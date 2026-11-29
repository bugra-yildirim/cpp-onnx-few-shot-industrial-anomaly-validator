# Project-local launcher. No system service, startup registration or policy change.
param([Parameter(ValueFromRemainingArguments=$true)][string[]]$QueueArguments)
$ErrorActionPreference = 'Stop'
$queueRoot = Split-Path -Parent $PSScriptRoot
$queueScript = Join-Path $PSScriptRoot 'opencode_coordinator.py'
$pythonCommand = Get-Command python.exe -ErrorAction SilentlyContinue
if (-not $pythonCommand) { throw 'Python 3.10+ is required for the host coordinator.' }
$queuePython = $pythonCommand.Source
if ($QueueArguments.Count -eq 0) { $QueueArguments = @('status') }

if ($QueueArguments[0] -eq 'start') {
    $statusText = & $queuePython -X utf8 $queueScript status
    if ($LASTEXITCODE -ne 0) { throw 'Cannot inspect coordinator status' }
    $queueStatus = ($statusText | Out-String) | ConvertFrom-Json
    if ($queueStatus.runner_running) { Write-Output 'Coordinator already running'; exit 0 }
    $queueState = Join-Path $queueRoot '.agent_state'
    New-Item -ItemType Directory -Path $queueState -Force | Out-Null
    $launchArguments = @('-X','utf8',('"' + $queueScript + '"'),'run','--watch')
    $queueProcess = Start-Process -FilePath $queuePython -ArgumentList $launchArguments `
        -WorkingDirectory $queueRoot -WindowStyle Hidden -PassThru `
        -RedirectStandardOutput (Join-Path $queueState 'runner.stdout.log') `
        -RedirectStandardError (Join-Path $queueState 'runner.stderr.log')
    for ($readyAttempt = 0; $readyAttempt -lt 20; $readyAttempt++) {
        if ($queueProcess.HasExited) { throw 'Coordinator exited; inspect .agent_state/runner.stderr.log' }
        $readyText = & $queuePython -X utf8 $queueScript status
        if ($LASTEXITCODE -eq 0 -and (($readyText | Out-String) | ConvertFrom-Json).runner_running) {
            Write-Output ('Coordinator running, PID ' + $queueProcess.Id)
            exit 0
        }
        Start-Sleep -Milliseconds 200
    }
    throw 'Coordinator did not become ready; inspect project runtime logs'
}
& $queuePython -X utf8 $queueScript @QueueArguments
exit $LASTEXITCODE
