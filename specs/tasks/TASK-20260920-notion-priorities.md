# Notion priorities in the local dashboard

## Goal and audience
Help the representative decide what to work on now and what needs their judgment, using real Notion schedule records with source links and reasons.

## Scope and data
- Read only: integrated schedule database 129b80dd-9d00-4706-87ac-961c7e7d4ad3, data source 3697b636-3fc3-4f02-b197-6b9a1e3267a3.
- Current connector snapshot: incomplete or unknown completion, planned through 2026-09-27 plus undated records. SQL pagination by URL, 167 records.
- Local UI polls every 2 seconds; optional direct API refresh every 300 seconds. Display snapshot/live/error and last successful sync separately.
- Two primary panels: current execution candidates and representative review; expandable later/deferred records, date/type/search filters, Notion links.
- Sort by explicit review evidence and planned date. Overdue means completion confirmation, not failed or urgent execution. Unknown completion stays unknown.
- Explicit DEQA and B-2 deferrals take precedence. Do not automatically resume deferred work. Preserve original completion properties.
- The database has no priority/approval field. Recommendations are local rules, not Notion-assigned priorities. Bodies are not comprehensively reviewed; show this limitation.

## Acceptance
- [x] Actual metadata visible; no fabricated tasks or completion.
- [x] Boundary dates, completed/unknown, deferred, pagination, cache errors, URL safety tested.
- [x] Browser rendering, filtering and source notices verified.
- [x] harness_check.ps1 then verify.ps1 executed; actual outcomes recorded.

## Authority
Local reversible implementation and requested Notion reads only. No Notion writes, messages, publication, approval actions, or credential output. Existing token used only by API client. Cache selected task metadata under ignored .dashboard/.

## Result
In progress. Local integration currently cannot access the schedule; connector reads succeeded. Human connection-sharing action requested for autonomous refresh.


## Verification and remaining work
- Local feature implemented: 167 actual records, 5 current candidates / 75 review / 46 later / 41 deferred on 2026-09-20. Source and rule evidence in docs/live-dashboard.md.
- Scoped pytest: 89 passed, 1 upstream audioop warning. Priority browser checks: 12 passed. Harness: passed.
- Full verify.ps1: BLOCKED by pre-existing product01 stale workbook in delivery ZIP, after 32 script tests passed. Not a fully verified repository completion.
- Direct Notion sync: implemented with synthetic pagination/cache tests, NOT live-verified. Actual local connection returned 404 for schedule DB and no search matches. App connector read succeeded after one transport timeout.
- User asked to share the integrated schedule with SC_one; no answer received as of this record. Running server therefore uses explicit snapshot mode, not auto sync. No Notion writes or approval actions performed.
- Local server restarted with current implementation, PID 27848. Logs and selected source metadata remain ignored under .dashboard/.
