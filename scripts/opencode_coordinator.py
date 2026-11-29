"""Project-local asynchronous OpenCode queue; Python standard library only.

Host coordination tooling, not the Linux model/runtime or Phase 0 test package.
Workers never accept their own results. Runtime state stays in .agent_state/.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import uuid
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ACTIVE = {"DISPATCHING", "RUNNING"}
ATTENTION = {"REVIEW_READY", "BLOCKED", "FAILED", "TIMED_OUT"}
DEFAULTS = {"schema_version": 1, "poll_seconds": 30, "rpc_timeout_seconds": 25,
            "soft_deadline_seconds": 600, "hard_deadline_seconds": 1800,
            "max_tool_calls": 24}


class QueueError(RuntimeError):
    """Actionable local queue error."""


class RpcError(QueueError):
    """Transport/API failure; do not infer that a model task was not submitted."""


def redact(text: str) -> str:
    return re.sub(r"gh[pousr]_[A-Za-z0-9]+|github_pat_[A-Za-z0-9_]+|AKIA[A-Z0-9]{16}",
                  "[REDACTED]", text)


def clean_error(value: object) -> str:
    return redact(str(value))[:1200]


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def atomic_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + "." + uuid.uuid4().hex + ".tmp")
    try:
        with temp.open("w", encoding="utf-8", newline="\n") as stream:
            json.dump(value, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


class FileLock:
    """OS-held lock released on exit/crash; PID files are not the lock."""

    def __init__(self, path: Path):
        self.path = path
        self.stream = None

    def __enter__(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.stream = self.path.open("a+b")
        if self.path.stat().st_size == 0:
            self.stream.write(b"0")
            self.stream.flush()
        self.stream.seek(0)
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(self.stream.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(self.stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as error:
            self.stream.close()
            raise QueueError(f"Coordinator lock busy: {self.path.name}") from error
        return self

    def __exit__(self, *_):
        if os.name == "nt":
            import msvcrt
            self.stream.seek(0)
            msvcrt.locking(self.stream.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            fcntl.flock(self.stream, fcntl.LOCK_UN)
        self.stream.close()


def discover_cli(override: str | None = None) -> str:
    explicit = override or os.environ.get("PROMPTAD_OPENCODE_CLI")
    if explicit:
        if not Path(explicit).is_file():
            raise QueueError("Configured OpenCode CLI does not exist")
        if Path(explicit).suffix.lower() in {".cmd", ".bat"}:
            raise QueueError("Use the native OpenCode executable, not a shell shim")
        return str(Path(explicit).resolve())
    found = shutil.which("opencode")
    if found and Path(found).suffix.lower() not in {".cmd", ".bat"}:
        return found
    base = Path(os.environ.get("APPDATA", "")) / "ai.opencode.desktop/cli"
    candidates = list(base.glob("*/opencode-cli.exe"))
    if not candidates:
        raise QueueError("OpenCode CLI not found; set PROMPTAD_OPENCODE_CLI or --cli")
    def version(path):
        return tuple(int(part) for part in re.findall(r"\d+", path.parent.name))
    return str(max(candidates, key=version))


class OpenCode:
    """Use OpenCode's own local authenticated CLI, without reading credentials."""

    def __init__(self, cli: str, root: Path, timeout: float):
        self.cli, self.root, self.timeout = cli, root, timeout

    def call(self, operation: str, body: dict | None = None, **params) -> dict:
        args = [self.cli, "api", operation]
        if body is not None:
            args += ["--data", json.dumps(body, ensure_ascii=False)]
        for key, value in params.items():
            args += ["--param", f"{key}={value}"]
        return self._run(args)

    def export(self, session: str) -> dict:
        return self._run([self.cli, "session", "export", session])

    def _run(self, args: list[str]) -> dict:
        try:
            result = subprocess.run(args, cwd=self.root, capture_output=True, text=True,
                                    encoding="utf-8", timeout=self.timeout, check=False)
        except (OSError, subprocess.TimeoutExpired) as error:
            raise RpcError(clean_error(error)) from error
        if result.returncode:
            raise RpcError(clean_error(result.stderr or result.stdout))
        try:
            value = json.loads(result.stdout) if result.stdout.strip() else {}
        except ValueError as error:
            raise RpcError("OpenCode returned non-JSON output") from error
        if not isinstance(value, dict) or value.get("error"):
            raise RpcError(clean_error(value.get("error") if isinstance(value, dict) else value))
        return value


