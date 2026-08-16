[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$root = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
$entryPoint = Join-Path $PSScriptRoot 'router.py'
$logDir = Join-Path $root 'service-logs'

New-Item -ItemType Directory -Path $logDir -Force | Out-Null
$stdoutLog = Join-Path $logDir 'router.stdout.log'
$stderrLog = Join-Path $logDir 'router.stderr.log'

function Require-UserEnvironmentVariable([string]$name) {
    $value = [Environment]::GetEnvironmentVariable($name, 'User')
    if ([string]::IsNullOrWhiteSpace($value)) {
        throw "$name is not set in the User environment."
    }
    return $value
}

if (-not (Test-Path -LiteralPath $python)) { throw "Project Python was not found: $python" }
if (-not (Test-Path -LiteralPath $entryPoint)) { throw "Router entry point was not found: $entryPoint" }

$env:ROUTER_API_TOKEN = Require-UserEnvironmentVariable 'ROUTER_API_TOKEN'
$env:QWEN_GATEWAY_TOKEN = Require-UserEnvironmentVariable 'QWEN_GATEWAY_TOKEN'
$env:QWEN_GATEWAY_URL = 'https://192.168.0.142:8090/qwen'
$env:QWEN_GATEWAY_CA = Join-Path $root 'certs\ca\ca.cert.pem'
$env:ROUTER_TLS_CERT = Join-Path $root 'certs\router-current\router.cert.pem'
$env:ROUTER_TLS_KEY = Join-Path $root 'certs\router-current\router.key.pem'
$env:ROUTER_ALLOWED_IPS = '127.0.0.1,::1,192.168.0.165,192.168.0.142'

foreach ($path in @($env:QWEN_GATEWAY_CA, $env:ROUTER_TLS_CERT, $env:ROUTER_TLS_KEY)) {
    if (-not (Test-Path -LiteralPath $path)) { throw "Required certificate file was not found: $path" }
}

Add-Content -LiteralPath $stdoutLog -Value "$(Get-Date -Format o) router service starting"
$process = Start-Process -FilePath $python -ArgumentList @('-u', $entryPoint) -Wait -PassThru -NoNewWindow `
    -RedirectStandardOutput $stdoutLog -RedirectStandardError $stderrLog
exit $process.ExitCode
