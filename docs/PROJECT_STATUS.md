# Project status

Updated: 2026-11-30 (Europe/Istanbul). Single current progress source.

```yaml
project: cpp-onnx-few-shot-industrial-anomaly-validator
current_phase: Phase 0 - Engineering Foundation
phase_status: IN_PROGRESS
workspace: D:/Github/PromptAD_Lite
primary_execution: Ubuntu WSL2 at /mnt/d/Github/PromptAD_Lite
windows_native_trials: deferred until Linux validation
verified_pre_recovery_checkpoint: bf49d26d9de98bb0c4d18d8ff425df98aab1fcf0
upstream_sha: 0f86ce0dc1ed59007d51348d8d566aed31360cf9
next_work_package: D2 - WP0.4 dependency ownership/compatibility review, then WP0.5 audit repairs
implementation_approval: D1 delivered; user learning assessment pending; later deliveries not started
work_state: D1_ENGINEERING_COMPLETE; ready for the next delivery instruction
implementation_mode: direct Codex design/code/tests in this chat; WSL execution
external_agents: optional separately agreed review; OpenCode watcher remains stopped
execution_blocker: none for WP0.3; remaining foundation checks are open
boot_repair_authorization: APPROVED 2026-11-30; current-entry Off-to-Auto applied and verified
windows_restart_authorization: explicitly requested by user; post-restart WSL and CUDA smoke verified 2026-11-30
engineering_gate: PENDING
validation_gate: PENDING
learning_gate: PENDING
phase_report_R0: PENDING
master_review_required_before_phase_1: true
```

## Baseline and workspace decision

Six original commits, the remote and initialized pinned submodule were recovered
without resetting or changing the original Ubuntu checkout. GitHub main matched
`bf49d26` at recovery. Setup branch was `chore/workspace-handoff`; D1 is on
`feat/verify-upstream`. No push/merge/release.
Determine current HEAD using Git rather than a self-referential document hash.

The user accepted the Windows source/docs workspace + WSL execution arrangement
on 2026-11-29, deferring Windows-native execution tests until the end.
[ADR-0001](adr/0001-windows-workspace-wsl-execution.md) records the change from the
plan's Linux source-location preference. Agent entry, handoff, controlled sources
and progress records now live in this checkout.

## Work packages

| WP | Status | Evidence | Next missing work |
|---|---|---|---|
| 0.1 Host/WSL audit | PARTIAL | Historical host audit; live WSL/shared-path/CUDA checks pass | Integrate live tool inventory into complete foundation audit |
| 0.2 Repository/hygiene | PASS for recorded baseline and shared-path recheck | `a3c1218`; history preserved; WSL parent/upstream clean | Retain one active checkout |
| 0.3 Official upstream | PASS (engineering) | Pin/provenance plus recurring verifier; 18 Linux tests, 12 black-box cases, real pin passes | Preserve pin/read-only policy; user learning remains pending |
| 0.4 Repro environment | PARTIAL | Live Python 3.10.21/torch 2.3.0+cu118 imports and CUDA arithmetic pass | Full compatibility/dependency-intent and Conda/pip ownership verification |
| 0.5 Environment audit | PARTIAL | `0866bde`, `bf49d26`; two defects reproduced | User-first fixes/regression; optional imports; live rerun |
| 0.6 Python foundation | OPEN | No package/pyproject; pytest/Ruff unavailable in activated repro env | Skeleton and actual smoke checks |
| 0.7 C++/CMake foundation | OPEN | No targets/presets; gcc/g++/cmake/ctest/ninja not on activated PATH | Toolchain setup, Debug/Release + CTest |
| 0.8 Minimal CI | OPEN | No workflow or successful CI evidence | Implement and observe actual successful jobs |
| 0.9 Initial documentation | PARTIAL | Agent/docs index, ADR, upstream/dataset/standards and phase-0 matrix | Review against live env; relevant ADRs/learning evidence |
| 0.10 Environment lock | OPEN | Inventory only, no working spec/lock | Verify compatibility, capture Conda AND pip |
| 0.11 Phase closure | OPEN | No approved R0 closure or tag | Complete gates, R0 and Master review |

Do not recreate the existing environment or repeat pinning. Workspace organization
does not complete Python/C++ foundations or Phase 0.

## Tests and evidence

- [Recovery audit](../reports/recovery_2026-11-29/RECOVERY_AUDIT.md): historical findings/Git evidence.
- [Snapshot evidence](../reports/recovery_2026-11-29/snapshot_evidence.json): Git checks, file hashes and package metadata.
- [Fault probes](../reports/recovery_2026-11-29/audit_fault_probes.json): two defects, two passing controls, optional-import finding.
- [Elevated diagnostics](../reports/recovery_2026-11-29/host_evidence_admin.json): features/firmware enabled, boot hypervisor Off.
- [Remote evidence](../reports/recovery_2026-11-29/remote_evidence.json): main SHA match; no green CI established.
- [Workspace verification](../reports/recovery_2026-11-29/workspace_setup.json): relocation, source hashes, Git integrity and docs checks.

Recovery/setup did not run live runtime checks. After restart, WSL startup,
shared Git path/pin, existing environment activation, six package imports and
CUDA tensor arithmetic **PASS**. [Actual evidence](../reports/resume_2026-11-30/post_restart_check.json).
Upstream model smoke, project pytest/Ruff and CMake/CTest remain **NOT RUN**.
No package/tool installation occurred. Learning scores remain unassigned.

