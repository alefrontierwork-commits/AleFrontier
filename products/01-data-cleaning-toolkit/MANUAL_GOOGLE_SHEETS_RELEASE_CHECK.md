# Manual Google Sheets release check — Data Cleaning Toolkit v1

Status: required human-operated release check. Use only the synthetic sample included with the product. Do not upload customer data.

## Goal

Confirm that the buyer-facing workbook imports into Google Sheets and that the optional Apps Script produces the documented outputs.

## Steps and evidence

1. Upload `data_cleaning_toolkit.xlsx` to a personal Google Drive test location and open it as Google Sheets.
2. Confirm the five tabs appear: Read Me, Input, Cleaned, Change Log, and Settings.
3. In Settings, set `REVIEW`; verify an ambiguous date such as `09/01/2026` remains unchanged and is flagged for review.
4. Repeat with `MM/DD` and `DD/MM` on a copied workbook. Confirm the selected convention is applied consistently.
5. Open Extensions → Apps Script, replace starter code with `cleaning_script.gs`, save, reload the spreadsheet, and confirm the Data Cleaning Toolkit menu appears.
6. Run **Data Cleaning Toolkit → Run Cleaning**. Confirm Cleaned contains the expected synthetic rows and Change Log shows processed, kept, blank, duplicate, and missing-ID counts.
7. Paste enough synthetic duplicate rows to exceed the initial Cleaned-sheet capacity. Run again and confirm the output grows without a range error.
8. Record the Google account type, browser, spreadsheet timezone, date, and screenshots of Settings, Cleaned, and Change Log. Do not record any credentials.

## Pass condition

Every step completes with the documented outcome. A failure blocks external publication until it is reproduced, repaired, and rechecked through the product quality gate.

