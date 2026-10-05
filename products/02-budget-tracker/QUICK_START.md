# Budget & Expense Tracker — Quick Start

1. Replace the synthetic transaction inputs; preserve Month (G) and Entry QA (I).
2. Update monthly targets in Categories and resolve every Entry QA REVIEW flag.
   REVIEW also appears when the category's type in Categories does not match
   the transaction's Income/Expense type.
3. Dashboard B3 controls the KPI month. To review an earlier month, enter its
   final date in B3. This is separate from the chart window.
4. Monthly Summary shows 12 months ending in the latest transaction month.
   Enter any date in Monthly Summary B4 to select another end month; clear B4
   to restore automatic selection. No input dates means an empty chart window.
5. Optional Google Sheets menu: paste budget_tracker_script.gs into Apps Script.
   Add Transaction fills the first entirely empty input row in rows 7:1005.
   Partial rows are preserved, and Month formulas do not occupy input slots.
   At the 999-entry limit, no write occurs and a capacity warning is shown.

Back up your workbook before archiving or clearing entries. This template does
not upload data and does not provide accounting or financial advice.
