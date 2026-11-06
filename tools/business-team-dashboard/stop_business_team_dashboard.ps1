$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$stateDir = Join-Path $root '.dashboard'
$pidFile = Join-Path $stateDir 'business-team-dashboard.pid'
if (-not (Test-Path -LiteralPath $pidFile)) {
    Write-Output '사업팀 콘솔 서버가 실행 중이 아니거나 시작 스크립트에서 관리하지 않는 프로세스입니다.'
    exit 0
}
$serverPid = [int](Get-Content -LiteralPath $pidFile -Raw).Trim()
$process = Get-CimInstance Win32_Process -Filter "ProcessId = $serverPid" -ErrorAction SilentlyContinue
$expectedScript = (Resolve-Path (Join-Path $PSScriptRoot 'server.py')).Path
if ($null -ne $process -and $process.CommandLine -like "*$expectedScript*") {
    Stop-Process -Id $serverPid -ErrorAction Stop
    Write-Output '사업팀 콘솔 서버를 중지했습니다.'
} else {
    Write-Output 'PID 파일의 프로세스가 이 대시보드 서버와 일치하지 않아 중지하지 않았습니다.'
}
Remove-Item -LiteralPath $pidFile -Force
