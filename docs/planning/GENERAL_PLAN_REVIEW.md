# General plan review and bounded Phase 0 trial

Date: 2026-11-29. Status: **PROPOSED FOR USER DISCUSSION**.
This reviews the existing Master Plan; it does not close a gate, start Phase 1,
authorize implementation or replace the controlled source. ADR-0001/0002 remain.

Historical discussion snapshot: WSL startup/import/CUDA readiness and the writing
trial were subsequently verified. Model/data feasibility remains open. The current
Phase 0 route is [delivery plan v2](PHASE_00_DELIVERY_PLAN.md): direct Codex
implementation under ADR-0003, D1 engineering delivered and D2 planned next. Initial default
external-executor assumptions below are historical. Do not replay resolved
prerequisites or external jobs from this draft.

## Purpose and deliverable

Build an explainable, reproducible few-shot industrial anomaly-detection prototype:
use 1/2/4 normal support images to produce image anomaly scores and pixel anomaly
maps, evaluate on MVTec AD and VisA, measure representative support selection and
controlled lightweight variants, and demonstrate numerical preservation through
PyTorch -> Python ORT -> C++17 ORT CPU deployment.

Three linked outcomes under learning-first ownership/gates: defensible scientific
evidence, a usable/tested deployment validator and transferable user competence.
The model package, executable and
evidence must be rebuildable from recorded code/environment/config/data protocol.
Here explainable means the user can trace and justify the pipeline, tensors,
scoring, interfaces and failure modes. It does not add a new post-hoc XAI research
workstream or claim that a heatmap is a causal explanation.
Aircraft demo is conditional; native Windows trials follow the Linux pipeline.
Industrial prototype positioning is preserved, with no certification claim.

## Hypotheses, not promised wins

- RQ1: pinned official PromptAD can be reproduced under a documented protocol on
  available resources; the hardware pilot must establish feasibility first.
- RQ2: representative normal support improves mean, variance or worst-case results
  against seeded Random. Negative or mixed results are valid outcomes.
- RQ3/4: controlled Lite changes trade resources for bounded metric loss, and the
  smart-selection effect may depend on model variant. Report all four systems.
- RQ5/6: runtime parity and cross-dataset generalization hold under measured,
  explicitly accepted conditions rather than assumed numerical equivalence.

Do not tune repeatedly on final test outcomes or select a favorable seed. Lock
the confirmatory candidate/protocol before running its final comparison.

## Route and stop conditions

| Stage | Work | Required evidence before moving on |
|---|---|---|
| Phase 0 | Existing environment/upstream recovery, audit robustness, Python/C++ foundations, CI, locks/docs/learning | Working Linux technical checks, real CI, reproducible environment, R0 and assessed learning |
| 1A/1B | Small MVTec pilot, image/pixel flow, VisA pilot, broader baseline as resources allow | R1 with protocol, categories/support manifests, deviations, metrics and baseline lock |
| 1.1 | Random/K-center/K-medoids and paired multiseed comparisons | Leakage/determinism tests, selection cost separate from embedding cost, R2 decision |
| 2/2.1 | At least three one-variable Lite ablations; Full/Lite x Random/Smart; VisA check | Resource/metric/export trade-offs, R3/R4, final candidate lock |
| 3A | Visual encoder ONNX + external text/gallery/versioned artifacts | Checker/shapes, Python ORT smoke and feature/score/map parity, R5 |
| 3B/4 | C++ package/preprocessing/inference/scoring/map/metrics and Release benchmark | Independent golden/parity, warning/sanitizer coverage, metric comparison and R6 |
| 5/Final | Conditional aircraft demonstration, release/portfolio and late Windows portability trials | Honest data/claim limits, R7 or justified skip, R8/release evidence; no mandatory gaps hidden |

This is dependency order, not a committed calendar or permission to run all
experiments now. Use pilot -> eliminate -> confirm, preserving mandatory VisA
and original quality/learning gates. Do not add infrastructure in place of model
and correctness evidence now that the coordinator is installed.

