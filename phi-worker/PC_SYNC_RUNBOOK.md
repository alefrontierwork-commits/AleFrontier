# Laptop-PC work synchronization

This MVP exchanges approved development work through one shared folder. It never sends mail bodies, attachments, customer details, credentials, or source `input` fields.

## Shared folder

Create one folder synchronized on both machines, for example `Google Drive\AleFrontier-PC-Queue`. Set the same value on both machines before running a command:

```powershell
$env:ALEFRONTIER_PC_QUEUE = 'G:\My Drive\AleFrontier-PC-Queue'
```

For a persistent user setting, use Windows Environment Variables and restart the terminal afterward.

## Workflow

1. In the laptop task board, set an `Agent 설계·구축`, `테스트·데모`, or `운영·개선` work item to `APPROVED`.
2. Dispatch it:

```powershell
C:\AleFrontier\phi-worker\run_pc_sync.cmd dispatch --work-id work-00001
```

3. On the PC, start the automatic worker once. It claims approved work, asks the local Qwen model for a result, runs a second local-Qwen QA pass, and writes `COMPLETED` or `FAILED` automatically:

```powershell
C:\AleFrontier\phi-worker\run_pc_auto_worker.cmd
```

To keep it running after restart without opening PowerShell for each task, register the PC logon task once:

```powershell
powershell -ExecutionPolicy Bypass -File C:\AleFrontier\phi-worker\register_pc_auto_worker.ps1
```

For a one-time diagnostic run, use `run_pc_auto_worker.cmd --once`. The worker never runs shell commands or accesses files requested by a queue item.

4. The laptop brings the result into the task record:

```powershell
C:\AleFrontier\phi-worker\run_pc_sync.cmd sync
```

`fail` may be used instead of `complete`. It requires the same `--task-id` and summary.

## MVP boundary

One PC worker is supported. The PC never automatically executes arbitrary instructions from a queue item; it only sends the sanitized task specification to local Qwen and records the resulting QA outcome. Add a server queue only when multiple PCs or concurrent workers are actually needed.
