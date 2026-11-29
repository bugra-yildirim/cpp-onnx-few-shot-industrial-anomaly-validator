# TASK-ID - Short goal

## Goal and non-goals

State one meaningful task. Preserve the active Windows checkout / WSL execution
decision and current phase/learning gates. Do not repeat completed work.

## Contract

Specify input/output, allowed source changes, assumptions and failure behavior.
The adjacent JSON spec is the machine permission/budget contract. Only the
controller creates/enqueues it. Reference required context rather than asking
for a whole-project audit on every small task.

## Verification and return

List exact relevant commands and expected evidence. A worker report does not
constitute acceptance. Report NOT RUN/BLOCKED when appropriate. Return changed
files, test commands/exit codes and limitations, then the unique completion marker.
Never claim Learning Gate PASS, commit/push/merge, install dependencies, modify
upstream or alter OS settings without separately authorized task scope.