## What is clear and what is open

| Area | State | Decision/evidence still needed |
|---|---|---|
| Repository/execution ownership | Accepted | D: single checkout; Linux heavy I/O/runtime; final Windows trial |
| Upstream ownership | Pinned and clean; recurring verifier missing | Wrapper first; verify exact gitlink/repo identity/dirty/error cases |
| GPU/runtime feasibility | Historical torch/CUDA success only | Live model construction + representative training/inference memory/time; 4 GB VRAM is a constraint, not proof of success/failure |
| Dataset/model assets | Not audited/prepared in current evidence | Local availability, disk, provenance, terms, weight source/checksum and loader expectations |
| Baseline protocol | 1/2/4 shot and MVTec/VisA fixed | Actual pilot categories, seed count, runtime budget, upstream settings and controlled deviations after audit |
| Selection representation | Methods and leakage boundary fixed | Embedding identity/layers/normalization and support-manifest reuse between Full/Lite comparisons |
| Lite acceptance | Ablation order fixed; numerical target provisional | Measure baseline, then accept metric/resource/export trade-off; example 1-2 points / 30% is not an approved hard limit |
| Deployment contract | Visual encoder only; preprocessing outside graph | Exact output layers/shapes, scoring/fusion/interpolation semantics, artifact sizes and versions from traced baseline |
| Parity/performance acceptance | Layers and metadata known | Measured tolerances; reference CPU, stage boundaries, warm-up/repeats/threads, I/O inclusion and quantitative targets |
| Learning | Required; unassessed | Explain/Trace/Implement/Debug, small independent implementation, fault diagnosis and recall evidence |

Pinned source currently lists ViT-B-16-plus-240 / ViT-B-16 and laion400m_e32, with
training CLI resolution default 400. These source observations are not a locked
project baseline or proof that the full run fits the current GPU. Trace actual
configuration/preprocessing and measure before choosing a deviation.

Additional controller observations from the pinned source:

- `datasets/mvtec.py` and `visa.py` read selected sample indices from seed files;
  global training seed changes must not be assumed to choose different supports.
  Resolve actual filenames and record manifest/order before comparing runs.
- `datasets/dataset.py` resizes to 1024, model transforms use resize/crop settings
  with CLI defaults 240, and output map resolution defaults 400. These are distinct
  stages; do not treat the resolution flag as the whole preprocessing contract.
- Smart selection may inspect a larger normal candidate pool to select k support
  images. Keep the same k training/support budget, disclose extra data access and
  embedding/selection cost; do not claim the system only ever sees k normal images.
- Hold support manifests fixed for a Full/Lite comparison that isolates a Lite
  change. Define representation/initialization/seed roles before the selector
  comparison, not by looking at favorable final results.
- Profile baseline stage memory/time and inspect encoder exportability before
  committing to a large Lite grid. This belongs after baseline lock, within the
  existing ablation/export-audit work, not a Phase 0 export implementation.

Mandatory scope remains MVTec + VisA, 1/2/4-shot, all three selector methods, at
least three controlled Lite ablations, the four-system comparison and runtime
parity/evidence. Resource-aware expansion does not make these optional.

## Decision timing and readiness

Now: agree purpose, responsibility, minimum evidence, a bounded first task and
the rule that OOM/asset failure stops a broad run rather than silently redefining
the official baseline. Current WSL/asset/hardware readiness is not proven.

After dataset/environment audit and a cheap representative feasibility smoke:
select pilot categories, actual assets, baseline settings and run budget BEFORE
the corresponding pilot. A tiny diagnostic run is not a confirmatory experiment.

After reproduction: lock baseline and learning evidence; choose selection
representation/initialization before Phase 1.1 comparisons. Derive Lite limits,
export output contract and parity tolerances in their evidence-producing phases.
Do not block baseline reproduction by demanding all future numerical decisions now.

