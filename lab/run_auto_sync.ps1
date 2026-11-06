$ErrorActionPreference = 'Continue'
$log = Join-Path $PSScriptRoot 'auto-sync.log'
"[$(Get-Date -Format o)] Starting lab sync" | Out-File -LiteralPath $log -Append -Encoding utf8
& (Join-Path $PSScriptRoot '.venv\Scripts\python.exe') -u (Join-Path $PSScriptRoot 'auto_sync.py') *>&1 | Out-File -LiteralPath $log -Append -Encoding utf8
$code = $LASTEXITCODE
"[$(Get-Date -Format o)] Exit code: $code" | Out-File -LiteralPath $log -Append -Encoding utf8
exit $code
