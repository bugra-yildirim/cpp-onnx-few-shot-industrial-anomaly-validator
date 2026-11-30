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
next_work_package: D5 remote CI authorization/validation, then D6 learning and closure review
implementation_approval: user authorized Phase 0 implementation on 2026-11-30
work_state: D1-D4_ENGINEERING_COMPLETE; D5_PARTIAL; D6_OPEN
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

## Current Phase 0 result

The user authorized full Phase 0 implementation. D2 audit fixes, D3 Python foundation and D4 C++ foundation now pass locally. D5 CI configuration and environment records are prepared. Remote CI is NOT RUN pending explicit push authorization. D6 user learning and closure review remain PENDING. See [R0 and actual evidence](../reports/phase_00/foundation_2026-11-30/R0.md).

The source remains shared between Windows and WSL under ADR-0001. Existing repro environment was retained. Evren is inactive. The [phase plan](planning/PROJECT_PHASE_PLAN.md) remains the subsequent route, including the final simulated-board trial. Phase 1 is not started.

| WP | Status | Evidence / remaining work |
|---|---|---|
| 0.1 Host/WSL audit | PASS engineering | Live schema-2 audit including hardware and tool inventory |
| 0.2 Repository/hygiene | PASS recorded baseline | Original history preserved, upstream unchanged |
| 0.3 Upstream | PASS engineering | Existing verifier and fixture evidence retained |
| 0.4 Repro environment | PASS current import/entry-point compatibility | pip check, upstream help, CUDA pass; model/data evidence belongs to Phase 1 |
| 0.5 Audit | PASS engineering | Eight regression cases, live report; historical reports preserved |
| 0.6 Python foundation | PASS engineering | Installed package import, 26 pytest cases and Ruff pass |
| 0.7 C++ foundation | PASS engineering | Debug/Release build and CTest pass |
| 0.8 Minimal CI | PARTIAL | Workflow ready and local checks pass; actual remote run pending |
| 0.9 Documentation | PARTIAL | R0 draft/commands/status updated; closure review pending |
| 0.10 Environment records | PARTIAL | Intent and Conda/pip snapshots captured; fresh restoration NOT RUN |
| 0.11 Closure | OPEN | Learning, remote CI and Master review pending |

Live setuptools is 59.5.0 and pip-owned. No stale Conda metadata exists now. The historical ownership discrepancy did not reproduce. Tooling additions and Ubuntu compiler dependency updates are listed in R0.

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

Finish the pending remote CI step after explicit user authorization to push the reviewed local branch. Record actual run results. Complete user learning/recall evidence and Master review before Phase 0 closure. Use [R0](../reports/phase_00/foundation_2026-11-30/R0.md) and the [foundation commands](verification/foundation_commands.md).

Do not replay D1-D4, boot recovery or coordinator trials. Existing baseline/coordination descriptions above are historical observations. Current full-phase implementation authorization supersedes earlier D1-only scope notes. No Phase 1 experiment starts automatically.
