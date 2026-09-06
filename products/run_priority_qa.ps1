[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$NodePath,
    [Parameter(Mandatory)][string]$NodeModulesPath
)
$ErrorActionPreference = 'Stop'
$repo = Split-Path -Parent $PSScriptRoot
$qaDirectory = Join-Path $repo ('.test-tmp/priority-qa-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $qaDirectory | Out-Null
New-Item -ItemType Junction -Path (Join-Path $qaDirectory 'node_modules') -Target (Resolve-Path -LiteralPath $NodeModulesPath).Path | Out-Null
Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'test_priority_fixes.mjs') -Destination $qaDirectory
$previousProducts = $env:ALEFRONTIER_PRODUCTS
try {
    $env:ALEFRONTIER_PRODUCTS = $PSScriptRoot
    & $NodePath --test (Join-Path $qaDirectory 'test_priority_fixes.mjs')
    if ($LASTEXITCODE -ne 0) { throw "Priority product QA failed: $LASTEXITCODE" }
} finally {
    $env:ALEFRONTIER_PRODUCTS = $previousProducts
}
