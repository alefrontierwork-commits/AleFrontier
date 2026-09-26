# AleFrontier live operations dashboard

## Goal
Deliver and open a local working dashboard showing team activity, live command runs, ledger states, failures and recent observable work events with automatic refresh.

## Scope
Extend the existing Python operations tooling with a localhost web UI, read-only snapshot API and an explicit local command reporter. Keep existing Discord bot and source ledger unchanged. No public hosting, remote access, work dispatch or approval buttons.

## Inputs and evidence
Current conversation; AGENTS.md; docs/security.md; docs/architecture.md; discord_status_core.py; existing orchestration ledger; WORK_EVENT_LOG.md.

## Acceptance criteria
- Six-team UI, team/state/blog filtering, task detail, activity view and connection status.
- Two-second polling with source timestamps and visible stale/disconnected states.
- Executed commands report STARTING/RUNNING/exit status and five-second heartbeats.
- Dead reporters turn stale; successful commands do not assert product completion.
- Original ledger is read-only; no secrets or customer source records exposed.
- HTTP listener is loopback-only, has no mutation endpoints, rejects foreign Host/Origin and arbitrary file paths.
- Unit/integration tests and browser desktop/mobile/live-update checks use synthetic fixtures.
- Run harness_check.ps1 then verify.ps1; report actual outcomes including existing product blocker.

## Risk and authority
Local reversible implementation. Public hosting and phone access outside this PC are not configured. No Discord messages or external actions.

## Completion record
Local dashboard is running at http://127.0.0.1:8778 and is reviewable. Full repository verification remains blocked; do not mark the complete repository task verified.

- Server started hidden for this session, process ID 2380, output logs in ignored .dashboard/. Future starts use phi-worker/run_live_dashboard.cmd or python live_dashboard.py.
- Added live_task.py, live_dashboard.py, four static UI assets, run_live_dashboard.cmd, test_live_dashboard.py, docs/live-dashboard.md, ignored .dashboard/ runtime state.
- Existing source ledger not migrated or mutated. Six-team view projects existing workflow stages; current source returned 13 runs / 65 stages with old event timestamp visibly identified.
- Process reporter creates STARTING/RUNNING, writes five-second heartbeats, records actual process exit, and derives STALE after 20 seconds without reports. Wrapper subprocess output explicitly inherits stdout/stderr.
- Dashboard polls every two seconds; pauses hidden/background tabs; source errors and HTTP disconnects remain distinguishable. Local titles and event metadata render through textContent.
- Backend tests 15 passed. Dashboard + Discord + orchestration regressions 75 passed with 1 upstream audioop deprecation warning.
- First sandbox browser launch exited 1; approved retry passed. Final browser check passed 15 scenarios; JSON report and actual-source desktop/mobile screenshots in outputs/live-dashboard-20260920/qa/. Synthetic UI responses existed only inside the browser route test, never in the live DB.
- scripts/harness_check.ps1 passed. scripts/verify.ps1 failed at preexisting product 01 delivery ZIP/workbook consistency assertion after 32 cleaning script tests. Later full-suite phases did not run. No deferred product artifacts changed.
- Actual browser QA and validation commands are recorded in the live dashboard with their observed outcomes, including failed attempts. No success claims replace these records.
- No external hosting or Discord action. Phone layout verified, but access from another physical device is not configured.

Next: review local dashboard, use the command reporter for subsequent executed work, and handle the existing ZIP mismatch in its separate product scope before full repository verification. Additional AI/Notion connectors require explicit implementation and validation.
