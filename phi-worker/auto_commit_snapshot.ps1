[CmdletBinding()]
param(
    [string]$Repository,
    [string]$ApprovalManifest,
    [string]$StateDirectory
)

$ErrorActionPreference = 'Stop'
if (-not $Repository) { $Repository = Split-Path -Parent $PSScriptRoot }
if (-not $StateDirectory) { $StateDirectory = Join-Path $env:LOCALAPPDATA 'AleFrontier\auto-snapshot' }
$approvalPath = if ($ApprovalManifest) { $ApprovalManifest } else { Join-Path $StateDirectory 'approved.json' }
if (-not (Test-Path -LiteralPath $approvalPath)) {
    New-Item -ItemType Directory -Path (Split-Path -Parent $approvalPath) -Force | Out-Null
    $head = (& git -C $Repository rev-parse HEAD).Trim()
    if ($LASTEXITCODE -ne 0 -or $head -notmatch '^[0-9a-fA-F]{40}$') { throw 'Cannot initialize empty approval manifest.' }
    $emptyApproval = @{ version = 1; repository = $Repository; base_head = $head; files = @() } | ConvertTo-Json -Compress
    [System.IO.File]::WriteAllText($approvalPath, $emptyApproval, (New-Object System.Text.UTF8Encoding($false)))
}
$python = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python312\python.exe'
if (-not (Test-Path -LiteralPath $python)) {
    $python = (Get-Command python.exe -ErrorAction Stop).Source
}
$arguments = @((Join-Path $PSScriptRoot 'approved_snapshot.py'), '--repository', $Repository)
if ($ApprovalManifest) { $arguments += @('--approval-manifest', $ApprovalManifest) }
$arguments += @('--state-dir', $StateDirectory)
$mirrorScript = Join-Path $Repository 'scripts\mirror_status_to_obsidian.ps1'
if (-not (Test-Path -LiteralPath $mirrorScript -PathType Leaf)) { throw 'Obsidian status mirror script missing; snapshot stopped.' }
& powershell.exe -NoProfile -ExecutionPolicy Bypass -File $mirrorScript
if ($LASTEXITCODE -ne 0) { throw "Obsidian status mirror failed ($LASTEXITCODE); snapshot stopped." }
& $python @arguments
exit $LASTEXITCODE
