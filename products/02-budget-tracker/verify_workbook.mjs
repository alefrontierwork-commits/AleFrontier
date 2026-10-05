import fs from 'node:fs/promises';
import path from 'node:path';
import { FileBlob, SpreadsheetFile } from '@oai/artifact-tool';

const root = path.resolve(import.meta.dirname);
const workbookPath = path.join(root, 'budget_expense_tracker.xlsx');
const previewDir = path.join(root, '.verification-preview');
const expectedSheets = ['Dashboard', 'Transactions', 'Categories', 'Monthly Summary', 'Instructions'];

const source = await FileBlob.load(workbookPath);
const workbook = await SpreadsheetFile.importXlsx(source);
const sheets = await workbook.inspect({ kind: 'sheet', include: 'id,name', maxChars: 2000 });
const sheetNames = [...sheets.ndjson.matchAll(/"name":"([^"]+)"/g)].map((match) => match[1]);

if (JSON.stringify(sheetNames) !== JSON.stringify(expectedSheets)) {
  throw new Error(`Unexpected worksheet order: ${JSON.stringify(sheetNames)}`);
}

const transactions = workbook.worksheets.getItem('Transactions');
const dates = (await transactions.getRange('A7:A1005').values).flat();
const populatedRows = dates.filter((value) => value !== null && value !== '').length;
if (populatedRows !== 99) {
  throw new Error(`Expected 99 synthetic transaction rows, found ${populatedRows}`);
}

const dashboard = workbook.worksheets.getItem('Dashboard');
const formulas = await dashboard.getRange('A3:G6').formulas;
const values = await dashboard.getRange('A6:G6').values;
const expectedFormulas = {
  B3: '=IF(COUNT(\'Transactions\'!$A$7:$A$1005)=0,"",EOMONTH(MAX(\'Transactions\'!$A$7:$A$1005),0))',
  A6: '=SUMIFS(\'Transactions\'!$F$7:$F$1005,\'Transactions\'!$C$7:$C$1005,"Income",\'Transactions\'!$G$7:$G$1005,$B$3)',
  C6: '=SUMIFS(\'Transactions\'!$F$7:$F$1005,\'Transactions\'!$C$7:$C$1005,"Expense",\'Transactions\'!$G$7:$G$1005,$B$3)',
  E6: '=A6-C6',
  G6: '=IF(A6=0,"No income",E6/A6)',
};
const observedFormulas = {
  B3: formulas[0][1],
  A6: formulas[3][0],
  C6: formulas[3][2],
  E6: formulas[3][4],
  G6: formulas[3][6],
};
for (const [cell, formula] of Object.entries(expectedFormulas)) {
  if (observedFormulas[cell] !== formula) {
    throw new Error(`${cell} formula mismatch: ${observedFormulas[cell]}`);
  }
}

const [income, , expenses, , netCashFlow, , savingsRate] = values[0];
if (income !== 5475 || expenses !== 3223 || netCashFlow !== 2252 || Math.abs(savingsRate - (2252 / 5475)) > 1e-12) {
  throw new Error(`Dashboard output mismatch: ${JSON.stringify({ income, expenses, netCashFlow, savingsRate })}`);
}

const formulaErrors = await workbook.inspect({
  kind: 'match',
  searchTerm: '#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A',
  options: { useRegex: true, maxResults: 300 },
  summary: 'budget tracker formula error scan',
  maxChars: 2000,
});
if (/"address"/.test(formulaErrors.ndjson)) {
  throw new Error(`Formula errors found: ${formulaErrors.ndjson}`);
}

await fs.rm(previewDir, { recursive: true, force: true });
await fs.mkdir(previewDir, { recursive: true });
for (const sheetName of expectedSheets) {
  const preview = await workbook.render({ sheetName, autoCrop: 'all', scale: 1, format: 'png' });
  await fs.writeFile(path.join(previewDir, `${sheetName.replaceAll(' ', '_')}.png`), new Uint8Array(await preview.arrayBuffer()));
}

console.log(JSON.stringify({
  status: 'PASS',
  workbook: workbookPath,
  sheets: sheetNames,
  syntheticTransactionRows: populatedRows,
  dashboard: { income, expenses, netCashFlow, savingsRate },
  formulaErrorMatches: 0,
  previewDir,
}));
