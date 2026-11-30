# WP0.3 upstream verifier acceptance

Date: 2026-11-30 (Europe/Istanbul). Engineering: PASS. Learning: PENDING.
Direct Codex implementation on `feat/verify-upstream`, from `ad2ebfe`.
User resumed the approved direct D1 package with "devam edelim". No external
worker, dependency installation, upstream edit, boot change or remote write.

## Implementation and scope

`scripts/verify_upstream.py` is a standard-library/local-Git CLI, with importable
typed verification and a result returned only on success. It reads the expected
160000 gitlink from committed HEAD, checks committed/working path registration,
local initialization and own repository identity, then verifies actual HEAD and
tracked/untracked cleanliness. Submodule names are discovered, not hard-coded.

Git commands have a ten-second per-command timeout, no optional index writes,
no lazy fetching, disabled fsmonitor and no inherited Git environment redirection.
Failures produce `[FAIL]` on stderr and exit 1, never a successful clean result.
CLI argument errors use argparse's nonzero exit. No fetch/repair/repin/cleanup.
Ignored artifacts and unrelated parent changes do not invalidate upstream.

## Actual validation

1. Before implementation, the positive CLI acceptance test failed because the
   verifier did not exist: `positive_test_before.json`. This is test-first feature
   evidence, not proof that the older audit defects were repaired.
2. Existing Linux repro Python ran the focused unittest suite: exit 0, 18 tests,
   no skips, OK. Real temporary local Git repositories exercise spaces in paths,
   committed versus staged pins, initialization/registration errors, dirty state,
   repository fallback, symlink escape, environment redirection and read-only
   behavior. Missing executable/timeout/nonzero handling is also mocked.
   See `linux_tests.json`.
3. The separately authored preimplementation oracle was executed unmodified:
   `reports/agent_runs/OC-006/controller_probe_draft.py`. All 12 black-box cases
   passed, including actual missing Git, forced exit 128 and a real sleeping Git
   shim. Timeout exited 1 after about 10.08 seconds. Every fixture's file hashes
   stayed unchanged. See `black_box_acceptance.json`.
4. The real shared upstream passed, with expected and actual
   `0f86ce0dc1ed59007d51348d8d566aed31360cf9`, status clean, exit 0:
   `live_verification.json`. `acceptance.json` records source hashes.

Commands ran with `/home/halit/miniforge3/envs/promptad-repro/bin/python -B`:

```bash
cd /mnt/d/Github/PromptAD_Lite
python -B -m unittest discover -s tests/foundation -p test_verify_upstream.py -v
python -B scripts/verify_upstream.py
python -B reports/agent_runs/OC-006/controller_probe_draft.py scripts/verify_upstream.py
```

The draft oracle remains preserved at its historical path; the new run result
belongs here. Independent evidence refers to separately derived fixtures and
reference behavior, not a separate model/peer review.

## Limits and resume point

This verifies local Git identity/state. It does not contact a remote, authenticate
upstream authors, test model inference or make a model-weight/dataset license
determination. This package did not fix AUDIT-001/002/003 in audit_environment.py.
Full environment/ownership audit, Python/C++ foundation, CI and locks remain open.
The user delegated engineering; no user learning attempt or score was fabricated.
Phase 0 gates/R0 remain pending. Next planned delivery is D2 (WP0.4/0.5), outside
this completed D1 package.
