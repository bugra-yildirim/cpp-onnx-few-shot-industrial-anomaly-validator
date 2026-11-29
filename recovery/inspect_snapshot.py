"""Collect read-only evidence from the offline WSL recovery snapshot.

This helper is recovery tooling, not a replacement project checkout or an
environment lock. It never runs the recovered project's application code.
"""

import argparse
import ast
import email
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit


def git(root: Path, *args: str) -> dict:
    result = subprocess.run(
        ["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
         "-c", "core.filemode=false", "-C", str(root), *args],
        capture_output=True, text=True, encoding="utf-8", timeout=30,
        check=False,
    )
    return {"returncode": result.returncode, "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip()}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    base = args.snapshot.resolve()
    root = base / "home/halit/projects/cpp-onnx-few-shot-industrial-anomaly-validator"
    if not (root / ".git/HEAD").is_file():
        parser.error("Expected an extracted recovery snapshot with Git metadata")

    commands = {
        "head": ("rev-parse", "HEAD"),
        "history": ("log", "-15", "--format=%H %aI %s"),
        "refs": ("show-ref",),
        "status": ("status", "--porcelain=v1", "--untracked-files=all",
                   "--ignore-submodules=all"),
        "tracked_tree": ("ls-tree", "-r", "--long", "HEAD"),
        "upstream_gitlink": ("ls-tree", "HEAD", "third_party/PromptAD"),
        "fsck": ("fsck", "--full"),
        "tags": ("tag", "--list"),
        "reachable_objects": ("rev-list", "--objects", "--all"),
    }
    project = {name: git(root, *argv) for name, argv in commands.items()}
    remote = git(root, "config", "--get", "remote.origin.url")
    if remote["returncode"] == 0:
        parsed = urlsplit(remote["stdout"])
        remote["stdout"] = urlunsplit(
            (parsed.scheme, parsed.hostname or "", parsed.path, "", "")
        ) if parsed.scheme in {"http", "https"} else "[non-HTTP remote omitted]"
    project["remote_sanitized"] = remote
    upstream = root / "third_party/PromptAD"
    upstream_checks = {
        "head": git(upstream, "rev-parse", "HEAD"),
        "status": git(upstream, "status", "--porcelain=v1", "--untracked-files=all"),
        "fsck": git(upstream, "fsck", "--full"),
    }

    files = {}
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if not path.is_file() or ".git" in relative.parts or "__pycache__" in relative.parts:
            continue
        if relative.parts[0] == "third_party":
            continue
        content = path.read_bytes()
        files[relative.as_posix()] = {
            "bytes": len(content), "sha256": hashlib.sha256(content).hexdigest()
        }

    env_root = base / "home/halit/miniforge3/envs/promptad-repro"
    conda = []
    for path in sorted((env_root / "conda-meta").glob("*.json")):
        metadata = json.loads(path.read_text(encoding="utf-8"))
        conda.append({key: metadata.get(key) for key in ("name", "version", "build", "subdir")})
    pip = []
    for path in sorted((env_root / "lib/python3.10/site-packages").glob("*.dist-info/METADATA")):
        metadata = email.message_from_string(path.read_text(encoding="utf-8"))
        pip.append({"name": metadata["Name"], "version": metadata["Version"]})
    wanted = {"git", "gcc", "g++", "cmake", "clang", "build-essential", "ninja-build",
              "python3", "python3-pytest", "python3-ruff", "ruff"}
    installed = {}
    for block in (base / "var/lib/dpkg/status").read_text(encoding="utf-8").split("\n\n"):
        metadata = email.message_from_string(block)
        if metadata.get("Package") in wanted:
            installed[metadata["Package"]] = {
                "status": metadata.get("Status"), "version": metadata.get("Version")
            }

    source = (root / "scripts/audit_environment.py").read_text(encoding="utf-8")
    ast.parse(source, feature_version=(3, 10))
    evidence = {
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
        "mode": "offline read-only snapshot; Linux runtime NOT RUN",
        "original_repository": "/home/halit/projects/cpp-onnx-few-shot-industrial-anomaly-validator",
        "snapshot_root": str(root),
        "limitations": [
            "Windows content checks ignore executable-mode differences.",
            "No live remote query, Linux process, CUDA smoke, pytest, Ruff, CMake or CI run.",
            "Package metadata is inventory, not an environment export or proof of compatibility.",
        ],
        "project_git": project,
        "upstream_git": upstream_checks,
        "project_file_checksums": files,
        "historical_environment_audit": json.loads(
            (root / "reports/phase_00/environment_audit.json").read_text(encoding="utf-8")
        ),
        "conda_metadata": conda,
        "pip_metadata": pip,
        "dpkg_tool_records": {name: installed.get(name) for name in sorted(wanted)},
        "syntax_check": {"file": "scripts/audit_environment.py", "python_grammar": "3.10", "status": "PASS"},
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output), "head": project["head"],
                      "project_status": project["status"], "upstream_status": upstream_checks["status"],
                      "conda_records": len(conda), "pip_records": len(pip),
                      "project_files": len(files)}, indent=2))


if __name__ == "__main__":
    main()
