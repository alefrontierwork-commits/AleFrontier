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

## Execution record

Pending the initial execution in this environment.
