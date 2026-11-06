$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
$python = Join-Path $root 'phi-worker/.venv/Scripts/python.exe'
$report = 'reports/2026-10-19-followup'
$checks = @(
    @{Name='n1-tests'; Exe=$python; Args=@('-m','unittest','discover','-s','competitions/monad-metropolis-2026','-p','test_offline_feedback.py','-v')},
    @{Name='n2-tests'; Exe=$python; Args=@('-m','unittest','discover','-s','competitions/hack-apertus-2026','-p','test_offline_experiment.py','-v')},
    @{Name='automation-tests'; Exe=$python; Args=@('-m','unittest','discover','-s','products/04-ai-automation-starter','-p','test_workflow_checker.py','-v')},
    @{Name='budget-boundaries'; Exe=$python; Args=@('products/02-budget-tracker/recalc_boundary_check.py')},
    @{Name='budget-script'; Exe='node'; Args=@('products/02-budget-tracker/test_budget_tracker_script.mjs')},
    @{Name='budget-source'; Exe=$python; Args=@('products/02-budget-tracker/verify_portfolio_source.py')},
    @{Name='ecommerce-structure'; Exe=$python; Args=@('products/03-ecommerce-dashboard/verify_product.py')},
    @{Name='ecommerce-patterns'; Exe='node'; Args=@('--test','products/03-ecommerce-dashboard/qa/test_public_patterns.mjs')},
    @{Name='priority-fixes'; Exe='node'; Args=@('--test','products/test_priority_fixes.mjs')}
)
$failed = @()
foreach ($check in $checks) {
    $log = "$report/$($check.Name).txt"
    $arguments = $check.Args
    & $check.Exe @arguments *> $log
    $result = $LASTEXITCODE
    & "$PSScriptRoot/log_obsidian_event.ps1" -Event MODIFIED -Task NONBLOG-FOLLOWUP -Summary "Saved $($check.Name) output" -Artifact $log
    $event = if ($result -eq 0) {'VERIFIED'} else {'VERIFY_FAILED'}
    & "$PSScriptRoot/log_obsidian_event.ps1" -Event $event -Task NONBLOG-FOLLOWUP -Summary $check.Name -Evidence "$($check.Exe) $($arguments -join ' ') exit $result; $log"
    Write-Host "$($check.Name): exit $result"
    if ($result -ne 0) { $failed += $check.Name }
}
if ($failed.Count) { throw "Failed checks: $($failed -join ', ')" }