For each dispatched work package, replace high-level report labels with exact
artifacts, independent expected outputs and acceptance commands. Worker-written
tests are useful but not the controller's sole oracle. Additional independent
negative fixtures are appropriate; an elaborate secret testing service is not required.

## Responsibility and model policy

Codex owns problem framing, architecture, scientific protocol, task decomposition,
contracts, acceptance oracles, independent review and evidence-based decisions.
OpenCode CLI/API is the dispatch interface, not the application execution OS.
The initial review proposed DeepSeek v4.1 for bounded implementation. ADR-0003
supersedes that assignment: Codex implements directly; DeepSeek is retained only
for separately agreed optional review or external work.

Coding complexity alone does not determine learning ownership. Critical selectors,
preprocessing/layout, metrics, C++ ownership and parity need user prediction,
explanation, transfer/debug work; agent-generated code does not pass that gate.
Explicit agent-led critical implementation can carry separate learning debt.

Other models are available at the user's discretion, but abundant tokens are
not by themselves a reason to add model hops. Independent read-only review can
run alongside controller analysis; this installation still has one active queued
executor. Do not enable multiple writing workers on the same checkout during the
first short trial. Isolated worktrees/parallel execution would be a later measured
coordination decision rather than an implicit queue-policy change.

## Proposed first short trial: WP0.3 recurring verifier

One real small work package, not a new official phase. Goal: verify a source pin
reliably and test task -> implementation -> independent acceptance on bounded code.
No selector, Lite change, dataset experiment, OS setting or dependency install.

Before dispatch, agree on user-first learning interaction and the exact contract.
Proposed boundary: `scripts/verify_upstream.py`, focused Git fixture tests and
minimal relevant docs. Do not combine the audit fixes, CMake, CI and environment
lock into this same trial; those remain later work packages.

Required behavior: expected gitlink vs own upstream repository HEAD, initialized
path, clean tracked/untracked state; missing path, parent-repo fallback, wrong SHA,
dirty tree, failed command, missing Git and timeout must fail explicitly. No
automatic repair, fetch/repin or cleanup. Controller specifies acceptance cases;
worker implements/scaffolds them. User completes a small Git-result/identity
prediction and debug/transfer task before any learning PASS.

The utility is stdlib/Git tooling, so a host-only implementation/fixture check may
be possible before WSL is repaired. This is a proposal to clarify the overly broad
WSL prerequisite in recovery/NEXT_WORK_PACKAGE.md; do not silently remove the
required later Linux verification or phase gate. If accepted, label host and
Linux evidence separately and update the resume note explicitly.

Trial acceptance: bounded diff, independent happy/edge/failure checks, demonstrated
fault detection, unchanged upstream/unauthorized files, real outputs and separate
engineering/learning results. Learn whether the worker can make a correct scoped
edit; do not confuse the earlier receipt-only smoke with that capability.

Before the first writing trial, correct the observed coordinator report-collection
defect: text in an earlier `finish=length` reply was omitted when the collector
selected only `finish=stop` replies. Preserve original artifacts and add a focused
regression when implementing that small tooling fix. This is a real prerequisite,
not an additional scientific phase or permission to expand orchestration features.

## Independent review disposition

OC-003 used the existing DeepSeek v4.1 model read-only while Codex reviewed the
source/plan. See [complete recovered critique](../../reports/agent_runs/OC-003/full_review.md)
and [controller disposition](../../reports/agent_runs/OC-003/controller_review.md).
Independent acceptance and evidence separation are adopted into this draft;
premature locking of future representation/tolerance details and an extra XAI
workstream are not adopted. The overall plan still awaits user discussion.

## Discussion conclusions sought

Confirm purpose/priority (learning + research + deployment), this dependency route,
open readiness decisions, responsibility split and the first trial's boundaries.
Then author implementation tasks. Calendar/throughput commitments should wait for
the first real model/hardware pilot. Current Linux boot repair remains separately
pending authorization and no planning discussion changes it.
