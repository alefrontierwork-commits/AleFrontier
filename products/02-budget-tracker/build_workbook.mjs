import fs from 'node:fs/promises';
import { SpreadsheetFile, Workbook } from '@oai/artifact-tool';

const outputPath = 'C:/AleFrontier/products/02-budget-tracker/budget_expense_tracker.xlsx';
const outDir = 'C:/AleFrontier/products/02-budget-tracker';
const transactionLastRow = 1005;

const palette = {
  navy: '#17324D',
  teal: '#0F766E',
  blue: '#2563EB',
  sky: '#E8F3FA',
  mint: '#E7F5F1',
  cream: '#FFF8E7',
  red: '#B42318',
  redSoft: '#FDECEA',
  green: '#157A54',
  greenSoft: '#EAF6EE',
  text: '#1F2937',
  muted: '#64748B',
  line: '#D8E1E8',
  white: '#FFFFFF',
};

function dateAt(year, monthIndex, day) { return new Date(year, monthIndex, day); }

function title(sheet, range, text, color = palette.navy) {
  sheet.mergeCells(range);
  const cell = sheet.getRange(range);
  cell.values = [[text]];
  cell.format = {
    fill: color,
    font: { bold: true, color: palette.white, size: 16 },
    horizontalAlignment: 'left', verticalAlignment: 'center'
  };
  cell.format.rowHeight = 30;
}

function section(sheet, range, text) {
  sheet.mergeCells(range);
  const cell = sheet.getRange(range);
  cell.values = [[text]];
  cell.format = {
    fill: palette.sky,
    font: { bold: true, color: palette.navy, size: 11 },
    horizontalAlignment: 'left', verticalAlignment: 'center'
  };
  cell.format.rowHeight = 22;
}

function header(sheet, range) {
  const cell = sheet.getRange(range);
  cell.format = {
    fill: palette.teal,
    font: { bold: true, color: palette.white },
    horizontalAlignment: 'center', verticalAlignment: 'center', wrapText: true,
    borders: { preset: 'outside', style: 'thin', color: palette.teal }
  };
  cell.format.rowHeight = 28;
}

function card(sheet, labelRange, valueRange, label, formula, fill) {
  sheet.mergeCells(labelRange);
  sheet.mergeCells(valueRange);
  sheet.getRange(labelRange).values = [[label]];
  sheet.getRange(labelRange).format = { fill, font: { bold: true, color: palette.navy, size: 10 }, horizontalAlignment: 'center', verticalAlignment: 'center' };
  sheet.getRange(valueRange).formulas = [[formula]];
  sheet.getRange(valueRange).format = { fill, font: { bold: true, color: palette.text, size: 16 }, horizontalAlignment: 'center', verticalAlignment: 'center', numberFormat: '$#,##0' };
  sheet.getRange(labelRange).format.borders = { preset: 'outside', style: 'thin', color: palette.line };
  sheet.getRange(valueRange).format.borders = { preset: 'outside', style: 'thin', color: palette.line };
  sheet.getRange(labelRange).format.rowHeight = 20;
  sheet.getRange(valueRange).format.rowHeight = 30;
}

const workbook = Workbook.create();
const dashboard = workbook.worksheets.add('Dashboard');
const transactions = workbook.worksheets.add('Transactions');
const categories = workbook.worksheets.add('Categories');
const monthly = workbook.worksheets.add('Monthly Summary');
const instructions = workbook.worksheets.add('Instructions');

for (const sheet of [dashboard, transactions, categories, monthly, instructions]) sheet.showGridLines = false;

