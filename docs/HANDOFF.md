# Agent handoff

Updated: 2026-11-30. Read root AGENTS.md and PROJECT_STATUS.md first.

## Active workspace

Use `D:\Github\PromptAD_Lite` (Ubuntu: `/mnt/d/Github/PromptAD_Lite`). This is a
real checkout with the original history. Setup branch: `chore/workspace-handoff`.
Use Git for current HEAD/status. Original remote:
`https://github.com/bugra-yildirim/cpp-onnx-few-shot-industrial-anomaly-validator.git`.

The original `/home/halit/projects/cpp-onnx-few-shot-industrial-anomaly-validator`
and ignored `tmp/recovery_2026-11-29/` snapshot remain recovery sources. Do not
develop there or automate two-way synchronization.

## Session result

- Recovered original six-commit history and initialized PromptAD metadata/gitlink.
- Established central source/docs workspace and user-approved location ADR.
- Added agent entry, current status, controlled sources, learning, error/risk/session
  records and engineering documentation foundations.
- Preserved original source/audit and the WSL environment.
- Windows-native runtime trials deferred until Linux validation.
- User-approved current-entry boot setting changed Off to Auto and verified.
- Explicitly requested Windows restart followed by successful WSL/CUDA recheck.
- No dependency installation, push or merge.

## Resolved startup blocker and next task

The 2026-11-30 startup recheck reproduced `HCS_E_HYPERV_NOT_INSTALLED` before
repair. The user then explicitly authorized checking/changing the boot setting.
Elevated current-entry read confirmed Off; set Auto returned 0; readback confirmed
Auto. See reports/resume_2026-11-30/boot_repair.json. The user subsequently
explicitly requested Windows restart after a failed pre-restart retry. On resume,
recheck WSL first. Do not repeat boot repair or restart from historical approval.
Prior feature/firmware evidence was enabled; packages/features were not changed.
The post-restart check now passes: Ubuntu starts, shared checkout and upstream
pin are correct/clean, existing repro activation/imports work, CUDA is available
and GPU tensor arithmetic passes. Evidence:
reports/resume_2026-11-30/post_restart_check.json. Do not repeat the repair/restart.

Initial startup/runtime/Git verification is complete. Follow WORKSPACE.md; complete
`recovery/NEXT_WORK_PACKAGE.md`. Do not repeat pinning or recreate `promptad-repro`.
Revalidate compatibility and fix AUDIT-001/002/003 using real regression evidence.

Latest request: update the plan for direct Codex implementation here, then wait
for the user's "başla". See docs/planning/PHASE_00_DELIVERY_PLAN.md v2 and
docs/adr/0003-direct-codex-execution.md. Documentation only until that command.

On "başla", implement verifier and focused fixtures directly, validate with WSL,
separately derived acceptance cases and the real clean upstream, then record and
commit the result. The user delegated engineering; do not repeat that permission
or require the deferred exercise before coding. Learning debt stays PENDING.
Use reports/agent_runs/OC-006/controller_probe_draft.py as an unexecuted draft,
not a passing test. No later delivery/install/remote write/phase transition is
part of D1. Do not create a new OpenCode task for this direct work.

OC-006 remains cancelled with no source deliverable and remote inactive. Its
BLOCKED queue state is historical cancellation, not a direct-execution blocker.
Watcher stays stopped. Keep queue/contracts/evidence; external review is optional
and separately agreed, never automatically triggered by "başla".

## Learning and verification

Learning Gate PENDING; Explain/Trace/Implement/Debug unassessed. Critical logic
remains user-first. Fault probes are offline mocked observations, not a passing
project suite. Python/C++ smoke and CI remain unimplemented/unrun. Do not close
Phase 0 or start Phase 1 from workspace setup alone.

## OpenCode coordination update

An authorized read-only OC-001 trial succeeded in a dedicated correctly located
OpenCode Plan session using the user's existing Evren model. Read
`docs/AGENT_WORKFLOW.md` and `reports/agent_runs/OC-001/controller_review.md` before
reusing that route. The user reports responses may take ten minutes; short status
waits must not cancel jobs. The user then authorized installing the task queue:
`scripts/agent_queue.ps1 status` is its entry point. State is local/ignored under
`.agent_state/`; the watcher is explicitly started and reports are versioned.
OC-002 was independently ACCEPTED with the original 24 host tests. OC-005 now
closes the writing trial: 30 tests and nine independent cases passed. The watcher
is stopped and no jobs are active. Read ADR-0002/workflow before enqueueing and
start explicitly to load the final collector. Automatic review is not installed.
The coordination trial itself completed no critical application implementation
or Learning Gate. Initial Linux import/CUDA smoke is separately recorded above.

## General planning review

Read `docs/planning/GENERAL_PLAN_REVIEW.md` before authoring the next code task.
It is PROPOSED for user discussion, not a phase/scope change or an authorized
implementation plan. OC-003 read-only critique was recovered in full and assessed.
The initial DeepSeek executor policy is superseded by ADR-0003: Codex implements
directly, with optional external review and one active writer per checkout.
The report-collection correction is now accepted; see the trial result below.
WP0.3 still requires Linux readiness and the user-first contract. Do not alter
WSL settings from generic continuation or planning authorization alone.

## Phase 0 trial result

The user requested preparation to resume Phase 0 and place the short trial there.
Read `docs/planning/PHASE_00_EXECUTION_PLAN.md`. The user subsequently authorized
execution. OC-004 made bounded edits and passed 28 tests, but independent 7/9
oracle evidence required revision. OC-005 fixed the actual terminal-message
selection; 30 tests and 9/9 independent cases passed, and both new regressions
failed on the previous candidate. ACCEPTED before the pause; evidence/docs
finalized on resume. See reports/agent_runs/OC-005/controller_validation.md.
Resume Linux readiness/WP0.3 and the user-first learning contract. This result
does not accept every general-roadmap proposal or authorize unrelated system
changes/restart. The separately approved targeted boot repair is recorded above.
Keep application, host-tool and learning evidence separate.

## End-of-session duty

Record actual changes/results in SESSION_LOG and PROJECT_STATUS. Refresh this
handoff when the blocker/resume point changes. Retain historical evidence and use
ADRs for material decisions. Check user changes before writing or committing.
