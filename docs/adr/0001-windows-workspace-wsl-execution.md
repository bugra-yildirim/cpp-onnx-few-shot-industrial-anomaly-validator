# ADR-0001: Central Windows checkout with WSL execution

Status: Accepted
Date: 2026-11-29
Authority: user accepted the hybrid proposal and instructed folder configuration,
with Windows-native execution trials at the end.

## Context

Existing Ubuntu work includes a repro environment and six foundation commits.
The user wants source/notes/agent handoffs in `D:\Github\PromptAD_Lite`. The Master
Plan preferred Linux source/data storage. WSL startup currently fails because
hypervisor launch is disabled in Windows boot configuration.

## Decision

One active checkout: `D:\Github\PromptAD_Lite`, accessed from Ubuntu as
`/mnt/d/Github/PromptAD_Lite`. Preserve history/submodule. Keep primary Python,
CUDA, ONNX, C++ and parity execution in WSL2/Ubuntu. Environments, datasets,
checkpoints, caches and build products stay on Linux storage outside source.
Native Windows execution trials follow Linux validation. Old Linux checkout and
snapshot remain inactive recovery sources; do not sync two active copies.

## Alternatives

- Linux source checkout: aligns with original filesystem preference, less direct
  access for the user's Windows agent workflow.
- Full native Windows now: requires separate dependency/toolchain validation and
  moves primary work away from the already established Linux environment.
- Two active synchronized copies: source and evidence ownership could diverge.

## Rationale and evidence

Explicit user decision. Recovery verified project
`bf49d26d9de98bb0c4d18d8ff425df98aab1fcf0` and upstream
`0f86ce0dc1ed59007d51348d8d566aed31360cf9`; historical audit/package metadata show
real environment work to preserve. Evidence: `reports/recovery_2026-11-29/`.

[Microsoft filesystem guidance](https://learn.microsoft.com/en-us/windows/wsl/filesystems)
prefers Linux storage for Linux tool performance. This source-root choice accepts
that trade-off for accessibility and keeps heavy I/O on Linux; no measured
performance equivalence is claimed.

## Consequences and version impact

Updates only the Master Plan v2.0 source-location preference. Linux parity target,
architecture, experimental protocol and quality gates stay. The controlled PDF
remains unchanged; this ADR is its explicit accepted delta. No model/package/
contract version change. Handle paths, line endings, executable modes and case
sensitivity intentionally. Boot repair remains separately pending.

## Revisit condition

Measured mounted-drive I/O bottlenecks, reproducible tooling failures caused by
source location, or changed deployment priorities. Record evidence before moving
source again or changing runtime targets.
