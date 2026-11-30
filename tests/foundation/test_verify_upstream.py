"""Offline Git fixtures and failure regression for the upstream verifier."""

import contextlib
import hashlib
import importlib.util
import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/verify_upstream.py"
UPSTREAM = "third_party/PromptAD"


class VerifierTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory(prefix="promptad_verifier_")
        self.base = Path(self.temporary.name).resolve()
        self.assertEqual(self.base.parent, Path(tempfile.gettempdir()).resolve())
        self.addCleanup(self.temporary.cleanup)
        self.source = self.base / "local source"
        self.project = self.base / "project with spaces"
        self.source.mkdir()
        self.project.mkdir()
        self.git(self.source, "init", "-q")
        (self.source / "sample.txt").write_text("first\n", encoding="utf-8")
        (self.source / ".gitignore").write_text("ignored.tmp\n", encoding="utf-8")
        self.git(self.source, "add", ".")
        self.git(self.source, "commit", "-qm", "first fixture commit")
        self.old_sha = self.git(self.source, "rev-parse", "HEAD")
        (self.source / "sample.txt").write_text("second\n", encoding="utf-8")
        self.git(self.source, "commit", "-qam", "second fixture commit")
        self.expected_sha = self.git(self.source, "rev-parse", "HEAD")
        self.git(self.project, "init", "-q")
        self.git(self.project, "-c", "protocol.file.allow=always", "submodule", "add",
                 "-q", "--name", "fixture", str(self.source), UPSTREAM)
        self.git(self.project, "commit", "-qm", "pin upstream fixture")
        self.upstream = self.project / UPSTREAM

    def git(self, root: Path, *args: str) -> str:
        result = subprocess.run(
            ["git", "--no-optional-locks", "-c", "user.name=Verifier fixture",
             "-c", "user.email=fixture@example.invalid", "-c", "commit.gpgsign=false",
             "-C", str(root), *args],
            capture_output=True, text=True, timeout=20, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def invoke(self, root: Path | None = None) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), "--project-root", str(root or self.project)],
            capture_output=True, text=True, timeout=30, check=False,
        )

    def assert_failure(self, result: subprocess.CompletedProcess, diagnostic: str) -> None:
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("[FAIL]", result.stderr)
        self.assertIn(diagnostic.lower(), result.stderr.lower())
        self.assertNotIn("Traceback", result.stderr)
        self.assertNotIn("[PASS]", result.stdout)

    def load_verifier(self):
        spec = importlib.util.spec_from_file_location("upstream_verifier_under_test", SCRIPT)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        self.addCleanup(sys.modules.pop, spec.name, None)
        spec.loader.exec_module(module)
        return module

    def snapshot(self) -> dict[str, str]:
        return {str(p.relative_to(self.project)): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in self.project.rglob("*") if p.is_file()}

    def test_clean_pin_and_paths_with_spaces(self) -> None:
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("[PASS]", result.stdout)
        self.assertGreaterEqual(result.stdout.count(self.expected_sha), 2)
        self.assertIn("clean", result.stdout.lower())

    def test_verification_does_not_change_worktree_or_git_files(self) -> None:
        before = self.snapshot()
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(before, self.snapshot())

    def test_missing_project_and_non_repository_fail(self) -> None:
        self.assert_failure(self.invoke(self.base / "absent"), "project")
        self.assert_failure(self.invoke(self.base), "git")

    def test_project_root_cannot_fall_back_to_parent(self) -> None:
        nested = self.project / "nested"
        nested.mkdir()
        self.assert_failure(self.invoke(nested), "root")

    def test_missing_gitlink_fails(self) -> None:
        self.git(self.project, "update-index", "--force-remove", UPSTREAM)
        self.git(self.project, "commit", "-qm", "remove committed gitlink")
        self.assert_failure(self.invoke(), "gitlink")

    def test_non_gitlink_tree_entry_fails(self) -> None:
        blob = self.git(self.source, "rev-parse", "HEAD:sample.txt")
        # The blob lives in the submodule object database, so create a parent blob.
        (self.project / "ordinary.txt").write_text(blob, encoding="utf-8")
        parent_blob = self.git(self.project, "hash-object", "-w", "ordinary.txt")
        self.git(self.project, "update-index", "--cacheinfo", "100644", parent_blob, UPSTREAM)
        self.git(self.project, "commit", "-qm", "replace gitlink with regular blob")
        self.assert_failure(self.invoke(), "gitlink")

    def test_wrong_head_fails(self) -> None:
        self.git(self.upstream, "checkout", "-q", "--detach", self.old_sha)
        self.assert_failure(self.invoke(), "sha")

    def test_expected_pin_comes_from_head_not_staged_index(self) -> None:
        self.git(self.upstream, "checkout", "-q", "--detach", self.old_sha)
        self.git(self.project, "add", UPSTREAM)
        self.assert_failure(self.invoke(), "sha")

    def test_tracked_staged_and_untracked_dirt_fail(self) -> None:
        tracked = self.upstream / "sample.txt"
        tracked.write_text("dirty\n", encoding="utf-8")
        self.assert_failure(self.invoke(), "dirty")
        self.git(self.upstream, "add", "sample.txt")
        self.assert_failure(self.invoke(), "dirty")
        self.git(self.upstream, "reset", "--hard", "-q", "HEAD")
        (self.upstream / "unexpected.txt").write_text("untracked\n", encoding="utf-8")
        self.git(self.upstream, "config", "status.showUntrackedFiles", "no")
        self.assert_failure(self.invoke(), "dirty")

    def test_ignored_artifacts_and_unrelated_parent_dirt_are_allowed(self) -> None:
        (self.upstream / "ignored.tmp").write_text("generated\n", encoding="utf-8")
        (self.project / "development.txt").write_text("parent work\n", encoding="utf-8")
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_missing_and_empty_upstream_fail(self) -> None:
        self.upstream.rename(self.base / "parked")
        self.assert_failure(self.invoke(), "path")
        self.upstream.mkdir()
        self.assertEqual(self.git(self.upstream, "rev-parse", "--show-toplevel"), str(self.project))
        self.assert_failure(self.invoke(), "repository")

    def test_missing_or_changed_working_registration_fails(self) -> None:
        path = self.project / ".gitmodules"
        original = path.read_text(encoding="utf-8")
        path.unlink()
        self.assert_failure(self.invoke(), "registration")
        path.write_text(original.replace(UPSTREAM, "third_party/Wrong"), encoding="utf-8")
        self.assert_failure(self.invoke(), "registration")

    def test_missing_committed_registration_fails(self) -> None:
        self.git(self.project, "rm", "-q", ".gitmodules")
        self.git(self.project, "commit", "-qm", "remove committed registration")
        self.assert_failure(self.invoke(), "git")

    def test_duplicate_path_registration_fails(self) -> None:
        path = self.project / ".gitmodules"
        with path.open("a", encoding="utf-8") as stream:
            stream.write(f'\n[submodule "duplicate"]\n\tpath = {UPSTREAM}\n')
        self.assert_failure(self.invoke(), "registration")

    def test_uninitialized_local_registration_fails(self) -> None:
        self.git(self.project, "config", "--local", "--remove-section", "submodule.fixture")
        self.assert_failure(self.invoke(), "initialized")

    def test_missing_git_timeout_and_nonzero_status_never_report_clean(self) -> None:
        module = self.load_verifier()
        for error, text in [
            (FileNotFoundError("git"), "not found"),
            (subprocess.TimeoutExpired(["git"], 10), "timed out"),
        ]:
            with self.subTest(error=type(error).__name__):
                stderr = io.StringIO()
                with patch.object(module.subprocess, "run", side_effect=error), contextlib.redirect_stderr(stderr):
                    result = module.main(["--project-root", str(self.project)])
                self.assertNotEqual(result, 0)
                self.assertIn(text, stderr.getvalue().lower())
                self.assertNotIn("clean", stderr.getvalue().lower())
        failed = subprocess.CompletedProcess(["git"], 128, stdout="", stderr="fatal: fixture error")
        stderr = io.StringIO()
        with patch.object(module.subprocess, "run", return_value=failed), contextlib.redirect_stderr(stderr):
            result = module.main(["--project-root", str(self.project)])
        self.assertNotEqual(result, 0)
        self.assertIn("128", stderr.getvalue())
        self.assertNotIn("clean", stderr.getvalue().lower())

    def test_git_environment_cannot_redirect_repository_or_index(self) -> None:
        module = self.load_verifier()
        with patch.dict(os.environ, {"GIT_DIR": str(self.source / ".git"),
                                     "GIT_WORK_TREE": str(self.source),
                                     "GIT_INDEX_FILE": str(self.base / "alternate-index")}):
            result = module.verify_upstream(self.project)
        self.assertEqual(result.expected_sha, self.expected_sha)

    @unittest.skipIf(os.name == "nt", "Linux filesystem fixture; native Windows trial is deferred")
    def test_upstream_symlink_cannot_escape_checkout(self) -> None:
        self.upstream.rename(self.base / "parked")
        self.upstream.symlink_to(self.source, target_is_directory=True)
        self.assert_failure(self.invoke(), "path")


if __name__ == "__main__":
    unittest.main()
