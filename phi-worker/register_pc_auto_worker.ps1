param(
  [int]$Seconds = 5,
  [string]$QueueRoot = $env:ALEFRONTIER_PC_QUEUE
)

if ($Seconds -lt 1) { throw 'Seconds must be positive.' }
if ([string]::IsNullOrWhiteSpace($QueueRoot)) { throw 'ALEFRONTIER_PC_QUEUE must be set to the shared queue path.' }
if (-not (Test-Path -LiteralPath $QueueRoot)) { throw "Shared queue path was not found: $QueueRoot" }
[Environment]::SetEnvironmentVariable('ALEFRONTIER_PC_QUEUE', $QueueRoot, 'User')
$name = 'AleFrontier PC Auto Worker'
$python = (Get-Command python.exe -ErrorAction Stop).Source
if (-not (Test-Path -LiteralPath $python)) { throw "Python runtime was not found: $python" }
$pythonw = Join-Path (Split-Path $python) 'pythonw.exe'
if (-not (Test-Path $pythonw)) { throw "pythonw.exe was not found: $pythonw" }
$worker = Join-Path $PSScriptRoot 'pc_auto_worker.py'
$command = "`"$pythonw`" `"$worker`" --interval $Seconds"
schtasks.exe /create /tn $name /tr $command /sc onlogon /ru $env:USERNAME /it /rl LIMITED /f
if ($LASTEXITCODE -ne 0) { throw "Task Scheduler registration failed: $LASTEXITCODE" }
$settings = New-ScheduledTaskSettingsSet `
  -ExecutionTimeLimit ([TimeSpan]::Zero) `
  -RestartCount 3 `
  -RestartInterval (New-TimeSpan -Minutes 1) `
  -MultipleInstances IgnoreNew `
  -AllowStartIfOnBatteries `
  -DontStopIfGoingOnBatteries
Set-ScheduledTask -TaskName $name -Settings $settings | Out-Null
schtasks.exe /run /tn $name
schtasks.exe /query /tn $name /fo LIST
