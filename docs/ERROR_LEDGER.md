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
