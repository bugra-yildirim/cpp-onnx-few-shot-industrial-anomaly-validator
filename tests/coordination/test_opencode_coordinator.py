"""Deterministic coordinator tests; no provider, WSL or application runtime."""

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from opencode_coordinator import Coordinator, FileLock, QueueError, RpcError, atomic_json


class FakeWorkspace:
    def __init__(self):
        self.files = {"code.txt": "old", "docs/note.md": "unchanged"}
        self.revision = "a" * 40
        self.is_dirty = False

    def head(self):
        return self.revision

    def dirty(self):
        return self.is_dirty

    def snapshot(self):
        return {"files": dict(self.files), "head": self.head(),
                "branch": "test", "upstream_head": "b" * 40}


class FakeOpenCode:
    def __init__(self):
        self.sessions = {}
        self.lose_prompt_ack = False
        self.fail_poll = False

    def call(self, operation, body=None, **params):
        if operation == "session.create":
            sid = body["id"]
            self.sessions.setdefault(sid, {"info": {"id": sid, "location": body["location"]},
                                           "messages": [], "active": False})
            return {"data": self.sessions[sid]["info"]}
        if operation == "session.prompt":
            session = self.sessions[params["sessionID"]]
            if not any(m["id"] == body["id"] for m in session["messages"]):
                session["messages"].append({"id": body["id"], "type": "user", "text": body["text"]})
                session["active"] = True
            if self.lose_prompt_ack:
                self.lose_prompt_ack = False
                raise RpcError("Lost acknowledgement after server queued prompt")
            return {"data": {"id": body["id"]}}
        if operation == "session.active":
            if self.fail_poll:
                raise RpcError("Local RPC timeout; worker state unknown")
            return {"data": {sid: {} for sid, value in self.sessions.items() if value["active"]}}
        session = self.sessions[params["sessionID"]]
        if operation == "session.get":
            return {"data": session["info"]}
        if operation == "session.interrupt":
            session["active"] = False
            session["messages"].append({"id": "idle-cancel", "type": "idle", "outcome": "interrupted"})
            return {"interrupted": True}
        raise AssertionError(operation)

    def export(self, sid):
        return copy.deepcopy(self.sessions[sid])

    def finish(self, sid, text="OC-TEST COMPLETE", finish="stop", outcome="succeeded"):
        session = self.sessions[sid]
        session["active"] = False
        session["info"]["outcome"] = outcome
        session["messages"].extend([
            {"id": "assistant-final", "type": "assistant", "finish": finish,
             "content": [{"type": "text", "text": text}]},
            {"id": "idle-final", "type": "idle", "outcome": outcome},
        ])


