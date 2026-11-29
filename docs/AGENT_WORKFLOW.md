# Codex / OpenCode workflow

Updated: 2026-11-29. **Read-only pilot verified; durable queue/coordinator proposed,
not implemented or enabled.** This is not authorization for unattended delegation.

## Proven connection

Installed OpenCode v2.4.2 supports structured API calls through its own CLI. The
controller can create a session, submit a task, wait/read status, retrieve final
output and review the repository. This uses the existing local desktop server
and existing provider connection; no custom MCP server or credential copying was
needed. [OC-001 evidence](../reports/agent_runs/OC-001/controller_review.md).

The existing user PromptAD review used `evren/deepseek-v4.1-flash`. The pilot used
that same model with `plan`, explicit repository location and restricted session
permissions. Passing this trial establishes read-only delegation, not arbitrary
implementation reliability or automatic acceptance.

## Proposed async design for slow provider responses

The user reports that Evren responses sometimes take about ten minutes. Keep one
active executor per repository and persist task state instead of tying correctness
to a short foreground connection. OpenCode already owns durable sessions; a small
local coordinator can manage the queue and status files without adding a database,
custom MCP server or large orchestration framework initially.

Suggested future structure:

```text
tasks/<task-id>.md                 # goal, baseline, allowed paths, tests, stop rules
tasks/state/<task-id>.json         # state, session/message IDs, timestamps, budgets
reports/agent_runs/<task-id>/      # final answer, tool/test evidence, controller verdict
```

Suggested state machine:

`QUEUED -> RUNNING -> REVIEW_READY -> ACCEPTED | REVISION_REQUIRED`

Failures are explicit: `BLOCKED`, `FAILED`, `TIMED_OUT`. A quiet period waiting for
a slow response is not itself failure. No task is DONE only because its prompt
was queued or its worker says it finished.

Proposed starting time policy, pending implementation/measurement:

- Poll/wait calls: 30-60 seconds, returning control without cancelling the job.
- Quiet provider delay: log last observed activity, do not claim its internal cause.
- Soft job threshold: 10 minutes, status observation rather than automatic restart.
- Hard job deadline: 30 minutes initially, with an explicit resumable outcome.
- Do not retry merely because a response is slow; preserve session/message IDs
  and check completion before any retry to avoid duplicate work or charges.
- Allow one controlled corrective retry for a diagnosed configuration error;
  persist total calls/time and the reason. Auth/permissions need user attention
  when the authorized scope cannot resolve them.

These are proposed controller defaults, not measured service guarantees. Changes
to time/budget/provider policy should be recorded with evidence.

## Roles and execution contract

Codex/controller: break work into bounded meaningful packages, define acceptance,
dispatch, independently inspect diff/tests, record verdict and update status.
OpenCode/executor: carry out only its scoped task and return evidence. Plan for
inspection; later Build sessions need explicit path/command limits. One writer at
a time, with a known baseline and no automatic commit/push/merge by the worker.

Every task should include goal/non-goals, starting HEAD, allowed changes, actual
verification commands, required evidence, output limits, time/step budget and stop
conditions. Keep one session for related work within a WP; create a clean session
with a short handoff when scope changes. Avoid repeated whole-project audits and
tiny model jobs for checks that deterministic local tools can perform directly.

Critical algorithms, contracts and debugging remain user-first. Delegation does
not pass a Learning Gate. Agent-led critical implementation needs explicit scope
and separate learning-debt evidence; mastery is not inferred from working code.

## Compatibility learned in the pilot

- Specify `location.directory` on creation; the server default can be the user's
  home or Default Project rather than the terminal's intended repository.
- Tested read permissions use repo-relative resources such as `docs/**`, not
  unverified absolute Windows path patterns.
- Preserve at least a narrow read tool for this provider: an empty tools array
  failed with HTTP 400 in the pilot. Do not remove restrictions broadly to fix it.
- Prompt submission acknowledges queuing, not completion. Use actual idle/latest
  messages plus a task marker; stale `interrupted` metadata was visible while a
  resumed job was active.
- Inspect the worker's real tool output and diff; do not accept a report alone.
  Raw exports/reasoning stay ignored under `tmp/`; retain selected final evidence.

## Automation boundary

This active Codex chat can dispatch and observe tasks. It is not automatically
woken by an external OpenCode completion after ending its turn. Always-on dispatch
or automatic review would need a separate local coordinator process and an
explicit review mechanism. A first queue version can simply mark REVIEW_READY for
review here; fully autonomous review is a later separately validated addition.

Official interfaces: [OpenCode API](https://opencode.ai/docs/api/),
[CLI](https://opencode.ai/docs/cli/), [agents](https://opencode.ai/docs/agents/).
