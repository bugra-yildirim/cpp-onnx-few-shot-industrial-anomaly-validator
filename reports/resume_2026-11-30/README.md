# Linux readiness recheck

Date: 2026-11-30 (Europe/Istanbul). See wsl_startup.json for commands, return codes
and actual outputs. Initial sandbox enumeration returned E_ACCESSDENIED; the
recorded retry ran outside that sandbox without administrator elevation.

Ubuntu is registered as stopped WSL2. Starting `/bin/true` fails with
HCS_E_HYPERV_NOT_INSTALLED. No environment/package/source mutation occurred.
The prior elevated read-only audit recorded hypervisorlaunchtype Off with both
Windows features enabled and firmware virtualization enabled. That boot setting
was not re-read with administrator privileges in this recheck.

Historical proposal before authorization: with explicit user authorization, re-read
the current boot entry as administrator and, if still Off, run
`bcdedit /set hypervisorlaunchtype Auto`. Leave the Windows restart to the user
at a suitable time. After their restart, repeat WSL startup and live shared-path,
interpreter/Git/CUDA checks. Do not reinstall the existing repro environment or
change Windows features based only on the generic HCS error text.

Authorization boundary: AGENTS.md explicitly distinguishes workspace approval
from boot-setting changes/restart. Generic resumption completed the pending
project records; it did not provide this separate system-change authorization.

## Authorized repair result

The user subsequently explicitly approved the targeted repair. The elevated
helper recovery/Set-HypervisorLaunchAuto.ps1 read the current entry as Off,
ran `bcdedit /set {current} hypervisorlaunchtype Auto` (exit 0), and confirmed
Auto by readback. boot_repair.json retains before/set/after outputs. It confirms
administrator context, successful setting change, and restart_performed false.
No other boot settings, Windows features or packages were changed. Post-restart
WSL smoke remains pending; the user controls restart timing.

## Post-restart validation

After the user's explicit restart request and return, Ubuntu `/bin/true` exits 0.
post_restart_check.json records the clean shared parent/upstream Git states,
expected pinned upstream, existing Python 3.10.21, torch 2.3.0+cu118 and matching
torchvision, NumPy/OpenCV/ONNX/ORT imports. CUDA 11.8 is available on the RTX
3050 Ti; a CUDA tensor sum returns 6 and synchronization succeeds. Normal Conda
activation selects the existing repro interpreter. No package/environment change.

Activated PATH lacks gcc/g++/cmake/ctest/ninja; pytest/Ruff are unavailable. These
are discovery observations, not proof that tools cannot exist elsewhere or a
completed dependency audit. Upstream model inference/training, C++ and CI were
not run. The startup issue is resolved; full foundation/learning gates remain open.
