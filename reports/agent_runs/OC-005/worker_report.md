Changed files:
- `scripts/opencode_coordinator.py`
- `tests/coordination/test_opencode_coordinator.py`

Fix: terminal selection now uses the last assistant message regardless of visible text; visible report text is still collected only from ordered text-bearing assistants, excluding private reasoning/tool payloads. Empty-content terminal messages therefore expose `error`, `length`, or `tool_calls` finishes instead of hiding behind earlier text.

Regression fixtures added:
1. `test_textless_terminal_error_after_marker_never_reaches_review` — marker-bearing stop then textless error must be `FAILED`, never `REVIEW_READY`.
2. `test_empty_terminal_stop_preserves_prior_text_and_reaches_review` — length text/marker then empty-content stop must be `REVIEW_READY` with the visible text preserved.

Failing before (current candidate):
```text
python -X utf8 -m unittest discover -s tests/coordination -v
Ran 30 tests, exit 1, failures=2
```
Both new fixtures failed as expected: error case returned `REVIEW_READY`; empty-stop case returned `FAILED`.

Passing after:
```text
python -X utf8 -m unittest discover -s tests/coordination -v
Ran 30 tests, exit 0, OK
```
All 28 prior tests remain, plus the two regressions.

Limitations: only the authorized deterministic suite was run; no live provider or controller-oracle rerun. No Git, dependency, settings, queue-schema, model-policy, commit/push, phase, or learning-gate action was performed. Status/docs files were intentionally not changed under the two-file scope.

OC-005 COMPLETE
