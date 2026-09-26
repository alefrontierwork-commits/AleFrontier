# Discord status bot

## Goal
Create a runnable Discord conversational status bot for AleFrontier teams and blog work, with current read-only summaries and bounded live observation.

## Scope
Read-only ledger and Control Center summaries; Korean slash commands; authorized guild/channel/users; ephemeral replies; local setup and offline tests. No work execution, approvals, publishing or autonomous notifications.

## Inputs and evidence
Current conversation; docs/security.md; docs/architecture.md; orchestration.py; control_center_core.py; Discord application command and interaction documentation; discord.py 2.6.4.

## Acceptance criteria
- Source reads never initialize or migrate operational stores.
- Missing/corrupt data is distinguishable from zero work.
- No source text, customer data, credential, local path or raw identifier reaches Discord.
- Six-team view is a documented projection of legacy workflow steps.
- Expired running leases are not represented as healthy running work.
- Authorization rejects DMs and wrong guild/channel/users before source reads.
- Observation updates every 15 seconds for at most 10 minutes and can stop.
- Commands and adapter are exercised without network using synthetic fixtures.
- Run scripts/harness_check.ps1 followed by scripts/verify.ps1 and record actual outcomes.

## Risk and authority
LOW for local development. Discord registration/login/replies are external actions, not performed during development. Explicit local start requires user-supplied token and server/channel/user IDs. No secrets in source or documentation.

## Completion record
Local implementation and offline validation are ready for review; full task completion is blocked by repository verification and live setup.

- Added discord_status_core.py, discord_status_bot.py, requirements-discord.txt, run_discord_status_bot.ps1, test_discord_status_bot.py and docs/discord-status-bot.md.
- Installed discord.py 2.6.4 and its dependencies in the existing project virtual environment after approved network installation.
- Final scoped command: `phi-worker/.venv/Scripts/python.exe -X utf8 -m pytest phi-worker/test_discord_status_bot.py phi-worker/test_orchestration.py phi-worker/test_orchestration_dashboard.py -q -p no:cacheprovider --basetemp .test-tmp/discord-deterministic-20260920`: 60 passed, 1 upstream audioop deprecation warning.
- Bot-specific suite: 28 tests. One earlier 30ms wall-clock timer assertion was flaky on Windows; replaced with injected clock/wait, exercising all 600 seconds and 39 refreshes deterministically.
- Launcher local preview passed without Connect, credential prompts or network activity. Existing ledger reported 13 runs / 65 steps; latest event 2026-09-09, explicitly shown as no recent worker liveness evidence.
- scripts/harness_check.ps1 passed. scripts/verify.ps1 failed after 32 successful cleaning script tests because `delivery ZIP contains a stale copy of data_cleaning_toolkit.xlsx`. Later full-suite phases did not run. Known unrelated product blocker was not repaired or bypassed.
- The user has no Discord server yet. Server/app creation, token entry, guild command registration, real mobile/desktop replies and actual 10-minute live observation remain unverified. No Discord connection or message was sent during development.
- No Notion, blog publication URL or platform analytics integration; no confirmed approval-request field in the existing source schema. These limits are shown in bot responses and setup documentation.
- No changes to the active seven-team source ledger, task state, existing AI work scheduling or product deliverables.

Next action: user creates the Discord server and dedicated app following docs/discord-status-bot.md, then runs the interactive launcher with Connect and RegisterCommands. Token stays in local hidden input. Resolve the separate product ZIP consistency issue within its authorized product work before marking repository-wide verification complete.
