# Linux readiness recheck

Date: 2026-11-30 (Europe/Istanbul). See wsl_startup.json for commands, return codes
and actual outputs. Initial sandbox enumeration returned E_ACCESSDENIED; the
recorded retry ran outside that sandbox without administrator elevation.

Ubuntu is registered as stopped WSL2. Starting `/bin/true` fails with
HCS_E_HYPERV_NOT_INSTALLED. No environment/package/source mutation occurred.
The prior elevated read-only audit recorded hypervisorlaunchtype Off with both
Windows features enabled and firmware virtualization enabled. That boot setting
was not re-read with administrator privileges in this recheck.

Proposed next action, not executed: with explicit user authorization, re-read
the current boot entry as administrator and, if still Off, run
`bcdedit /set hypervisorlaunchtype Auto`. Leave the Windows restart to the user
at a suitable time. After their restart, repeat WSL startup and live shared-path,
interpreter/Git/CUDA checks. Do not reinstall the existing repro environment or
change Windows features based only on the generic HCS error text.

Authorization boundary: AGENTS.md explicitly distinguishes workspace approval
from boot-setting changes/restart. Generic resumption completed the pending
project records; it did not provide this separate system-change authorization.
