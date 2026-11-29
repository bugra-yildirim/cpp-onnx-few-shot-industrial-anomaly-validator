# OC-005 independent acceptance and trial conclusion

Recorded: 2026-11-30 (Europe/Istanbul), after the user resumed the paused session.
Verdict: ACCEPTED. The acceptance occurred before the pause; this closes its
pending evidence/documentation/commit work. No new provider task or repeated suite
was needed on resume. A controller comment was clarified without changing logic.

## Evidence

- DeepSeek v4.1 completed the follow-up in 213.49 seconds, with 11 tool calls and
  zero coordinator RPC errors. Only the two allowed source/test paths changed;
  no outside-path or Git/branch/upstream metadata changes were observed.
- Worker tests: 30 cases, two expected new failures before correction; all 30
  passing afterward. Controller independently ran the complete suite: exit 0,
  30 tests, OK. See controller_tests.txt.
- Independent controller oracle: 9/9 cases, exit 0. See controller_oracle.json;
  its source is retained in ../OC-004/controller_probe.py. Original source passed
  5/9, first candidate 7/9, accepted source 9/9.
- Controller loaded the previous `d365c35` collector into an isolated test process:
  both newly added regressions failed as expected, without errors. The control
  command returned 0 because exactly those two failures were expected. See
  controller_regression_control.txt.
- Runtime queue state and controller_review.md record ACCEPTED. run.json preserves
  the earlier REVIEW_READY completion snapshot; it is not a contradictory final
  verdict and was not rewritten. acceptance_evidence.json records source/evidence
  hashes and the distinction between historical tests and resume checks.

## Result and limits

The collector retains all ordered visible assistant text after the dispatched
prompt, including length-truncated continuations, and checks the actual terminal
assistant finish independently of text presence. Earlier task responses and
reasoning/tool payloads stay excluded. Successful idle, inactive worker, marker,
scope and manual review remain required. OC-REPORT-001 is RESOLVED for this
contract. Original OC-003/004 evidence remains unchanged.

The live trial needed one explicit revision: OC-004 was not accepted merely
because its tests passed. Worker times total 791.67 seconds (about 13 minutes
12 seconds), excluding controller work and waiting between tasks. This is one
sample, not a throughput guarantee. One denied Git shell attempt in OC-004 showed
the permission boundary working; OC-005 used only granted calls.

Keep Codex responsible for contracts and independent acceptance, and DeepSeek
v4.1 responsible for bounded implementation. Prefer meaningful bounded packages
over tiny round trips. Retain one writing executor; no additional orchestration
features or models are justified by this trial alone.

The watcher is stopped with no active jobs. Start it explicitly for the next
authorized delegation so it loads the accepted collector. No application, WSL,
CUDA, CI, Phase 0 closure or user learning gate passed through these host checks.
