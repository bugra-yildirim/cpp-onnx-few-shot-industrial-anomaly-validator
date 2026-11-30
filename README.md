# PromptAD-Lite - Few-Shot Industrial Anomaly Deployment Validator

Research-to-deployment engineering project: reproduce official PromptAD on MVTec
AD and VisA, evaluate representative normal support selection, develop a
deployment-oriented PromptAD-Lite variant, and validate inference with ONNX
Runtime and Modern C++17.

PromptAD-Lite is this project's working variant, not an official PromptAD release.
The target is a validated research/engineering prototype. No production-line,
safety-critical or certification claim is made.

## Start here

- [Agent instructions](AGENTS.md)
- [Current project status](docs/PROJECT_STATUS.md) - single current progress record
- [Resume handoff](docs/HANDOFF.md)
- [Workspace and execution guide](docs/WORKSPACE.md)
- [Installed OpenCode task queue](docs/AGENT_WORKFLOW.md)
- [Documentation index](docs/README.md)

## Workspace and current phase

The active checkout is `D:\Github\PromptAD_Lite`, also accessible from Ubuntu at
`/mnt/d/Github/PromptAD_Lite`. Source, tests, reports and agent documents live in
this one checkout. Execute and validate primarily in WSL2/Ubuntu; native Windows
execution trials are deferred until the Linux pipeline is verified.

The project is in **Phase 0 - Engineering Foundation**. Existing upstream pinning,
environment creation and historical evidence are preserved. WSL/CUDA, the repaired
audit, Python tests and C++ Debug/Release checks pass. GitHub CI and fresh environment restoration pass.
The Phase 0 learning assessment remains pending. See the
[foundation commands](docs/verification/foundation_commands.md) and
[R0 evidence](reports/phase_00/foundation_2026-11-30/R0.md).

Datasets, environments, caches and large model/build artifacts stay outside the
checkout on Linux storage. [ADR-0001](docs/adr/0001-windows-workspace-wsl-execution.md)
records the accepted source-location decision and its I/O trade-off.

## Architecture

Pinned official PromptAD -> upstream-faithful reproduction -> baseline lock ->
project-owned support selection and Lite ablations -> final candidate lock ->
ONNX visual encoder and versioned text/gallery artifacts -> Python ORT parity ->
C++17/ORT CPU validation, parity and benchmark.

Preprocessing stays outside ONNX under a shared versioned contract. Training losses
and prompt-learning graphs are not part of C++ runtime. Critical modules require
engineering evidence and demonstrated user understanding. See
[architecture](docs/ARCHITECTURE.md) and [controlled sources](docs/reference/README.md).

## Repository areas

| Path | Purpose |
|---|---|
| `src/`, `scripts/` | Project-owned Python code and engineering utilities |
| `cpp/`, `tests/`, `configs/` | Runtime, verification and experiment configuration |
| `environments/` | Environment specifications and exact snapshots |
| `third_party/PromptAD/` | Pinned official upstream; read-only by convention |
| `docs/`, `reports/` | Decisions, learning, current status and evidence |
| `recovery/` | Host/snapshot diagnostics, not runtime validation |
| `tmp/` | Ignored local snapshots and generated previews |

Several foundation directories are placeholders, not implemented components.
Use PROJECT_STATUS for completion evidence and WORKSPACE for available commands.

## Upstream and licensing

Official [PromptAD](https://github.com/FuNz-0/PromptAD), CVPR 2024,
is pinned at `0f86ce0dc1ed59007d51348d8d566aed31360cf9`.
See [upstream provenance](docs/UPSTREAM.md).

For a fresh clone:

```bash
git clone --recurse-submodules https://github.com/bugra-yildirim/cpp-onnx-few-shot-industrial-anomaly-validator.git
```

Project-owned code uses PolyForm Noncommercial License 1.0.0; see [LICENSE](LICENSE)
and [NOTICE](NOTICE). PromptAD retains its own license and attribution; see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Dataset/pretrained-weight
redistribution permissions must be checked separately.
