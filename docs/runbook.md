# AleFrontier Harness Runbook

## Standard task lifecycle

1. Create a task file from `specs/tasks/TASK-TEMPLATE.md`.
2. Read the minimum relevant architecture and safety documents.
3. Implement the smallest change that meets the acceptance criteria.
4. Run `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1`,
   then `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1`.
5. Record files changed, verification output, risks, and confidence in the
   task result section.
6. Obtain explicit human approval before any external or high-risk action.

## Obsidian event logging

Use `scripts/log_obsidian_event.ps1` immediately after each observable event.
It appends to `docs/obsidian-updates/WORK_EVENT_LOG.md`, which Obsidian refreshes
when that folder is part of the active vault. This log records work state; it
does not decide that a task is complete.

```powershell
# Saved modification
powershell -ExecutionPolicy Bypass -File .\scripts\log_obsidian_event.ps1 `
  -Event MODIFIED -Task 'Task name' -Summary 'What changed' `
  -Artifact 'relative/path/to/file'

# External publication: only after a receipt or URL exists
powershell -ExecutionPolicy Bypass -File .\scripts\log_obsidian_event.ps1 `
  -Event UPLOADED -Task 'Task name' -Summary 'What was uploaded' `
  -Artifact 'relative/path/to/artifact' -Evidence 'Receipt ID or published URL'

# Command outcome, including a failed verification
powershell -ExecutionPolicy Bypass -File .\scripts\log_obsidian_event.ps1 `
  -Event VERIFIED -Task 'Task name' -Summary 'Verification completed' `
  -Evidence 'scripts/verify.ps1: 166 passed, 1 skipped'
```

`UPLOADED`, `VERIFIED`, and `VERIFY_FAILED` require `-Evidence`; `MODIFIED`
requires at least one `-Artifact`. Use `UPLOAD_ATTEMPTED` for a submitted but
unconfirmed external action.

Set `ALEFRONTIER_VAULT_LOG_ROOT` to the existing `자동 커밋 기록` folder to
place events and status mirrors in its current KST date subfolder. The existing
`ALEFRONTIER_VAULT_LOG_DIR` exact-directory override takes precedence. If the
configured root is unavailable, the event stays in the repository with a warning
and status mirroring fails; do not commit or push an hourly sync. The OneDrive
fallback remains temporarily during migration and must not be interpreted as a
completed cutover.

## Verification

`scripts/harness_check.ps1` verifies the agent-facing repository contract
before code tests. `scripts/verify.ps1` runs that check automatically, then
discovers the project virtual environment, creates a new ignored `.test-tmp`
directory for each run, and executes every `phi-worker/test_*.py` plus
`competitions/opencv-ai-competition-2026/test_*.py` file. It does not use
production queues, credentials, or live automation state.

If verification fails, do not claim completion. Diagnose the first failure,
apply an evidence-backed fix, and rerun the command.
