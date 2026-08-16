[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet('Router', 'QwenGateway')]
    [string]$Role,

    [ValidateSet('Status', 'Restart')]
    [string]$Action = 'Status'
)

$ErrorActionPreference = 'Stop'

$configuration = switch ($Role) {
    'Router' {
        [pscustomobject]@{
            TaskName = 'AleFrontier-Router-TLS'
            Port = 8080
            ErrorLog = 'C:\AleFrontier\service-logs\router.stderr.log'
        }
    }
    'QwenGateway' {
        [pscustomobject]@{
            TaskName = 'AleFrontier-Qwen-Gateway-TLS'
            Port = 8090
            ErrorLog = 'C:\AleFrontier\service-logs\qwen-gateway.stderr.log'
        }
    }
}

function Get-ServiceStatus {
    param($config, [string]$role)

    $task = Get-ScheduledTask -TaskName $config.TaskName -ErrorAction Stop
    $taskInfo = Get-ScheduledTaskInfo -TaskName $config.TaskName -ErrorAction Stop
    $listener = Get-NetTCPConnection -LocalPort $config.Port -State Listen -ErrorAction SilentlyContinue |
        Select-Object -First 1

    [pscustomobject]@{
        Role = $role
        TaskName = $config.TaskName
        TaskState = $task.State
        LastTaskResult = $taskInfo.LastTaskResult
        Port = $config.Port
        Listening = [bool]$listener
        OwningProcess = if ($listener) { $listener.OwningProcess } else { $null }
        ErrorLog = $config.ErrorLog
    }
}

if ($Action -eq 'Restart') {
    $task = Get-ScheduledTask -TaskName $configuration.TaskName -ErrorAction Stop
    if ($task.State -eq 'Running') {
        Stop-ScheduledTask -TaskName $configuration.TaskName
        Start-Sleep -Seconds 2
    }
    $orphanListener = Get-NetTCPConnection -LocalPort $configuration.Port -State Listen -ErrorAction SilentlyContinue |
        Select-Object -First 1
    if ($orphanListener) {
        Write-Warning "Stopping the existing process $($orphanListener.OwningProcess) on port $($configuration.Port) before restart."
        Stop-Process -Id $orphanListener.OwningProcess -Force
        Start-Sleep -Seconds 1
    }
    Start-ScheduledTask -TaskName $configuration.TaskName

    $deadline = (Get-Date).AddSeconds(20)
    do {
        Start-Sleep -Seconds 1
        $listener = Get-NetTCPConnection -LocalPort $configuration.Port -State Listen -ErrorAction SilentlyContinue |
            Select-Object -First 1
    } while (-not $listener -and (Get-Date) -lt $deadline)

    if (-not $listener) {
        throw "$Role did not start listening on port $($configuration.Port). Check $($configuration.ErrorLog)."
    }
}

Get-ServiceStatus -config $configuration -role $Role | Format-List
if (Test-Path -LiteralPath $configuration.ErrorLog) {
    Write-Output "Recent error log: $($configuration.ErrorLog)"
    Get-Content -LiteralPath $configuration.ErrorLog -Tail 20
}
