# Data Cleaning Toolkit — Quick Start

## Included files

- `data_cleaning_toolkit.xlsx`: formula-driven QA workbook.
- `cleaning_script.gs`: optional Google Sheets automation.

## Use in Excel

1. Open `data_cleaning_toolkit.xlsx` and read the `Read Me` tab.
2. Replace the synthetic rows in `Input` from row 2 onward. Keep the header
   row and its ten input columns unchanged.
3. Open `Settings` and choose `REVIEW`, `MM/DD`, or `DD/MM` for slash/dash
   numeric dates.
4. Review `QA Flag` before using the data elsewhere. Do not edit or delete
   hidden helper columns L:AK; `QA Flag` depends on them.

## Use in Google Sheets

1. Import the workbook into Google Sheets and save a copy.
2. In `Settings`, choose one slash/dash date convention for the whole table.
3. Paste your data into `Input` from row 2 onward. Do not edit or delete hidden
   helper columns L:AK.
4. Select **Extensions > Apps Script**, replace any starter code with
   `cleaning_script.gs`, save, and reload the spreadsheet.
5. Select **Data Cleaning Toolkit > Run Cleaning**. Review `Cleaned`,
   including its `Date Note` column, and then review `Change Log`.

## Date rule

Use `YYYY-MM-DD` whenever possible. `DD.MM.YYYY` always means day.month.year,
and dates with a named month are supported. For slash/dash dates, select one
rule in `Settings`: `MM/DD` or `DD/MM` applies that rule consistently to the
whole table. `REVIEW` is the safe default; a date with two valid readings,
such as `09/01/2026`, stays unchanged and is marked for review.

## Row capacity

Excel and the formula-only Google Sheets workflow provide QA flags for 1,000
data rows (rows 2:1001). For a larger table, use the Google Sheets Apps Script:
it expands `Cleaned` and `Change Log` before writing and can process additional
input rows. Do not extend the hidden formulas manually; rows beyond 1001 do not
receive the workbook's formula QA flag.

## Privacy and limits

The Apps Script skips only entirely empty rows. Rows missing an OrderID or
customer name are kept for review when any other input is present. Duplicate
nonblank IDs retain the first occurrence. In Change Log, Rows processed equals
Rows kept + Duplicate IDs removed + Blank rows skipped.

The workbook and Apps Script run in your own workbook. They do not upload data
to AleFrontier. The toolkit is not a managed cleaning service and does not
perform custom mapping, fuzzy matching, SKU matching, external validation, or
Excel macro automation.
