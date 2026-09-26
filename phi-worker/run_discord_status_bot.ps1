[CmdletBinding()]
param(
    [switch]$Connect,
    [switch]$RegisterCommands,
    [string]$Ledger,
    [string]$WorkItems
)
$ErrorActionPreference = 'Stop'
$python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $python)) { throw 'Project virtual environment is missing.' }
$botArgs = @('-X', 'utf8', (Join-Path $PSScriptRoot 'discord_status_bot.py'))
if ($Ledger) { $botArgs += @('--ledger', $Ledger) }
if ($WorkItems) { $botArgs += @('--work-items', $WorkItems) }
if ($RegisterCommands -and -not $Connect) { throw 'RegisterCommands requires Connect.' }
if (-not $Connect) { & $python @botArgs; exit $LASTEXITCODE }

if (-not $env:ALEFRONTIER_DISCORD_GUILD_ID) { $env:ALEFRONTIER_DISCORD_GUILD_ID = Read-Host 'Discord server ID' }
if (-not $env:ALEFRONTIER_DISCORD_CHANNEL_ID) { $env:ALEFRONTIER_DISCORD_CHANNEL_ID = Read-Host 'Private status channel ID' }
if (-not $env:ALEFRONTIER_DISCORD_USER_IDS) { $env:ALEFRONTIER_DISCORD_USER_IDS = Read-Host 'Allowed user IDs (comma separated)' }
$temporaryToken = -not $env:ALEFRONTIER_DISCORD_BOT_TOKEN
try {
    if ($temporaryToken) {
        $secureToken = Read-Host 'Bot token (hidden; not saved)' -AsSecureString
        $tokenPointer = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secureToken)
        try { $env:ALEFRONTIER_DISCORD_BOT_TOKEN = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($tokenPointer) }
        finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($tokenPointer); $secureToken.Dispose() }
    }
    $botArgs += '--connect'
    if ($RegisterCommands) { $botArgs += '--register' }
    & $python @botArgs
    $botExit = $LASTEXITCODE
}
finally {
    if ($temporaryToken) { Remove-Item Env:ALEFRONTIER_DISCORD_BOT_TOKEN -ErrorAction SilentlyContinue }
}
exit $botExit
