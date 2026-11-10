# Copy the newest PROJECT_STATUS.md section into the Obsidian daily folder and verify it by read-back.
# Exit 1 on any failure so the hourly sync can stop before commit/push.
$ErrorActionPreference = 'Stop'
$repo = Split-Path -Parent $PSScriptRoot
$now = [TimeZoneInfo]::ConvertTimeBySystemTimeZoneId([DateTimeOffset]::UtcNow, 'Korea Standard Time')
$vaultRoot = $env:ALEFRONTIER_VAULT_LOG_ROOT
if ([string]::IsNullOrWhiteSpace($vaultRoot)) {
    $vaultRoot = [Environment]::GetEnvironmentVariable('ALEFRONTIER_VAULT_LOG_ROOT', 'User')
}
$base = if ($env:ALEFRONTIER_VAULT_LOG_DIR) { Split-Path -Parent $env:ALEFRONTIER_VAULT_LOG_DIR } elseif (-not [string]::IsNullOrWhiteSpace($vaultRoot)) { [System.IO.Path]::GetFullPath($vaultRoot) } else { $null }
if (-not $base -or -not (Test-Path -LiteralPath $base -PathType Container)) { Write-Error 'Obsidian vault folder not found'; exit 1 }
$text = [IO.File]::ReadAllText((Join-Path $repo 'PROJECT_STATUS.md'), [Text.Encoding]::UTF8)
$m = [regex]::Match($text, '(?ms)^## .*?(?=^## |\z)')
if (-not $m.Success) { Write-Error 'No section in PROJECT_STATUS.md'; exit 1 }
$section = $m.Value.TrimEnd()
$dir = Join-Path $base $now.ToString('yyyy-MM-dd'); New-Item -ItemType Directory -Force -Path $dir | Out-Null
$file = Join-Path $dir ($now.ToString('HHmm') + ' PROJECT_STATUS.md')
[IO.File]::WriteAllText($file, "# PROJECT_STATUS $($now.ToString('yyyy-MM-dd HH:mm')) KST`r`n`r`n$section`r`n", [Text.UTF8Encoding]::new($false))
if (-not ([IO.File]::ReadAllText($file, [Text.Encoding]::UTF8)).Contains($section)) { Write-Error 'Read-back mismatch'; exit 1 }
Write-Output "PROJECT_STATUS mirrored: $file"
