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

3. On the PC, claim the next task:

```powershell
C:\AleFrontier\phi-worker\run_pc_sync.cmd claim --worker-id pc-main
```

4. When PC work ends, report a short non-sensitive result:

```powershell
C:\AleFrontier\phi-worker\run_pc_sync.cmd complete --task-id pc-work-00001 --summary "Tests passed" --next-action "Review release"
```

5. On the laptop, bring the result into the task record:

```powershell
C:\AleFrontier\phi-worker\run_pc_sync.cmd sync
```

`fail` may be used instead of `complete`. It requires the same `--task-id` and summary.

## MVP boundary

One PC worker is supported. The PC never automatically executes arbitrary instructions from a queue item; it only receives a sanitized task specification and reports a result. Add a server queue only when multiple PCs or concurrent workers are actually needed.
