[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Path
)

$ErrorActionPreference = 'Stop'
$root = (Resolve-Path -LiteralPath $Path).Path
$required = @('README.md', 'LICENSE', 'CHANGELOG.md', 'examples', 'docs', 'screenshots', 'verify')
$forbiddenNames = @('.env', 'credentials.json', 'gmail-token.json', 'id_rsa', 'id_ed25519')
$forbiddenExtensions = @('.xlsx', '.xlsm', '.zip', '.pem', '.pfx', '.key')
$errors = [System.Collections.Generic.List[string]]::new()

foreach ($item in $required) {
    if (-not (Test-Path -LiteralPath (Join-Path $root $item))) {
        $errors.Add("Missing required public portfolio item: $item")
    }
}

$files = Get-ChildItem -LiteralPath $root -Recurse -File -Force
foreach ($file in $files) {
    if ($forbiddenNames -contains $file.Name -or $forbiddenExtensions -contains $file.Extension.ToLowerInvariant()) {
        $errors.Add("Forbidden file: $($file.FullName)")
    }
}

$textFiles = $files | Where-Object { $_.Extension -in '.md', '.ps1', '.py', '.txt', '.json', '.csv' }
foreach ($file in $textFiles) {
    if (Select-String -LiteralPath $file.FullName -Pattern '(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*[^\s$<]' -Quiet) {
        $errors.Add("Possible credential assignment: $($file.FullName)")
    }
}

if ($errors.Count -gt 0) {
    $errors | ForEach-Object { Write-Error $_ }
    exit 1
}

Write-Host "Public portfolio check passed: $root"
