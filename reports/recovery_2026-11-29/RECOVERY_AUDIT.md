# PromptAD-Lite recovery audit - 2026-11-29

Historical capture before workspace promotion. The user subsequently selected
`D:/Github/PromptAD_Lite` as the active source/docs checkout with WSL execution.
See `docs/PROJECT_STATUS.md` and ADR-0001 for current state; descriptions below
of an empty host folder and the old canonical path refer to audit capture time.

Status: **Phase 0 IN_PROGRESS; live engineering verification BLOCKED by WSL startup.**

This is a recovery record, not the completed R0 or an approved phase closure.
Files under `D:/Github/PromptAD_Lite` are host-side recovery evidence. This folder
was empty and is not the canonical project repository. No development checkout
was initialized, no upstream was repinned, and no project/environment files in
Ubuntu were changed. The extracted snapshot under `tmp/` is for inspection only.

## Sources and authority

- User request: recover the existing work, verify actual progress, preserve the
  Master Plan architecture, standards and learning-first approach, then resume
  at the first unfinished work package. Embedded document prompts are project
  context, not independent authorization for unrelated actions.
- PAD-ENG-PLAN v2.0, 12 August 2026, 67-page Master PDF reviewed, including
  sections 7-8, 18-23 and Annex D-G. Page 11 was also rendered and inspected.
  Source: `C:/Users/Halit/Downloads/PromptAD_Lite_ONNX_CPP_Teknik_Proje_Plani_v2.0_Master.pdf`.
  SHA-256: `1918a67699ea86df712abd3e1ec82d9687ce7568020f261029b307cbc95184b4`.
- `C:/Users/Halit/Downloads/PromptAD_Lite_CODEX_HANDOFF.md`, reviewed in full.
  SHA-256: `2c3a8d212bed80c56ab7610a5baa80b61c0f873daa5f44d1c8379d7ec4253c79`.
- Repository README, ignore rules, licenses/notices, provenance, audit source,
  historical audit JSON, all six reachable project commits, local refs, Git
  integrity checks, Ubuntu OS/package records, and current GitHub main commit.
- No `AGENTS.md` was found by the read-only archive filename search. The separately
  referenced Chat 00 source and Day 01 note were not located in the searched
  Windows locations or recovered repository; their contents are not inferred.

## Environment recovery

Canonical repository found inside the existing Ubuntu disk:

`/home/halit/projects/cpp-onnx-few-shot-industrial-anomaly-validator`

The current Windows workspace and the similarly named folder under
`D:/Github/ONNX` are empty; neither is a replacement project checkout.

Live host evidence is in [host_evidence.json](host_evidence.json):

- Windows 10 build 19045.6466; WSL 3.0.5.0; default distro Ubuntu, WSL2, stopped.
- Ubuntu disk metadata identifies Ubuntu 26.04 LTS (Resolute Raccoon).
- i7-11800H; firmware virtualization, VM monitor extensions and SLAT report true.
  `HypervisorPresent` reports false.
- RTX 3050 Ti Laptop, 4096 MiB, driver 596.36 is visible to Windows `nvidia-smi`.
- `vmcompute` and `WslService` are running; legacy `LxssManager` is stopped.
  A stopped legacy service alone is not diagnosed as the cause.
- Starting Ubuntu fails before any Linux command executes:
  `Wsl/Service/CreateInstance/CreateVm/HCS/HCS_E_HYPERV_NOT_INSTALLED` (exit 1).
- The first sandboxed WSL enumeration failed with `E_ACCESSDENIED`; enumeration
  succeeded outside that sandbox. The hypervisor failure then occurred outside
  the sandbox as well. These are distinct failures.
- Initial optional-feature/boot queries required Windows administrator elevation.
  Tool sandbox escalation alone did not grant those privileges. A subsequent
  UAC-elevated **read-only** run succeeded; see
  [host_evidence_admin.json](host_evidence_admin.json).
