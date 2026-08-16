[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$root = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
$entryPoint = Join-Path $PSScriptRoot 'pc_qwen_worker.py'
$logDir = Join-Path $root 'service-logs'

New-Item -ItemType Directory -Path $logDir -Force | Out-Null
$stdoutLog = Join-Path $logDir 'qwen-gateway.stdout.log'
$stderrLog = Join-Path $logDir 'qwen-gateway.stderr.log'

function Require-UserEnvironmentVariable([string]$name) {
    $value = [Environment]::GetEnvironmentVariable($name, 'User')
    if ([string]::IsNullOrWhiteSpace($value)) {
        throw "$name is not set in the User environment."
    }
    return $value
}

if (-not (Test-Path -LiteralPath $python)) { throw "Project Python was not found: $python" }
if (-not (Test-Path -LiteralPath $entryPoint)) { throw "Qwen Gateway entry point was not found: $entryPoint" }

$env:QWEN_GATEWAY_TOKEN = Require-UserEnvironmentVariable 'QWEN_GATEWAY_TOKEN'
$env:ROUTER_API_TOKEN = Require-UserEnvironmentVariable 'ROUTER_API_TOKEN'
$env:QWEN_TLS_CERT = Join-Path $root 'certs\qwen-gateway\qwen-gateway.cert.pem'
$env:QWEN_TLS_KEY = Join-Path $root 'certs\qwen-gateway\qwen-gateway.key.pem'
$env:QWEN_ALLOWED_IPS = '127.0.0.1,::1,192.168.0.165'
$env:ROUTER_WORKER_RESULT_URL = 'https://192.168.0.165:8080/worker-result'
$env:ROUTER_TLS_CA = Join-Path $root 'certs\qwen-gateway\ca.cert.pem'

foreach ($path in @($env:QWEN_TLS_CERT, $env:QWEN_TLS_KEY, $env:ROUTER_TLS_CA)) {
    if (-not (Test-Path -LiteralPath $path)) { throw "Required certificate file was not found: $path" }
}

Add-Content -LiteralPath $stdoutLog -Value "$(Get-Date -Format o) qwen gateway service starting"
$process = Start-Process -FilePath $python -ArgumentList @('-u', $entryPoint) -Wait -PassThru -NoNewWindow `
    -RedirectStandardOutput $stdoutLog -RedirectStandardError $stderrLog
exit $process.ExitCode