// Categories and monthly budgets are the central editable assumptions.
title(categories, 'A1:D1', 'Budget & Expense Tracker | Categories & Monthly Budgets');
categories.getRange('A3:D3').values = [['Edit the monthly budget amounts in column B. Use these exact names in Transactions so the dashboard can classify spending.']];
categories.mergeCells('A3:D3');
categories.getRange('A3:D3').format = { fill: palette.cream, font: { color: palette.text, italic: true }, wrapText: true, verticalAlignment: 'center' };
categories.getRange('A3:D3').format.rowHeight = 34;
categories.getRange('A6:D6').values = [['Category', 'Monthly Budget', 'Type', 'Guidance']];
header(categories, 'A6:D6');
const categoryRows = [
  ['Housing', 1800, 'Expense', 'Rent, mortgage, repairs'],
  ['Utilities', 260, 'Expense', 'Electricity, internet, phone'],
  ['Groceries', 620, 'Expense', 'Food and household essentials'],
  ['Dining & Coffee', 220, 'Expense', 'Restaurants and takeaway'],
  ['Transport', 240, 'Expense', 'Fuel, transit, rideshare'],
  ['Health & Wellness', 120, 'Expense', 'Fitness, medical, self-care'],
  ['Subscriptions', 75, 'Expense', 'Recurring services'],
  ['Shopping', 260, 'Expense', 'Personal and household purchases'],
  ['Savings & Goals', 600, 'Expense', 'Savings and debt payoff'],
  ['Other', 150, 'Expense', 'Unplanned or uncategorized'],
  ['Salary', 0, 'Income', 'Primary income'],
  ['Freelance & Other Income', 0, 'Income', 'Side income, refunds, gifts'],
];
categories.getRange('A7:D18').values = categoryRows;
categories.getRange('B7:B18').format.numberFormat = '$#,##0';
categories.getRange('A7:D18').format.borders = { preset: 'insideHorizontal', style: 'thin', color: palette.line };
categories.getRange('A7:D18').format.verticalAlignment = 'center';
categories.getRange('B7:B18').format.fill = palette.cream;
categories.getRange('B7:B18').format.font = { color: palette.navy, bold: true };
categories.getRange('A7:D18').format.rowHeight = 21;
categories.getRange('A1:A18').format.columnWidth = 24;
categories.getRange('B1:B18').format.columnWidth = 16;
categories.getRange('C1:C18').format.columnWidth = 12;
categories.getRange('D1:D18').format.columnWidth = 34;
categories.freezePanes.freezeRows(6);

// Transaction log: synthetic, deterministic samples only.
title(transactions, 'A1:I1', 'Budget & Expense Tracker | Transactions');
transactions.mergeCells('A3:I3');
transactions.getRange('A3:I3').values = [['Enter each transaction on a new row. Amounts are always positive; choose Income or Expense in column C and a category of the same type in column D. The Month and Entry QA columns are formula-driven. Resolve every REVIEW flag before relying on dashboard totals.']];
transactions.getRange('A3:I3').format = { fill: palette.cream, font: { color: palette.text, italic: true }, wrapText: true, verticalAlignment: 'center' };
transactions.getRange('A3:H3').format.rowHeight = 32;
transactions.getRange('A6:I6').values = [['Date', 'Description', 'Type', 'Category', 'Payment Method', 'Amount', 'Month', 'Notes', 'Entry QA']];
header(transactions, 'A6:I6');

