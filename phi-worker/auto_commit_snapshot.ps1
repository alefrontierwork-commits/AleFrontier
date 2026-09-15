[CmdletBinding()]
param([string]$Repository = (Split-Path -Parent $PSScriptRoot))

$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $Repository

$branch = git symbolic-ref --quiet --short HEAD
if ($LASTEXITCODE -ne 0) { throw 'Snapshot requires an attached branch.' }
git rev-parse --verify '@{upstream}' | Out-Null
if ($LASTEXITCODE -ne 0) { throw 'Snapshot requires a configured upstream.' }

foreach ($state in @('MERGE_HEAD', 'rebase-merge', 'rebase-apply', 'CHERRY_PICK_HEAD', 'REVERT_HEAD', 'sequencer')) {
    $statePath = git rev-parse --git-path $state
    if ($LASTEXITCODE -ne 0) { throw 'Cannot inspect Git operation state.' }
    if (Test-Path -LiteralPath $statePath) { throw "Resolve the existing Git operation first: $state" }
}
$unmerged = @(git ls-files --unmerged)
if ($LASTEXITCODE -ne 0 -or $unmerged.Count -gt 0) { throw 'Cannot pull with unresolved files.' }

# Preserve tracked edits during the merge; conflicting untracked files stop Git.
git pull --no-rebase --ff --autostash --no-edit
if ($LASTEXITCODE -ne 0) {
    throw 'Snapshot pull failed. Commit/push stopped; inspect git status and git stash list before retrying.'
}
# Git can return zero even when restoring its autostash produced conflicts.
$unmerged = @(git ls-files --unmerged)
if ($LASTEXITCODE -ne 0 -or $unmerged.Count -gt 0) {
    throw 'Pull restored conflicting local changes. Commit/push stopped; the autostash is retained by Git.'
}

$status = git status --porcelain
if ($LASTEXITCODE -ne 0) { throw 'Snapshot status check failed.' }
if ($status) {
    git add -A
    if ($LASTEXITCODE -ne 0) { throw 'Snapshot staging failed.' }
    $stamp = Get-Date -Format 'yyyy-MM-dd HH:mm'
    git commit -m "auto-snapshot: $stamp" | Out-Null
    if ($LASTEXITCODE -ne 0) {
        throw "Snapshot commit failed: $LASTEXITCODE"
    }
    Write-Output "Committed local snapshot at $stamp"
}
else {
    Write-Output 'No changes to commit. Checking for commits to push.'
}

git push
if ($LASTEXITCODE -ne 0) {
    throw "Snapshot push failed: $LASTEXITCODE"
}

Write-Output 'Pushed local commits to the upstream remote.'
