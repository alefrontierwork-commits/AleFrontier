[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [ValidateSet('MODIFIED', 'UPLOAD_ATTEMPTED', 'UPLOADED', 'VERIFIED', 'VERIFY_FAILED')]
    [string]$Event,

    [Parameter(Mandatory)]
    [ValidateNotNullOrEmpty()]
    [string]$Task,

    [Parameter(Mandatory)]
    [ValidateNotNullOrEmpty()]
    [string]$Summary,

    [string[]]$Artifact = @(),
    [string]$Evidence,
    [string]$NextAction,
    [string]$VaultPath
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function ConvertTo-SingleLine([string]$Value) {
    if ([string]::IsNullOrWhiteSpace($Value)) {
        return ''
    }

    return (($Value -replace "[\r\n]+", ' ') -replace '\|', '\|').Trim()
}

if ($Event -eq 'MODIFIED' -and $Artifact.Count -eq 0) {
    throw 'MODIFIED events require at least one -Artifact path.'
}

if ($Event -in @('UPLOADED', 'VERIFIED', 'VERIFY_FAILED') -and [string]::IsNullOrWhiteSpace($Evidence)) {
    throw "$Event events require -Evidence. Record an external receipt, URL, command result, or failure output."
}

$repoRoot = Split-Path -Parent $PSScriptRoot
if ([string]::IsNullOrWhiteSpace($VaultPath)) {
    $targetDirectory = Join-Path $repoRoot 'docs\obsidian-updates'
}
else {
    $targetDirectory = [System.IO.Path]::GetFullPath($VaultPath)
}

if (-not (Test-Path -LiteralPath $targetDirectory -PathType Container)) {
    throw "Obsidian target directory does not exist: $targetDirectory"
}

$targetFile = Join-Path $targetDirectory 'WORK_EVENT_LOG.md'
$now = [TimeZoneInfo]::ConvertTimeBySystemTimeZoneId([DateTimeOffset]::UtcNow, 'Korea Standard Time')
$dateHeading = "## $($now.ToString('yyyy-MM-dd'))"
$timeLabel = $now.ToString("HH:mm 'KST'")
$safeTask = ConvertTo-SingleLine $Task
$safeSummary = ConvertTo-SingleLine $Summary
$safeEvidence = ConvertTo-SingleLine $Evidence
$safeNextAction = ConvertTo-SingleLine $NextAction
$artifactLines = @($Artifact | ForEach-Object { ConvertTo-SingleLine $_ } | Where-Object { $_ })

$entry = [System.Collections.Generic.List[string]]::new()
$entry.Add("### $timeLabel — $Event")
$entry.Add("- Task: $safeTask")
$entry.Add("- Summary: $safeSummary")
if ($artifactLines.Count -gt 0) {
    $entry.Add("- Artifacts: $($artifactLines -join '; ')")
}
if ($safeEvidence) {
    $entry.Add("- Evidence: $safeEvidence")
}
if ($safeNextAction) {
    $entry.Add("- Next action: $safeNextAction")
}
$entryText = ($entry -join [Environment]::NewLine) + [Environment]::NewLine

$lockStream = $null
for ($attempt = 1; $attempt -le 5; $attempt++) {
    try {
        $lockStream = [System.IO.File]::Open($targetFile, [System.IO.FileMode]::OpenOrCreate, [System.IO.FileAccess]::ReadWrite, [System.IO.FileShare]::None)
        break
    }
    catch [System.IO.IOException] {
        if ($attempt -eq 5) { throw }
        Start-Sleep -Milliseconds (100 * $attempt)
    }
    catch {
        throw "Unable to open Obsidian event log <$targetFile>: $($_.Exception.Message)"
    }
}

try {
    $reader = [System.IO.StreamReader]::new($lockStream, [System.Text.UTF8Encoding]::new($false), $true, 4096, $true)
    $existing = $reader.ReadToEnd()
    $reader.Dispose()

    if ([string]::IsNullOrWhiteSpace($existing)) {
        $existing = "# Work Event Log`r`n`r`nThis log records observable modification, upload, and verification outcomes; it does not declare a task complete.`r`n`r`n$dateHeading`r`n`r`n"
    }
    elseif ($existing -notmatch [regex]::Escape($dateHeading)) {
        $existing = $existing.TrimEnd() + "`r`n`r`n$dateHeading`r`n`r`n"
    }
    elseif (-not $existing.EndsWith([Environment]::NewLine)) {
        $existing += [Environment]::NewLine
    }

    $writer = [System.IO.StreamWriter]::new($lockStream, [System.Text.UTF8Encoding]::new($false), 4096, $true)
    $lockStream.SetLength(0)
    $lockStream.Position = 0
    $writer.Write($existing + $entryText)
    $writer.Flush()
    $writer.Dispose()
}
finally {
    if ($null -ne $lockStream) { $lockStream.Dispose() }
}

Write-Output "Obsidian event recorded: $targetFile [$Event]"

# Mirror to the live Obsidian vault (daily folder); only on the default (repo) target so VaultPath callers/tests stay isolated.
if ([string]::IsNullOrWhiteSpace($VaultPath)) {
    $mirror = $env:ALEFRONTIER_VAULT_LOG_DIR
    if ([string]::IsNullOrWhiteSpace($mirror)) {
        $root = $env:ALEFRONTIER_VAULT_LOG_ROOT
        if ([string]::IsNullOrWhiteSpace($root)) {
            $root = [Environment]::GetEnvironmentVariable('ALEFRONTIER_VAULT_LOG_ROOT', 'User')
        }
        if ([string]::IsNullOrWhiteSpace($root)) { Write-Warning 'Vault log root is not configured (repo log kept).' }
        if ($root) {
            if (Test-Path -LiteralPath $root -PathType Container) {
                $mirror = Join-Path ([System.IO.Path]::GetFullPath($root)) $now.ToString('yyyy-MM-dd')
            }
            else { Write-Warning "Vault log root is unavailable (repo log kept): $root" }
        }
    }
    if ($mirror) {
        try {
            New-Item -ItemType Directory -Force -Path $mirror | Out-Null
            & $PSCommandPath -Event $Event -Task $Task -Summary $Summary -Artifact $Artifact -Evidence $Evidence -NextAction $NextAction -VaultPath $mirror | Out-Null
            Write-Output "Obsidian vault mirror recorded: $mirror"
        }
        catch { Write-Warning "Vault mirror failed (repo log kept): $($_.Exception.Message)" }
    }
}
