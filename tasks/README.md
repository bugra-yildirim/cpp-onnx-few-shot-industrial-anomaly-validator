# Controller-authored task queue

Copy TEMPLATE.md and TEMPLATE.json.example to a new unique ID. The Markdown is
the bounded prompt; JSON is the machine permission/budget contract. Task files
are versioned but do not execute just because they exist. Explicitly enqueue:

```powershell
.\scripts\agent_queue.ps1 enqueue tasks/OC-003.json
.\scripts\agent_queue.ps1 start
.\scripts\agent_queue.ps1 status
```

Define OC-003 first; this is an example. Current is the enqueue-time resolved HEAD,
not an implicit environment identity. Include goal/non-goals, exact paths, tests,
completion marker and stop conditions. Reusing a completed ID cannot generate a
new job. Correction requires a new ID and the appropriate controller review.

Read [workflow](../docs/AGENT_WORKFLOW.md) for permission format, timing, review and
recovery. Keep runtime state in ignored `.agent_state/`, never commit tokens or
raw reasoning. Worker results are evidence, not automatic acceptance or learning.
