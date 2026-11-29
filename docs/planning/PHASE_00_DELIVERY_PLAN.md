# Remaining Phase 0 delivery plan v1

Date: 2026-11-30 (Europe/Istanbul).
Status: **D1 APPROVED FOR EXECUTION** on 2026-11-30.
Authority: user accepted the proposal and instructed completing the first package.
Current execution is limited to D1 and is now PAUSED at the user's request.
D2-D6 remain the subsequent roadmap, not work to start in this package.
The user delegated engineering implementation; learning evidence remains pending.

## Objective and scope

Finish the existing Engineering Foundation so the project has a trustworthy
source verifier, robust environment report, usable Python/C++ test loop,
reproducible environment record and evidence-backed R0. This enables the later
official PromptAD reproduction; no model metric is promised in Phase 0.

Source: Master Plan v2.0 sections 7.2-8.4, PDF pages 11-12, plus accepted workspace
and coordination ADRs. This is an execution proposal, not a replacement for the
controlled plan. Later route remains reproduction -> support selection -> Lite
ablations/comparison -> visual-encoder ONNX -> C++ CPU parity/benchmark -> final
delivery, with VisA mandatory and aircraft conditional. Windows runtime trials
remain late. No later-phase work starts through this approval.

## Verified starting point

At planning, Git HEAD is `4a7579d`; parent and pinned upstream are clean.
WSL starts; the shared checkout, existing repro activation, six package imports
and a CUDA tensor calculation pass. See [live evidence](../../reports/resume_2026-11-30/post_restart_check.json).
The OpenCode writing trial is independently accepted after one revision: 30
tests and 9 controller cases. See [trial assessment](../../reports/agent_runs/OC-005/controller_validation.md).

Do not repeat recovery, workspace setup, pinning, boot repair or the coordination
trial. Remaining work is in [PROJECT_STATUS](../PROJECT_STATUS.md). Verifier is
absent; audit has three recorded defects; application package/build/CI/lock/R0
are unfinished. pytest/Ruff are unavailable and compiler/CMake tools were not
found on activated PATH. These observations do not prove absence from all storage.

## Delivery sequence and acceptance

| Delivery | Work packages / output | Required acceptance |
|---|---|---|
| D1. Trust the upstream identity | WP0.3: `scripts/verify_upstream.py`, focused offline Git fixtures, documentation and evidence | Negative cases really fail; real pinned checkout passes in WSL; no upstream mutation; independent controller checks |
| D2. Trust the environment report | Remaining WP0.1/0.4/0.5: dependency-intent/ownership audit; fix AUDIT-001/002/003; new live report | Explicit missing/error states; regression reproduction; report runs in existing Linux environment; compatibility findings/deviations recorded |
| D3. Establish the Python loop | WP0.6: minimal `src/promptad_lite` package, `pyproject.toml`, Ruff and pytest smoke/unit integration | Import/smoke and meaningful D1/D2 tests pass; configured Ruff passes; no ML feature implementation |
| D4. Establish the C++ loop | WP0.7: minimal C++17 executable, root CMake configuration, Debug/Release presets and CTest | Both configurations build and CTest passes; warning settings recorded; builds outside mounted source |
| D5. Make checks repeatable | WP0.8/0.9/0.10: minimal CI, aligned documentation, human-readable repro spec and exact resolved snapshot | Local CI commands pass; actual remote jobs must also be green; both Conda/pip captured after compatibility checks; no invented closure |
| D6. Close Phase 0 | WP0.11: verification matrix, learning evidence, R0 and checkpoint proposal | Engineering/validation/documentation/learning evidence reviewed; Master review before Phase 1 |

This orders dependencies, not calendar days. Each delivery ends with a compact
result report and evidence; routine accepted local work can then continue under
the approved scope. A delivery may contain several narrow worker tasks. Do not
combine verifier, audit, package, CMake and CI into one large prompt.

## D1: concrete first implementation contract

Use [the existing WP0.3 contract](../../recovery/NEXT_WORK_PACKAGE.md), with these
proposed concrete boundaries:

- Worker writes only `scripts/verify_upstream.py` and
  `tests/foundation/test_verify_upstream.py`. Controller updates upstream docs,
  status, evidence and learning records separately after execution/review.
- Standard library and local Git only. Default project root comes from the script
  location; `--project-root PATH` permits isolated fixture checks. Read the
  expected gitlink from the committed parent tree, not a second hard-coded SHA.
- Validate registered gitlink/path, initialization, independent repository
  identity, actual SHA and tracked/untracked cleanliness. Output a concise
  expected/actual/clean summary on success and an actionable diagnostic on failure.
  Exit 0 only on success; failures are nonzero. No fetch, repair, repin or cleanup.
- Offline fixtures: matching clean pin; absent/uninitialized path; empty-folder
  parent fallback; missing/mismatched registration; wrong SHA; tracked and
  untracked dirt; nonzero Git return code; absent Git; timeout. Use temporary
  local repositories, never corrupt the real upstream for a test.
- Linux acceptance, using the existing activated repro interpreter:

```bash
python -m unittest discover -s tests/foundation -p test_verify_upstream.py -v
python scripts/verify_upstream.py
```

