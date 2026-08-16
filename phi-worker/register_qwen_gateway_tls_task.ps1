[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$taskName = 'AleFrontier-Qwen-Gateway-TLS'
$launcher = Join-Path $PSScriptRoot 'start_qwen_gateway_tls_service.ps1'
$powershell = (Get-Command powershell.exe -ErrorAction Stop).Source

if (-not (Test-Path -LiteralPath $launcher)) { throw "Qwen Gateway launcher was not found: $launcher" }

$command = "`"$powershell`" -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$launcher`""
schtasks.exe /create /tn $taskName /tr $command /sc onlogon /ru $env:USERNAME /it /rl LIMITED /f
if ($LASTEXITCODE -ne 0) { throw "Task Scheduler registration failed: $LASTEXITCODE" }

$settings = New-ScheduledTaskSettingsSet -ExecutionTimeLimit ([TimeSpan]::Zero) `
    -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1) `
    -MultipleInstances IgnoreNew -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
Set-ScheduledTask -TaskName $taskName -Settings $settings | Out-Null
schtasks.exe /run /tn $taskName
if ($LASTEXITCODE -ne 0) { throw "Task Scheduler start failed: $LASTEXITCODE" }
schtasks.exe /query /tn $taskName /fo LIST /v