const samples = [];
const expensePlan = [
  ['Housing', 'Rent payment', 'Bank Transfer', 1800, 1],
  ['Utilities', 'Utilities bundle', 'Card', 238, 4],
  ['Groceries', 'Neighborhood market', 'Card', 146, 7],
  ['Groceries', 'Weekly groceries', 'Card', 122, 16],
  ['Dining & Coffee', 'Cafe and lunch', 'Card', 58, 11],
  ['Transport', 'Transit and fuel', 'Card', 86, 13],
  ['Health & Wellness', 'Fitness membership', 'Card', 49, 18],
  ['Subscriptions', 'Digital subscriptions', 'Card', 42, 20],
  ['Shopping', 'Home supplies', 'Card', 74, 22],
  ['Savings & Goals', 'Emergency fund transfer', 'Bank Transfer', 600, 25],
  ['Other', 'Household miscellaneous', 'Cash', 36, 27],
];
for (let monthIndex = 0; monthIndex < 8; monthIndex++) {
  samples.push([dateAt(2026, monthIndex, 1), 'Monthly salary', 'Income', 'Salary', 'Bank Transfer', 4800 + (monthIndex % 3) * 50, null, 'Synthetic sample']);
  if (monthIndex === 1 || monthIndex === 4 || monthIndex === 7) {
    samples.push([dateAt(2026, monthIndex, 14), 'Project milestone', 'Income', 'Freelance & Other Income', 'Bank Transfer', 450 + monthIndex * 25, null, 'Synthetic sample']);
  }
  for (const [category, description, method, baseAmount, day] of expensePlan) {
    const variation = ((monthIndex * 17 + day) % 5 - 2) * (category === 'Housing' || category === 'Savings & Goals' ? 0 : 7);
    samples.push([dateAt(2026, monthIndex, day), description, 'Expense', category, method, Math.max(10, baseAmount + variation), null, 'Synthetic sample']);
  }
}
transactions.getRange(`A7:H${6 + samples.length}`).values = samples;
transactions.getRange('G7').formulas = [['=IF(A7="","",EOMONTH(A7,0))']];
transactions.getRange(`G7:G${transactionLastRow}`).fillDown();
transactions.getRange('I7').formulas = [[`=IF(A7="","",IF(OR(NOT(ISNUMBER(A7)),NOT(OR(C7="Income",C7="Expense")),COUNTIFS('Categories'!$A$7:$A$18,D7,'Categories'!$C$7:$C$18,C7)=0,NOT(ISNUMBER(F7)),F7<=0),"REVIEW: invalid transaction",""))`]];
transactions.getRange(`I7:I${transactionLastRow}`).fillDown();
transactions.getRange(`A7:A${transactionLastRow}`).format.numberFormat = 'yyyy-mm-dd';
transactions.getRange(`F7:F${transactionLastRow}`).format.numberFormat = '$#,##0.00';
transactions.getRange(`G7:G${transactionLastRow}`).format.numberFormat = 'mmm yyyy';
transactions.getRange(`A7:I${6 + samples.length}`).format.borders = { preset: 'insideHorizontal', style: 'thin', color: palette.line };
transactions.getRange(`F7:F${transactionLastRow}`).format.horizontalAlignment = 'right';
transactions.getRange(`A7:I${transactionLastRow}`).format.verticalAlignment = 'center';
transactions.getRange(`A7:I${transactionLastRow}`).format.rowHeight = 20;
transactions.getRange(`C7:C${transactionLastRow}`).dataValidation = { rule: { type: 'list', values: ['Income', 'Expense'] } };
transactions.getRange(`D7:D${transactionLastRow}`).dataValidation = { rule: { type: 'list', formula1: "'Categories'!$A$7:$A$18" } };
transactions.getRange(`E7:E${transactionLastRow}`).dataValidation = { rule: { type: 'list', values: ['Card', 'Bank Transfer', 'Cash', 'Other'] } };
transactions.getRange(`I7:I${transactionLastRow}`).conditionalFormats.add('notContainsBlanks', { format: { fill: palette.redSoft, font: { color: palette.red, bold: true } } });
transactions.getRange(`A1:A${transactionLastRow}`).format.columnWidth = 13;
transactions.getRange(`B1:B${transactionLastRow}`).format.columnWidth = 24;
transactions.getRange(`C1:C${transactionLastRow}`).format.columnWidth = 12;
transactions.getRange(`D1:D${transactionLastRow}`).format.columnWidth = 22;
transactions.getRange(`E1:E${transactionLastRow}`).format.columnWidth = 18;
transactions.getRange(`F1:F${transactionLastRow}`).format.columnWidth = 14;
transactions.getRange(`G1:G${transactionLastRow}`).format.columnWidth = 14;
transactions.getRange(`H1:H${transactionLastRow}`).format.columnWidth = 20;
transactions.getRange(`I1:I${transactionLastRow}`).format.columnWidth = 28;
transactions.freezePanes.freezeRows(6);
transactions.tables.add(`A6:I${6 + samples.length}`, true, 'TransactionsTable').style = 'TableStyleMedium2';

