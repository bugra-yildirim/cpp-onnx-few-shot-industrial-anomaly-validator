# Workspace and execution guide

## Accepted layout

| Concern | Location |
|---|---|
| Active source/docs checkout | `D:\Github\PromptAD_Lite` |
| Same checkout in Ubuntu | `/mnt/d/Github/PromptAD_Lite` |
| Existing repro environment | `/home/halit/miniforge3/envs/promptad-repro` |
| Datasets/checkpoints | Linux filesystem outside checkout; actual setup not verified |
| Build products/caches | Linux filesystem outside checkout; targets not implemented |
| Old Linux checkout | Preserved recovery source; inactive for development |
| `tmp/recovery_*` | Ignored offline inspection snapshot, not active source |

Source and Markdown are shared; Windows/Linux runtime installations and compiled
objects are not interchangeable. No automatic source synchronization is needed.

## PowerShell: source/documentation

```powershell
Set-Location 'D:\Github\PromptAD_Lite'
git status --short --branch
git log -6 --oneline
git -C third_party/PromptAD rev-parse HEAD
```

Host Python is not the Linux repro interpreter. Recovery helpers use a separate
bundled interpreter and do not prove project runtime compatibility.

For host-only document inspection, OC-001 verified that the bundled Codex Python
has `pypdf`; absence from the system PATH does not establish absence of all PDF
tools. Its machine-specific executable and the read-only probe are recorded in
`tasks/OC-001-readonly-review-pilot.md`. This is not a project dependency install.

## Ubuntu: verified startup and existing environment

Post-restart checks on 2026-11-30 verified shared Git path/pin, existing Conda
activation, Python 3.10.21/PyTorch 2.3.0+cu118 and CUDA tensor arithmetic. Evidence:
reports/resume_2026-11-30/post_restart_check.json. Use the same path/environment:

```bash
cd /mnt/d/Github/PromptAD_Lite
source /home/halit/miniforge3/etc/profile.d/conda.sh
conda activate promptad-repro
git status --short --branch
git -C third_party/PromptAD status --short
python -c "import sys, torch; print(sys.executable); print(torch.__version__); print(torch.version.cuda); print(torch.cuda.is_available())"
```

Start Ubuntu with `wsl -d Ubuntu` from Windows. gcc/g++/cmake/ctest/ninja were not
found on the activated PATH; pytest/Ruff were unavailable. Their later foundation
setup remains open; no tools/packages were installed by this check. Record unexpected status or
interpreter mismatch. Do not overwrite historical environment evidence by running
the known-defective audit before reviewing its failure/output handling.

## Project-local agent queue

Default work is direct Codex design/code/tests in this chat with WSL project
execution; see ADR-0003. The queue below is retained and inactive. Do not start
or enqueue it for the user's generic start/resume command. External work is
optional and separately agreed; use PROJECT_STATUS for current delivery progress.

Execution update: the user resumed D1, which is now complete under ADR-0003;
no queue was started. Run `python -B scripts/verify_upstream.py` in the existing
Linux repro environment for the implemented recurring upstream check. See
reports/phase_00/wp0_3_verifier_2026-11-30/README.md for actual acceptance.

Use `scripts/agent_queue.ps1 status`, `start`, `stop`, and `doctor` for the installed
host coordinator. Read [AGENT_WORKFLOW](AGENT_WORKFLOW.md) before defining/enqueueing
tasks. Runtime state is ignored in `.agent_state/`; final reports are versioned.
This tool reuses host Python and OpenCode, not the Linux repro interpreter.

## Filesystem and Git

Windows source storage enables agent/editor access. Dataset/build/cache I/O stays
on Linux to limit cross-filesystem cost. Performance has not been benchmarked;
measure real workloads and revisit ADR-0001 if needed.

Tracked text uses LF with existing `.gitattributes` Windows-script exceptions.
`.editorconfig` guides editors. Parent and upstream have checkout-local
`core.filemode=false`, `core.autocrlf=false`; no global settings changed.
Review executable bits explicitly when introducing Linux launch scripts; avoid
case-only names and assumptions about Windows case sensitivity.

Future CMake presets should build outside Windows source on Linux storage.
Exact presets/compiler/dependency paths belong to WP0.7. Native Windows validation
comes later and needs separate environment and verification evidence.

## Phase 0 implementation update

Python package, pytest/Ruff, GNU C++ and CMake are now installed and verified. Follow [foundation commands](verification/foundation_commands.md). CMake builds outside the checkout in the Linux cache. [R0](../reports/phase_00/foundation_2026-11-30/R0.md) supersedes the earlier unavailable-tool observations.
