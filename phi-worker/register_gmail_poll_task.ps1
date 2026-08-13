param([int]$Minutes = 15)

if ($Minutes -lt 5) { throw 'Minutes must be at least 5.' }
$name = 'AleFrontier Gmail Read-Only Poll'
$command = 'cmd.exe /c "C:\AleFrontier\phi-worker\run_gmail_api_poll.cmd"'
schtasks.exe /create /tn $name /tr $command /sc minute /mo $Minutes /ru $env:USERNAME /it /rl LIMITED /f
if ($LASTEXITCODE -ne 0) { throw "Task Scheduler registration failed: $LASTEXITCODE" }
schtasks.exe /query /tn $name /fo LIST
