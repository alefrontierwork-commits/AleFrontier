$root = Split-Path -Parent $PSScriptRoot
& (Join-Path $root '..\tools\verify_public_portfolio.ps1') -Path $root
exit $LASTEXITCODE
