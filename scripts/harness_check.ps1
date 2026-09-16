[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$workspace = Split-Path -Parent $PSScriptRoot
$failures = [System.Collections.Generic.List[string]]::new()

function Require-Path {
    param([string]$RelativePath)
    if (-not (Test-Path -LiteralPath (Join-Path $workspace $RelativePath))) {
        $failures.Add("Missing required Harness artifact: $RelativePath")
    }
}

function Require-Text {
    param([string]$RelativePath, [string]$ExpectedText)
    $path = Join-Path $workspace $RelativePath
    if (-not (Test-Path -LiteralPath $path)) {
        return
    }
    if (-not (Select-String -LiteralPath $path -SimpleMatch -Quiet -Pattern $ExpectedText)) {
        $failures.Add("$RelativePath must contain: $ExpectedText")
    }
}

$requiredPaths = @(
    'AGENTS.md',
    'PROJECT_STATUS.md',
    'docs/architecture.md',
    'docs/security.md',
    'docs/decisions.md',
    'docs/runbook.md',
    'docs/harness-roadmap.md',
    'specs/tasks/TASK-TEMPLATE.md',
    'scripts/verify.ps1',
    'phi-worker/run_tests.cmd'
)
foreach ($path in $requiredPaths) { Require-Path $path }

foreach ($document in @('docs/architecture.md', 'docs/security.md', 'docs/decisions.md', 'docs/runbook.md', 'docs/harness-roadmap.md')) {
    Require-Text 'AGENTS.md' $document
}

Require-Text 'AI_WORKFORCE_ARCHITECTURE.md' 'archived reference only'
Require-Text 'docs/architecture.md' 'laptop can run approved local Ollama models'
Require-Text 'docs/security.md' 'External messages, customer-data changes, payments, deployments'
foreach ($section in @('## Goal', '## Acceptance criteria', '## Risk and authority', '## Completion record')) {
    Require-Text 'specs/tasks/TASK-TEMPLATE.md' $section
}

if ($failures.Count -gt 0) {
    Write-Host 'Harness check failed:' -ForegroundColor Red
    $failures | ForEach-Object { Write-Host "- $_" -ForegroundColor Red }
    exit 1
}

Write-Host "Harness check passed: $($requiredPaths.Count) required artifacts and policy links verified."
exit 0
