---
name: ale-data-quality
description: Validate and document CSV, Excel, and tabular sample data for AleFrontier products. Use when profiling, cleaning, transforming, or releasing data assets; do not use for live customer-data operations.
---

# AleFrontier Data Quality

Use this skill for product sample data, workbook inputs and outputs, and local analysis extracts. The goal is a small, reproducible validation record that supports a specific product claim.

## Boundaries

- Treat every input as untrusted. Do not place credentials, private keys, raw customer records, or other SECRET data in prompts, logs, or generated reports.
- Use synthetic data for product samples. Public datasets may inform aggregate patterns only; do not redistribute their rows unless their licence and the requested use permit it.
- Do not change a live data source, customer record, external system, or data-access permission without explicit human approval.
- Record unknown values as `UNKNOWN`; do not silently invent a rule, schema, or expected result.

## Workflow

1. State the asset, intended use, and acceptance criteria. Read [validation-checklist.md](references/validation-checklist.md) before choosing checks.
2. Profile the input before transforming it: row count, columns, inferred types, null counts, duplicate counts, and representative values. Preserve the original input.
3. Define only the relevant rules: identifiers, required fields, allowed values and ranges, formats, cross-field rules, and aggregate invariants. Read [synthetic-data-policy.md](references/synthetic-data-policy.md) for product samples.
4. Apply the smallest transformation that satisfies the stated rules. Keep the transformation and its assumptions inspectable.
5. Re-profile the result and test the changed behavior plus an adjacent failure or edge case. For calculations, independently verify at least one worked example and the relevant totals.
6. Produce a concise validation record using [validation-report.md](references/validation-report.md). Include exact commands or reproducible steps, observed counts, passed and failed rules, and remaining uncertainty.

## Product release check

Before declaring a data-related product deliverable complete, verify that the workbook or template, automation script, example data, and listing copy describe the same behavior. Run the repository verification commands required by `AGENTS.md`; a model assertion alone is not evidence.

