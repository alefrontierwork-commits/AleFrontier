$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$python = Join-Path $root 'phi-worker\.venv\Scripts\python.exe'
$url = 'http://127.0.0.1:8780/'
try {
    $response = Invoke-WebRequest -Uri $url -UseBasicParsing -TimeoutSec 2
    if ($response.StatusCode -ne 200) { throw 'Unexpected dashboard response' }
} catch {
    $logDir = Join-Path $root '.dashboard'
    New-Item -ItemType Directory -Force -Path $logDir | Out-Null
    $process = Start-Process -FilePath $python -ArgumentList @('-X','utf8',(Join-Path $PSScriptRoot 'server.py')) -WorkingDirectory $root -WindowStyle Hidden -PassThru -RedirectStandardOutput (Join-Path $logDir 'business-team-dashboard.log') -RedirectStandardError (Join-Path $logDir 'business-team-dashboard-error.log')
    Set-Content -LiteralPath (Join-Path $logDir 'business-team-dashboard.pid') -Value $process.Id -Encoding ascii
    $ready = $false
    for ($attempt = 0; $attempt -lt 20; $attempt++) {
        Start-Sleep -Milliseconds 300
        try {
            $response = Invoke-WebRequest -Uri $url -UseBasicParsing -TimeoutSec 2
            if ($response.StatusCode -eq 200) { $ready = $true; break }
        } catch { }
    }
    if (-not $ready) { throw 'Local dashboard did not become ready. Check .dashboard/business-team-dashboard-error.log.' }
}
Write-Output "사업팀 콘솔: $url"
