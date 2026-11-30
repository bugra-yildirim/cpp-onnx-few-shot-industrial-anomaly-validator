"""Read-only verification of the committed PromptAD submodule pin.

Uses only the standard library and local Git. Exit 0 means the registered,
initialized upstream owns its repository, matches HEAD's gitlink and is clean.
Ignored files and unrelated parent-project changes do not count as upstream dirt.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence


PROJECT_ROOT = Path(__file__).resolve().parents[1]
UPSTREAM_PATH = "third_party/PromptAD"
GIT_TIMEOUT_SECONDS = 10.0


class VerificationError(RuntimeError):
    """The source contract could not be established; never means clean."""


@dataclass(frozen=True)
class VerificationResult:
    """Successful verification only; failed checks raise VerificationError."""

    upstream_path: Path
    expected_sha: str
    actual_sha: str


def _run_git(root: Path, *args: str, timeout: float) -> str:
    # Repository/index redirection inherited from the caller must not change
    # what we verify. Disable optional index writes and lazy network fetching.
    environment = {key: value for key, value in os.environ.items()
                   if not key.startswith("GIT_")}
    environment.update(GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0")
    command = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
               "-C", str(root), *args]
    try:
        result = subprocess.run(
            command, capture_output=True, text=True, encoding="utf-8", errors="replace",
            check=False, timeout=timeout, env=environment,
        )
    except FileNotFoundError as error:
        raise VerificationError("Git executable not found; check Git installation and PATH") from error
    except subprocess.TimeoutExpired as error:
        raise VerificationError(f"Git command timed out after {timeout:g}s: {' '.join(args)}") from error
    except OSError as error:
        raise VerificationError(f"Cannot execute Git: {error}") from error
    if result.returncode != 0:
        diagnostic = (result.stderr or result.stdout).strip() or "no diagnostic output"
        raise VerificationError(
            f"Git {' '.join(args)} failed (exit {result.returncode}): {diagnostic}"
        )
    return result.stdout


def _registration(root: Path, source: Sequence[str], timeout: float) -> str:
    """Return the unique configured key registering the required path."""
    output = _run_git(root, "config", "--no-includes", "--null", *source,
                      "--get-regexp", r"^submodule\..*\.path$", timeout=timeout)
    matching = []
    for record in output.split("\0"):
        if not record:
            continue
        key, separator, value = record.partition("\n")
        if not separator:
            raise VerificationError("Malformed submodule path registration from Git")
        if value == UPSTREAM_PATH:
            matching.append(key)
    if len(matching) != 1:
        raise VerificationError(f"Expected one submodule registration for {UPSTREAM_PATH}; found {len(matching)}")
    return matching[0]


def verify_upstream(project_root: Path, *, timeout: float = GIT_TIMEOUT_SECONDS) -> VerificationResult:
    """Verify the fixed upstream path without altering source, config or index.

    The committed HEAD tree supplies the expected pin; the staging index cannot
    redefine it. Missing, invalid or failed observations raise VerificationError.
    """
    if timeout <= 0:
        raise VerificationError("Git timeout must be positive")
    try:
        root = project_root.expanduser().resolve()
        if not root.is_dir():
            raise VerificationError(f"Project root does not exist or is not a directory: {root}")
        own_root = Path(_run_git(root, "rev-parse", "--show-toplevel", timeout=timeout).strip()).resolve()
        if own_root != root:
            raise VerificationError(f"Project root discovers another repository: {own_root}")

        entry = _run_git(root, "ls-tree", "-z", "HEAD", "--", UPSTREAM_PATH, timeout=timeout)
        metadata, separator, path = entry.rstrip("\0").partition("\t")
        fields = metadata.split()
        if (not separator or path != UPSTREAM_PATH or len(fields) != 3
                or fields[:2] != ["160000", "commit"]
                or not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", fields[2])):
            raise VerificationError(f"No valid committed gitlink for {UPSTREAM_PATH}")
        expected_sha = fields[2]
        committed_key = _registration(root, ["--blob", "HEAD:.gitmodules"], timeout)
        modules = root / ".gitmodules"
        if not modules.is_file() or modules.is_symlink():
            raise VerificationError("Working .gitmodules registration is missing or not a regular file")
        working_key = _registration(root, ["--file", str(modules)], timeout)
        if working_key != committed_key:
            raise VerificationError("Working submodule registration differs from committed registration")

        upstream = root / UPSTREAM_PATH
        if upstream.is_symlink() or not upstream.resolve().is_relative_to(root):
            raise VerificationError(f"Upstream path escapes the project or is a symlink: {upstream}")
        if not upstream.is_dir():
            raise VerificationError(f"Upstream path is missing or not a directory: {upstream}")
        actual_root = Path(_run_git(upstream, "rev-parse", "--show-toplevel", timeout=timeout).strip()).resolve()
        if actual_root != upstream.resolve():
            raise VerificationError(f"Upstream does not own its repository; Git discovered {actual_root}")

        # A cloned directory alone is insufficient evidence of initialization
        # as this parent's registered submodule. Do not print configured URLs.
        name = committed_key[len("submodule."):-len(".path")]
        try:
            initialized_url = _run_git(root, "config", "--local", "--no-includes",
                                       "--get", f"submodule.{name}.url", timeout=timeout)
        except VerificationError as error:
            raise VerificationError(f"Submodule is not initialized or initialization check failed: {error}") from error
        if not initialized_url.strip():
            raise VerificationError("Submodule is not initialized (empty local registration)")

        actual_sha = _run_git(upstream, "rev-parse", "--verify", "HEAD^{commit}", timeout=timeout).strip()
        if actual_sha != expected_sha:
            raise VerificationError(f"Upstream SHA mismatch: expected {expected_sha}; actual {actual_sha}")
        status = _run_git(upstream, "status", "--porcelain=v1", "--untracked-files=all",
                          "--ignore-submodules=none", timeout=timeout)
        if status:
            raise VerificationError(f"Upstream is dirty (tracked and/or untracked changes):\n{status.rstrip()}")
        return VerificationResult(upstream, expected_sha, actual_sha)
    except (OSError, RuntimeError) as error:
        if isinstance(error, VerificationError):
            raise
        raise VerificationError(f"Cannot inspect project/upstream paths: {error}") from error


def main(argv: Sequence[str] | None = None) -> int:
    """Print a verification summary or actionable failure; never repair/fetch."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=PROJECT_ROOT,
                        help="parent repository root (default: this script's project)")
    args = parser.parse_args(argv)
    try:
        result = verify_upstream(args.project_root)
    except VerificationError as error:
        print(f"[FAIL] PromptAD verification: {error}", file=sys.stderr)
        return 1
    print(f"[PASS] PromptAD verification: {result.upstream_path}")
    print(f"expected: {result.expected_sha}\nactual:   {result.actual_sha}\nstatus:   clean")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
