# Read-only host diagnostics. Does not change Windows features or boot settings.
[CmdletBinding()]
param(
    [string]$OutputPath = (Join-Path (Split-Path $PSScriptRoot -Parent) 'reports\recovery_2026-11-29\host_evidence.json')
)

$ErrorActionPreference = 'Stop'
$identity = [Security.Principal.WindowsIdentity]::GetCurrent()
$principal = New-Object Security.Principal.WindowsPrincipal($identity)
$isAdmin = $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

function Invoke-ReadOnlyCommand {
    param([string]$Command, [string[]]$CommandArguments)
    try {
        $rawOutput = (& $Command @CommandArguments 2>&1 | Out-String)
        $nativeExit = $LASTEXITCODE
        return @{ exit_code = $nativeExit; output = ($rawOutput -replace "`0", '').Trim() }
    } catch {
        return @{ exit_code = $null; error = $_.Exception.Message }
    }
}

$record = [ordered]@{
    recorded_at = (Get-Date).ToString('o')
    mode = 'Read-only Windows host diagnostics; no repair performed'
    elevated = $isAdmin
    windows = [Environment]::OSVersion.VersionString
}
try {
    $record.computer = Get-CimInstance Win32_ComputerSystem |
        Select-Object Manufacturer, Model, HypervisorPresent
    $record.cpu = Get-CimInstance Win32_Processor |
        Select-Object Name, VirtualizationFirmwareEnabled, VMMonitorModeExtensions, SecondLevelAddressTranslationExtensions
} catch { $record.hardware_query_error = $_.Exception.Message }

$record.wsl_version = Invoke-ReadOnlyCommand 'wsl.exe' @('--version')
$record.wsl_status = Invoke-ReadOnlyCommand 'wsl.exe' @('--status')
$record.wsl_distributions = Invoke-ReadOnlyCommand 'wsl.exe' @('--list', '--verbose')
$record.gpu = Invoke-ReadOnlyCommand 'nvidia-smi.exe' @('--query-gpu=name,memory.total,driver_version', '--format=csv,noheader')
$record.services = @(Get-Service vmcompute,WslService,LxssManager -ErrorAction SilentlyContinue |
    Select-Object Name, @{Name='Status';Expression={$_.Status.ToString()}})

if ($isAdmin) {
    try {
        $record.virtual_machine_platform = Get-WindowsOptionalFeature -Online -FeatureName VirtualMachinePlatform |
            Select-Object FeatureName, @{Name='State';Expression={$_.State.ToString()}}
        $record.wsl_optional_feature = Get-WindowsOptionalFeature -Online -FeatureName Microsoft-Windows-Subsystem-Linux |
            Select-Object FeatureName, @{Name='State';Expression={$_.State.ToString()}}
    } catch { $record.optional_feature_query_error = $_.Exception.Message }
    $record.boot_configuration = Invoke-ReadOnlyCommand 'bcdedit.exe' @('/enum')
} else {
    $record.administrative_checks = 'PENDING: run this same read-only script in Administrator PowerShell to inspect feature and boot states'
}

$vhdPath = 'C:\Users\Halit\AppData\Local\wsl\{badfb67f-adaf-4921-8604-f7ddbd3e42c1}\ext4.vhdx'
if (Test-Path -LiteralPath $vhdPath) {
    $record.ubuntu_disk = Get-Item -LiteralPath $vhdPath |
        Select-Object FullName, Length, @{Name='LastWriteTime';Expression={$_.LastWriteTime.ToString('o')}}
}
$parent = Split-Path -Parent ([IO.Path]::GetFullPath($OutputPath))
New-Item -ItemType Directory -Path $parent -Force | Out-Null
$record | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $OutputPath -Encoding UTF8
Write-Output "Host evidence written to: $OutputPath"
Write-Output "Elevated: $isAdmin"
if (-not $isAdmin) { Write-Output $record.administrative_checks }
