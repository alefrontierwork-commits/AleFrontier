# Changelog

## 2026-09-28 — Edge-case formula fixes

- Dashboard month stays blank instead of showing January 1900 when no transactions exist.
- Income Left shows `No income` and category Used shows `No budget` instead of a misleading 0%.
- Entry QA now flags a category whose type does not match the transaction type, matching `verify/recalculate.py`; `income_left_pct` is `null` when income is zero.

## 2026-09-23 — Publication candidate

- Added a limited synthetic August 2026 example, independent recalculation, and dashboard screenshot.
- Corrected the dashboard KPI label to “Income Left” to match the calculation.
- Added attribution, license, and a self-contained prepublication check.
