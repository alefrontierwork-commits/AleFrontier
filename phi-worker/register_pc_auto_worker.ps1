param([int]$Seconds = 5, [string]$Model = 'qwen3:8b')

if ($Seconds -lt 1) { throw 'Seconds must be positive.' }
[Environment]::SetEnvironmentVariable('ALEFRONTIER_PC_QUEUE', 'C:\AleFrontier-PC-Queue', 'User')
[Environment]::SetEnvironmentVariable('PC_QWEN_MODEL', $Model, 'User')
$name = 'AleFrontier PC Auto Worker'
$python = (& py -3 -c "import sys; print(sys.executable)").Trim()
$pythonw = Join-Path (Split-Path $python) 'pythonw.exe'
if (-not (Test-Path $pythonw)) { throw "pythonw.exe was not found: $pythonw" }
$command = "$pythonw C:\AleFrontier\phi-worker\pc_auto_worker.py --interval $Seconds"
schtasks.exe /create /tn $name /tr $command /sc onlogon /ru $env:USERNAME /it /rl LIMITED /f
if ($LASTEXITCODE -ne 0) { throw "Task Scheduler registration failed: $LASTEXITCODE" }
schtasks.exe /run /tn $name
schtasks.exe /query /tn $name /fo LIST
