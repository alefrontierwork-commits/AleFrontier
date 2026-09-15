$ErrorActionPreference = 'Stop'
$sourceRoot = 'C:/Users/ahnse/NexonPortfolio'
$stageRoot = Join-Path $PSScriptRoot 'NexonPortfolio'
$manifest = Get-Content (Join-Path $PSScriptRoot 'apply-manifest.json') -Raw | ConvertFrom-Json
foreach ($entry in $manifest) {
    $original = Join-Path $sourceRoot $entry.Path
    $prepared = Join-Path $stageRoot $entry.Path
    if ((Get-FileHash -LiteralPath $prepared).Hash -ne $entry.PreparedHash) { throw "Prepared file changed: $($entry.Path)" }
    if ($entry.OriginalHash) {
        if (!(Test-Path -LiteralPath $original) -or (Get-FileHash -LiteralPath $original).Hash -ne $entry.OriginalHash) { throw "Original changed: $($entry.Path)" }
    } elseif (Test-Path -LiteralPath $original) { throw "New target now exists: $($entry.Path)" }
}
foreach ($entry in $manifest) {
    $original = Join-Path $sourceRoot $entry.Path
    if ($entry.OriginalHash) {
        $backup = Join-Path (Join-Path $PSScriptRoot 'original-backup') $entry.Path
        New-Item -ItemType Directory -Path (Split-Path $backup -Parent) -Force | Out-Null
        Copy-Item -LiteralPath $original -Destination $backup
    }
    New-Item -ItemType Directory -Path (Split-Path $original -Parent) -Force | Out-Null
    Copy-Item -LiteralPath (Join-Path $stageRoot $entry.Path) -Destination $original
    & 'C:/AleFrontier/scripts/log_obsidian_event.ps1' -Event MODIFIED -Task 'Nextorial README' -Summary 'Applied reviewed artifact to original Unity project; existing file backed up' -Artifact $original
    if ((Get-FileHash -LiteralPath $original).Hash -ne $entry.PreparedHash) { throw "Copy mismatch: $($entry.Path)" }
}
& 'C:/AleFrontier/scripts/log_obsidian_event.ps1' -Event VERIFIED -Task 'Nextorial README' -Summary 'Original project files match reviewed artifacts' -Evidence 'SHA256 match for all 10 applied files; this is copy verification, not an original-folder Unity rerun.'
