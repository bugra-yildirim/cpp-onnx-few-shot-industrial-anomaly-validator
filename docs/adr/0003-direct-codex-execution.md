# ADR-0003: Direct Codex implementation with optional external review

Status: Accepted
Date: 2026-11-30
Authority: user chose to continue directly in this chat, requested the plan update,
and reserved implementation start for the subsequent "başla" command.

## Context and evidence

OpenCode/Evren coordination was installed and tested. OC-004/005 delivered a
small correction with one revision and about 13 minutes 12 seconds of combined
worker time, excluding controller work. OC-006 ran about 10 minutes 57 seconds
without a source deliverable before the user's pause. Permission boundaries and
task design contributed to overhead; these observations are not a controlled
model-quality comparison. Token/cost savings were not measured.

## Decision

Codex in this chat owns design, implementation, tests, review, records and local
commits. Execute project checks in the existing WSL repro environment and retain
the single shared Windows checkout. No default handoff to OpenCode or additional
agent/model is required for coding.

Keep the installed queue, contracts and evidence as optional infrastructure.
Evren/DeepSeek v4.1 may provide a separately agreed second opinion or bounded
task; it is not a mandatory stage. Do not start the watcher, enqueue a job or
replay OC-006 from a generic start/resume command. Its cancellation evidence is
historical and does not block direct implementation.

The current update is documentation only. Wait for the user's "başla" before
implementing WP0.3. On that command, continue the existing contract directly,
review the retained draft oracle and test with real Linux Git fixtures. A new
external task ID, permission setup and fixture-only worker round are unnecessary.

## Quality and learning

Keep contract-first expected outputs, negative fixtures, fault reproduction and
real WSL acceptance. Independent evidence means checks using separately derived
fixtures/reference commands; it does not imply independent model review when
the same agent implements and reviews.

The prior user delegation permits agent-led engineering without repeating the
learning-permission question. User Explain/Trace/Implement/Debug and recall
remain PENDING until assessed. Architecture, Phase 0 gates and later-phase scope
remain unchanged. No claim of lower measured token consumption is made.

## Relationship to earlier decisions

ADR-0001 remains in force. This ADR supersedes the default executor assignment
associated with ADR-0002, not its retained queue design or historical evidence.
Reconsider external execution only with concrete need and observed benefit;
retain one active writer per checkout.

Implementation record: the user's subsequent "devam edelim" resumed approved
D1. Direct implementation passed 18 Linux tests, 12 separately authored cases
and real pinned-upstream verification. See
[WP0.3 acceptance](../../reports/phase_00/wp0_3_verifier_2026-11-30/README.md).
The start-wait statement above records the original decision-time boundary;
do not replay it to block or repeat the completed package. Learning remains pending.
