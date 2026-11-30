# Active risk register - recovery/foundation

Updated: 2026-11-30. This phase-focused record does not replace the Master Plan's
later-phase parity/leakage/VRAM/security/release risks, which remain open.

| ID | Risk / severity | Mitigation / evidence | Status / residual risk / revisit |
|---|---|---|---|
| R-ENV-01 | WSL unavailable / High | Approved Off-to-Auto, restart, live WSL/shared-path/import/CUDA smoke passed | RESOLVED for startup; revisit if startup regresses; full env compatibility still pending |
| R-REPRO-01 | Mixed pip/Conda package ownership / High | Conda setuptools 84 record vs installed 59.5 metadata; audit both managers before lock | RESOLVED in live check; setuptools is pip-owned 59.5.0, no stale Conda metadata |
| R-LEARN-01 | Agent-generated work not understood / Critical | Critical logic user-first; separate engineering/learning status | OPEN; no mastery scores until actual assessment |
| R-FS-01 | Mounted Windows source I/O/mode/case differences / Medium | Heavy I/O on Linux; local LF/filemode settings; ADR-0001 | MITIGATING; measure workloads; revisit on actual tooling/performance failure |
| R-SOURCE-01 | Two workspaces drift / High | Only D: checkout active; old Linux/snapshot recovery-only; central status/handoff | MITIGATING; no auto-sync; revisit if either old copy changes |
| R-AUDIT-01 | False environment confidence / High | Two defects reproduced, optional-import finding; status/ledger explicit | RESOLVED for recorded audit defects; regressions and live audit pass |
| R-SEC-01 | Recovery cache or datasets enter Git / High | `/tmp/`, datasets/checkpoints/artifacts/build ignores; review staged files | MITIGATING; dedicated secret/dependency checks still pending |

Requirement traceability and actual acceptance evidence must precede closure.

Remote CI and fresh environment restoration now pass. User learning assessment remains open. Revisit restoration after future dependency changes. [Evidence](../reports/phase_00/foundation_2026-11-30/R0.md).