class GitWorkspace:
    def __init__(self, root: Path):
        self.root = root

    def git(self, *args, root=None) -> str:
        result = subprocess.run(["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
                                 "-C", str(root or self.root), *args], capture_output=True,
                                text=True, encoding="utf-8", timeout=25, check=False)
        if result.returncode:
            raise QueueError(clean_error(result.stderr))
        return result.stdout.strip()

    def head(self) -> str:
        return self.git("rev-parse", "HEAD")

    def branch(self) -> str:
        return self.git("branch", "--show-current")

    def dirty(self) -> bool:
        return bool(self.git("status", "--porcelain"))

    def snapshot(self) -> dict:
        files = {}
        for repo, prefix in [(self.root, ""), (self.root / "third_party/PromptAD", "third_party/PromptAD/")]:
            if not repo.is_dir():
                raise QueueError("Expected initialized PromptAD workspace")
            names = self.git("ls-files", "--cached", "--others", "--exclude-standard", "-z", root=repo)
            for name in names.split("\0"):
                path = repo / name
                relative = prefix + name
                if not name or relative.startswith(".agent_state/"):
                    continue
                if path.is_symlink():
                    files[relative] = hashlib.sha256(os.readlink(path).encode()).hexdigest()
                elif path.is_file():
                    files[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
        return {"files": files, "head": self.head(), "branch": self.branch(),
                "upstream_head": self.git("rev-parse", "HEAD", root=self.root / "third_party/PromptAD")}


def safe_pattern(value: str, writable: bool = False) -> str:
    if not isinstance(value, str):
        raise QueueError("Paths must be strings")
    value = value.replace("\\", "/")
    plain = value[:-3] if value.endswith("/**") else value
    if (not plain or plain.startswith("/") or ":" in plain
            or any(part.lower() in {"..", ".git", ".agent_state"} for part in plain.split("/"))
            or any(char in plain for char in "*?[]")
            or writable and plain.split("/")[0].lower() == "third_party"):
        raise QueueError(f"Unsafe or unsupported repo-relative path: {value}")
    if writable and plain.startswith("reports/agent_runs"):
        raise QueueError("Worker reports are collected by the controller, not edited by workers")
    return value


def matches(path: str, pattern: str) -> bool:
    return path == pattern or pattern.endswith("/**") and path.startswith(pattern[:-3] + "/")


class Coordinator:
    def __init__(self, root: Path, config: dict, client, workspace=None, now=time.time):
        self.root, self.config, self.client = root, {**DEFAULTS, **config}, client
        self.workspace = workspace or GitWorkspace(root)
        self.now = now
        self.state = root / ".agent_state"
        (self.state / "jobs").mkdir(parents=True, exist_ok=True)

    def jobs(self) -> list[dict]:
        return sorted((read_json(p) for p in (self.state / "jobs").glob("*.json")),
                      key=lambda j: (j["created_at"], j["id"]))

    def save(self, job: dict) -> None:
        job["updated_at"] = self.now()
        atomic_json(self.state / "jobs" / (job["id"] + ".json"), job)

    def event(self, job: dict, status: str, note: str = "") -> None:
        job["status"] = status
        job.setdefault("events", []).append({"at": self.now(), "status": status, "note": clean_error(note)})
        self.save(job)

    def enqueue(self, spec_path: Path) -> dict:
        spec_path = spec_path.resolve()
        if not spec_path.is_relative_to(self.root / "tasks"):
            raise QueueError("Task specs must be inside this project's tasks directory")
        spec = read_json(spec_path)
        allowed = {"schema_version", "id", "prompt_file", "read_paths", "write_paths", "shell_commands",
                   "completion_marker", "baseline", "hard_deadline_seconds", "max_tool_calls"}
        if spec.keys() - allowed or spec.get("schema_version") != 1:
            raise QueueError("Unknown task schema/fields")
        task_id = spec.get("id", "")
        if not re.fullmatch(r"[A-Z][A-Z0-9-]{2,63}", task_id):
            raise QueueError("Invalid task ID")
        prompt_path = (self.root / safe_pattern(spec["prompt_file"])).resolve()
        if not prompt_path.is_relative_to(self.root / "tasks"):
            raise QueueError("Prompt must stay in tasks/")
        prompt = prompt_path.read_text(encoding="utf-8")
        for key in ("read_paths", "write_paths"):
            if not isinstance(spec.get(key, []), list):
                raise QueueError(f"{key} must be a list")
            spec[key] = [safe_pattern(p, writable=key == "write_paths") for p in spec.get(key, [])]
            for pattern in spec[key]:
                target = self.root / (pattern[:-3] if pattern.endswith("/**") else pattern)
                if not target.resolve().is_relative_to(self.root):
                    raise QueueError("Permission path resolves outside this checkout")
        for command in spec.get("shell_commands", []):
            if not command.strip() or any(char in command for char in "*?[]\r\n"):
                raise QueueError("Shell permissions must be nonempty exact single-line commands")
        marker = spec.get("completion_marker")
        if not isinstance(marker, str) or len(marker) < 5:
            raise QueueError("Explicit completion marker required")
        for key in ("hard_deadline_seconds", "max_tool_calls"):
            if key in spec and (not isinstance(spec[key], int) or spec[key] < 1):
                raise QueueError(f"{key} must be a positive integer")
            if key in spec and spec[key] > self.config[key]:
                raise QueueError(f"{key} exceeds the project maximum")
        digest = hashlib.sha256((json.dumps(spec, sort_keys=True) + prompt).encode()).hexdigest()
        existing = self.state / "jobs" / (task_id + ".json")
        if existing.exists():
            job = read_json(existing)
            if job["task_digest"] != digest:
                raise QueueError("Task ID already exists with different content; use a new ID")
            return job
        if (self.root / "reports/agent_runs" / task_id).exists():
            raise QueueError("Task ID already has historical reports; use a new ID")
        head = self.workspace.head()
        if spec.get("baseline", "current") not in {"current", head}:
            raise QueueError("Task baseline does not match current HEAD")
        job = {"schema_version": 1, "id": task_id, "spec": spec, "prompt": prompt,
               "task_digest": digest, "baseline_head": head, "created_at": self.now(),
               "status": "QUEUED", "session_id": "ses_" + uuid.uuid4().hex,
               "message_id": "msg_" + uuid.uuid4().hex, "events": [], "rpc_errors": 0,
               "remote_may_be_active": False}
        job["settings"] = json.loads(json.dumps(self.config))
        for key in ("hard_deadline_seconds", "max_tool_calls"):
            if key in spec:
                job["settings"][key] = spec[key]
        self.event(job, "QUEUED")
        return job

    def permissions(self, job: dict) -> list[dict]:
        spec = job["spec"]
        rules = [{"action": "*", "resource": "*", "effect": "deny"}]
        # This provider rejects tools=[]; always retain one narrow real read tool.
        for path in dict.fromkeys(["AGENTS.md", *spec["read_paths"], *spec["write_paths"]]):
            rules.append({"action": "read", "resource": path, "effect": "allow"})
        for path in spec["write_paths"]:
            rules.append({"action": "edit", "resource": path, "effect": "allow"})
        for command in spec.get("shell_commands", []):
            rules.append({"action": "shell", "resource": command, "effect": "allow"})
        return rules

    def dispatch(self, job: dict) -> None:
        if job["status"] == "QUEUED":
            if self.workspace.head() != job["baseline_head"]:
                self.event(job, "BLOCKED", "HEAD changed since enqueue; review/requeue explicitly")
                return
            if job["spec"]["write_paths"] and self.workspace.dirty():
                self.event(job, "BLOCKED", "Write jobs require a clean reviewed worktree")
                return
            job["before"] = self.workspace.snapshot()
            job["started_at"] = self.now()
            # Persist IDs and intent BEFORE side effects; retries reuse the same IDs.
            self.event(job, "DISPATCHING")
        created = self.client.call("session.create", {
            "id": job["session_id"], "title": "PromptAD " + job["id"],
            "agent": "build" if job["spec"]["write_paths"] else "plan",
            "model": job.get("settings", self.config)["model"], "location": {"directory": str(self.root)},
            "permissions": self.permissions(job),
            "metadata": {"task": job["id"], "controller": "PromptAD coordinator"}})["data"]
        if Path(created["location"]["directory"]).resolve() != self.root:
            self.event(job, "BLOCKED", "OpenCode session location mismatch")
            return
        text = (f"Project-scoped task {job['id']}; baseline {job['baseline_head']}.\n"
                "Follow AGENTS.md and this task. No subagents, commit/push/merge, OS settings, "
                "dependency installation or learning-gate claims. Only the granted paths/commands "
                "are authorized. If blocked, report it; do not bypass permissions.\n\n" + job["prompt"])
        self.client.call("session.prompt", {"id": job["message_id"], "text": text},
                         sessionID=job["session_id"])
        job["remote_may_be_active"] = True
        self.event(job, "RUNNING")

    def changes(self, job: dict) -> dict:
        after = self.workspace.snapshot()
        before = job["before"]
        old, new = before["files"], after["files"]
        changed = sorted(name for name in old.keys() | new.keys() if old.get(name) != new.get(name))
        outside = [name for name in changed if not any(matches(name, p) for p in job["spec"]["write_paths"])]
        metadata = [key for key in ("head", "branch", "upstream_head") if before[key] != after[key]]
        return {"changed_files": changed, "outside_allowed_paths": outside, "git_metadata_changes": metadata}

    def halt(self, job: dict, status: str, reason: str) -> None:
        try:
            self.client.call("session.interrupt", sessionID=job["session_id"])
            active = self.client.call("session.active")["data"]
            job["remote_may_be_active"] = job["session_id"] in active
        except RpcError as error:
            job["remote_may_be_active"] = True
            job["last_error"] = clean_error(error)
        if "before" in job:
            job["changes"] = self.changes(job)
        self.event(job, status, reason)
        self.report(job, "# Coordinator stop record\n\nNo worker final reply accepted.\n\n" + reason, [])

    def poll(self, job: dict) -> None:
        elapsed = self.now() - job["started_at"]
        settings = job.get("settings", self.config)
        deadline = job["spec"].get("hard_deadline_seconds", settings["hard_deadline_seconds"])
        if elapsed >= deadline:
            self.halt(job, "TIMED_OUT", "Total job deadline reached; no automatic resubmission")
            return
        if elapsed >= settings["soft_deadline_seconds"] and not job.get("soft_warning"):
            job["soft_warning"] = True
            job["events"].append({"at": self.now(), "status": "RUNNING", "note": "Soft time threshold; job continues"})
        active = self.client.call("session.active")["data"]
        info = self.client.call("session.get", sessionID=job["session_id"])["data"]
        transcript = self.client.export(job["session_id"])
        messages = transcript["messages"]
        start = next((i for i, m in enumerate(messages) if m.get("id") == job["message_id"]), None)
        relevant = messages[start:] if start is not None else []
        tools = [part for m in relevant if m.get("type") == "assistant"
                 for part in m.get("content", []) if part.get("type") == "tool"]
        job["tool_calls"] = len(tools)
        job["last_observed_at"] = self.now()
        job["remote_may_be_active"] = job["session_id"] in active
        budget = job["spec"].get("max_tool_calls", settings["max_tool_calls"])
        if len(tools) > budget:
            self.halt(job, "BLOCKED", "Total tool-call budget exceeded")
            return
        if job["remote_may_be_active"] or start is None:
            self.save(job)
            return
        # Ignore stale outcome metadata; require an idle event after OUR message.
        idle = next((m for m in reversed(relevant) if m.get("type") == "idle"), None)
        if idle is None:
            self.save(job)
            return
        # Collect ordered visible text after OUR prompt, including length-truncated
        # continuation blocks. Reasoning/tool parts are never report text.
        assistants = [m for m in relevant if m.get("type") == "assistant"]
        # The actual terminal assistant decides completion even without visible text.
        terminal = assistants[-1] if assistants else None
        text_blocks = [m for m in assistants
                       if any(p.get("type") == "text" for p in m.get("content", []))]
        text = "\n".join(p.get("text", "") for m in text_blocks
                         for p in m.get("content", []) if p.get("type") == "text")
        job["changes"] = self.changes(job)
        job["server_outcome"] = idle.get("outcome", info.get("outcome"))
        if job["changes"]["outside_allowed_paths"] or job["changes"]["git_metadata_changes"]:
            self.event(job, "BLOCKED", "Unexpected source/Git changes; preserved for review, never reset")
        # An earlier stop does not excuse a later incomplete terminal response.
        elif (job["server_outcome"] != "succeeded" or terminal is None
              or terminal.get("finish") != "stop"
              or job["spec"]["completion_marker"] not in text):
            errors = [m.get("error") for m in relevant if m.get("error")]
            job["last_error"] = clean_error(errors[-1] if errors else "Missing successful final response/marker")
            self.event(job, "FAILED", job["last_error"])
        else:
            self.event(job, "REVIEW_READY", "Worker finished; independent acceptance required")
        self.report(job, text, tools)

    def report(self, job: dict, text: str, tools: list) -> None:
        directory = self.root / "reports/agent_runs" / job["id"]
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "worker_report.md").write_text(redact(text) + "\n", encoding="utf-8", newline="\n")
        evidence = {key: job.get(key) for key in ("id", "baseline_head", "session_id", "message_id",
                    "status", "started_at", "updated_at", "server_outcome", "tool_calls", "changes", "last_error",
                    "remote_may_be_active", "rpc_errors")}
        evidence["tools"] = [{"name": p.get("name"), "status": p.get("state", {}).get("status")}
                             for p in tools]
        evidence["scope"] = "Worker evidence only; not controller acceptance or project gate evidence"
        evidence["resolved_settings"] = job.get("settings", self.config)
        atomic_json(directory / "run.json", evidence)

    def tick(self) -> dict:
        jobs = self.jobs()
        job = next((j for j in jobs if j["status"] in ACTIVE), None)
        if job is None:
            attention = next((j for j in jobs if j["status"] in ATTENTION or j.get("remote_may_be_active")), None)
            if attention:
                return {"attention": attention["id"], "status": attention["status"]}
            job = next((j for j in jobs if j["status"] == "QUEUED"), None)
        if job is None:
            return {"status": "IDLE"}
        try:
            if job["status"] == "DISPATCHING" and self.now() - job["started_at"] >= job["spec"].get(
                    "hard_deadline_seconds", job.get("settings", self.config)["hard_deadline_seconds"]):
                self.halt(job, "TIMED_OUT", "Dispatch deadline reached; remote state checked before release")
                return {"id": job["id"], "status": job["status"]}
            if job["status"] in {"QUEUED", "DISPATCHING"}:
                self.dispatch(job)
            if job["status"] == "RUNNING":
                self.poll(job)
        except RpcError as error:
            job["rpc_errors"] += 1
            job["last_error"] = clean_error(error)
            self.save(job)  # Keep dispatch intent/IDs; never duplicate on lost ACK.
        except (QueueError, OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
            self.event(job, "BLOCKED", str(error))
        return {"id": job["id"], "status": job["status"], "last_error": job.get("last_error")}

    def review(self, task_id: str, verdict: str, note: str) -> dict:
        job = self.get(task_id)
        if job["status"] not in ATTENTION:
            raise QueueError("Job is not awaiting review")
        if job.get("remote_may_be_active"):
            raise QueueError("Remote execution may still be active; cancel/reconcile it first")
        if verdict == "accepted" and job["status"] != "REVIEW_READY":
            raise QueueError("Only REVIEW_READY can be accepted")
        status = "ACCEPTED" if verdict == "accepted" else "REVISION_REQUIRED"
        self.event(job, status, note)
        directory = self.root / "reports/agent_runs" / task_id
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "controller_review.md").write_text(
            f"# Controller review: {task_id}\n\nVerdict: {status}\n\n{note}\n", encoding="utf-8", newline="\n")
        return job

    def get(self, task_id: str) -> dict:
        if not re.fullmatch(r"[A-Z][A-Z0-9-]{2,63}", task_id):
            raise QueueError("Invalid task ID")
        path = self.state / "jobs" / (task_id + ".json")
        if not path.exists():
            raise QueueError("Unknown task ID")
        return read_json(path)

    def cancel(self, task_id: str) -> dict:
        job = self.get(task_id)
        if job["status"] == "QUEUED":
            self.event(job, "REVISION_REQUIRED", "Cancelled before dispatch")
        elif job["status"] in ACTIVE or job.get("remote_may_be_active"):
            self.halt(job, "BLOCKED", "Explicit cancellation; review required")
        else:
            raise QueueError("Finished/reviewed job cannot be cancelled; use review without replacing evidence")
        return job


