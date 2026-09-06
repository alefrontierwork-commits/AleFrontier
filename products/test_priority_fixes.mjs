import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';
import vm from 'node:vm';
import { FileBlob, SpreadsheetFile } from '@oai/artifact-tool';

const root = process.env.ALEFRONTIER_PRODUCTS || path.resolve('products');
const script = async (file, globals = {}) => {
  const context = vm.createContext(globals);
  vm.runInContext(await fs.readFile(path.join(root, file), 'utf8'), context);
  return context;
};

test('cleaning preserves partial rows and prototype-like IDs, with row reconciliation', async () => {
  const row = id => [id, '', '', 'buyer@example.test', '', 'Item', 1, 10, 'USD', 'Paid'];
  const rows = [row(''), row('constructor'), row('__proto__'), row('toString'), row('constructor'), Array(10).fill('')];
  const writes = {};
  const output = name => ({getLastRow: () => 1, getMaxRows: () => 100,
    getRange: () => ({clearContent() {}, setValues(v) { writes[name] = v; }})});
  const ss = {getSheetByName: name => name === 'Input'
    ? {getLastRow: () => rows.length + 1, getRange: () => ({getValues: () => rows})}
    : name === 'Settings' ? null : output(name)};
  const s = await script('01-data-cleaning-toolkit/cleaning_script.gs', {
    SpreadsheetApp: {getActiveSpreadsheet: () => ss, getUi: () => ({alert() {}})},
  });
  s.runCleaning();
  assert.equal(writes.Cleaned?.length, 4);
  const counts = Object.fromEntries(writes['Change Log']);
  assert.equal(counts['Duplicate IDs removed'], 1);
  assert.equal(counts['Blank rows skipped'], 1);
  assert.equal(counts['Rows processed'], counts['Rows kept'] + counts['Duplicate IDs removed'] + counts['Blank rows skipped']);
});

async function enterTransaction(occupied, cancelAt = -1) {
  const writes = [], alerts = [];
  const entries = Array.from({length: 999}, (_, i) => occupied(i));
  const answers = ['2027-01-12', 'Lunch', 'Expense', 'Other', 'Cash', '25', ''];
  let promptIndex = 0;
  const ui = {ButtonSet: {OK_CANCEL: 1}, Button: {OK: 'OK'},
    prompt: () => {const i = promptIndex++; return {getSelectedButton: () => i === cancelAt ? 'CANCEL' : 'OK', getResponseText: () => answers[i]};},
    alert: message => alerts.push(message)};
  const transactions = {getRange: (row, column, count, width) => {
    assert.notEqual(row, 'A:A', 'Must search input values, not the end of the whole column');
    return {getValues: () => entries, setValues(v) {writes.push({row, column, width, values: v});}, setNumberFormat() {}};
  }};
  const ss = {getSheetByName: name => name === 'Transactions' ? transactions : {
    getLastRow: () => 18, getRange: () => ({getDisplayValues: () => [['Other']]})}, toast() {}};
  const s = await script('02-budget-tracker/budget_tracker_script.gs', {
    SpreadsheetApp: {getUi: () => ui, getActiveSpreadsheet: () => ss, flush() {}},
  });
  s.addTransaction();
  return {writes, alerts};
}

test('budget entry uses first entirely empty input row, skipping partial rows and formulas', async () => {
  const r = await enterTransaction(i => i === 0 ? ['', 'partial', '', '', '', '', '=month', ''] : ['', '', '', '', '', '', '=month', '']);
  assert.equal(r.writes[0].row, 8);
  assert.equal(r.writes[0].values[0][5], 25);
});
test('budget entry reaches final prepared row and blocks overflow without writing', async () => {
  const full = () => ['2027-01-01', 'filled', 'Expense', 'Other', 'Cash', 1, '', ''];
  const last = await enterTransaction(i => i === 998 ? ['', '', '', '', '', '', '=month', ''] : full());
  assert.equal(last.writes[0].row, 1005);
  const overflow = await enterTransaction(full);
  assert.equal(overflow.writes.length, 0);
  assert.ok(overflow.alerts.some(s => /full|capacity/i.test(s)));
});
test('cancelled budget entry does not write', async () => {
  const r = await enterTransaction(() => Array(8).fill(''), 2);
  assert.equal(r.writes.length, 0);
});

const serial = (y, m, d) => (Date.UTC(y, m - 1, d) - Date.UTC(1899, 11, 30)) / 86400000;
const open = file => FileBlob.load(path.join(root, file)).then(b => SpreadsheetFile.importXlsx(b));
const value = (s, address) => s.getRange(address).values[0][0];