// Monthly summary is auditable and drives the dashboard trend chart.
title(monthly, 'A1:F1', 'Budget & Expense Tracker | Monthly Summary');
monthly.mergeCells('A3:F3');
monthly.getRange('A3:F3').values = [['Monthly figures update from the Transactions tab. Budget is the total of expense-category targets in Categories.']];
monthly.getRange('A3:F3').format = { fill: palette.cream, font: { color: palette.text, italic: true }, wrapText: true, verticalAlignment: 'center' };
monthly.getRange('A3:F3').format.rowHeight = 30;
monthly.getRange('A6:F6').values = [['Month', 'Income', 'Expenses', 'Net Cash Flow', 'Expense Budget', 'Budget Variance']];
header(monthly, 'A6:F6');
monthly.getRange('A4').values = [['End month (optional)']];
monthly.getRange('B4').format = { fill: palette.cream, numberFormat: 'mmm yyyy' };
monthly.mergeCells('C4:F4');
monthly.getRange('C4').values = [['Blank = latest date; shows 12 months ending in the selected month.']];
monthly.getRange('C4:F4').format = { wrapText: true, font: { color: palette.muted } };
monthly.getRange('A4:F4').format.rowHeight = 32;
for (let i = 0; i < 12; i++) monthly.getRange(`A${7 + i}`).formulas = [[`=IF(AND($B$4="",COUNT('Transactions'!$A$7:$A$${transactionLastRow})=0),"",EOMONTH(IF($B$4="",MAX('Transactions'!$A$7:$A$${transactionLastRow}),$B$4),${i - 11}))`]];
monthly.getRange('A7:A18').format.numberFormat = 'mmm yyyy';
monthly.getRange('B7').formulas = [[`=SUMIFS('Transactions'!$F$7:$F$${transactionLastRow},'Transactions'!$C$7:$C$${transactionLastRow},"Income",'Transactions'!$G$7:$G$${transactionLastRow},A7)`, `=SUMIFS('Transactions'!$F$7:$F$${transactionLastRow},'Transactions'!$C$7:$C$${transactionLastRow},"Expense",'Transactions'!$G$7:$G$${transactionLastRow},A7)`, '=B7-C7', "=SUMIFS('Categories'!$B$7:$B$18,'Categories'!$C$7:$C$18,\"Expense\")", '=E7-C7']];
monthly.getRange('B7:F7').formulas = [monthly.getRange('B7:F7').formulas[0].map(f => `=IF(A7="","",${f.slice(1)})`)];
monthly.getRange('B7:F18').fillDown();
monthly.getRange('B7:F18').format.numberFormat = '$#,##0';
monthly.getRange('A7:F18').format.borders = { preset: 'insideHorizontal', style: 'thin', color: palette.line };
monthly.getRange('A7:F18').format.rowHeight = 22;
monthly.getRange('A1:A18').format.columnWidth = 15;
monthly.getRange('B1:F18').format.columnWidth = 17;
monthly.getRange('F7:F18').conditionalFormats.add('cellIs', { operator: 'lessThan', formula: 0, format: { fill: palette.redSoft, font: { color: palette.red } } });
// Text month labels prevent spreadsheet viewers from rendering chart x-axes as serial dates.
monthly.getRange('H6:J6').values = [['Month Label', 'Income', 'Expenses']];
header(monthly, 'H6:J6');
monthly.getRange('H7').formulas = [['=IF(A7="","",TEXT(A7,"mmm yyyy"))', '=IF(A7="","",B7)', '=IF(A7="","",C7)']];
monthly.getRange('H7:J18').fillDown();
monthly.getRange('I7:J18').format.numberFormat = '$#,##0';
monthly.getRange('H1:H18').format.columnWidth = 15;
monthly.getRange('I1:J18').format.columnWidth = 14;
monthly.freezePanes.freezeRows(6);