D1/WP0.3 engineering now **PASS**: [acceptance evidence](../reports/phase_00/wp0_3_verifier_2026-11-30/README.md).
The positive CLI test failed before implementation; afterward 18 focused Linux
tests and 12 separately authored black-box cases passed, including real command
timeout and unchanged fixture file hashes. The real pinned upstream passes.
This is separate from the 30 host coordinator tests and from unbuilt package/C++
smoke. Existing audit defects remain open; no learning or Phase 0 closure claimed.

## External-agent trial (separate from phase gates)

The user authorized a Codex -> OpenCode/Evren trial. OC-001 completed read-only
delegation, deterministic probe comparison and final-report retrieval, with no
worker source changes. Overall verdict: PASS WITH LIMITATIONS (permission-path
refinement, empty-tools provider compatibility, latency and aggregate call budget).
See [controller review](../reports/agent_runs/OC-001/controller_review.md) and
[workflow](AGENT_WORKFLOW.md). Phase/gate states stay unchanged.

The user subsequently authorized installation. The project-local coordinator,
task contracts, ignored state, launcher and 24 host tests are installed. OC-002
passed live enqueue -> background execution -> REVIEW_READY -> independent
ACCEPTED with no source changes or duplicate generation. State survived watcher
restart. See [installation evidence](../reports/agent_runs/OC-002/installation.json).
OC-004 subsequently exercised live two-file editing. Its 28 tests passed, but
independent acceptance found two terminal-response edge failures: REVISION_REQUIRED.
See [initial validation](../reports/agent_runs/OC-004/controller_validation.md).
OC-005 corrected both failures and is ACCEPTED: 30 tests and nine independent
controller cases passed; both new regressions fail on the previous candidate.
See [final acceptance](../reports/agent_runs/OC-005/controller_validation.md).
The watcher is stopped, with no active job. Automatic review is not installed.
Host tooling does not complete WP0.6/0.7/0.8 or resolve WSL.

## Planning discussion (not implementation authorization)

The user requested a general roadmap review before choosing a short code trial.
See [proposed review](planning/GENERAL_PLAN_REVIEW.md). Codex retains conceptual/
scientific decision ownership. OpenCode DeepSeek v4.1 was the initial bounded
executor; direct Codex is now default under [ADR-0003](adr/0003-direct-codex-execution.md).
OC-003 supplied independent read-only critique; no source/model work
was delegated. The draft distinguishes decisions needed now from measurements
deliberately deferred to later phases. WP0.3 remains the candidate first project
trial, with Linux acceptance/learning still explicit.

OC-REPORT-001 is RESOLVED after OC-005 independent acceptance. Full OC-003 and
initial OC-004 evidence remain preserved. This closes a host-tool defect, not
the Phase 0 engineering/validation/learning gates.

## Resume sequence

The user's "devam edelim" resumed the approved direct D1 package. Codex implemented
and verified WP0.3 here under [ADR-0003](adr/0003-direct-codex-execution.md).
Do not repeat the implementation or earlier coordination/boot work. OC-006 is
historical cancellation evidence; no external job ran in D1. Learning debt stays
PENDING, and later deliveries have not started.

Next planned package is D2: inspect live Conda/pip ownership and upstream dependency
intent (WP0.4), then repair the three known audit defects with regression evidence
(WP0.5). Keep the existing repro environment; no blind upgrades/recreation. See
[delivery plan v2](planning/PHASE_00_DELIVERY_PLAN.md) for scope. Do not start Phase 1.

Preparation for the Phase 0 trial is recorded in
[execution plan](planning/PHASE_00_EXECUTION_PLAN.md). OC-004's prompt/permission
files were prepared and then explicitly executed at the user's request. OC-004
remains REVISION_REQUIRED historically; its explicit follow-up OC-005 is ACCEPTED.
The tooling trial is complete. Resume the Linux-dependent sequence below; gates
and boot authorization remain unchanged.

2026-11-30 recheck: outside the managed sandbox, WSL enumerates Ubuntu as stopped
WSL2, but `/bin/true` still fails with `HCS_E_HYPERV_NOT_INSTALLED`.
[Evidence](../reports/resume_2026-11-30/wsl_startup.json). Initial sandbox
enumeration access denial was an execution restriction, not proof of distro loss.
The diagnosed boot setting comes from the prior elevated read-only audit; no
boot configuration was changed during this recheck.

Subsequent explicit user approval authorized the targeted repair. Elevated read
confirmed current-entry Off; setting Auto succeeded (exit 0), and a second read
confirmed Auto. [Repair evidence](../reports/resume_2026-11-30/boot_repair.json).
No restart occurred. WSL/runtime acceptance remains pending after the user restarts.
At the user's request, a pre-restart retry after the repair still returned the
same HCS error; [actual output](../reports/resume_2026-11-30/wsl_after_repair_before_restart.json).

Post-restart result: Ubuntu starts successfully; existing environment activation
selects `/home/halit/miniforge3/envs/promptad-repro/bin/python`. CUDA is available
on RTX 3050 Ti, and GPU sum `[1,2,3]` returns 6. Shared checkout/pin are correct
and clean. The WSL startup blocker is resolved; this is not Phase 0 closure.

1. Do not repeat boot repair/restart. Startup and initial runtime recheck passed.
2. Keep using `/mnt/d/Github/PromptAD_Lite` and existing `promptad-repro`.
3. WP0.3 engineering is complete; its deferred learning is separately recorded.
   Next: revalidate WP0.4 and repair WP0.5 with regression evidence in D2.
4. Continue WP0.6 onward in order. Update status/session/handoff after meaningful
   work and keep all phase gates explicit.
