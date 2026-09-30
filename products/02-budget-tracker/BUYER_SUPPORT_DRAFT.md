# Budget & Expense Tracker — Buyer Support Draft

**Internal version:** 1.0.0

**Status:** Draft for human review. This file is not a published offer or a promise of marketplace support or refund terms.

## Post-purchase message

Thank you for your purchase. Download the workbook and save a private working copy before replacing the sample transactions. The sample rows are synthetic and can be removed after you have reviewed the workflow.

Start in `Instructions`, then replace transaction inputs on `Transactions` rows 7–1005. Keep the `Month` and `Entry QA` formula columns in place. Set your category budgets in `Categories`, and resolve each `REVIEW` flag before relying on a total. The Dashboard month selector is `B3`; the chart window is controlled separately in `Monthly Summary`.

The workbook does not connect to a bank or upload transaction data. Keep one currency in each workbook; it does not convert currencies or provide accounting, tax, investment, or legal advice. The Apps Script quick-entry menu is optional and only for a Google Sheets copy.

Please do not send transaction histories or account credentials when asking for help. A screenshot with names, account numbers, merchants, and amounts removed—or a small invented example—is enough to describe a workbook issue.

## Frequently asked questions

### 1. What does the template do?

It records income and outflows, compares category spending with monthly targets, and summarizes a selected month. The workbook includes a dashboard and two charts. It organizes entries that you provide; it does not fetch transactions from a bank.

### 2. How do I start without changing the formulas?

Save a private copy first. Replace sample entries on `Transactions` from row 7 onward. Keep the `Month` and `Entry QA` columns intact, set category targets on `Categories`, and review every `REVIEW` result before using the totals.

### 3. Does it work in Excel or Google Sheets?

The download is an `.xlsx` workbook. It is prepared for import into Google Sheets and can also be opened in compatible Excel versions. After importing, inspect the workbook in your own account before relying on it; spreadsheet applications can render charts or formulas differently. The optional Apps Script menu requires a Google Sheets copy.

### 4. Does the workbook connect to my bank or upload my data?

No. The workbook uses the entries in your copy and does not include a bank connection or automatic upload to AleFrontier. The optional Apps Script adds a quick-entry menu to your own Google Sheets copy.

### 5. Can I change categories and budgets?

Yes. Update the permitted category names and monthly targets on `Categories`. Use the same category names in `Transactions`; entries with an unknown category are flagged for review.

### 6. Why does the dashboard show a different month from the chart?

The Dashboard month selector is `Dashboard!B3`. The `Monthly Summary` chart window is controlled separately by `Monthly Summary!B4`. Enter the final date of a month in the relevant selector, and check both cells when the two views appear out of sync.

### 7. What does “Income Left” mean?

It is income minus recorded outflows, divided by income. The sample `Savings & Goals` transfer is counted as an outflow, so this measure is not the same as a conventional savings rate. It is a summary of the entries and categories in the workbook, not financial advice.

### 8. Why is an entry flagged `REVIEW`?

The Entry QA column checks for invalid dates, transaction types, categories, or amounts. Correct the input or category configuration, then confirm the flag clears. Do not hide a flag by deleting the formula; the workbook does not know which correction is right for your situation.

### 9. How many transactions can I enter?

The prepared input and Entry QA range covers rows 7–1005, for up to 999 transaction rows. The optional Apps Script stops at that limit and shows a capacity warning. Do not extend the formula range manually unless you also validate the added rows.

### 10. Is Apps Script required?

No. The workbook formulas and dashboard work without the script. The script only adds an `Add Transaction` quick-entry menu in Google Sheets. You can skip it and enter transactions in the workbook directly.

## Support, changes, and refunds

This draft limits seller support to access or download problems, workbook instructions, and reproducible defects in the included formulas or validation. Support should use the marketplace's approved channel and stay within its then-current policies. Buyers should not send account credentials, bank exports, or unredacted financial records.

Custom categories, buyer-specific formulas, data cleanup, bank connections, imports, integrations, and new features are outside the included template support. A separate written scope and price must be agreed before any custom work begins.

Refunds and cancellations must follow the marketplace's current policy and applicable consumer-protection requirements. This draft does not declare purchases non-refundable or limit any mandatory buyer rights. Confirm the selected marketplace's exact policy and have the final wording reviewed before publishing.

## Publication checklist

- Confirm the listing platform, its refund and support rules, and the permitted response channel.
- Confirm the workbook version, supported spreadsheet applications, and delivery files match the live offer.
- Keep the optional script clearly optional and explain that the buyer runs it in their own Google Sheets copy.
- Do not publish until price, listing, and support terms receive the required human approval.