// Dashboard: top-level KPIs, category budget comparison, and two formula-backed charts.
title(dashboard, 'A1:H1', 'Budget & Expense Tracker | Dashboard');
dashboard.getRange('A3').values = [['Dashboard month']];
dashboard.getRange('A3').format = { fill: palette.sky, font: { bold: true, color: palette.navy }, horizontalAlignment: 'center' };
dashboard.getRange('B3').formulas = [[`=IF(COUNT('Transactions'!$A$7:$A$${transactionLastRow})=0,"",EOMONTH(MAX('Transactions'!$A$7:$A$${transactionLastRow}),0))`]];
dashboard.getRange('B3').format = { fill: palette.cream, font: { bold: true, color: palette.navy }, horizontalAlignment: 'center', numberFormat: 'mmm yyyy', borders: { preset: 'outside', style: 'thin', color: palette.line } };
dashboard.mergeCells('D3:H3');
dashboard.getRange('D3:H3').values = [['To review another month, replace the formula in B3 with that month’s final date.']];
dashboard.getRange('D3:H3').format = { font: { color: palette.muted, italic: true }, verticalAlignment: 'center' };
card(dashboard, 'A5:B5', 'A6:B7', 'INCOME', `=SUMIFS('Transactions'!$F$7:$F$${transactionLastRow},'Transactions'!$C$7:$C$${transactionLastRow},"Income",'Transactions'!$G$7:$G$${transactionLastRow},$B$3)`, palette.mint);
card(dashboard, 'C5:D5', 'C6:D7', 'EXPENSES', `=SUMIFS('Transactions'!$F$7:$F$${transactionLastRow},'Transactions'!$C$7:$C$${transactionLastRow},"Expense",'Transactions'!$G$7:$G$${transactionLastRow},$B$3)`, palette.redSoft);
card(dashboard, 'E5:F5', 'E6:F7', 'NET CASH FLOW', '=A6-C6', palette.sky);
card(dashboard, 'G5:H5', 'G6:H7', 'INCOME LEFT', '=IF(A6=0,"No income",E6/A6)', palette.cream);
dashboard.getRange('G6:H7').format.numberFormat = '0.0%';
section(dashboard, 'A10:E10', 'Budget vs. Actual Spending');
dashboard.getRange('A11:E11').values = [['Category', 'Monthly Budget', 'Actual Spending', 'Variance', 'Used']];
header(dashboard, 'A11:E11');
dashboard.getRange('A12').formulas = [["='Categories'!A7"]];
dashboard.getRange('A12:A21').fillDown();
dashboard.getRange('B12').formulas = [["='Categories'!B7"]];
dashboard.getRange('B12:B21').fillDown();
dashboard.getRange('C12').formulas = [[`=SUMIFS('Transactions'!$F$7:$F$${transactionLastRow},'Transactions'!$C$7:$C$${transactionLastRow},"Expense",'Transactions'!$D$7:$D$${transactionLastRow},A12,'Transactions'!$G$7:$G$${transactionLastRow},$B$3)`]];
dashboard.getRange('C12:C21').fillDown();
dashboard.getRange('D12').formulas = [['=B12-C12']];
dashboard.getRange('D12:D21').fillDown();
dashboard.getRange('E12').formulas = [['=IF(B12=0,IF(C12=0,0,"No budget"),C12/B12)']];
dashboard.getRange('E12:E21').fillDown();
dashboard.getRange('B12:D21').format.numberFormat = '$#,##0';
dashboard.getRange('E12:E21').format.numberFormat = '0.0%';
dashboard.getRange('A12:E21').format.borders = { preset: 'insideHorizontal', style: 'thin', color: palette.line };
dashboard.getRange('A12:E21').format.rowHeight = 21;
dashboard.getRange('D12:D21').conditionalFormats.add('cellIs', { operator: 'lessThan', formula: 0, format: { fill: palette.redSoft, font: { color: palette.red, bold: true } } });
dashboard.getRange('E12:E21').conditionalFormats.add('cellIs', { operator: 'greaterThan', formula: 1, format: { fill: palette.redSoft, font: { color: palette.red, bold: true } } });
dashboard.getRange('A1:A21').format.columnWidth = 23;
dashboard.getRange('B1:D21').format.columnWidth = 15;
dashboard.getRange('E1:E21').format.columnWidth = 11;
dashboard.getRange('F1:H21').format.columnWidth = 14;
dashboard.freezePanes.freezeRows(3);