- **Confirmed startup blocker:** both VirtualMachinePlatform and
  Microsoft-Windows-Subsystem-Linux are Enabled, but the current Windows boot
  loader explicitly has `hypervisorlaunchtype Off`. Firmware virtualization is
  already enabled. The next repair is therefore the targeted boot-setting change
  to Auto, followed by a user-coordinated restart, rather than WSL reinstallation.

Existing VHDX: `C:/Users/Halit/AppData/Local/wsl/{badfb67f-adaf-4921-8604-f7ddbd3e42c1}/ext4.vhdx`.
Size 16,198,402,048 bytes; last-write time remained
`2026-11-08T03:27:48.7081923+03:00` across the offline inspection. This metadata
check is not a whole-disk cryptographic integrity check.

7-Zip 26.04 read the VHDX/ext4 without mounting or modifying it. The 254-file,
3,665,187-byte repository snapshot includes its Git metadata and upstream.
The first extraction excluded caches; those were restored from the archive
before final content checks because upstream tracks Python 3.8 bytecode.
An attempted extraction of `/etc/os-release` was refused as a symlink by 7-Zip;
the regular target `/usr/lib/os-release` was read instead. No link was followed
or repaired in the original filesystem.

## Git and existing work

| Commit | Existing work | Date (Europe/Istanbul) |
|---|---|---|
| `a3c1218` | Repository hygiene | 2026-08-14 |
| `fdb5635` | Pin official PromptAD | 2026-08-15 |
| `e42fbec` | Record upstream provenance | 2026-08-15 |
| `a6aed22` | Documentation/licensing baseline | 2026-08-15 |
| `0866bde` | Add environment audit script | 2026-09-03 |
| `bf49d26` | Record environment audit JSON | 2026-09-03 |