for (const [folder, file, inputName, end, dateCol] of [
  ['02-budget-tracker', 'budget_expense_tracker.xlsx', 'Transactions', 1005, 'A'],
  ['03-ecommerce-dashboard', 'ecommerce_order_inventory_dashboard.xlsx', 'Orders', 506, 'B'],
]) {
  test(`${folder}: monthly summary follows new years and month-end timestamps`, async () => {
    const wb = await open(`${folder}/${file}`);
    const input = wb.worksheets.getItem(inputName), monthly = wb.worksheets.getItem('Monthly Summary');
    input.getRange(`A7:${inputName === 'Orders' ? 'H' : 'F'}${end}`).clear({applyTo: 'contents'});
    if (inputName === 'Orders') input.getRange('A7:H8').values = [
      ['NEW-1', serial(2027, 12, 31) + 0.5, 'Shop', 'SKU', 'Item', 'Paid', 1, 25],
      ['NEW-2', serial(2028, 1, 31) + 0.5, 'Shop', 'SKU', 'Item', 'Paid', 2, 25],
    ];
    else input.getRange('A7:F8').values = [
      [serial(2027, 12, 31) + 0.5, 'One', 'Income', 'Salary', 'Cash', 25],
      [serial(2028, 1, 31) + 0.5, 'Two', 'Income', 'Salary', 'Cash', 50],
    ];
    const dates = monthly.getRange('A7:A18').values.flat();
    assert.ok(dates.includes(serial(2028, 1, 31)), JSON.stringify(dates));
    const latest = dates.indexOf(serial(2028, 1, 31)) + 7;
    assert.equal(value(monthly, `B${latest}`), 50);
    const prior = dates.indexOf(serial(2027, 12, 31)) + 7;
    assert.equal(value(monthly, `B${prior}`), 25);
    monthly.getRange('B4').values = [[serial(2027, 12, 15)]];
    assert.equal(value(monthly, 'A18'), serial(2027, 12, 31));
    input.getRange(`A7:${inputName === 'Orders' ? 'H' : 'F'}${end}`).clear({applyTo: 'contents'});
    monthly.getRange('B4').clear({applyTo: 'contents'});
    assert.equal(value(monthly, 'A18'), '');
  });
}

test('ecommerce: missing IDs are visible, excluded from sales and dashboard warns', async () => {
  const wb = await open('03-ecommerce-dashboard/ecommerce_order_inventory_dashboard.xlsx');
  const orders = wb.worksheets.getItem('Orders'), dash = wb.worksheets.getItem('Dashboard');
  orders.getRange('A7:H506').clear({applyTo: 'contents'});
  orders.getRange('A7:H7').values = [['', serial(2028, 1, 1), 'Shop', 'SKU', 'Item', 'Paid', 1, 100]];
  assert.match(String(value(orders, 'K7')), /missing OrderID/);
  assert.equal(value(orders, 'I7'), 0);
  assert.equal(value(orders, 'J7'), 0);
  assert.match(String(value(dash, 'A8')), /REVIEW/);
  orders.getRange('A7').values = [['VALID-1']];
  assert.equal(value(orders, 'K7'), '');
  assert.equal(value(orders, 'I7'), 100);
  assert.equal(value(dash, 'A6'), 100);
  assert.equal(value(dash, 'C6'), 1);
  for (const [cell, bad, expected, restored] of [
    ['A7', '   ', /missing OrderID/, 'VALID-1'],
    ['B7', 'not-a-date', /invalid OrderDate/, serial(2028, 1, 1)],
    ['F7', 'Unknown', /invalid status/, 'Paid'],
    ['G7', -1, /invalid quantity/, 1],
    ['H7', -5, /invalid UnitPrice/, 100],
  ]) {
    orders.getRange(cell).values = [[bad]];
    assert.match(String(value(orders, 'K7')), expected);
    assert.equal(value(dash, 'A6'), 0);
    assert.equal(value(dash, 'C6'), 0);
    orders.getRange(cell).values = [[restored]];
  }
  orders.getRange('A506:H506').values = [['VALID-1', serial(2028, 1, 1), 'Shop', 'SKU', 'Item', 'Paid', 1, 100]];
  assert.match(String(value(orders, 'K506')), /identical order lines/);
  assert.equal(value(dash, 'A6'), 0);
  orders.getRange('A506').values = [['LAST-ROW']];
  assert.equal(value(dash, 'A6'), 200);
  assert.equal(value(dash, 'C6'), 2);
  orders.getRange('A506:H506').clear({applyTo: 'contents'});
  orders.getRange('A7:H7').clear({applyTo: 'contents'});
  assert.equal(value(orders, 'K7'), '');
  assert.equal(value(dash, 'A6'), 0);
});

test('saved sample KPIs and monthly totals reconcile', async () => {
  for (const [file, expected] of [
    ['02-budget-tracker/budget_expense_tracker.xlsx', [5475, 3223, 2252]],
    ['03-ecommerce-dashboard/ecommerce_order_inventory_dashboard.xlsx', [467, 7, 18]],
  ]) {
    const w = await open(file), d = w.worksheets.getItem('Dashboard');
    assert.deepEqual(['A6', 'C6', 'E6'].map(c => value(d, c)), expected);
    if (file.startsWith('03')) {
      const m = w.worksheets.getItem('Monthly Summary');
      m.getRange('B20:D20').formulas = [['=SUM(B7:B18)', '=SUM(C7:C18)', '=SUM(D7:D18)']];
      assert.deepEqual(['B20', 'C20', 'D20'].map(c => value(m, c)), expected);
      assert.match(String(value(d, 'A8')), /2 order lines/);
    }
  }
});
