Set-Location C:\AleFrontier

$status = git status --porcelain
if ($status) {
    git add -A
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
