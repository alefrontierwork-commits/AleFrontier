param([switch]$Apply)

$workspace = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$roots = @($workspace, $PSScriptRoot)
$patterns = @('.pytest_cache', 'pytest-*', 'tmp*', 'codex-pytest-*')
$targets = @()

foreach ($root in $roots) {
    foreach ($pattern in $patterns) {
        $targets += Get-ChildItem -LiteralPath $root -Directory -Force -Filter $pattern -ErrorAction SilentlyContinue
    }
}

$targets = $targets | Sort-Object FullName -Unique
$failures = @()
foreach ($target in $targets) {
    $resolved = (Resolve-Path -LiteralPath $target.FullName).Path
    if (-not $resolved.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar)) {
        throw "Refusing to process a path outside the workspace: $resolved"
    }
    if ($Apply) {
        try {
            Remove-Item -LiteralPath $resolved -Recurse -Force -ErrorAction Stop
            Write-Output "REMOVED $resolved"
        } catch {
            $failures += $resolved
            Write-Output "FAILED $resolved"
        }
    } else {
        Write-Output "PREVIEW $resolved"
    }
}

if (-not $targets) {
    Write-Output 'No generated test artifacts were found.'
} elseif (-not $Apply) {
    Write-Output 'Preview only. Run with -Apply to remove these directories.'
}

if ($failures) {
    throw "Some generated directories could not be removed: $($failures -join ', ')"
}
