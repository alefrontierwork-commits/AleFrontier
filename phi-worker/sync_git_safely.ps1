[CmdletBinding()]
param(
    [ValidateSet('Status', 'Update')]
    [string]$Action = 'Status'
)

$ErrorActionPreference = 'Stop'
$repository = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path

Push-Location $repository
try {
    $branch = (git branch --show-current).Trim()
    if ([string]::IsNullOrWhiteSpace($branch)) {
        throw 'Detached HEAD is not supported. Switch to the shared AleFrontier branch first.'
    }

    $upstream = (git rev-parse --abbrev-ref --symbolic-full-name '@{u}').Trim()
    if ([string]::IsNullOrWhiteSpace($upstream)) {
        throw "Branch '$branch' has no upstream remote branch."
    }

    $changes = @(git status --porcelain)
    $isClean = $changes.Count -eq 0

    if ($Action -eq 'Update' -and -not $isClean) {
        throw "Working tree has local changes. Safe update stopped without fetching or merging. Review 'git status --short' first."
    }

    if ($Action -eq 'Update') {
        git fetch --prune
        if ($LASTEXITCODE -ne 0) { throw "git fetch failed: $LASTEXITCODE" }
    }

    $counts = (git rev-list --left-right --count "$upstream...HEAD").Trim().Split([char[]]" `t", [System.StringSplitOptions]::RemoveEmptyEntries)
    $behind = [int]$counts[0]
    $ahead = [int]$counts[1]

    if ($Action -eq 'Update') {
        if ($ahead -gt 0) {
            throw "This device has $ahead unpushed commit(s). Safe update stopped; do not mix local commits with an automatic pull."
        }
        if ($behind -gt 0) {
            git pull --ff-only
            if ($LASTEXITCODE -ne 0) { throw "Fast-forward update failed: $LASTEXITCODE" }
            $message = "Updated $behind commit(s) from $upstream."
        }
        else {
            $message = 'Already up to date.'
        }
    }
    else {
        $message = if ($isClean) { 'Working tree is clean. Remote counts may be stale until Update is run.' } else { 'Local changes found. Update will deliberately refuse to run.' }
    }

    [pscustomobject]@{
        Action = $Action
        Branch = $branch
        Upstream = $upstream
        WorkingTreeClean = $isClean
        Behind = $behind
        Ahead = $ahead
        Result = $message
    } | Format-List
}
finally {
    Pop-Location
}
