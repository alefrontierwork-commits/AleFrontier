# TASK-2026-PROJECT-D-2: Budget and expense portfolio evidence

## Goal

Turn the existing budget tracker into a verifiable, limited portfolio example using only synthetic data. Preserve the paid workbook and automation outside the portfolio candidate.

## Scope

- In scope: user decision, saved-workbook source parity, calculation definitions, dashboard screenshot, independent CSV recalculation, clean-copy link and command check.
- Out of scope: sales listing, public posting, buyer data, Google Sheets import or Apps Script live validation.

## Inputs and evidence

- Notion D-2: `https://app.notion.com/p/3caae940862481a592f9d7eac4ec4fa7`.
- Jira: `https://raphaelahn777.atlassian.net/browse/KAN-50`.
- Source workbook: `products/02-budget-tracker/budget_expense_tracker.xlsx`, SHA-256 `027D854B57712065D6637C437789107D1852E33ECE78B20DB88F2447DB35B4DE`.
- Source generator and prior record: `products/02-budget-tracker/build_workbook.mjs`, `WORKBOOK_COMPLETION_RECORD.md`.
- User decision on 2026-09-23: apply B-2's pre-sale value validation priority to D-2.

## Acceptance criteria

- [x] The D-2 priority decision is recorded in the status source and Notion.
- [x] The 99 synthetic source rows and 13-row August portfolio extract agree.
- [x] Calculation definitions state the actual formulas and the savings-rate terminology limit.
- [x] The example contains a dashboard screenshot, CSV inputs, and a reproducible recalculation command.
- [x] A clean copy runs the command and resolves every relative link; an input mutation changes results and fails the expected-value check.
- [x] The candidate contains no paid workbook, Apps Script, customer records, credentials, or private paths.
- [x] `scripts/harness_check.ps1` followed by `scripts/verify.ps1` passes for this change.

## Risk and authority

- Risk level: MEDIUM. The former “Savings Rate” label was corrected to “Income Left” on 2026-09-23. The savings transfer remains an expense in the source model and the ratio cannot be described as total savings.
- External action required: YES for later public posting or sales; the current work is local and private.
- Sensitive-data handling: synthetic rows only; no customer data or credentials.

## Completion record

- Files changed: `PROJECT_STATUS.md`; `portfolio/budget-expense-evidence/`; `products/02-budget-tracker/verify_portfolio_source.py`; this task record; Notion D-2 page; Jira KAN-50.
- Verification: `verify_portfolio_source.py` passed; `recalculate.py --check` passed with income 5,475, expenses 3,223, net 2,252, budget 4,345, variance 1,122; clean-copy check passed; +1 salary mutation changed income/net and failed `--check` as intended; five relative links resolved. `scripts/harness_check.ps1` passed (10 required artifacts); `scripts/verify.ps1` passed (236 non-Studio tests, 18 Studio tests, 1 isolated Studio test).
- Renderer caveat: the bundled `verify_workbook.mjs` printed PASS but its Node process exited `-1073740791`, so that run is not counted as a pass. The independent workbook source parity and CSV calculation checks above are accepted evidence for this task.
- Remaining risks: the corrected KPI still excludes the savings transfer from income left and must not be described as total savings. Google Sheets and optional Apps Script were not exercised in a live application.
- Confidence: HIGH for the synthetic August arithmetic and saved-workbook parity; no claim about live Google Sheets behavior.

## 2026-09-23 follow-up

The `Income Left` correction, native Google Sheets import and live recalculation, and clean-copy publication checks are recorded in `docs/d2-budget-tracker-release-readiness.md`. This extends the evidence beyond the original portfolio task. Optional Apps Script execution and external publication remain separate gates.

Jira KAN-50 was moved from Done to Incomplete at the user's request on 2026-09-23 while those gates remain open.
