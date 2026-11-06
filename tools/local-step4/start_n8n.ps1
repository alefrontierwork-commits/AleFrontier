[CmdletBinding()]
param([ValidateSet('start','import','publish','version')][string]$Action = 'start')
$ErrorActionPreference = 'Stop'
$env:N8N_USER_FOLDER = Join-Path $PSScriptRoot '.n8n-local'
$env:N8N_LISTEN_ADDRESS = '127.0.0.1'
$env:N8N_HOST = '127.0.0.1'
$env:N8N_PORT = '5678'
$env:N8N_PROTOCOL = 'http'
# n8n 2.43.8 CLI publish updates activeVersionId; use its supported startup activator.
$env:N8N_USE_WORKFLOW_PUBLICATION_SERVICE = 'false'
$env:N8N_UNVERIFIED_PACKAGES_ENABLED = 'false'
$env:N8N_DIAGNOSTICS_ENABLED = 'false'
$env:N8N_VERSION_NOTIFICATIONS_ENABLED = 'false'
$env:N8N_TEMPLATES_ENABLED = 'false'
$env:N8N_COMMUNITY_PACKAGES_ENABLED = 'false'
$env:N8N_PERSONALIZATION_ENABLED = 'false'
$env:N8N_LICENSE_AUTO_RENEW_ENABLED = 'false'
$env:N8N_BLOCK_ENV_ACCESS_IN_NODE = 'true'
$env:EXECUTIONS_DATA_SAVE_ON_ERROR = 'none'
$env:EXECUTIONS_DATA_SAVE_ON_SUCCESS = 'none'
$env:EXECUTIONS_DATA_SAVE_ON_PROGRESS = 'false'
$env:EXECUTIONS_DATA_SAVE_MANUAL_EXECUTIONS = 'false'
$env:N8N_RUNNERS_BROKER_LISTEN_ADDRESS = '127.0.0.1'
$cli = Join-Path $PSScriptRoot 'node_modules/n8n/bin/n8n'
$workflowFile = Join-Path $PSScriptRoot 'tri_ai_n8n_workflow.json'
switch ($Action) {
    'import' { node $cli import:workflow "--input=$workflowFile" }
    'publish' { node $cli publish:workflow --id=alefrontier-local-step4 }
    'version' { node $cli --version }
    'start' { node $cli start }
}
exit $LASTEXITCODE
