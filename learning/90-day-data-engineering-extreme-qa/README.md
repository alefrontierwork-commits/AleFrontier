# 90-day Data Engineering · Extreme QA

This folder contains isolated, synthetic learning exercises for the 90-day
execution plan. It is not connected to products, customer data, credentials, or
external services.

## Day 1: CSV intake contract

The contract requires `record_id`, a positive decimal `amount`, and an ISO-8601
`event_date`. A file is `ACCEPTED` only if all rows meet the contract. Any
invalid row causes `REVIEW`; the checker does not guess a replacement value.

Run from the repository root:

```powershell
& .\phi-worker\.venv\Scripts\python.exe learning\90-day-data-engineering-extreme-qa\csv_intake.py learning\90-day-data-engineering-extreme-qa\samples\valid_records.csv
& .\phi-worker\.venv\Scripts\python.exe learning\90-day-data-engineering-extreme-qa\csv_intake.py learning\90-day-data-engineering-extreme-qa\samples\invalid_records.csv
& .\phi-worker\.venv\Scripts\python.exe -m unittest learning\90-day-data-engineering-extreme-qa\test_csv_intake.py -v
```

## Day 2: Plan, technical analysis, and implementation documents

Three documents define the full v0.1 scope (FR-01 through FR-12), map each
requirement to its technical design section, and lay out the day-by-day
implementation schedule: [01-project-plan.md](01-project-plan.md),
[02-technical-analysis.md](02-technical-analysis.md),
[03-implementation-plan.md](03-implementation-plan.md). Only FR-01's contract
checks are actually implemented today (`csv_intake.py`); everything else is a
documented target, explicitly marked as not implemented.

## Execution record

The Day 1 baseline was reproduced against the synthetic valid and invalid
samples on Python 3.12.10. Commands, expected-versus-actual output, exit codes,
and current unverified boundaries are recorded in [evidence/day-01.md](evidence/day-01.md).

Day 2 verified that all 12 FRs trace to a technical-analysis section and an
implementation Day range, and that current-vs-proposed implementation status
is explicitly distinguished. It also found that prior Notion-recorded claims
(documents already reviewed, automation paused, a report email sent) did not
match this repository or a live Gmail lookup — recorded in
[evidence/day-02.md](evidence/day-02.md).

Day 3 added fail-closed header validation: required columns may be reordered,
but duplicate headers and columns outside the three-column contract cause the
entire file to return `REVIEW` before any row is parsed. Five synthetic header
fixtures and six focused tests are recorded in [evidence/day-03.md](evidence/day-03.md).

Day 4 defined `record_id` as a 1~64 character identifier that starts with an
ASCII letter or digit and then uses only letters, digits, hyphens, or underscores.
An invalid ID or a second occurrence of a valid ID causes the entire file to
return `REVIEW`. The boundary and duplicate evidence is in [evidence/day-04.md](evidence/day-04.md).

Day 8 fixed the date-only form of the `event_date` contract as `YYYY-MM-DD`.
Calendar-invalid dates, including February 29 in a non-leap year, return
`invalid_event_date`; February 29 in a leap year is accepted. The synthetic
boundary cases and verification record are in [evidence/day-08.md](evidence/day-08.md).
