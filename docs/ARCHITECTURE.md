# Architecture and phase boundaries

Controlled design: Master Plan v2.0 plus accepted ADRs. This is a roadmap, not a
claim that the listed components exist. See PROJECT_STATUS for implementation.

1. Official PromptAD is pinned under `third_party/PromptAD`, read-only by convention.
   Integrate through project-owned adapters; document minimal compatibility changes.
2. Establish upstream-faithful MVTec AD and VisA reproduction in `promptad-repro`.
   Lock environment/config/protocol and baseline evidence before extensions.
3. Develop deterministic Random/K-center/K-medoids selectors and controlled Lite
   ablations in project code. Support selection sees only normal training inputs;
   no test labels/masks/metrics. `promptad-dev` follows baseline lock.
4. Lock a final candidate. Export only the visual encoder to ONNX; ship learned
   text features, normal galleries and versioned metadata separately.
5. Keep preprocessing outside ONNX with a shared Python/C++ contract. Validate
   names, shapes, dtypes, layouts, versions, byte order/count and SHA-256.
6. Demonstrate PyTorch -> Python ORT -> C++17/ORT CPU feature/score/map/metric
   parity. Pure scoring/metrics remain testable without ORT. C++ main orchestrates.
7. Benchmark validated Release builds under recorded conditions; report R0-R8,
   requirements, limitations, licenses/provenance and release integrity.

Primary runtime/validation remains Linux. Native Windows execution is a later
portability check. Deployment excludes training losses and prompt-learning graph.
Exact package versions/opset/tolerances/Lite settings/benchmark parameters are
evidence-based decisions at their phase, not template defaults to freeze now.

Aircraft demonstration is conditional on suitable licensed/provenanced data and
is not a replacement for MVTec/VisA. No certification/safety-critical claim.

Phase completion requires engineering, validation, a phase report and updated decision and risk records. User learning assessments are disabled under ADR-0004.
