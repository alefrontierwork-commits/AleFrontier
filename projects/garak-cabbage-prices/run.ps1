[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$OutputEncoding = [Console]::OutputEncoding
$previousPythonIoEncoding = [Environment]::GetEnvironmentVariable('PYTHONIOENCODING', 'Process')
$secureKey = Read-Host 'Enter data.go.kr service key (hidden)' -AsSecureString
try {
    $env:DATA_GO_KR_SERVICE_KEY = [System.Net.NetworkCredential]::new('', $secureKey).Password
    $env:PYTHONIOENCODING = 'utf-8'
    & python (Join-Path $PSScriptRoot 'collect.py')
    $result = $LASTEXITCODE
}
finally {
    Remove-Item Env:DATA_GO_KR_SERVICE_KEY -ErrorAction SilentlyContinue
    if ($null -eq $previousPythonIoEncoding) {
        Remove-Item Env:PYTHONIOENCODING -ErrorAction SilentlyContinue
    }
    else {
        $env:PYTHONIOENCODING = $previousPythonIoEncoding
    }
    $secureKey.Dispose()
}
exit $result
