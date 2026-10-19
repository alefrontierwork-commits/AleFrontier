[CmdletBinding()]
param(
    [ValidateSet('qwen3.5:9b', 'gemma4:12b', 'qwen3:8b')]
    [string]$Model = 'gemma4:12b'
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$identity = [Security.Principal.WindowsIdentity]::GetCurrent()
$principal = [Security.Principal.WindowsPrincipal]::new($identity)
if (-not $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    throw 'Administrator elevation and explicit firewall-change approval are required.'
}

$workspace = Split-Path -Parent $PSScriptRoot
$evidenceDir = Join-Path $workspace ('outputs\local-ai-install\' + $Model.Replace(':', '-'))
New-Item -ItemType Directory -Path $evidenceDir -Force | Out-Null
$ollamaPath = 'C:\Users\ahnse\AppData\Local\Programs\Ollama\ollama.exe'
$ruleNames = @(
    '{eb85a532-6f3f-4ed0-8529-48e043e3d304}',
    '{31204c5f-1331-41e8-9610-27cde8c05c8b}'
)
$rules = @($ruleNames | ForEach-Object { Get-NetFirewallRule -Name $_ })
foreach ($rule in $rules) {
    $program = ($rule | Get-NetFirewallApplicationFilter).Program
    if ($rule.DisplayName -ne 'AleFrontier - Block Ollama Internet' -or
        $rule.Direction -ne 'Outbound' -or $rule.Action -ne 'Block' -or
        $rule.Enabled -ne 'True' -or $program -ne $ollamaPath) {
        throw 'Firewall preconditions changed. No rules were modified.'
    }
}
if (-not (Test-Path -LiteralPath $ollamaPath -PathType Leaf)) {
    throw 'Ollama executable not found.'
}

$result = [ordered]@{
    model = $Model
    download_ok = $false
    firewall_restored = $false
    error = $null
    finished_at = $null
}
try {
    foreach ($rule in $rules) { Disable-NetFirewallRule -Name $rule.Name }
    $download = Start-Process -FilePath $ollamaPath -ArgumentList @('pull', $Model) `
        -WindowStyle Hidden -Wait -PassThru `
        -RedirectStandardOutput (Join-Path $evidenceDir 'pull.stdout.log') `
        -RedirectStandardError (Join-Path $evidenceDir 'pull.stderr.log')
    if ($download.ExitCode -ne 0) { throw "Ollama pull failed: exit $($download.ExitCode)" }
    $result.download_ok = $true
}
catch {
    $result.error = $_.Exception.Message
}
finally {
    $restoreErrors = @()
    foreach ($rule in $rules) {
        try { Enable-NetFirewallRule -Name $rule.Name }
        catch { $restoreErrors += $_.Exception.Message }
    }
    $restored = @($ruleNames | ForEach-Object { Get-NetFirewallRule -Name $_ })
    $result.firewall_restored = $restoreErrors.Count -eq 0 -and
        @($restored | Where-Object { $_.Enabled -ne 'True' }).Count -eq 0
    if ($restoreErrors.Count) { $result.error = ($restoreErrors -join ' | ') }
    $result.finished_at = (Get-Date).ToString('o')
    $result | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $evidenceDir 'download-result.json') -Encoding UTF8
}
if (-not $result.download_ok -or -not $result.firewall_restored) { exit 1 }
