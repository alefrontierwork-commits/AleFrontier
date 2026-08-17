Set-Location C:\AleFrontier

$status = git status --porcelain
if (-not $status) {
    Write-Output 'No changes. Skipping snapshot.'
    exit 0
}

git add -A
$stamp = Get-Date -Format 'yyyy-MM-dd HH:mm'
git commit -m "auto-snapshot: $stamp" | Out-Null
Write-Output "Committed local snapshot at $stamp"
