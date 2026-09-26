# Budget and expense tracker: calculation evidence

This local portfolio example shows how a synthetic August 2026 transaction log rolls up to monthly totals and a dashboard. The 13 transactions and 12 category settings are invented demonstration data. No customer records or third-party dataset rows are included.

## Result

| August 2026 measure | Recalculated value |
| --- | ---: |
| Income | $5,475 |
| Expenses | $3,223 |
| Net cash flow | $2,252 |
| Expense budget | $4,345 |
| Budget variance | $1,122 |
| Income left after recorded outflows | 41.1% |

The [dashboard screenshot](screenshots/dashboard.png) shows the saved workbook's August view. “Income left” is net cash flow divided by income, as described in [calculation definitions](docs/calculation-definitions.md). A $600 savings transfer is classified as an expense in this example, so the displayed ratio is **not** a measure of all money saved.

## Recalculate

From this directory, run:

```text
python verify/recalculate.py --check
```

The script uses only the Python standard library. It reads [synthetic transactions](examples/august_2026_transactions.csv) and [category settings](examples/categories.csv), validates dates, type/category pairs, and positive whole-number amounts, then recalculates the results above. `--check` fails if the sample no longer matches those values. To explore a changed input, pass `--transactions PATH` or `--categories PATH` without `--check`.

The CSVs are a limited one-month illustration. They do not contain the reusable workbook, spreadsheet formulas, automation script, listing, or delivery package.

## Publication check and rights

Run `powershell -ExecutionPolicy Bypass -File verify/prepublish.ps1` before publication. The check scans the candidate structure and common accidental inclusions. See the [MIT License](LICENSE), [attribution](docs/attribution.md), and [changelog](CHANGELOG.md).

## Scope and limits

- One currency and one month are represented. All amounts are whole units.
- Budget variance is budget minus expense; positive means under budget.
- The screenshot is a saved output view, while `recalculate.py` is executable evidence for the published CSV. See [calculation definitions](docs/calculation-definitions.md) for the mapping.
- This example organizes transactions; it does not provide financial, accounting, tax, investment, or legal advice.