// Charts point directly to formula-driven summary cells, so no copied values are used.
const mixChart = dashboard.charts.add('doughnut', { chartType: 'doughnut', title: 'Expense Mix by Category', hasLegend: true });
const mixSeries = mixChart.series.add('Actual Spending');
mixSeries.categoryFormula = "'Dashboard'!$A$12:$A$21";
mixSeries.formula = "'Dashboard'!$C$12:$C$21";
mixChart.setPosition('G10', 'N24');
const trendChart = dashboard.charts.add('line', monthly.getRange('H6:J18'));
trendChart.title = 'Monthly Income vs. Expenses';
trendChart.hasLegend = true;
trendChart.xAxis = { axisType: 'textAxis' };
trendChart.yAxis = { numberFormatCode: '$#,##0' };
trendChart.setPosition('A24', 'H39');

// Plain-language setup instructions.
title(instructions, 'A1:F1', 'Budget & Expense Tracker | Start Here');
instructions.mergeCells('A3:F3');
instructions.getRange('A3:F3').values = [['This workbook contains synthetic demonstration data only. Replace it with your own entries when you are ready to use the tracker.']];
instructions.getRange('A3:F3').format = { fill: palette.cream, font: { bold: true, color: palette.navy }, wrapText: true, verticalAlignment: 'center' };
instructions.getRange('A3:F3').format.rowHeight = 32;
instructions.getRange('A6:B6').values = [['Step', 'What to do']];
header(instructions, 'A6:B6');
instructions.getRange('A7:B12').values = [
  [1, 'Open Categories and edit the monthly budget amounts in column B. Keep category names consistent.'],
  [2, 'Add one transaction per row in Transactions. Use positive amounts, select Income or Expense with a category of the same type, and resolve every Entry QA REVIEW flag.'],
  [3, 'Open Dashboard to see income, expenses, cash flow, category variance, and charts update automatically.'],
  [4, 'Dashboard!B3 selects its KPI month. Monthly Summary!B4 independently selects the end of the 12-month chart window; leave B4 blank for the latest date.'],
  [5, 'Optional: paste budget_tracker_script.gs into Extensions > Apps Script, save, and reload to enable quick transaction entry.'],
  [6, 'The sample rows are synthetic. Clear or replace them before entering your own information.'],
];
instructions.getRange('A7:A12').format = { horizontalAlignment: 'center', font: { bold: true, color: palette.teal } };
instructions.getRange('A7:B12').format = { wrapText: true, verticalAlignment: 'center', borders: { preset: 'insideHorizontal', style: 'thin', color: palette.line } };
instructions.getRange('A7:B12').format.rowHeight = 34;
instructions.getRange('A1:A12').format.columnWidth = 10;
instructions.getRange('B1:B12').format.columnWidth = 92;
instructions.mergeCells('A15:F15');
instructions.getRange('A15:F15').values = [['Template scope: personal organization and budgeting only; not financial, investment, tax, or legal advice.']];
instructions.getRange('A15:F15').format = { fill: palette.redSoft, font: { color: palette.red, italic: true }, horizontalAlignment: 'center' };

await fs.mkdir(outDir, { recursive: true });
const xlsx = await SpreadsheetFile.exportXlsx(workbook);
await xlsx.save(outputPath);

// Compact verification inside the authoring run.
const check = await workbook.inspect({ kind: 'table', range: 'Dashboard!A1:E21', include: 'values,formulas', tableMaxRows: 21, tableMaxCols: 5 });
const errors = await workbook.inspect({ kind: 'match', searchTerm: '#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A', options: { useRegex: true, maxResults: 100 }, summary: 'formula error scan' });
console.log(check.ndjson);
console.log(errors.ndjson);
for (const [sheetName, range] of [['Dashboard', 'A1:N39'], ['Transactions', 'A1:I28'], ['Categories', 'A1:D18'], ['Monthly Summary', 'A1:F18'], ['Instructions', 'A1:F15']]) {
  const preview = await workbook.render({ sheetName, range, scale: 1, format: 'png' });
  await fs.writeFile(`${outDir}/preview_${sheetName.replace(/ /g, '_')}.png`, new Uint8Array(await preview.arrayBuffer()));
}
