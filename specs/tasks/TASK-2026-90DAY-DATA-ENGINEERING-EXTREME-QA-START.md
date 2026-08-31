# TASK-2026-90DAY-DATA-ENGINEERING-EXTREME-QA-START: Safe CSV intake baseline

## Goal

Create the first reproducible learning artifact for the 90-day Data Engineering
and Extreme QA plan: a small CSV intake checker with a normal and a deliberately
invalid synthetic input.

## Scope

- In scope: isolated learning folder, synthetic inputs, validation code, tests,
  and an execution record.
- Out of scope: customer data, external systems, products, deployment, and
  learning-memory promotion.

## Inputs and evidence

- Relevant source: Notion page `90일 데이터 엔지니어링·Extreme QA 실행`.
- Required evidence: one valid synthetic input produces `ACCEPTED`; one invalid
  synthetic input produces `REVIEW` with explicit reasons.

## Acceptance criteria

- [ ] The isolated learning folder contains executable validation and tests.
- [ ] Invalid rows are reported as `REVIEW`, never converted into valid values.
- [ ] Execution record lists commands and observed results.
- [ ] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: LOW
- External action required: NO
- Sensitive-data handling: synthetic data only; no credentials or customer data.

## Forbidden

- Do not bypass tests or validation.
- Do not access credentials or SECRET data.
- Do not change unrelated behavior.

## Completion record

- Files changed:
- Verification command and result:
- Evidence produced:
- Remaining risks:
- Confidence:
