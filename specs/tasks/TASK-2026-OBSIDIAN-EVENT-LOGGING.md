# TASK-2026-OBSIDIAN-EVENT-LOGGING: 수정·업로드·검증 이벤트 기록

## Goal

Add an evidence-bound Obsidian event log so saved modifications, external upload outcomes, and verification outcomes are recorded independently of an ambiguous task-completion judgement.

## Scope

- In scope: a local PowerShell logger, an Obsidian Markdown log, and mandatory repository workflow guidance.
- Out of scope: accessing an Obsidian account, installing plugins, reading private vault notes, publishing externally, or using customer data.

## Inputs and evidence

- Event logger: `scripts/log_obsidian_event.ps1`.
- Default target: `docs/obsidian-updates/작업 이벤트 로그.md`.
- Workflow rules: `AGENTS.md`, `docs/runbook.md`.

## Acceptance criteria

- [x] `MODIFIED`, upload, and verification outcomes are distinct event types.
- [x] Successful upload and verification events require evidence.
- [x] The logger writes a readable, date-grouped Markdown entry.
- [x] Logger behaviour is exercised in an isolated directory.
- [ ] `scripts/harness_check.ps1` passes.
- [ ] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: LOW.
- External action required: NO. The logger only records facts after authorised external actions occur.
- Sensitive-data handling: Never write credentials, customer data, private email addresses, or raw receipts containing personal data.

## Completion record

- Files changed: `scripts/log_obsidian_event.ps1`, `AGENTS.md`, `docs/runbook.md`, this task file, and `docs/obsidian-updates/작업 이벤트 로그.md`.
- Verification command and result: isolated logger test passed: a `MODIFIED` entry was written to a temporary vault and `UPLOADED` without evidence was rejected. Repository verification pending.
- Evidence produced: two `MODIFIED` entries in `docs/obsidian-updates/작업 이벤트 로그.md` record this setup's saved changes.
- Remaining risks: a folder must be part of the user's active Obsidian vault to appear in Obsidian immediately.
- Confidence: HIGH for the logger's isolated write and evidence gate; repository-wide verification pending.
