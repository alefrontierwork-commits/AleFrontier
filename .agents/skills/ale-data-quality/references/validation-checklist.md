# Validation checklist

Choose checks that correspond to the asset's claimed behavior. Do not add checks merely to make a report look comprehensive.

## Baseline profile

- Row and column count
- Column names and inferred data types
- Null count and rate by column
- Duplicate full rows and duplicate business keys
- Representative values, including unusual but non-sensitive values

## Rule categories

- Identity: business key exists, has the expected uniqueness, and is stable through the transformation.
- Completeness: required fields meet their stated null policy.
- Validity: values meet declared formats, ranges, and allowed sets.
- Consistency: related fields do not contradict each other; amounts, dates, statuses, and derived fields agree.
- Referential integrity: when multiple tables are involved, child keys resolve to the documented parent keys.
- Aggregate invariants: record counts, totals, and category distributions match the stated expectation or an independently worked example.

## Evidence threshold

Report each failed rule with its observed count or rate, examples that are safe to show, and the disposition: corrected, deliberately retained, or unresolved. A passing command without the relevant observed result is insufficient evidence.