class CoordinatorTests(unittest.TestCase):
    def setUp(self):
        cache = ROOT / "tmp/coordinator_tests"
        cache.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=cache)
        self.root = Path(self.temp.name).resolve()
        assert self.root.is_relative_to(cache.resolve())
        (self.root / "tasks").mkdir()
        self.workspace = FakeWorkspace()
        self.client = FakeOpenCode()
        self.clock = 1000.0
        self.config = {"model": {"providerID": "test", "id": "fake"}}
        self.queue = self.new_queue()

    def tearDown(self):
        assert self.root.is_relative_to((ROOT / "tmp/coordinator_tests").resolve())
        self.temp.cleanup()

    def new_queue(self):
        return Coordinator(self.root, self.config, self.client, self.workspace, now=lambda: self.clock)

    def spec(self, name="OC-TEST", **overrides):
        (self.root / "tasks" / (name + ".md")).write_text("Do the bounded test", encoding="utf-8")
        data = {"schema_version": 1, "id": name, "prompt_file": f"tasks/{name}.md",
                "read_paths": ["AGENTS.md", "docs/**"], "write_paths": [],
                "shell_commands": [], "completion_marker": "OC-TEST COMPLETE", **overrides}
        path = self.root / "tasks" / (name + ".json")
        path.write_text(json.dumps(data), encoding="utf-8")
        return path

    def start_job(self, **overrides):
        job = self.queue.enqueue(self.spec(**overrides))
        self.queue.tick()
        return self.queue.get(job["id"])

    def test_enqueue_idempotent_and_rejects_changed_same_id(self):
        path = self.spec()
        first = self.queue.enqueue(path)
        self.assertEqual(first["session_id"], self.queue.enqueue(path)["session_id"])
        (self.root / "tasks/OC-TEST.md").write_text("changed", encoding="utf-8")
        with self.assertRaises(QueueError):
            self.queue.enqueue(path)

    def test_paths_and_wildcard_shell_permissions_are_rejected(self):
        for value in ["../secret", "/absolute", "C:/outside", ".git/config", ".GIT/config",
                      ".AGENT_STATE/jobs/**", "**"]:
            with self.subTest(value=value), self.assertRaises(QueueError):
                self.queue.enqueue(self.spec(read_paths=[value]))
        with self.assertRaises(QueueError):
            self.queue.enqueue(self.spec(shell_commands=["python *"]))

    def test_upstream_read_can_be_granted_but_upstream_write_is_rejected(self):
        job = self.queue.enqueue(self.spec(read_paths=["third_party/PromptAD/**"]))
        self.assertTrue(any(rule["resource"] == "third_party/PromptAD/**" and rule["action"] == "read"
                            for rule in self.queue.permissions(job)))
        with self.assertRaises(QueueError):
            self.queue.enqueue(self.spec("OC-UPSTREAM", write_paths=["third_party/PromptAD/**"]))

    def test_readonly_policy_retains_tool_and_denies_edits(self):
        job = self.queue.enqueue(self.spec())
        rules = self.queue.permissions(job)
        self.assertEqual(rules[0], {"action": "*", "resource": "*", "effect": "deny"})
        self.assertTrue(any(r["action"] == "read" and r["resource"] == "AGENTS.md" for r in rules))
        self.assertFalse(any(r["action"] in {"edit", "shell", "subagent"} for r in rules))

    def test_lost_prompt_ack_reuses_ids_without_duplicate_generation(self):
        self.client.lose_prompt_ack = True
        job = self.queue.enqueue(self.spec())
        self.assertEqual(self.queue.tick()["status"], "DISPATCHING")
        recovered = self.new_queue()
        self.assertEqual(recovered.tick()["status"], "RUNNING")
        self.assertEqual(len(self.client.sessions), 1)
        self.assertEqual(len(self.client.sessions[job["session_id"]]["messages"]), 1)

    def test_long_response_and_rpc_timeout_do_not_resubmit_or_cancel(self):
        job = self.start_job()
        self.clock += 601
        self.client.fail_poll = True
        self.assertEqual(self.queue.tick()["status"], "RUNNING")
        self.client.fail_poll = False
        self.queue.tick()
        self.assertTrue(self.queue.get(job["id"])["soft_warning"])
        self.assertTrue(self.client.sessions[job["session_id"]]["active"])
        self.assertEqual(len(self.client.sessions[job["session_id"]]["messages"]), 1)

    def test_restart_and_stale_outcome_do_not_complete_running_job(self):
        job = self.start_job()
        self.client.sessions[job["session_id"]]["info"]["outcome"] = "interrupted"
        self.assertEqual(self.new_queue().tick()["status"], "RUNNING")

    def test_enqueued_settings_are_frozen_across_config_changes(self):
        job = self.queue.enqueue(self.spec())
        self.queue.config["model"]["id"] = "changed-later"
        self.queue.config["hard_deadline_seconds"] = 1
        self.queue.tick()
        self.clock += 2
        self.assertEqual(self.queue.tick()["status"], "RUNNING")
        saved = self.queue.get(job["id"])
        self.assertEqual(saved["settings"]["model"]["id"], "fake")
        self.assertEqual(saved["settings"]["hard_deadline_seconds"], 1800)

    def test_final_response_waits_for_manual_acceptance(self):
        job = self.start_job()
        self.client.finish(job["session_id"])
        self.assertEqual(self.queue.tick()["status"], "REVIEW_READY")
        self.assertTrue((self.root / "reports/agent_runs/OC-TEST/worker_report.md").exists())
        result = self.queue.review(job["id"], "accepted", "Independently verified receipt")
        self.assertEqual(result["status"], "ACCEPTED")

    def test_second_job_is_not_dispatched_until_review(self):
        first = self.start_job()
        self.queue.enqueue(self.spec("OC-NEXT"))
        self.client.finish(first["session_id"])
        self.queue.tick()
        self.queue.tick()
        self.assertEqual(len(self.client.sessions), 1)
        self.queue.review(first["id"], "accepted", "Reviewed")
        self.queue.tick()
        self.assertEqual(len(self.client.sessions), 2)

    def test_length_text_and_stop_continuation_are_both_reported_in_order(self):
        job = self.start_job()
        session = self.client.sessions[job["session_id"]]
        session["messages"].extend([
            {"id": "assistant-length", "type": "assistant", "finish": "length",
             "content": [{"type": "text", "text": "first visible half"}]},
            {"id": "assistant-stop", "type": "assistant", "finish": "stop",
             "content": [{"type": "text", "text": "continuation OC-TEST COMPLETE"}]},
        ])
        session["active"] = False
        session["info"]["outcome"] = "succeeded"
        session["messages"].append({"id": "idle-final", "type": "idle", "outcome": "succeeded"})
        self.assertEqual(self.queue.tick()["status"], "REVIEW_READY")
        report = (self.root / "reports/agent_runs/OC-TEST/worker_report.md").read_text()
        self.assertIn("first visible half\ncontinuation OC-TEST COMPLETE", report)

    def test_textless_terminal_error_after_marker_never_reaches_review(self):
        job = self.start_job()
        session = self.client.sessions[job["session_id"]]
        session["messages"].extend([
            {"id": "assistant-stop", "type": "assistant", "finish": "stop",
             "content": [{"type": "text", "text": "earlier reply OC-TEST COMPLETE"}]},
            {"id": "assistant-error", "type": "assistant", "finish": "error", "error": "provider failed",
             "content": []},
        ])
        session["active"] = False
        session["info"]["outcome"] = "succeeded"
        session["messages"].append({"id": "idle-final", "type": "idle", "outcome": "succeeded"})
        self.assertEqual(self.queue.tick()["status"], "FAILED")
        self.assertNotEqual(self.queue.get(job["id"])["status"], "REVIEW_READY")

    def test_empty_terminal_stop_preserves_prior_text_and_reaches_review(self):
        job = self.start_job()
        session = self.client.sessions[job["session_id"]]
        session["messages"].extend([
            {"id": "assistant-length", "type": "assistant", "finish": "length",
             "content": [{"type": "text", "text": "truncated but complete OC-TEST COMPLETE"}]},
            {"id": "assistant-empty-stop", "type": "assistant", "finish": "stop", "content": []},
        ])
        session["active"] = False
        session["info"]["outcome"] = "succeeded"
        session["messages"].append({"id": "idle-final", "type": "idle", "outcome": "succeeded"})
        self.assertEqual(self.queue.tick()["status"], "REVIEW_READY")
        report = (self.root / "reports/agent_runs/OC-TEST/worker_report.md").read_text()
        self.assertIn("truncated but complete OC-TEST COMPLETE", report)

    def test_old_response_and_reasoning_or_tool_payloads_are_excluded(self):
        job = self.start_job()
        session = self.client.sessions[job["session_id"]]
        session["messages"][0:0] = [
            {"id": "old-assistant", "type": "assistant", "finish": "stop",
             "content": [{"type": "text", "text": "OLD RESPONSE TEXT"}]},
            {"id": "old-idle", "type": "idle", "outcome": "succeeded"},
        ]
        session["messages"].extend([
            {"id": "assistant-reasoning", "type": "assistant", "finish": "stop",
             "content": [{"type": "reasoning", "text": "PRIVATE REASONING"}]},
            {"id": "assistant-tools", "type": "assistant",
             "content": [{"type": "tool", "name": "read", "text": "TOOL PAYLOAD",
                          "state": {"status": "completed"}}]},
            {"id": "assistant-final", "type": "assistant", "finish": "stop",
             "content": [{"type": "text", "text": "current visible response OC-TEST COMPLETE"}]},
            {"id": "idle-final", "type": "idle", "outcome": "succeeded"},
        ])
        session["active"] = False
        session["info"]["outcome"] = "succeeded"
        self.assertEqual(self.queue.tick()["status"], "REVIEW_READY")
        report = (self.root / "reports/agent_runs/OC-TEST/worker_report.md").read_text()
        self.assertIn("current visible response OC-TEST COMPLETE", report)
        for excluded in ("OLD RESPONSE TEXT", "PRIVATE REASONING", "TOOL PAYLOAD"):
            self.assertNotIn(excluded, report)

    def test_earlier_stop_does_not_excuse_incomplete_terminal_response(self):
        job = self.start_job()
        session = self.client.sessions[job["session_id"]]
        session["messages"].extend([
            {"id": "assistant-early-stop", "type": "assistant", "finish": "stop",
             "content": [{"type": "text", "text": "earlier reply OC-TEST COMPLETE"}]},
            {"id": "assistant-length", "type": "assistant", "finish": "length",
             "content": [{"type": "text", "text": "later truncated tail"}]},
            {"id": "idle-final", "type": "idle", "outcome": "succeeded"},
        ])
        session["active"] = False
        session["info"]["outcome"] = "succeeded"
        self.assertEqual(self.queue.tick()["status"], "FAILED")
        with self.assertRaises(QueueError):
            self.queue.review(job["id"], "accepted", "Cannot accept incomplete terminal output")

    def test_marker_with_unsuccessful_idle_never_reaches_review(self):
        job = self.start_job()
        self.client.finish(job["session_id"], outcome="interrupted")
        self.assertEqual(self.queue.tick()["status"], "FAILED")
        self.assertNotEqual(self.queue.get(job["id"])["status"], "REVIEW_READY")

    def test_missing_marker_and_truncated_reply_fail(self):
        for finish, text in [("stop", "not complete"), ("length", "OC-TEST COMPLETE")]:
            with self.subTest(finish=finish):
                job = self.start_job(name="OC-TEST" if finish == "stop" else "OC-TRUNC")
                self.client.finish(job["session_id"], text=text, finish=finish)
                self.assertEqual(self.queue.tick()["status"], "FAILED")
                with self.assertRaises(QueueError):
                    self.queue.review(job["id"], "accepted", "Cannot accept failed output")
                self.queue.review(job["id"], "revision_required", "New task needed")

    def test_historical_report_identity_is_not_reused(self):
        (self.root / "reports/agent_runs/OC-TEST").mkdir(parents=True)
        with self.assertRaises(QueueError):
            self.queue.enqueue(self.spec())

    def test_lost_ack_dispatch_also_has_a_hard_deadline(self):
        self.client.lose_prompt_ack = True
        job = self.queue.enqueue(self.spec())
        self.queue.tick()
        self.clock += 1801
        self.assertEqual(self.queue.tick()["status"], "TIMED_OUT")
        self.assertFalse(self.client.sessions[job["session_id"]]["active"])

    def test_old_idle_event_cannot_complete_current_message(self):
        job = self.start_job()
        session = self.client.sessions[job["session_id"]]
        session["active"] = False
        session["messages"].insert(0, {"id": "old", "type": "idle", "outcome": "succeeded"})
        self.assertEqual(self.queue.tick()["status"], "RUNNING")

    def test_write_job_detects_an_additional_outside_edit(self):
        job = self.start_job(write_paths=["code.txt"])
        self.workspace.files.update({"code.txt": "authorized", "docs/note.md": "outside"})
        self.client.finish(job["session_id"])
        self.assertEqual(self.queue.tick()["status"], "BLOCKED")
        self.assertEqual(self.queue.get(job["id"])["changes"]["outside_allowed_paths"], ["docs/note.md"])

    def test_readonly_source_mutation_is_blocked_and_preserved(self):
        job = self.start_job()
        self.workspace.files["code.txt"] = "unexpected"
        self.client.finish(job["session_id"])
        self.assertEqual(self.queue.tick()["status"], "BLOCKED")
        self.assertEqual(self.workspace.files["code.txt"], "unexpected")

    def test_scoped_edit_allowed_but_outside_edit_is_blocked(self):
        job = self.start_job(write_paths=["code.txt"])
        self.workspace.files["code.txt"] = "authorized"
        self.client.finish(job["session_id"])
        self.assertEqual(self.queue.tick()["status"], "REVIEW_READY")
        self.assertEqual(self.queue.get(job["id"])["changes"]["outside_allowed_paths"], [])

    def test_dirty_write_job_and_changed_head_are_blocked_before_submission(self):
        self.workspace.is_dirty = True
        job = self.queue.enqueue(self.spec(write_paths=["code.txt"]))
        self.assertEqual(self.queue.tick()["status"], "BLOCKED")
        self.assertEqual(len(self.client.sessions), 0)
        self.queue.review(job["id"], "revision_required", "Preserve user work")
        self.workspace.is_dirty = False
        self.queue.enqueue(self.spec("OC-NEXT"))
        self.workspace.revision = "c" * 40
        self.assertEqual(self.queue.tick()["status"], "BLOCKED")
        self.assertEqual(len(self.client.sessions), 0)

    def test_hard_deadline_interrupts_once_and_requires_attention(self):
        job = self.start_job()
        self.clock += 1801
        self.assertEqual(self.queue.tick()["status"], "TIMED_OUT")
        evidence = json.loads((self.root / "reports/agent_runs/OC-TEST/run.json").read_text())
        self.assertEqual(evidence["status"], "TIMED_OUT")
        self.assertFalse(evidence["remote_may_be_active"])
        self.assertFalse(self.client.sessions[job["session_id"]]["active"])
        self.assertEqual(self.queue.tick()["status"], "TIMED_OUT")

    def test_cancel_does_not_overwrite_completed_evidence(self):
        job = self.start_job()
        self.client.finish(job["session_id"])
        self.queue.tick()
        report = self.root / "reports/agent_runs/OC-TEST/worker_report.md"
        original = report.read_bytes()
        with self.assertRaises(QueueError):
            self.queue.cancel(job["id"])
        self.assertEqual(report.read_bytes(), original)

    def test_cancel_queued_job_never_submits_to_provider(self):
        job = self.queue.enqueue(self.spec())
        self.assertEqual(self.queue.cancel(job["id"])["status"], "REVISION_REQUIRED")
        self.assertEqual(self.client.sessions, {})

    def test_excess_tool_budget_stops_the_worker(self):
        job = self.start_job(max_tool_calls=1)
        self.client.sessions[job["session_id"]]["messages"].append({
            "id": "tools", "type": "assistant", "content": [
                {"type": "tool", "name": "read", "state": {"status": "completed"}},
                {"type": "tool", "name": "read", "state": {"status": "completed"}},
            ]})
        self.assertEqual(self.queue.tick()["status"], "BLOCKED")
        self.assertFalse(self.client.sessions[job["session_id"]]["active"])

    def test_atomic_failure_preserves_previous_state(self):
        path = self.root / "state.json"
        atomic_json(path, {"old": True})
        with patch("opencode_coordinator.os.replace", side_effect=OSError("injected")):
            with self.assertRaises(OSError):
                atomic_json(path, {"new": True})
        self.assertEqual(json.loads(path.read_text()), {"old": True})
        self.assertEqual(list(self.root.glob("*.tmp")), [])

    def test_os_lock_prevents_two_runners(self):
        path = self.root / "runner.lock"
        with FileLock(path):
            with self.assertRaises(QueueError):
                with FileLock(path):
                    self.fail("Second runner acquired lock")
        with FileLock(path):
            pass


if __name__ == "__main__":
    unittest.main()
