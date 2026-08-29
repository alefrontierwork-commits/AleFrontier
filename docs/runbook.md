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

## Verification

`scripts/harness_check.ps1` verifies the agent-facing repository contract
before code tests. `scripts/verify.ps1` runs that check automatically, then
discovers the project virtual environment, creates a new ignored `.test-tmp`
directory for each run, and executes every `phi-worker/test_*.py` plus
`competitions/opencv-ai-competition-2026/test_*.py` file. It does not use
production queues, credentials, or live automation state.

If verification fails, do not claim completion. Diagnose the first failure,
apply an evidence-backed fix, and rerun the command.
