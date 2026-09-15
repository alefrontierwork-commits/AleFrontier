# TASK-2026-DAILY-SCHEDULE-QA-CONTAINER

## Goal

Provide a containerized, offline daily schedule and QA runner before sales
begin. The runner must use the checked-in schedule snapshot that maps to the
existing Notion daily pages, and must not automate sales or change Notion.

## Acceptance criteria

- Select one and only one scheduled date and validate its required fields,
  Notion reference URL, and planned-minute total.
- Produce a JSON report with a pass/fail verdict and no external actions.
- Support a bounded `product01` profile that executes only the local workbook
  verifier and Apps Script regression test.
- Use a read-only, no-network Docker Compose service with a write-only reports
  mount.
- Keep any Notion read/write integration, marketplace publication, account
  setup, payment, and sales dashboard work out of scope.

## Completion record

- Implemented `phi-worker/daily_qa_runner.py` and its three focused tests.
  The runner selected `AF26-003` for 2026-09-10 and produced PASS reports for
  both the schedule-only and `product01` profiles. The latter ran
  `verify_product.py` plus 32 passing Apps Script tests with no skipped tests.
- Docker configuration was reviewed as a read-only, no-network Compose service
  with a writable reports mount only. Docker Desktop is not installed on the
  current host, so image build and Compose execution remain an environment
  prerequisite before scheduled container use can be enabled.
- Repository verification: `scripts/harness_check.ps1` passed;
  `scripts/verify.ps1` passed with 236 passed, then 18 passed and one
  intentionally deselected GUI test run in isolation, then 1 passed.
