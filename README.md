# Few-Shot Industrial Anomaly Detection — ONNX / C++

Engineering-focused project for reproducible few-shot industrial anomaly detection, PromptAD reproduction, ONNX deployment, and C++ runtime validation.

## Project Goals

1. Reproduce the official PromptAD baseline in a controlled environment.
2. Develop project-owned lightweight anomaly-detection components separately from upstream code.
3. Export validated inference models to ONNX.
4. Validate inference behavior and deployment from C++.

The project follows a learning-first and evidence-driven engineering workflow.

## Current Status

Phase 0 — Engineering Foundation

Completed so far:

- WSL2 / Linux development baseline audit
- Git repository foundation and hygiene
- Official PromptAD upstream verification
- PromptAD pinned as a Git submodule
- Exact upstream revision recorded
- Upstream license and provenance recorded
- GitHub repository initialized and synchronized

Current next step:

- promptad-repro reproduction environment

Later Phase 0 work:

- environment audit
- Python engineering skeleton
- C++ / CMake foundation
- minimal CI
- engineering documentation and reproducibility records

## Repository Structure

Main project areas:

- src/ — project-owned Python code
- cpp/ — project-owned C++ code
- configs/ — versioned configuration
- environments/ — environment specifications and snapshots
- scripts/ — engineering and reproducibility utilities
- tests/ — Python tests, fixtures, and golden evidence
- docs/ — engineering documentation and ADRs
- reports/ — phase evidence and reports
- third_party/PromptAD/ — official PromptAD upstream submodule

## Official PromptAD Upstream

Official repository:

https://github.com/FuNz-0/PromptAD

Local path:

third_party/PromptAD

Pinned revision:

0f86ce0dc1ed59007d51348d8d566aed31360cf9

The upstream source is treated as read-only by convention.

Project-owned logic must remain outside third_party/PromptAD.

Detailed provenance is recorded in:

reports/phase_00/upstream_identity.md

## Clone With Submodules

Clone the repository with its pinned PromptAD dependency using:

git clone --recurse-submodules https://github.com/bugra-yildirim/cpp-onnx-few-shot-industrial-anomaly-validator.git

For an existing clone:

git submodule update --init --recursive

## Licensing

Project-owned code is licensed under:

PolyForm Noncommercial License 1.0.0

See LICENSE and NOTICE.

Third-party components retain their own licenses.

PromptAD under third_party/PromptAD is not relicensed by this project and remains subject to its upstream license.

See THIRD_PARTY_NOTICES.md.

## Engineering Principle

The repository intentionally separates:

Official upstream reference
→ controlled reproduction
→ project-owned implementation
→ ONNX deployment
→ C++ validation

Reproducibility includes code revision, upstream revision, environment, configuration, protocol identity, and verification evidence.
