param(
    [Parameter(Mandatory = $true)]
    [string]$ProfilePath
)

if (-not (Test-Path -LiteralPath $ProfilePath)) {
    exit 0
}

$cfg = Get-Content -LiteralPath $ProfilePath -Raw | ConvertFrom-Json

if ($cfg.ALEFRONTIER_DATA_ROOT) {
    Write-Output "set ALEFRONTIER_DATA_ROOT=$($cfg.ALEFRONTIER_DATA_ROOT)"
}
if ($cfg.ALEFRONTIER_PC_QUEUE) {
    Write-Output "set ALEFRONTIER_PC_QUEUE=$($cfg.ALEFRONTIER_PC_QUEUE)"
}
if ($cfg.ALEFRONTIER_CONTROL_CENTER_DEVICE_ROLE) {
    Write-Output "set ALEFRONTIER_CONTROL_CENTER_DEVICE_ROLE=$($cfg.ALEFRONTIER_CONTROL_CENTER_DEVICE_ROLE)"
}
if ($cfg.ALEFRONTIER_GMAIL_POLL_MINUTES) {
    Write-Output "set ALEFRONTIER_GMAIL_POLL_MINUTES=$($cfg.ALEFRONTIER_GMAIL_POLL_MINUTES)"
}
