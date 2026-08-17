param([int]$Hours = 3)

if ($Hours -lt 1) { throw 'Hours must be at least 1.' }
$name = 'AleFrontier Auto Commit Snapshot'
$command = 'cmd.exe /c "C:\AleFrontier\phi-worker\run_auto_commit_snapshot.cmd"'
schtasks.exe /create /tn $name /tr $command /sc hourly /mo $Hours /ru $env:USERNAME /it /rl LIMITED /f
if ($LASTEXITCODE -ne 0) { throw "Task Scheduler registration failed: $LASTEXITCODE" }
schtasks.exe /query /tn $name /fo LIST
