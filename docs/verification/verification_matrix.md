# Phase 0 verification matrix - initial record

Updated: 2026-11-30. Scope is the engineering foundation, not completion of the
full requirement register in Master Plan section 5.2. Later-phase requirements
remain OPEN until their designs, acceptance criteria and evidence are defined.

| Requirement | Design/implementation | Acceptance | Method/evidence | Status |
|---|---|---|---|---|
| REQ-UPSTREAM-001 | Pinned submodule/provenance and implemented recurring verifier | Expected/actual pin match, initialized clean own repository, explicit invalid/error handling | WP0.3: 18 Linux tests, 12 black-box cases, real pin passes; no fixture mutation | PASS (engineering) |
| REQ-ENV-001 | Existing Linux repro env; future dev after baseline | Repro usable/isolated; spec + exact Conda/pip record and smoke | Live activation/import/CUDA, dependency ownership, snapshots and fresh restore pass | PASS engineering |
| REQ-REPRO-001 | Foundation audit and source identity | Code/env/config/protocol identity for confirmatory runs | No experiments yet; baseline protocol remains open | OPEN |
| REQ-TEST-001 | Foundation verifier unittest now; Ruff/pytest/package/CMake/CI still future | Actual required smoke/static/build jobs green | 26 current tests, Ruff, installed package, C++ Debug/Release and actual GitHub CI pass | PASS engineering |
| REQ-CPP-HARDEN-001 | Planned warning/static/sanitizer targets | Covered targets pass configured checks | No C++ targets yet | OPEN |
| REQ-SEC-001 | Git exclusions, licenses, future scans/SBOM | No secrets/big data; reviewed dependencies/licenses; release integrity | Small source-history inventory; no dedicated security/release scan | PARTIAL |
| REQ-LEARN-001 | User-first Explain/Trace/Implement/Debug, recall/transfer | Actual assessed capabilities meet relevant rubric | No scores or completed assessment | PENDING |
| REQ-DOC-001 | Source plan, ADR, agent/status/handoff, governance docs | Evidence-backed R0 and complete phase records | R0 and controlled-plan review recorded; learning closure separate | PASS engineering |

The data/model/selector/Lite/ONNX/contract/C++/parity/release requirements remain
OPEN for their own phases. Phase 0 documentation does not satisfy R1-R8 or the
final release. See PROJECT_STATUS for the operative work-package sequence.

## Phase 0 review

Current engineering checks and fresh environment restoration PASS. Actual GitHub CI passes. See [R0](../../reports/phase_00/foundation_2026-11-30/R0.md) and its controlled-plan review. User learning/recall remains PENDING. Runtime sanitizer, parity, model and deployment evidence enter their later phases.
