# Session log

Append meaningful work here; current truth lives in PROJECT_STATUS. Dates use
Europe/Istanbul. Record real checks and their limits, not inferred success.

## 2026-11-29 - Recovery audit

Read the handoff and Master Plan; inspected host/WSL registrations, existing disk,
offline repository/upstream/history and environment metadata. Verified GitHub main
matches the recovered checkpoint. Reproduced two audit failure-handling defects.
Elevated read-only diagnostics identified hypervisorlaunchtype Off; no boot repair
or restart performed. Full evidence is in `reports/recovery_2026-11-29/`.

## 2026-11-29 - Configure the accepted shared workspace

User selected Windows source/docs + WSL execution, with native Windows trials at
the end. Preserved original six-commit history/submodule in D: checkout, retained
the old Linux work untouched, and created local `chore/workspace-handoff` branch.
Added agent/status/handoff/workspace/ADR and engineering/learning records. Copied
the exact source PDF/handoff with verified hashes. Excluded local snapshots and
previews from Git. Kept placeholder foundation directories versioned without
claiming package/test/build implementation.

Validation: parent/submodule object integrity and pin checks, preserved baseline
source hashes, controlled reference hashes, Markdown link checks, JSON parsing,
staged-file review and Git whitespace/status checks. Actual machine-readable
results are in `reports/recovery_2026-11-29/workspace_setup.json`. Runtime, pytest,
Ruff, CMake/CTest and CI were not run. No push, merge, dependency install, boot
change or restart. Next: resolve WSL startup, then WP0.3 verifier and WP0.4/0.5.

## 2026-11-29 - Authorized OpenCode read-only delegation trial

Inspected the user's completed independent PromptAD review, including its earlier
text chunks. Confirmed known audit findings; qualified BOM/EOL and document-count
claims with deterministic observations. Created OC-001 and a read-only probe,
dispatched to a separate explicit-location OpenCode Plan session with the same
Evren model, and independently matched the returned probe JSON.

Corrected initial absolute-path permission matching to repo-relative allowlists.
Finalization exposed the provider's empty-tools HTTP 400; one narrow read tool
resolved it. Worker final marker/outcome succeeded; hash checks found no change
across 52 parent and 156 upstream files. Overall PASS WITH LIMITATIONS: aggregate
tool budget across retries exceeded target; source editing/runtime not tested.
Actual final report and selected telemetry: `reports/agent_runs/OC-001/`.

User then reported that Evren sometimes takes ten minutes per response. Recorded
an async one-executor queue/coordinator proposal with separate RPC/job deadlines,
persistent state, duplicate prevention and independent review. It is not yet
implemented or enabled. No OS, environment, upstream, push/merge or learning-gate
change; the Phase 0 WSL blocker and next technical task remain unchanged.

## 2026-11-29 - Install project-local asynchronous queue

User explicitly authorized implementing the proposed project-specific setup.
Added standard-library coordinator, versioned limits/model configuration, task
contracts/templates, ignored atomic state, OS locks and a hidden Windows launcher.
Session/message IDs are journaled before side effects for idempotent lost-ACK
recovery. One executor and manual REVIEW_READY acceptance are enforced. Defaults:
30-second polling, 25-second RPC timeout, ten-minute soft threshold, 30-minute
total deadline and 24 tool calls. No automatic generation retry or acceptance.

24 deterministic host tests passed. Initial sandbox fixture ACL failures required
sandbox escalation; the same tests then ran with project-local temp paths. OC-002
passed live dispatch/receipt/scope/marker checks, reached REVIEW_READY, and was
independently ACCEPTED. Duplicate enqueue and watcher restart preserved the same
session and a single prompt. Background launcher readiness and state persistence
were also checked. Evidence: `reports/agent_runs/OC-002/installation.json`.

The project-local watcher was restarted ready/idle after testing; no Windows
service/login registration was created. Automatic Codex review and live writing
worker validation remain outside this setup. ADR-0002/workflow/status/handoff
updated. No dependencies, OS boot settings, upstream, application runtime or
Learning Gate changed; WSL foundation work remains the next project task.
