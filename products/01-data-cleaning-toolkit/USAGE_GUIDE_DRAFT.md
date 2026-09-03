# Data Cleaning Toolkit v1 — Usage Guide Draft

## Purpose and safe use

Use this toolkit for a reviewable first cleanup pass on a small-to-medium
order or customer-data table before analysis, reporting, or a buyer-managed
import. Work on a copy of the original export and retain the original file.
The toolkit highlights conditions that need a decision; it does not certify a
dataset as correct or ready for a downstream system.

The workbook and optional Apps Script operate only in your own Excel or Google
Sheets file. AleFrontier does not receive, upload, retain, or inspect your
data.

## Before you begin

1. Save an untouched copy of the source export.
2. Check that the data can be arranged into the ten required columns below.
3. Prefer `YYYY-MM-DD` dates. If the source contains slash or dash numeric
   dates, determine whether the whole table uses month/day or day/month order.
4. Choose either the Excel QA workflow or the optional Google Sheets cleaning
   workflow. The Google Sheets workflow requires a user-owned Google account.

| Required column | Use |
| --- | --- |
| `OrderID` | Unique record or order identifier |
| `OrderDate` | Order or record date |
| `CustomerName` | Customer or contact name |
| `Email` | Email address |
| `Phone` | Phone number |
| `Product` | Product or item description |
| `Quantity` | Quantity for the record |
| `UnitPrice` | Per-unit price |
| `Currency` | Currency code or label |
| `Status` | Record or order status |

Do not rename, remove, reorder, or add to the Input header row. Map a source
with different headers yourself before pasting it into the template.

## Excel QA workflow

1. Open `data_cleaning_toolkit.xlsx` and read the `Read Me` tab.
2. On `Input`, preserve row 1 and clear the example rows from row 2 onward.
   Paste only the ten required source columns into columns A:J.
3. On `Settings`, choose the table-wide slash/dash date convention:
   `REVIEW`, `MM/DD`, or `DD/MM`. Keep `REVIEW` when the source convention is
   uncertain.
4. Review `QA Flag` in column K. Resolve or document every flagged row before
   using it downstream.
5. Use your resolved source copy for the next buyer-managed step. The Excel
   workbook does not run the automated `Cleaned` or `Change Log` process.

The formula-driven QA range is rows 2 through 1001 (up to 1,000 data rows).
Do not manually extend the hidden helper formulas in columns L:AK. Rows beyond
1001 do not receive the workbook QA flag.

## Optional Google Sheets cleaning workflow

1. Upload the workbook to Google Drive, open it with Google Sheets, and save a
   working copy.
2. Set the date convention in `Settings` before running the script.
3. Paste the ten required columns into `Input`, beginning at row 2. Leave the
   header row and hidden columns L:AK intact.
4. Open **Extensions > Apps Script**. Replace any starter code with the full
   contents of `cleaning_script.gs`, then save the project.
5. Reload the spreadsheet. Authorize the script only in the buyer-owned Google
   account when Google prompts for it.
6. Select **Data Cleaning Toolkit > Run Cleaning**.
7. Review both `Cleaned` and `Change Log`; do not treat a successful script run
   as an approval to import or publish the data.

The script expands its output sheets to accommodate additional input rows. It
removes later exact duplicate `OrderID` rows from `Cleaned`, keeps missing
`OrderID` rows for review, trims text fields, lowercases email addresses, and
normalizes supported unambiguous dates. It does not repair a row silently.

## How dates are handled

| Input pattern | Result |
| --- | --- |
| `YYYY-MM-DD` | Accepted when calendar-valid |
| `DD.MM.YYYY` | Treated as day.month.year |
| Named-month date | Parsed when supported by Google Sheets Apps Script |
| Slash or dash numeric date | Uses the single `MM/DD` or `DD/MM` setting for the whole table |
| Two-valid-reading date in `REVIEW` | Preserved and marked for manual review |
| Invalid or unsupported date | Preserved and marked for manual review |

For example, `09/01/2026` can mean two different dates. With `REVIEW`, the
toolkit keeps it unchanged instead of guessing. Correct the source to
`YYYY-MM-DD` or choose the documented convention only when it applies to the
entire table.

## Review checklist

- Confirm every required source column is present and in the expected order.
- Resolve duplicate `OrderID` records using the original source context.
- Investigate blank names or email values; the toolkit does not invent them.
- Check negative quantities against `Returned` or `Cancelled` status.
- Correct or explicitly retain every date shown for review.
- Compare the `Change Log` tally with the input before using `Cleaned`.
- Retain the untouched source and a dated working copy for your own audit
  trail.

## Limits and escalation

This v1 toolkit does not provide custom column mapping, fuzzy or entity
matching, SKU matching, address normalization, external validation, live
integrations, Excel macros, or regulatory/accounting/import-compliance
assurance. It is not a managed cleaning service. If your workflow needs one of
these capabilities, stop before assuming that the template provides it.

## Support-ready information

If you request product support after an approved sales channel is available,
share the product version, application used (Excel or Google Sheets), the
workflow step, and a non-sensitive description of the issue. Do not send
credentials, access links, or raw customer records.

## Draft status

Status: **DRAFT — internal review required before buyer delivery or external
publication.** This file is intentionally not part of the v1 buyer ZIP. The
current buyer package remains the workbook, optional Apps Script, and
`QUICK_START.md`; promotion of this guide into a delivery package requires a
separate release decision and human approval.
