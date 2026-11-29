# Project-local OpenCode coordinator

Current policy (2026-11-30): retained optional infrastructure, not the default
implementation route. [ADR-0003](adr/0003-direct-codex-execution.md) assigns code,
tests and WSL acceptance directly to Codex in this chat. The current session
updates documentation only and waits for the user's "başla". That command starts
direct D1 work; it does not authorize queue startup or an external task. Keep the
watcher stopped unless external work is separately agreed. The commands below
document the optional queue, not actions required to resume the project.

Installed: 2026-11-29, for this PromptAD-Lite checkout. The user authorized this
setup; individual jobs still need an explicit controller-authored task. Workers
never accept, commit, push or merge their own work or change OS settings.

## Components

| Path | Purpose |
|---|---|
| `scripts/opencode_coordinator.py` | Standard-library queue, dispatch, monitoring and review |
| `scripts/agent_queue.ps1` | Windows launcher with hidden background start/status/stop |
| `configs/opencode-coordinator.json` | Versioned model, timing and call ceilings |
| `tasks/*.json` + `tasks/*.md` | Versioned machine permission contract + worker prompt |
| `.agent_state/` | Ignored atomic job state, locks, heartbeat and logs |
| `reports/agent_runs/<id>/` | Worker evidence and independent controller verdict |
| `tests/coordination/` | Host tooling verification, separate from application tests |

Requires host Python 3.10+, Git and the existing native OpenCode CLI/server/provider.
No packages, new provider credentials or custom MCP server are installed. Native
CLI discovery checks PATH and the desktop CLI under APPDATA. Override with
`PROMPTAD_OPENCODE_CLI` or Python CLI `--cli`; shell .cmd/.bat shims are rejected.
Model: the user's existing `evren/deepseek-v4.1-flash`.
This Windows host tooling does not change the WSL application execution decision.

## Commands (PowerShell, repository root)

```powershell
.\scripts\agent_queue.ps1 doctor
.\scripts\agent_queue.ps1 status
.\scripts\agent_queue.ps1 start
.\scripts\agent_queue.ps1 enqueue tasks/OC-003.json
.\scripts\agent_queue.ps1 review OC-003 accepted --note 'Actual independent checks/results'
.\scripts\agent_queue.ps1 stop
```

OC-003 is an example: create its JSON/prompt from TEMPLATE first. `start` verifies
readiness and an OS lock prevents duplicate runners. No Windows service, scheduled
task or login-startup entry is registered. Use `start` after a machine restart.
`stop` stops the watcher, not an already submitted OpenCode worker. A later start
resumes saved session/message IDs. Direct Python equivalents:

```powershell
python -X utf8 scripts/opencode_coordinator.py run
python -X utf8 scripts/opencode_coordinator.py run --watch
python -X utf8 scripts/opencode_coordinator.py cancel OC-003
```

`run` performs one bounded poll; `run --watch` keeps watching. Explicit cancel
requests interruption and preserves source changes. Unknown remote state remains
blocking. Finished reports cannot be cancelled/overwritten. Inspect FAILED,
BLOCKED or TIMED_OUT evidence, then use `review ID revision_required --note 'reason'`
once remote execution is known stopped. Corrective work needs a new task ID.

## States, timing and recovery

`QUEUED -> DISPATCHING -> RUNNING -> REVIEW_READY -> ACCEPTED | REVISION_REQUIRED`

Only one executor runs. Pending review or uncertain remote activity blocks the
next dispatch. Job/session/message IDs are saved BEFORE side effects; uncertain
submission retries reuse the same IDs through OpenCode's idempotent API. Running
jobs are polled, never re-prompted due to slowness. Changed duplicate IDs and
historical report ID reuse are rejected. State uses atomic JSON replacement.

- Status poll: 30 seconds; local RPC timeout: 25 seconds.
- Soft threshold: ten minutes, warning only; total job deadline: 30 minutes.
- Total tool ceiling: 24; task contracts can lower time/call ceilings.
- Transport errors preserve IDs/state. Model failures require review; no automatic
  generation retry. Hard deadlines/budget excess request interruption and record
  whether remote activity might remain. An uncertain remote lease is not released.

These limits accommodate reported ten-minute responses, not measured latency
guarantees. Local polling/heartbeat does not send new model prompts. Explicit
time/tool limits are checked at polling boundaries, so running work may overshoot
between checks or while an interruption RPC is in flight; they are not provider-side
token/cost caps. Unconfirmed interruption retains the remote lease. Explicit
location.directory selects this checkout. Completion requires our message's idle
event, successful final response, marker and source-scope check, not stale outcome
metadata or a queued acknowledgement.

## Task contract and scope

Copy `tasks/TEMPLATE.md` and `tasks/TEMPLATE.json.example` to a new ID. Fields:
schema version, ID, prompt path, baseline, read/write paths, exact shell commands,
completion marker and optional lower deadline/tool ceiling. `baseline: current`
resolves to an explicit HEAD on enqueue. HEAD drift blocks dispatch. Writing jobs
require a clean reviewed tree; preserve user work instead of cleaning/stashing it.

Paths are exact repo-relative files or subtrees ending in `/**`. Absolute/traversal
paths, Git internals, runtime state, upstream writes and symlink escapes are rejected.
Specific upstream source reads may be granted for reference analysis.
Plan is used for read-only jobs; write allowlists select Build. Edit/shell access
must be explicit. Shell rules are literal single-line commands without glob
metacharacters. Search, subagents and network remain denied by default; supply
the relevant known paths. Keep a narrow AGENTS.md read tool exposed: this provider
rejected an empty tools array in OC-001.

Permissions/hash checks are defense in depth, not a full OS sandbox. Hashes cover
tracked/nonignored files and pinned upstream. Ignored generated files and arbitrary
effects of an authorized shell command are not fully sandboxed. Review exact
commands. Unexpected changes are preserved and blocked, never reset. Reports
retain final text/tool statuses, not raw reasoning. Common credential patterns are
redacted; that is not a complete secret scanner.

## Evidence and boundaries

30 deterministic host tests cover lost ACK/duplicate IDs, restart, slow responses,
RPC errors, stale completion, locks, path/scope, deadlines/budgets, atomic state and
manual acceptance, visible continuation collection and actual terminal-message
validation. Run `python -X utf8 -m unittest discover -s tests/coordination -v`.

OC-002 live smoke passed enqueue -> background worker -> REVIEW_READY -> independent
ACCEPTED, with no source changes or duplicate generation. Stop/start and duplicate
enqueue preserved the job. See [installation evidence](../reports/agent_runs/OC-002/installation.json).
OC-004/005 exercised live two-file editing: the first candidate required revision
despite its passing suite; OC-005 was independently ACCEPTED with 30 tests and
9/9 controller cases. See [trial conclusion](../reports/agent_runs/OC-005/controller_validation.md).
The watcher is currently stopped; start it only for a separately agreed external
task. One writing executor and manual review remain optional-queue policy.
No WSL/model runtime/CI or Learning Gate is passed by these host checks.

This chat can author/review tasks but is not automatically woken after ending a
turn. The watcher continues and marks REVIEW_READY; automatic Codex reasoning/
review is not installed. Critical implementation remains user-first. See ADR-0002.

Interfaces: [API](https://opencode.ai/docs/api/), [CLI](https://opencode.ai/docs/cli/),
[agents](https://opencode.ai/docs/agents/). Earlier [OC-001 evidence](../reports/agent_runs/OC-001/controller_review.md).
