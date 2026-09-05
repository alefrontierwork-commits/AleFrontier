[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$workspace = Split-Path -Parent $PSScriptRoot
$worker = Join-Path $workspace 'phi-worker'
$competition = Join-Path $workspace 'competitions\opencv-ai-competition-2026'
$wantedCompetition = Join-Path $workspace 'competitions\wanted-ai-championship-2026'
$python = Join-Path $worker '.venv\Scripts\python.exe'

& (Join-Path $PSScriptRoot 'harness_check.ps1')
if ($LASTEXITCODE -ne 0) {
    throw 'Harness contract validation failed.'
}

if (-not (Test-Path -LiteralPath $python)) {
    throw "Python virtual environment not found: $python. Run phi-worker/setup_pc_environment.ps1 first."
}

$tests = @(
    Get-ChildItem -LiteralPath $worker -Filter 'test_*.py' -File | ForEach-Object FullName
    Get-ChildItem -LiteralPath $competition -Filter 'test_*.py' -File | ForEach-Object FullName
    Get-ChildItem -LiteralPath $wantedCompetition -Filter 'test_*.py' -File | ForEach-Object FullName
)
if ($tests.Count -eq 0) {
    throw 'No verification test files were found.'
}

$testRoot = Join-Path (Join-Path $workspace '.test-tmp') ("pytest-" + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $testRoot -Force | Out-Null

$previousQueue = $env:ALEFRONTIER_PC_QUEUE
$previousTemp = $env:TEMP
$previousTmp = $env:TMP
try {
    $env:ALEFRONTIER_PC_QUEUE = Join-Path $testRoot 'queue'
    $env:TEMP = Join-Path $testRoot 'temp'
    $env:TMP = $env:TEMP

    Write-Host "AleFrontier verification: $($tests.Count) test files"
    & $python -m pytest -q $tests -p no:cacheprovider --basetemp (Join-Path $testRoot 'pytest')
    if ($LASTEXITCODE -ne 0) {
        throw "Verification failed with pytest exit code $LASTEXITCODE."
    }
    Write-Host 'AleFrontier verification passed.'
}
finally {
    $env:ALEFRONTIER_PC_QUEUE = $previousQueue
    $env:TEMP = $previousTemp
    $env:TMP = $previousTmp
    if (Test-Path -LiteralPath $testRoot) {
        Remove-Item -LiteralPath $testRoot -Recurse -Force -ErrorAction SilentlyContinue
    }
}
