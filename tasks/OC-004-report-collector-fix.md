# OC-004 - Preserve complete visible worker reports

## Goal and boundaries

Fix OC-REPORT-001 in the installed project-local coordinator. This is the first
small live writing trial, not application implementation or Phase 0 closure.
The adjacent JSON defines permissions. Read relevant context and existing
collector/tests; do not repeat a whole-repository audit. Use the transcript
format already handled by this code; no network research is needed.

Only edit `scripts/opencode_coordinator.py` and
`tests/coordination/test_opencode_coordinator.py`. Preserve queue commands,
state compatibility, deadlines, model settings, manual review and one-executor
behavior. Do not install packages, change configuration/Git metadata, alter
upstream/OS settings, enqueue another job or commit/push anything.

## Defect and required behavior

In OC-003, an assistant visible text block ended with `finish=length`, followed
by a short continuation with `finish=stop`. The collector saved only the tail.
Historical reports supplied for reading must remain unchanged.

Collect ordered visible assistant text belonging to the current dispatched
prompt, including length-truncated continuation blocks. Exclude earlier prompt
responses and all reasoning/tool payloads from the visible report. Preserve
existing redaction. Text/marker alone is not completion: require an inactive
worker, a successful idle event after our prompt, a successful terminal assistant
stop response, and the marker in the collected current response. An earlier
stop does not excuse a later incomplete terminal assistant response. Missing
current prompt or idle still cannot complete the task. Worker completion reaches
REVIEW_READY, never ACCEPTED automatically.

## Verification

First add a focused fixture reproducing the omission against the original
collector. Then make the smallest correction and run the suite. Cover:

1. Length text then stop continuation: both visible blocks retained in order.
2. Old response before our prompt and reasoning/tool blocks: absent from report.
3. Length-only response containing the marker: fails, never REVIEW_READY.
4. Earlier stop followed by length-only terminal response: fails.
5. Marker without successful completion / unsuccessful idle: never REVIEW_READY.

Retain existing scope, stale-event, lost-acknowledgement, restart, cancellation
and manual-acceptance tests. Use fake transcripts/temporary fixtures; no real
provider or WSL calls inside tests. Allowed command:

```text
python -X utf8 -m unittest discover -s tests/coordination -v
```

This is host coordinator verification. If interpreter/permission issues block
testing, report the exact failure and NOT RUN; do not expand shell access,
install dependencies or weaken assertions. The controller validates independently.

## Return

Report root cause, changed files, failing-before/passing-after evidence, command
and exit code, behavior and limitations in at most 500 words. No raw transcript
or reasoning export. Do not claim phase or learning completion. Finish with the
unique marker `OC-004 COMPLETE` only after the scoped work is done.
