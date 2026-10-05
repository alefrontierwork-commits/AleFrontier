# Calculation definitions

## Inputs

Each synthetic transaction has `date`, `description`, `type`, `category`, and positive `amount`. `type` is `Income` or `Expense`; a category must have the same type in `categories.csv`. The example selects transactions whose date is in August 2026. The saved workbook has 99 synthetic rows across January–August 2026, of which 13 are in August. The CSV includes only those 13 rows and omits payment method and notes.

## Monthly calculations

| Measure | Definition | August 2026 |
| --- | --- | ---: |
| Income | Sum of selected `Income` amounts | $5,475 |
| Expenses | Sum of selected `Expense` amounts | $3,223 |
| Net cash flow | Income minus expenses | $2,252 |
| Expense budget | Sum of all expense-category monthly targets | $4,345 |
| Budget variance | Expense budget minus expenses | $1,122 |
| Category actual | Sum of selected expense amounts for that category | Housing: $1,800 |
| Category variance | Category budget minus category actual | Housing: $0 |
| Category used | Category actual divided by category budget; zero when budget is zero | Housing: 100.0% |
| Income left | Net cash flow divided by income; zero when income is zero | 41.1% |

The workbook previously called the last ratio “Savings Rate.” That label was corrected to “Income Left” on 2026-09-23. Its `Savings & Goals` category includes a $600 transfer classified as an expense. Consequently, the ratio describes cash remaining **after** that transfer; it does not represent total savings divided by income.

## Workbook mapping

- `Transactions!A7:F1005` contains inputs; `G` calculates the month and `I` flags invalid entries. Valid input rows are limited to 7–1005. A flagged row must be resolved before trusting dashboard totals.
- `Dashboard!B3` chooses the KPI month. By default it uses the end of the latest transaction month; the saved example resolves to 2026-08-31. With no transaction dates it stays blank.
- `Dashboard!A6`, `C6`, `E6`, and `G6` show income, expenses, net cash flow, and the residual cash ratio. `A6` and `C6` use `SUMIFS` filtered by transaction type and month. `E6=A6-C6`; `G6` is `E6/A6`, or `No income` when income is zero.
- `Dashboard!C12:C21` totals expense transactions by category for the selected month. `D12:D21` subtracts actuals from budgets; `E12:E21` divides actuals by budgets; with a zero budget it shows 0 when nothing was spent and `No budget` when spending exists.
- `Monthly Summary!B7:F18` presents a 12-month window. `B4` can override its end month independently of `Dashboard!B3`. It computes monthly income, expenses, net cash flow, total expense budget, and budget variance. The August row is row 18 in the saved example.
- The expense mix chart reads `Dashboard!A12:A21` and `C12:C21`; the trend chart reads the monthly summary's chart helper range. The screenshot is a visual snapshot, not a recalculation engine.

## Validation boundary

`verify/recalculate.py --check` independently recomputes the limited CSV example. The private source parity check compares the CSV to the saved workbook and checks its cached values and formulas. A saved formula value and a matching screenshot do not establish recalculation behavior in every spreadsheet application. Google Sheets import and optional Apps Script behavior require separate application-level validation before a sales claim.
