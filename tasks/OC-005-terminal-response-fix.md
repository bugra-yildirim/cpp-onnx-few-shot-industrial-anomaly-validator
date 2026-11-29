# OC-005 - Validate the actual terminal assistant response

Follow-up to OC-004, which is REVISION_REQUIRED. The controller verified the
source baseline, queue and clean pinned upstream. Do not run Git commands: the
only allowed shell command is the test command below. Do not repeat a full audit.
Read AGENTS/current status/handoff/workspace/ADR as needed, the collector/tests,
and `reports/agent_runs/OC-004/controller_validation.md`.

Only edit `scripts/opencode_coordinator.py` and its existing
`tests/coordination/test_opencode_coordinator.py`. No installation, settings/Git
changes, upstream edits, new jobs, commit/push or phase/learning claims.

OC-004 correctly retains visible continuation text but chooses terminal from
text-bearing messages. The task requires the actual terminal assistant message,
independent of whether it has visible text. Reproduce and fix both cases:

1. Current prompt -> assistant stop with text/marker -> assistant error with no
   text -> idle succeeded: FAILED, never REVIEW_READY.
2. Current prompt -> assistant length text containing marker -> assistant stop
   with empty content -> idle succeeded: REVIEW_READY, preserve all visible text.

Add permanent regression fixtures before correcting the collector; verify they
fail on the current candidate, then pass after the minimal fix. Keep all 28
existing tests, ordered visible text collection, private/tool exclusion, marker,
successful idle, inactive-worker, scope and manual-acceptance checks intact.
Empty content must not hide a terminal error, length or tool-calls finish.
Do not change state schemas, permissions, model policy or queue behavior.

Allowed verification:

```text
python -X utf8 -m unittest discover -s tests/coordination -v
```

If blocked, report failure without bypassing permissions. Return changed files,
failing-before/passing-after command/exit evidence and limitations in at most
250 words. Finish with `OC-005 COMPLETE` after the scoped work is done.
