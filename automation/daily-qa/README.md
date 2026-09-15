# Daily Schedule QA Container

This container runs only offline checks against the checked-in 84-day Notion
schedule snapshot. It does not call the Notion API, create or update Notion
pages, publish products, access sales channels, collect payments, or process
customer data.

## What it does

1. Selects exactly one date from `planning/2026-autumn/schedule.json`.
2. Validates the selected row's required fields, daily time total, and Notion
   source-page link.
3. Saves a JSON result in `automation/daily-qa/reports/`.
4. With `QA_PROFILE=product01`, additionally runs the local Data Cleaning
   Toolkit product verifier and Apps Script test suite.

The schedule JSON is the local snapshot that was previously checked against 84
Notion pages. It keeps the Notion page URL as a reference, but it is not a live
Notion sync.

## Run after Docker Desktop is available

```powershell
Set-Location C:\AleFrontier\automation\daily-qa
$env:RUN_DATE = '2026-09-10'
$env:QA_PROFILE = 'schedule'  # or product01
docker compose up --build
```

The container has no network access and mounts the repository read-only. It can
write only the `reports` directory. A `FAIL` report is a release signal for
human review; it does not change the Notion schedule or execute sales actions.
