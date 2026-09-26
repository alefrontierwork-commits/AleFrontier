# Blog review metadata requirements

## Goal and scope

Persist the user's requirement that every blog review include a meta description and keyword list. Only repository guidance and work records change.

## Inputs and evidence

- User request on 2026-09-18: 앞으로 블로그 글 검수할 때 메타 문장이랑 키워드 반드시 포함해 줘.
- AGENTS.md and docs/runbook.md.

## Acceptance criteria

- AGENTS.md requires both items in the review output and supplies missing items.
- Guidance validation, scripts/harness_check.ps1, and scripts/verify.ps1 pass.

## Risk and authority

- LOW; user-authorized persistent preference. No external action or sensitive data.
- Preserve unrelated content.

## Completion record

- Changed: AGENTS.md, this task record, and the Obsidian event log.
- Guidance validator: valid true, no errors (project Python); default WindowsApps Python alias could not start.
- scripts/harness_check.ps1: passed, 10 required artifacts and policy links.
- git diff --check: passed.
- scripts/verify.ps1: product gate passed; main suite 236 passed; Studio suite 17 passed, 1 failed, 1 deselected because Tkinter could not find usable init.tcl.
- Preference saved; overall verification remains unsuccessful due to the Studio environment failure. No unrelated runtime changes made.
