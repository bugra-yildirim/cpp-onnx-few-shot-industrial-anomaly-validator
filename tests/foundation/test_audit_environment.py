"""Regression checks for partial or failed environment observations."""

import importlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import audit_environment as audit


class AuditTests(unittest.TestCase):
    def test_failed_git_never_means_clean(self):
        failed = {"returncode": 128, "stdout": "", "stderr": "failed"}
        with patch.object(audit, "run_command", return_value=failed):
            info = audit.collect_git_info()
        self.assertIsNone(info["project_dirty"])
        self.assertIsNone(info["upstream_dirty"])
        self.assertEqual(info["status"], "error")

    def test_missing_nvidia_is_reported(self):
        with patch.object(audit.subprocess, "run", side_effect=FileNotFoundError("missing")):
            info = audit.collect_nvidia_info()
        self.assertFalse(info["available"])
        self.assertEqual(info["status"], "unavailable")

    def test_timeout_is_bounded_error(self):
        with patch.object(audit.subprocess, "run",
                          side_effect=subprocess.TimeoutExpired(["git"], 15)):
            result = audit.run_command(["git"])
        self.assertEqual(result["status"], "error")
        self.assertIsNone(result["returncode"])

    def test_missing_optional_package(self):
        with patch.object(audit.importlib.util, "find_spec", return_value=None):
            result = audit.inspect_package("onnx", "onnx", required=False)
        self.assertEqual(result["status"], "unavailable")
        self.assertFalse(result["required"])

    def test_missing_required_package(self):
        with patch.object(audit.importlib.util, "find_spec", return_value=None):
            result = audit.inspect_package("torch", "torch", required=True)
        self.assertEqual(result["status"], "error")

    def test_installed_broken_optional_package(self):
        with patch.object(audit.importlib.util, "find_spec", return_value=object()), \
             patch.object(importlib, "import_module", side_effect=ImportError("missing dependency")):
            result = audit.inspect_package("onnx", "onnx", required=False)
        self.assertEqual(result["status"], "error")
        self.assertIn("missing dependency", result["error"])

    def test_report_preserves_existing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.json"
            path.write_text("history")
            with patch.object(audit, "build_audit", return_value={"status": "ok"}):
                self.assertNotEqual(audit.main(["--output", str(path)]), 0)
            self.assertEqual(path.read_text(), "history")

    def test_required_failure_has_nonzero_exit_and_report(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "failed.json"
            with patch.object(audit, "build_audit", return_value={"status": "error"}):
                self.assertEqual(audit.main(["--output", str(path)]), 1)
            self.assertIn('"error"', path.read_text())
