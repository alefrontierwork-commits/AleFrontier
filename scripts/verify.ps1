[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$workspace = Split-Path -Parent $PSScriptRoot
$worker = Join-Path $workspace 'phi-worker'
$competition = Join-Path $workspace 'competitions\opencv-ai-competition-2026'
$wantedCompetition = Join-Path $workspace 'competitions\wanted-ai-championship-2026'
$toolkit = Join-Path $workspace 'products\01-data-cleaning-toolkit'
$python = Join-Path $worker '.venv\Scripts\python.exe'

& (Join-Path $PSScriptRoot 'harness_check.ps1')
if ($LASTEXITCODE -ne 0) {
    throw 'Harness contract validation failed.'
}

if (-not (Test-Path -LiteralPath $python)) {
    throw "Python virtual environment not found: $python. Run phi-worker/setup_pc_environment.ps1 first."
}

# Data Cleaning Toolkit product gate (TK-005): these are the three commands
# ISSUES_AND_IMPROVEMENTS.md records as release-acceptance evidence.
# audit_known_issues.mjs is intentionally excluded — it is a diagnostic
# script, not an acceptance test (see its own header comment).
Write-Host 'Data Cleaning Toolkit product gate: 3 verification commands'
node (Join-Path $toolkit 'test_cleaning_script.mjs')
if ($LASTEXITCODE -ne 0) {
    throw 'Data Cleaning Toolkit regression tests failed.'
}
& $python (Join-Path $toolkit 'verify_product.py')
if ($LASTEXITCODE -ne 0) {
    throw 'Data Cleaning Toolkit product artifact verification failed.'
}
& $python (Join-Path $toolkit 'test_formula_parity.py')
if ($LASTEXITCODE -ne 0) {
    throw 'Data Cleaning Toolkit formula parity check failed.'
}
Write-Host 'Data Cleaning Toolkit product gate passed.'

# Budget tracker buyer package: build the ZIP, then re-open it and compare every
# member with its source so the delivered files cannot drift from the product.
& $python (Join-Path $workspace 'products\02-budget-tracker\build_delivery_package.py')
if ($LASTEXITCODE -ne 0) {
    throw 'Budget tracker delivery package check failed.'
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
$previousQwenSmoke = $env:ALEFRONTIER_RUN_PC_QWEN_SMOKE
try {
    $env:ALEFRONTIER_PC_QUEUE = Join-Path $testRoot 'queue'
    $env:TEMP = Join-Path $testRoot 'temp'
    $env:TMP = $env:TEMP
    # The execution-plane smoke test is part of the Harness contract. Run it
    # against the isolated queue so standard verification never reports a
    # skipped required check.
    $env:ALEFRONTIER_RUN_PC_QWEN_SMOKE = '1'

    Write-Host "AleFrontier verification: $($tests.Count) test files"
    $studio = Join-Path $worker 'test_studio.py'
    $otherTests = @($tests | Where-Object { $_ -ne $studio })

    # Tcl/Tk leaves process-global interpreter state after the Studio GUI test.
    # Run that test in its own Python process so every GUI test receives a fresh
    # interpreter, while retaining the same test coverage and failure behavior.
    & $python -m pytest -q $otherTests -p no:cacheprovider --basetemp (Join-Path $testRoot 'pytest-other')
    if ($LASTEXITCODE -ne 0) {
        throw "Non-Studio verification failed with pytest exit code $LASTEXITCODE."
    }
    & $python -m pytest -q $studio -k 'not test_gui_pipeline_history_resume_and_blog_save' -p no:cacheprovider --basetemp (Join-Path $testRoot 'pytest-studio')
    if ($LASTEXITCODE -ne 0) {
        throw "Studio verification failed with pytest exit code $LASTEXITCODE."
    }
    Write-Host 'Studio isolation: the one deselected GUI test is intentionally executed in the next fresh-process phase.'
    & $python -m pytest -q "$studio`::test_gui_pipeline_history_resume_and_blog_save" -p no:cacheprovider --basetemp (Join-Path $testRoot 'pytest-studio-gui')
    if ($LASTEXITCODE -ne 0) {
        throw "Isolated Studio GUI verification failed with pytest exit code $LASTEXITCODE."
    }
    Write-Host 'AleFrontier verification passed.'
}
finally {
    $env:ALEFRONTIER_PC_QUEUE = $previousQueue
    $env:TEMP = $previousTemp
    $env:TMP = $previousTmp
    $env:ALEFRONTIER_RUN_PC_QWEN_SMOKE = $previousQwenSmoke
    if (Test-Path -LiteralPath $testRoot) {
        Remove-Item -LiteralPath $testRoot -Recurse -Force -ErrorAction SilentlyContinue
    }
}
