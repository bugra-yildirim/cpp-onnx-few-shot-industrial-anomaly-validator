# OC-001 - Read-only reviewer handoff pilot

Controller: Codex. Executor: OpenCode Plan with the existing Evren model.
Scope: evaluate selected findings from the completed independent PromptAD review.
This is an authorized read-only delegation test, not an implementation task.

## Contract

Active repository: `D:\Github\PromptAD_Lite`.
Baseline setup commit: `61c46808c2915fbb253d7da1000b18f870867aa0`.
Do not work in the old Linux checkout or the OpenCode Default Project directory.
Do not change/create files, install tools, commit, push, change OS settings,
start WSL, or delegate. Do not create a plan file. No browser/network research.
Only read/glob/grep and the exact read-only probe command below are permitted.
Keep the task to at most 12 tool calls and the final answer below 650 words.

Read AGENTS.md and its required entry documents efficiently. Then inspect
`reports/recovery_2026-11-29/workspace_setup.json`, `.gitattributes`,
`recovery/Capture-HostAudit.ps1`, `recovery/inspect_review_evidence.py`, and
`docs/reference/README.md` as needed. Do not re-audit the whole repository.

## Questions

The prior review raised these findings. Independently classify each with evidence:

1. B1: host_evidence_admin.json starts with a UTF-8 BOM and fails Python's
   UTF-8 string parser. Does this establish that prior successful parsing was
   false, or a parser compatibility/documentation limitation? State both parser
   outcomes and the limits of your conclusion.
2. B2: audit script worktree bytes are CRLF while the Git blob uses LF. Is this
   source corruption, expected Git normalization, or a need to specify hash domains?
   Distinguish historical raw-snapshot hashes from committed blob hashes.
3. B4: setup evidence records 17 Markdown files / 47 relative links; a broader
   audit found 23 / 52. Reproduce the exact original scope at the setup commit;
   does a different scope alone establish an inconsistency?
4. B3: the prior reviewer could not extract the Master PDF. Run the bundled
   interpreter probe to test whether extraction is available without installing
   dependencies. From pages 11-12 only, identify the Phase 0 purpose/gates.
   Do not claim the entire PDF was reviewed in this pilot.

Exact permitted shell command (PowerShell):

```powershell
& 'C:\Users\Halit\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' -X utf8 'D:\Github\PromptAD_Lite\recovery\inspect_review_evidence.py'
```

If a permission/tool fails, report BLOCKED or NOT RUN; do not find a bypass.
No learning mastery, Phase 0 closure or runtime success may be inferred.

## Return contract

Reply in Turkish. Return one concise report with:
- Actual repository and HEAD; checks actually performed.
- B1/B2/B4/B3: verdict, observed values, evidence, residual limitation.
- At most three small follow-up recommendations; do not implement them.
- Explicit statement whether you changed files or ran runtime tests.
- Final marker: `OC-001 COMPLETE` or `OC-001 BLOCKED`.

The controller will independently check the report and repository integrity.
