# Error ledger

Updated: 2026-11-29. Historical evidence is retained; no application bug fix is
claimed by workspace organization.

| ID | Problem / root cause | Detection | Fix / regression | Status |
|---|---|---|---|---|
| ENV-RECOVERY-001 | Ubuntu cannot start: current boot configuration disables hypervisor launch | Elevated host evidence: features Enabled, firmware true, launch Off; HCS failure | Targeted Auto setting and coordinated restart pending approval; then WSL smoke | OPEN |
| AUDIT-001 | Git failure appears clean: return codes ignored, empty stdout converted to false | Mock exit 128 -> empty SHAs and both dirty flags false | User-first explicit error/unknown handling; permanent regression needed | OPEN |
| AUDIT-002 | Missing nvidia-smi aborts audit: executable lookup raises before return-code handling | Mock FileNotFoundError escapes | Structured unavailable result; missing-executable regression needed | OPEN |
| AUDIT-003 | Optional ML packages imported unconditionally | Source/AST shows top-level ONNX/ORT/OpenCV/NumPy imports | Verify absence handling; classify import failure vs real broken dependency | OPEN, static finding |
| STATUS-001 | README claimed environment creation was next, omitting September work | Commit/report comparison | README replaced with current status links; historical evidence retained | RESOLVED for workspace; keep current status updated |

Evidence: [fault probes](../reports/recovery_2026-11-29/audit_fault_probes.json),
[host diagnostics](../reports/recovery_2026-11-29/host_evidence_admin.json).
Residual risk: probes are offline/mocked, not live Linux regression tests.

## OC-REPORT-001 - Truncated reply continuation omitted from collected report

Observed: 2026-11-29 during OC-003 general-plan critique. The session contained
an assistant text reply with `finish=length` followed by a short `finish=stop`
continuation. `Coordinator.poll()` collected only stop-finished text, so the
automatic worker_report.md retained only the tail while the marker/outcome passed.

Detection: controller inspected the incomplete report and exported only visible
text blocks from the authorized session. Full critique was recovered in
`reports/agent_runs/OC-003/full_review.md`; no reasoning was retained. Original
automatic report is preserved for reproduction. Model source files were unchanged.

Status: OPEN. Before a writing trial, add a focused length -> continuation -> stop
fixture and collect all relevant final-response text after our prompt while still
requiring a successful terminal reply/marker. Avoid accidentally collecting old
task replies, reasoning or treating an unfinished length-only output as complete.
No code/test fix in this planning discussion; no automatic acceptance was bypassed.

Execution update: OC-004 retained continuation text and added four regressions;
28 tests pass independently. Status now PARTIAL, not resolved: controller oracle
passes 7/9 because terminal selection ignores textless assistant messages.
See `reports/agent_runs/OC-004/controller_validation.md`. OC-005 requires actual
terminal-assistant validation and two permanent regressions before acceptance.
