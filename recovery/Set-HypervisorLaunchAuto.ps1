# Targeted repair explicitly authorized by the user on 2026-11-30.
# Changes only hypervisorlaunchtype on the current boot entry. Never restarts.
$ErrorActionPreference = 'Stop'
$repairRoot = Split-Path -Parent $PSScriptRoot
$evidencePath = Join-Path $repairRoot 'reports\resume_2026-11-30\boot_repair.json'
if (Test-Path -LiteralPath $evidencePath) { throw 'Repair evidence already exists; preserve it and inspect PROJECT_STATUS before any new action' }
$principal = New-Object Security.Principal.WindowsPrincipal([Security.Principal.WindowsIdentity]::GetCurrent())
$record = [ordered]@{
    recorded_at = (Get-Date).ToString('o')
    authorization = 'User explicitly approved checking current entry and setting Off to Auto; restart left to user'
    elevated = $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
    boot_entry = '{current}'
    setting = 'hypervisorlaunchtype'
    changed = $false
    restart_performed = $false
    status = 'NOT_RUN'
}
$repairExit = 1
try {
    if (-not $record.elevated) { throw 'Administrator PowerShell is required' }
    $bcdExecutable = Join-Path $env:SystemRoot 'System32\bcdedit.exe'
    $beforeText = (& $bcdExecutable /enum '{current}' /v 2>&1 | Out-String).Trim()
    $record.before = @{ exit_code = $LASTEXITCODE; output = $beforeText }
    if ($record.before.exit_code -ne 0) { throw 'Cannot read current boot entry; no setting changed' }
    $valueMatch = [regex]::Match($beforeText, '(?im)^\s*hypervisorlaunchtype\s+(\S+)\s*$')
    if (-not $valueMatch.Success) { throw 'Explicit hypervisorlaunchtype value absent; no setting changed' }
    $record.previous_value = $valueMatch.Groups[1].Value
    if ($record.previous_value -ieq 'Off') {
        $setText = (& $bcdExecutable /set '{current}' hypervisorlaunchtype Auto 2>&1 | Out-String).Trim()
        $record.set_result = @{ exit_code = $LASTEXITCODE; output = $setText }
        if ($record.set_result.exit_code -ne 0) { throw 'Setting Auto failed; inspect recorded command result' }
        $record.changed = $true
    } elseif ($record.previous_value -ine 'Auto') {
        throw 'Unexpected value; no setting changed'
    }
    $afterText = (& $bcdExecutable /enum '{current}' /v 2>&1 | Out-String).Trim()
    $record.after = @{ exit_code = $LASTEXITCODE; output = $afterText }
    if ($record.after.exit_code -ne 0 -or $afterText -notmatch '(?im)^\s*hypervisorlaunchtype\s+Auto\s*$') {
        throw 'Post-change verification did not confirm Auto; inspect evidence'
    }
    $record.status = if ($record.changed) { 'AUTO_CONFIGURED_RESTART_PENDING' } else { 'ALREADY_AUTO_RUNTIME_UNVERIFIED' }
    $repairExit = 0
} catch {
    $record.status = 'FAILED'
    $record.error = $_.Exception.Message
} finally {
    $record | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $evidencePath -Encoding UTF8
}
exit $repairExit
