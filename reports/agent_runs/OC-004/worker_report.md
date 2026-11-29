Root cause: `Coordinator.poll()` built the report from only assistant messages with `finish == "stop"`, so text in a `finish=length` block followed by a short stop continuation was dropped. The same filter also let an earlier stop satisfy completion even when the terminal visible response was incomplete.

Changed files:
- `scripts/opencode_coordinator.py` — collect ordered `type: "text"` parts from assistant messages after our prompt; treat the last visible text block as terminal and require its `finish == "stop"`; still require inactive worker, successful idle after our prompt, and the marker in the collected text. Reasoning/tool parts remain excluded; redaction/reporting unchanged.
- `tests/coordination/test_opencode_coordinator.py` — added fixtures for length→stop retention/order, old-response and reasoning/tool exclusion, earlier-stop plus length-only terminal rejection, and marker with unsuccessful idle. Existing length-only marker test retained; all scope, stale-event, lost-ack, restart, cancellation and manual-acceptance tests untouched.

Evidence:
- Failing before fix: `python -X utf8 -m unittest discover -s tests/coordination -v` → exit `1`, 28 tests, 2 failures: length text omitted from report; earlier stop incorrectly reached `REVIEW_READY`.
- Passing after fix: same command → exit `0`, 28 tests, `OK`.

Behavior: worker completion can now only reach `REVIEW_READY`, never `ACCEPTED` automatically. Queue commands, state schema, deadlines, model settings, manual review and one-executor behavior are unchanged. Historical reports were not modified.

Limitations: fixtures are fake transcripts; no live provider export or WSL call was exercised. Marker acceptance remains anywhere in the current prompt's collected visible text, provided the terminal text block is a successful stop. This is host coordinator verification only—no phase, gate or learning completion is claimed.

OC-004 COMPLETE
