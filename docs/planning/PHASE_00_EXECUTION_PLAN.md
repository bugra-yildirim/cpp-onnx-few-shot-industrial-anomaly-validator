# Phase 0 preparation and bounded trial

Date: 2026-11-29 (Europe/Istanbul).
Status: PREPARED. No worker has been dispatched in this preparation session.
The general roadmap remains a discussion draft. This plan does not close gates
or approve boot changes, dependency replacement, push, merge or release.

## Purpose and starting evidence

Resume Engineering Foundation from its first missing work, preserving completed
pinning, provenance, repository setup and the existing repro environment.
The short delegation trial belongs inside Phase 0, not a new official phase.
See [current WP states](../PROJECT_STATUS.md) and the
[general roadmap](GENERAL_PLAN_REVIEW.md) for the later research/deployment route.

The parent checkout was clean at preparation; upstream HEAD is
`0f86ce0dc1ed59007d51348d8d566aed31360cf9` and its worktree is clean.
OC-002 proves read-only dispatch and restart behavior, not live scoped writing.
OC-003 exposed OC-REPORT-001; the recovered critique and original incomplete
report are retained. The previous 24 coordinator tests are historical host-tool
evidence, not application or Linux validation.

## Execution order

| Step | Owner and scope | Acceptance / exit |
|---|---|---|
| A. Tooling trial | OpenCode / DeepSeek v4.1: fix OC-REPORT-001 in two allowed files | Reproduce defect, complete visible report, existing suite passes, independent review, bounded diff |
| B. Restore Linux readiness | Coordinate WSL blocker with user; retain shared checkout and existing environment | Separately authorized boot repair/restart, then live interpreter/toolchain/CUDA/Git evidence |
| C. First missing project work: WP0.3 | User-first contract/prediction; worker may scaffold fixtures and mechanical code | Offline Git fixtures and real pinned-upstream check in WSL; separate engineering/learning results |
| D. Finish foundation | Revalidate WP0.4, fix WP0.5, then WP0.6-0.10 | Per-package checks, environment lock, Python/C++ smoke and observed CI evidence |
| E. Phase closure | Codex review with user learning evidence | R0, engineering/validation/learning gates and Master review before Phase 1 |

Step A is host coordination work. Windows host tests do not move the application
target from WSL or bring forward the final Windows runtime trials. The existing
WP0.3 recovery prerequisite remains: required live Linux acceptance waits for WSL.
Any earlier host-only verifier work needs explicit labeling and cannot substitute
for Linux acceptance.

## Step A dispatch packet

Prepared contract: [OC-004 prompt](../../tasks/OC-004-report-collector-fix.md) and
[machine permissions](../../tasks/OC-004-report-collector-fix.json).
Only `scripts/opencode_coordinator.py` and its existing test module may change.
No dependency installation or new orchestration feature is included.

Before dispatch, the controller checks the source baseline and queue state,
records preparation in Git and confirms no other executor is writing.
`baseline: current` resolves at explicit enqueue; task-file existence submits
nothing. Writing jobs require a clean checkout.

Installed policy stays: one executor, 30-second polling, ten-minute soft threshold,
30-minute hard deadline, 24 tool calls and manual acceptance. Slow replies alone
do not trigger duplicate generation. Scope violations, incomplete terminal replies
or failed checks require controller attention, not automatic retry.

The preimplementation acceptance oracle: ordered length-truncated visible text
followed by a successful stop continuation produces both blocks; earlier-task
text and reasoning are absent. Length-only output with a marker fails. A prior
stop followed by a truncated terminal reply also fails. Existing cancellation,
stale-idle, scope and duplicate-send checks stay passing. Test count alone is not
acceptance.

After completion, preserve the worker report, inspect the diff/test results and
independently run the suite plus a controller-chosen fixture. Record commands,
exit codes and changed paths. Only then review ACCEPTED or REVISION_REQUIRED
and update the error ledger. The worker never commits automatically.

## Step C learning and trial result

Use [the existing WP0.3 contract](../../recovery/NEXT_WORK_PACKAGE.md); do not
repin upstream. Before critical implementation, the user predicts parent-repo
fallback and failed-command behavior, then attempts the small equivalent check.
Agent scaffolding can help; Explain/Trace/Implement/Debug and later recall remain
PENDING until actual user evidence exists.

At trial end, record correctness, scope compliance, elapsed time, tool calls,
controller corrections and user learning separately. These determine whether to
expand delegation. No new models, multiple writing workers or broad model
experiments are required. Phase 0 remains IN_PROGRESS during preparation.
