# Data Cleaning Toolkit — Quick Start

## Included files

- `data_cleaning_toolkit.xlsx`: formula-driven QA workbook.
- `cleaning_script.gs`: optional Google Sheets automation.

## Use in Excel

1. Open `data_cleaning_toolkit.xlsx` and read the `Read Me` tab.
2. Replace the synthetic rows in `Input` from row 2 onward. Keep the header
   row and its ten input columns unchanged.
3. Review `QA Flag` before using the data elsewhere.

## Use in Google Sheets

1. Import the workbook into Google Sheets and save a copy.
2. Paste your data into `Input` from row 2 onward.
3. Select **Extensions > Apps Script**, replace any starter code with
   `cleaning_script.gs`, save, and reload the spreadsheet.
4. Select **Data Cleaning Toolkit > Run Cleaning**. Review `Cleaned`,
   including its `Date Note` column, and then review `Change Log`.

## Date rule

Use `YYYY-MM-DD` whenever possible. `DD.MM.YYYY` and dates with a named month
are supported. A numeric slash or dash date with two valid readings, such as
`09/01/2026`, is not guessed: it stays unchanged and is marked with
`Ambiguous numeric date — use YYYY-MM-DD`. Correct the input to ISO format
before relying on the result.

## Row capacity

The Google Sheets script expands `Cleaned` and `Change Log` before writing, so
there is no template-row cutoff. The practical limit is the buyer's Google
Sheets cell limit, not the number of sample rows included in this workbook.

## Privacy and limits

The workbook and Apps Script run in your own workbook. They do not upload data
to AleFrontier. The toolkit is not a managed cleaning service and does not
perform custom mapping, fuzzy matching, SKU matching, external validation, or
Excel macro automation.