These are future commands, **NOT RUN**: the files do not yet exist. The initial
suite uses unittest because pytest is not installed. WP0.6 can discover the same
cases with pytest; do not duplicate/rewrite working tests merely for tooling.
The controller adds independent fixtures, checks actual return codes and diff,
and verifies the original upstream SHA/cleanliness before acceptance.

Before worker implementation of critical checks, the user predicts the
parent-repo fallback/failed-command result and attempts a small equivalent
check. Preserve that contribution and commit the reviewed starting point before
enqueueing, because writing jobs need a clean checkout. No complete critical
solution is supplied in this planning document.

## Environment, tooling and D2-D5 decisions

First inspect upstream requirements/installer intent and live `conda list`, pip
metadata/checks and interpreter identity. Resolve the recorded setuptools
ownership discrepancy as evidence, not an instruction to upgrade/reinstall it.
Keep `promptad-repro`; do not create `promptad-dev` before the reproduction
baseline lock. Phase 0's environment snapshot is not the Phase 1 model/protocol
baseline lock.

For D2, specify report fields and required/optional/error severity before dispatch.
Failed Git cannot become clean; missing nvidia-smi must be reported; absent
optional packages must not abort collection. A broken installed dependency is
an error, not silently classified as absent. Required failures make the audit
unsuccessful; degraded optional observations remain visible. Preserve the old
report and store new dated evidence. No hidden environment repair inside audit.

Before the eventual snapshot, verify relevant upstream import/entry-point
compatibility without implicit downloads, plus existing imports/CUDA. If assets
or dependencies block the intended compatibility check, record BLOCKED and keep
the snapshot provisional; do not claim reproduction from tensor arithmetic.
Full model/data reproduction remains Phase 1.

Minimal planned additions are compatible pinned pytest/Ruff and, if confirmed
missing, Linux `build-essential`/CMake. Exact versions and install commands are
selected from actual compatibility evidence at the relevant delivery. Record
before/after inventories; do not run the upstream install script or upgrade all
packages. Any repro-environment change requires dependency and import/CUDA
rechecks. No extra dev environment, ORT C++ SDK, Docker or expanded orchestration
is needed now. Ninja is optional only if the selected build preset needs it.

CI runs lightweight Python lint/tests and CMake/CTest on Linux without datasets,
weights or CUDA training. Exclude upstream/generated artifacts from project lint
deliberately; do not disable meaningful checks to obtain green. CI configuration
is not CI success: prepare/review local changes first, then obtain the required
remote-write authorization and observe real jobs. Capture human intent plus
Conda builds/channels and pip-resolved packages only after compatibility checks;
do not install from an unvalidated lock to call it reproducible.

## Ownership and operating policy

Codex owns architecture, contracts, expected outcomes, task scope, dependency
decisions, independent Linux acceptance, evidence and local commits. OpenCode
with `evren/deepseek-v4.1-flash` implements bounded code/tests/mechanical changes.
The user owns critical prediction, small implementation, explanation/debug and
recall evidence. Agent code alone never passes learning.

One writing worker, existing queue/deadlines and manual acceptance remain. The
worker edits the shared checkout and receives only exact permitted shell commands;
the controller validates in WSL. No broad shell grants to compensate for latency.
Do not require repeated whole-repo audits or send duplicate prompts for slow
responses. Independent reading can accompany controller work; multiple writers,
new model hops and another coordinator trial are outside this plan.

For every task: controller contract/oracle -> user-first step when critical ->
bounded worker implementation -> worker evidence -> independent review ->
ACCEPTED or explicit correction task -> records and local commit. Failed checks,
unexpected source changes or unclear environment changes stop that task for
diagnosis; they do not permit resetting user work or weakening the gate.

## Learning, closure and approval boundary

Assess the Master rubric with real Explain/Trace/Implement/Debug evidence and
later recall. Phase 0 topics include environment isolation, submodule pinning,
command failure, smoke versus unit tests, Debug versus Release and joint
code/environment/config reproducibility. The user implements a small environment
reporting/checking task and explains a diagnosed fault. No scores are assigned
in advance; waiting for user evidence is a learning dependency, not a code defect.

R0 must reference actual checks, CI runs, environment spec/snapshot, unresolved
risks/deviations and learning evidence. Existing 30 host tests do not replace
application Python/C++ smoke. Phase 0 remains IN_PROGRESS until its gates and
Master review are complete; a checkpoint/tag is not fabricated from file presence.

Original requested approval: staged local implementation of D1-D5 and preparation of D6,
including the minimal audited tooling additions above. Routine in-scope fixes,
tests and local commits need no repeated approval. User learning interaction is
still required. Push/merge/publication, unrelated OS changes, Phase 1 experiments
and Phase 0 closure/tag remain subject to their separate concrete review or
authorization. The original planning session performed documentation only.
Subsequent instruction started D1. OC-006 was fixture-only; while it ran the user
delegated agent-led engineering instead of submitting a learning attempt. On
explicit resume, that delegation permits the verifier implementation, with
learning debt still separate. OC-006 was then interrupted at the user's pause
request with no source deliverable; review its stop record before a new task.
