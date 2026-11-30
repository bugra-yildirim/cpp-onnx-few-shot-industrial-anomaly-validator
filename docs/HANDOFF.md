# Agent handoff

Updated: 2026-11-30. Read root AGENTS.md and PROJECT_STATUS.md first.

## Active workspace

Phase 0 implementation was authorized. D1-D5 engineering and validation pass. D6 has a recorded controlled-plan review and pending user learning/recall. See [R0](../reports/phase_00/foundation_2026-11-30/R0.md) for evidence. The user authorized push, the branch is published and GitHub CI passed. The remaining overall phase gate is actual user learning/recall evidence. The existing repro environment was retained. Evren stays inactive.

Use `D:\Github\PromptAD_Lite` (Ubuntu: `/mnt/d/Github/PromptAD_Lite`). This is a
real checkout with the original history. Current delivery branch: `codex/phase-00-foundation`.
Use Git for current HEAD/status. Original remote:
`https://github.com/bugra-yildirim/cpp-onnx-few-shot-industrial-anomaly-validator.git`.

The original `/home/halit/projects/cpp-onnx-few-shot-industrial-anomaly-validator`
and ignored `tmp/recovery_2026-11-29/` snapshot remain recovery sources. Do not
develop there or automate two-way synchronization.

## Resume instructions

Run the [foundation commands](verification/foundation_commands.md) in WSL when changes warrant them. Current suite has 26 passing Python tests and clean Ruff. C++ Debug/Release each pass CTest. Upstream remains pinned and unmodified.

Known audit defects are fixed with real before/after evidence. Environment snapshots are in environments/ and fresh restoration in a separate Linux cache prefix passed version comparison, imports, CUDA and all 26 tests. Existing source, recovery and historical reports are preserved.

Do not repeat boot repair, restart, D1-D4 or external-agent trials. PROJECT_STATUS and R0 control the next action. CI results and the controlled-plan review are recorded. Code and passing tests do not assess user mastery. No Phase 1 or phase tag starts automatically.