def load_config(root: Path) -> dict:
    config = read_json(root / "configs/opencode-coordinator.json")
    if config.get("schema_version") != 1:
        raise QueueError("Unknown coordinator config version")
    for key in ("poll_seconds", "rpc_timeout_seconds", "soft_deadline_seconds", "hard_deadline_seconds", "max_tool_calls"):
        if not isinstance(config.get(key), int) or config[key] < 1:
            raise QueueError(f"Invalid config field: {key}")
    if config["soft_deadline_seconds"] >= config["hard_deadline_seconds"]:
        raise QueueError("Soft deadline must precede hard deadline")
    if not isinstance(config.get("model"), dict) or not all(
            isinstance(config["model"].get(k), str) and config["model"][k]
            for k in ("providerID", "id")):
        raise QueueError("A provider/model is required")
    return config


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", help="Native OpenCode executable; no credentials are read")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("doctor")
    commands.add_parser("status")
    commands.add_parser("stop", help="Stop watcher only; does not cancel the remote worker")
    enqueue = commands.add_parser("enqueue")
    enqueue.add_argument("spec", type=Path)
    run = commands.add_parser("run")
    run.add_argument("--watch", action="store_true", help="Keep watching the project queue")
    review = commands.add_parser("review")
    review.add_argument("id")
    review.add_argument("verdict", choices=["accepted", "revision_required"])
    review.add_argument("--note", required=True)
    cancel = commands.add_parser("cancel")
    cancel.add_argument("id")
    args = parser.parse_args()
    try:
        config = load_config(ROOT)
        state = ROOT / ".agent_state"
        state.mkdir(exist_ok=True)
        client = None if args.command in {"status", "stop", "enqueue", "review"} else OpenCode(
            discover_cli(args.cli), ROOT, config["rpc_timeout_seconds"])
        queue = Coordinator(ROOT, config, client)
        if args.command == "status":
            try:
                with FileLock(state / "runner.lock"):
                    running = False
            except QueueError:
                running = True
            print(json.dumps({"runner_running": running, "jobs": [{k: j.get(k) for k in
                ("id", "status", "session_id", "rpc_errors", "soft_warning", "last_error")}
                for j in queue.jobs()]}, ensure_ascii=False, indent=2))
        elif args.command == "doctor":
            location = client.call("location.get", **{"location[directory]": str(ROOT)})
            print(json.dumps({"cli": client.cli, "repository": str(ROOT), "head": queue.workspace.head(),
                              "api_reachable": bool(location), "model": config["model"]}, indent=2))
        elif args.command == "stop":
            (state / "stop").write_text("stop watcher\n", encoding="utf-8")
            print(json.dumps({"stop_requested": True, "remote_task_cancelled": False}))
        elif args.command == "run":
            with FileLock(state / "runner.lock"):
                (state / "stop").unlink(missing_ok=True)
                while True:
                    with FileLock(state / "state.lock"):
                        result = queue.tick()
                        atomic_json(state / "runner.json", {"pid": os.getpid(), "heartbeat": time.time(), **result})
                    print(json.dumps(result), flush=True)
                    if not args.watch or (state / "stop").exists():
                        break
                    # Check stop at most once per second; job polling remains infrequent.
                    for _ in range(config["poll_seconds"]):
                        if (state / "stop").exists():
                            break
                        time.sleep(1)
        else:
            with FileLock(state / "state.lock"):
                if args.command == "enqueue":
                    job = queue.enqueue(args.spec)
                elif args.command == "review":
                    job = queue.review(args.id, args.verdict, args.note)
                else:
                    job = queue.cancel(args.id)
                print(json.dumps({"id": job["id"], "status": job["status"]}, ensure_ascii=False))
        return 0
    except (QueueError, OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        print(json.dumps({"error": clean_error(error)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
