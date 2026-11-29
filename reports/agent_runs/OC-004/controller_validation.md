# OC-004 independent validation

Date: 2026-11-29 (Europe/Istanbul). Verdict: REVISION_REQUIRED.

The authorized DeepSeek v4.1 Build session completed through the installed queue
in 578.18 seconds, with 13 tool calls, one dispatched prompt and zero coordinator
RPC errors. The watcher loaded the original collector before this task; it will
be restarted to load the changed code before the follow-up. Completion was
REVIEW_READY, followed by explicit controller REVISION_REQUIRED.

## Scope and tests

The snapshot comparison found exactly the two permitted changed files; no
outside paths or Git/branch/upstream metadata changes. One attempted Git shell
command was rejected by the task permission policy. The worker then stayed
within the allowed test command; no permission expansion was made.

The worker reproduced two failures in 28 tests before its source correction and
reported all 28 passing afterward. The controller independently ran the suite
with the bundled Python 3.12.14: exit 0, 28 tests, OK (controller_tests.txt).
Sandbox execution hit the already known temporary-directory ACL restriction;
the controller reran fixtures outside that sandbox, without Windows administrator
privileges or system changes.

The independent controller oracle is retained in controller_probe.py. It runs
against a coordinator source path supplied as its argument, with fake API and
workspace objects, no provider calls and no worker-test dependency. Before:
5/9 cases pass on `cc23509` source. Candidate: 7/9 pass. Retained JSON outputs
identify every expected and observed state. The original continuation omission
and stop-then-truncation cases are corrected.

## Remaining acceptance failures

The candidate selects its terminal message only from text-bearing assistants.
This violates the successful terminal-assistant requirement:

- Text stop/marker followed by textless assistant error and succeeded idle is
  falsely REVIEW_READY; it must fail.
- Length text/marker followed by empty-content assistant stop and succeeded idle
  falsely fails; it must preserve the text and become REVIEW_READY.

These are additional controller fixtures, not existing worker tests or proof of
an observed live provider failure. OC-005 supplies the exact correction contract.
Keep OC-004's partial implementation and historical evidence; do not label the
bug resolved until independent follow-up acceptance.

This trial validates host delegation only. No WSL/application/CI/learning gate
passed, and no boot repair or environment change was performed.