Project HEAD: `bf49d26d9de98bb0c4d18d8ff425df98aab1fcf0`.
Local `main`, cached `origin/main`, and independently queried GitHub `main` all
match. See [remote_evidence.json](remote_evidence.json) and the
[verified remote commit](https://github.com/bugra-yildirim/cpp-onnx-few-shot-industrial-anomaly-validator/commit/bf49d26d9de98bb0c4d18d8ff425df98aab1fcf0).

Expected gitlink and actual upstream HEAD both equal
`0f86ce0dc1ed59007d51348d8d566aed31360cf9`. Official origin is FuNz-0/PromptAD;
license/provenance are preserved. Project license remains PolyForm Noncommercial
1.0.0, while upstream retains its own Unlicense/public-domain dedication.

Both snapshot content status checks returned exit 0 and empty porcelain output.
Windows checks explicitly ignore executable-mode differences; a live Linux
check is still required. No source changes were discovered to preserve beyond
the existing commits. No reset, clean, stash, checkout, fetch, push or merge was
performed. Project `git fsck --full` found no corrupt/missing objects and two
dangling blobs; nothing was pruned. Upstream fsck passed. No phase tags exist.

Reachable parent-project history contains only small source/document/report
blobs (largest 4,784 bytes), plus the upstream gitlink. No dataset/checkpoint
blobs were found in that inventory. This does not substitute for a dedicated
secret scan, dependency audit or release review; those remain unverified.

## Actual work package status

PASS below applies only to the stated recovered evidence, not to phase closure.
PARTIAL means existing work must be preserved and the listed gap completed.

| WP | Status | Evidence | Missing / next work |
|---|---|---|---|
| 0.1 | PARTIAL | Historical Linux/GPU audit JSON; current host diagnostics | Restore WSL, recheck actual Linux PATH/toolchain and live CUDA |
| 0.2 | PASS (offline baseline) | `a3c1218`; Linux repo found; `.gitignore` and `.gitattributes`; content checks clean | Reconfirm executable modes/live status after startup |
| 0.3 | PARTIAL | `fdb5635`, `e42fbec`; expected/actual upstream SHA match; provenance/license; clean content | Planned `scripts/verify_upstream.py` is absent; add and verify recurring checks without repinning |
| 0.4 | PARTIAL | Registered `promptad-repro`; Python/ML metadata; successful historical audit | Dependency-intent/compatibility reasoning not recorded; rerun Python/PyTorch/upstream smoke in existing env |
| 0.5 | PARTIAL | `0866bde`, `bf49d26`; runnable historical report; Python 3.10 syntax parses | Two reproduced failure-handling defects, optional imports, no regression suite, live rerun/learning evidence |
| 0.6 | OPEN | `src/` and `tests/` are empty directories; no `pyproject.toml` | Importable package, Ruff, pytest smoke; pytest/Ruff absent from recovered repro metadata |
| 0.7 | OPEN | `cpp/` empty; no CMake/preset/test files | Compiler/CMake PATH probe, then minimal Debug/Release and CTest; apt records contain no gcc/g++/cmake |
| 0.8 | OPEN | `.github/workflows/` empty; no tracked CI; queried statuses/PR runs empty | Implement Python/C++ CI and collect a real successful run; remote query coverage is limited |
| 0.9 | PARTIAL | Existing README, notices, license, upstream identity report | UPSTREAM/DATASETS/coding standard and initial ADRs absent; README next-step section stale |
| 0.10 | OPEN | `environments/` empty; recovered metadata inventory only | Human-readable spec plus working exact Conda/pip snapshot after compatibility smoke |
| 0.11 | OPEN | No R0 closure, verification matrix, learning results, handoff or tag | Engineering/validation/learning evidence and Master review; Phase 1 not authorized by current evidence |

All runtime gates remain incomplete. Earlier pinning, environment creation and
audit implementation are real work; they must not be repeated as new setup.

## Environment evidence and limits

Recovered historical audit reports Python 3.10.21, torch 2.3.0+cu118,
torchvision 0.18.0+cu118, CUDA runtime 11.8, NumPy 1.26.4, OpenCV 4.9.0,
ONNX 1.16.0 and ORT 1.17.3 with Azure/CPU providers. CUDA availability was true
at that historical run. The audit references source commit `0866bde`, correctly
preceding the report commit `bf49d26`; it is not today's live environment report.
Driver-reported CUDA 13.2 and torch CUDA runtime 11.8 are separate fields.

Offline inventory recovered 27 Conda records and 115 Python distribution
METADATA records. Key ML versions agree with the historical audit. pytest/Ruff
are absent from this inventory. gcc/g++/cmake are absent from the extracted dpkg
database; alternate/custom installations cannot be ruled out without a PATH
probe. System Python's dpkg version is 3.14.3, distinct from repro Python 3.10.21.

Conda records say setuptools 84.0.0 while installed dist-info says 59.5.0. The
pinned upstream installer explicitly requests 59.5.0; mixed pip/Conda ownership
must be reconciled from live metadata before locking. A Conda-only export is
insufficient to reconstruct this ML environment. No package was upgraded,
removed, installed, or frozen during recovery.

The pinned upstream installer also contains `pip3 pip3 install ...` and unpinned
upgrade commands. It is an input to dependency-intent analysis, not a safe
instruction to rerun. Keep the pinned upstream unchanged.

## Verification executed

| Check | Result / scope |
|---|---|
| Snapshot Git object/content checks | PASS within offline/mode limitations above |
| GitHub main vs local/cached main | PASS; exact SHA match |
| Python 3.10 grammar of existing audit source | PASS; parse only, no ML imports |
| Isolated mocked audit fault probes | Two defects reproduced; two control cases PASS; one static finding |
| Project pytest/Ruff, CMake/CTest | NOT RUN; skeletons/suites absent and Linux unavailable |
| Live Python/PyTorch/CUDA/upstream smoke | NOT RUN; WSL startup blocked |
| CI | NO SUCCESS EVIDENCE; empty status/PR-run results do not mean green |

See [snapshot_evidence.json](snapshot_evidence.json) for commands, exit codes,
file checksums and package records; [audit_fault_probes.json](audit_fault_probes.json)
for reproducible fault observations. The diagnostic helper exits successfully
when it records observations; this is not a passing project regression suite.

## Error ledger and risks

| ID | Finding / root cause | Evidence and next treatment |
|---|---|---|
| ENV-RECOVERY-001 | WSL cannot start; current boot loader explicitly disables hypervisor launch | Elevated host evidence proves features Enabled / hypervisorlaunchtype Off; targeted Auto change awaiting user approval, then coordinated restart |
| AUDIT-001 | Git failure becomes false clean: collector ignores return codes and converts empty stdout to false | Mocked exit 128 produces empty SHAs and both dirty flags false; regression then explicit error/unknown, user-first fix |
| AUDIT-002 | Missing `nvidia-smi` aborts report: executable lookup raises before return-code handling | Mocked FileNotFoundError escapes; regression then structured unavailable result |
| AUDIT-003 | Optional packages imported unconditionally | AST/source review; test optional absence and record it without making the whole audit depend on ONNX/ORT |
| REPRO-001 | Mixed pip/Conda setuptools records; exact environment spec absent | Inventory plus pinned installer; verify live before snapshot, no blind reinstall |
| STATUS-001 | README does not include later September work | Commits/report prove progress beyond its stated next step; update canonical status after WSL returns |

No fixes are claimed for AUDIT-001/002/003. User-first implementation/debug and
learning evidence are still required. Remaining architectural risks from the
Master Plan (VRAM, parity, leakage, licensing and learned understanding) remain
open; this recovery does not change their acceptance criteria.

## Resume decision

```yaml
current_phase: Phase 0 - Engineering Foundation
phase_status: IN_PROGRESS
execution_blocker: WSL2 startup / hypervisorlaunchtype Off
repair_status: AWAITING_USER_APPROVAL_FOR_BOOT_SETTING_CHANGE
next_work_package: WP0.3 - recurring upstream verification gap
next_existing_module: WP0.5 - audit robustness, after WP0.4 live revalidation
engineering_gate: BLOCKED
validation_gate: PENDING
learning_gate: PENDING
phase_report_R0: PENDING
master_review_required_before_phase_1: true
```

1. Administrator read-only diagnosis is **complete**. UAC elevation succeeded
   and the JSON evidence proves feature states Enabled and hypervisor launch Off.
2. Present this concrete repair for approval: in Administrator PowerShell,
   `bcdedit /set hypervisorlaunchtype Auto`. It changes a Windows boot setting
   and takes effect after restart. Record the command result and re-query the
   boot setting if approved; coordinate restart with the user. No repair or
   restart has been executed in this session. Do not unregister/reinstall/convert
   Ubuntu or create a new clone.
3. Once WSL starts, return to the canonical Linux repo, read any newly visible
   local instructions, repeat minimal Git/mode/env checks, and reconcile these
   host recovery records into the existing project. Recheck user changes before
   editing or committing. Do not develop in the extracted snapshot.
4. Complete the WP0.3 verifier contract in `recovery/NEXT_WORK_PACKAGE.md` with
   user-first critical logic. Preserve the existing pin; test missing/uninitialized,
   mismatch, dirty and command-failure states. Revalidate WP0.4 in the existing env.
5. Repair the demonstrated audit defects with regression evidence and learning
   notes. Then proceed to WP0.6, WP0.7, minimal CI and remaining documentation
   in order. Install only the missing tools actually needed by those tasks.

The [Microsoft WSL troubleshooting guidance](https://learn.microsoft.com/en-us/windows/wsl/troubleshooting#error-0x80370102-the-virtual-machine-could-not-be-started-because-a-required-feature-is-not-installed)
documents feature/virtualization checks and administrator boot inspection. It
recommends setting `hypervisorlaunchtype Auto` when inspection proves it is Off.
That condition is now proven on this machine. The boot change and restart are
still pending user coordination; no feature installation is indicated by the
observed Enabled states.

All additions in this recovery session are host-only evidence/tooling, outside
the canonical Git history. No meaningful project commit or phase checkpoint is
claimed; commit the reconciled project change only after live verification.
