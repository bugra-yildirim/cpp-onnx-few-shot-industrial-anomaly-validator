# ADR-0002: Project-local asynchronous OpenCode queue

Status: Accepted
Current use: retained optional infrastructure; default executor assignment
superseded by [ADR-0003](0003-direct-codex-execution.md) on 2026-11-30.
Date: 2026-11-29
Authority: user explicitly requested installing the proposed coordination setup
in this project after the pilot and latency discussion.

## Context

Codex defines/reviews bounded tasks; OpenCode/Evren performs scoped work. OC-001
proved the interface and exposed permission matching, empty tools and completion
pitfalls. Responses may take ten minutes; short RPC waits must not restart jobs.

## Decision

Use a standard-library Python coordinator, versioned task contracts, ignored
atomic runtime state and selected reports. Access the existing desktop server via
its native CLI API. One executor per checkout, explicit independent acceptance,
persisted session/message IDs and idempotent uncertain-submission recovery.

Start with 30-second polling, 25-second RPC timeout, ten-minute soft threshold,
30-minute total deadline and 24 tool calls. Tasks may lower limits. No automatic
generation/cost ceiling is claimed: time/tool checks happen at polling boundaries.
There is no automatic
generation retry. A hidden local watcher is explicitly started and is not a Windows
startup service. Stop does not cancel an already submitted worker.

## Alternatives

Foreground synchronous runs tie the user to long waits. A custom MCP server,
database or large framework adds unnecessary setup now. Fully automatic review
needs another independently validated controller and is deferred.

## Evidence and consequences

OC-001/OC-002 evidence under `reports/agent_runs/`; 24 host tests under
`tests/coordination/`. Existing Python/Git/OpenCode are reused; authentication stays
with OpenCode. No application environment/upstream/OS boot/phase gate changed.
Permissions/diff checks are not an OS sandbox; exact commands and independent
review remain essential. Live source editing is not yet tested, though mutation
cases are fixture-tested. Task files alone do not execute: enqueue is explicit.

## Revisit condition

Measured latency/failure/cost evidence, demonstrated need for parallel worktrees
or automatic review, or OpenCode API changes. Learning/critical-code ownership
and core architecture changes require their own decision, not a queue setting.
