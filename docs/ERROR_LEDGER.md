# Error ledger

Updated: 2026-11-30. Historical evidence is retained; no application bug fix is
claimed by workspace organization.

| ID | Problem / root cause | Detection | Fix / regression | Status |
|---|---|---|---|---|
| ENV-RECOVERY-001 | Ubuntu startup failed with hypervisor launch disabled | Elevated features/firmware enabled; Off and HCS failure | Approved Off-to-Auto, user-requested restart, then successful WSL/shared-path/import/CUDA checks on 2026-11-30 | RESOLVED for startup; full foundation remains open |
| AUDIT-001 | Git failure appears clean: return codes ignored, empty stdout converted to false | Mock exit 128 -> empty SHAs and both dirty flags false | Null unknown status, bounded commands, eight audit regressions and live report | RESOLVED |
| AUDIT-002 | Missing nvidia-smi aborts audit: executable lookup raises before return-code handling | Mock FileNotFoundError escapes | Structured unavailable result and missing-executable regression pass | RESOLVED |
| AUDIT-003 | Optional ML packages imported unconditionally | Source/AST shows top-level ONNX/ORT/OpenCV/NumPy imports | Lazy imports distinguish unavailable from broken installed dependency; regressions pass | RESOLVED |
| STATUS-001 | README claimed environment creation was next, omitting September work | Commit/report comparison | README replaced with current status links; historical evidence retained | RESOLVED for workspace; keep current status updated |

Evidence: [fault probes](../reports/recovery_2026-11-29/audit_fault_probes.json),
[host diagnostics](../reports/recovery_2026-11-29/host_evidence_admin.json).
Residual risk: probes are offline/mocked, not live Linux regression tests.

WP0.3 update: the separate upstream verifier now rejects command failure, missing
Git, timeout, wrong identity/pin and dirty state with real Linux regression/black-
box evidence under reports/phase_00/wp0_3_verifier_2026-11-30/. This does not fix
AUDIT-001/002/003 in scripts/audit_environment.py; those rows remain OPEN for D2.

## OC-REPORT-001 - Truncated reply continuation omitted from collected report

Observed: 2026-11-29 during OC-003 general-plan critique. The session contained
an assistant text reply with `finish=length` followed by a short `finish=stop`
continuation. `Coordinator.poll()` collected only stop-finished text, so the
automatic worker_report.md retained only the tail while the marker/outcome passed.

Detection: controller inspected the incomplete report and exported only visible
text blocks from the authorized session. Full critique was recovered in
`reports/agent_runs/OC-003/full_review.md`; no reasoning was retained. Original
automatic report is preserved for reproduction. Model source files were unchanged.

Status: RESOLVED by independently accepted OC-005. The original requirement was
ordered continuation collection while requiring successful terminal reply/marker,
excluding old task/private text and rejecting incomplete output. Initial planning
made no source fix; subsequent implementation evidence is recorded below.

Execution update: OC-004 retained continuation text and added four regressions;
28 tests passed independently, but controller oracle passed only 7/9 because
terminal selection ignored textless assistant messages. OC-004 was explicitly
REVISION_REQUIRED; see `reports/agent_runs/OC-004/controller_validation.md`.

Closure: OC-005 selects the actual last assistant independently of visible text.
30 tests and 9/9 independent controller cases passed. The new textless-error and
empty-stop regressions both fail against the previous candidate. Evidence and
ACCEPTED review: `reports/agent_runs/OC-005/controller_validation.md`. Historical
reports remain unchanged; this resolution passes no application or learning gate.

Phase 0 implementation update: AUDIT-001/002/003 are resolved by schema-2 audit with before/after evidence in [R0](../reports/phase_00/foundation_2026-11-30/R0.md). Earlier open observations above are historical.
