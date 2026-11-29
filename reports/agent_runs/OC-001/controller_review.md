# Codex controller review - OC-001

Date: 2026-11-29. Result: **PASS WITH LIMITATIONS** for a read-only delegation pilot.
This is not a Phase 0 gate, implementation trial or learning assessment.

## Completed prior PromptAD review

The requested review was found in OpenCode session
`ses_dd783cfe7ffeQ2P71Ys41wD91C`, with `build` and
`evren/deepseek-v4.1-flash`. Its location was `Default Project`, although it
explicitly inspected the PromptAD repository. It left this checkout unchanged.
The report came in multiple text chunks; the controller inspected the assembled
report, not only its final continuation. Raw exports remain ignored under `tmp/`.

The review correctly confirmed Phase 0 status, upstream pin/hygiene, unfinished
foundation work, known audit defects and pending learning/runtime gates. Its
additional BOM/EOL/count observations need the following qualifications:

| Prior finding | Controller adjudication |
|---|---|
| B1 BOM means JSON cannot parse / prior evidence misleading | BOM and strict UTF-8 string parser failure are real; `utf-8-sig` succeeds and was the original verification method. This is an interoperability/method-documentation issue, not proof that successful parsing was false. |
| B2 CRLF worktree differs from LF blob | Confirmed, but normalized bytes match. `.gitattributes` drives normalization; `core.autocrlf=false` alone is not the cause. Historical raw-snapshot and normalized blob hash domains must remain distinct. No source corruption was found. |
| B4 17/47 vs 23/52 counts | Original defined scope at commit `61c4680` reproduces exactly 17 Markdown / 47 links. A broader scan does not establish inconsistent evidence. Recording scope explicitly is still a useful improvement. |
| B3 PDF unavailable | Legitimate limitation of that reviewer invocation, not proof the machine lacks extraction tools. Bundled host Python/pypdf extracts the supplied PDF without installation. The pilot inspected pages 11-12 only. |
| B5 helper failures | Recovery helpers intentionally fail loudly on unavailable required inputs; further resilience may be useful but is not a new blocking work package. |
| B7 only WP0.3 can progress with WSL down | Too broad: documentation/scaffolding can also progress. Live Linux acceptance remains blocked. Do not reorder the plan from this statement. |

No raw historical evidence was rewritten or EOL/BOM-normalized during this trial.

## Trial and independent acceptance

Task: `tasks/OC-001-readonly-review-pilot.md`.
Session: `ses_dd74eac0bffeGmMMdrBBw8hoUK`, explicitly located at
`D:\Github\PromptAD_Lite`, `plan`, same Evren model as the prior review.

The controller created the scoped task, dispatched it through the installed
CLI's structured `api` interface, collected actual tool output and the final
report, then independently checked acceptance. The worker probe JSON matched the
controller run exactly. Final server outcome was `succeeded` and report contained
`OC-001 COMPLETE`. 52 parent files and 156 upstream files were unchanged across
worker execution (tracked plus nonignored untracked files present at dispatch).

Initial absolute-path read permissions failed. Repository-relative allowlists
worked. A slow final response was interrupted for short finalization. Denying
every tool then exposed a provider HTTP 400 (`tools` must not be empty); retaining
one harmless scoped read tool allowed the final response to succeed. Source
writing, network, OS changes and subagents stayed denied throughout.

The initial tool-call target was exceeded across retries. This is why the overall
verdict includes limitations. Future coordination needs persisted total budgets,
separate RPC/job timeouts and retry accounting, rather than treating each resume
as a fresh unrestricted budget. Source-edit execution was not tested.

See [result.json](result.json) for selected telemetry/observations and
[worker report](worker_report.md) for the final model response. No raw reasoning,
credentials or unrelated sessions are included in the committed reports.
