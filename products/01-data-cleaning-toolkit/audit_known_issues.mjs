// Diagnostic observations, not release acceptance tests. Uses synthetic rows only.
import { readFileSync } from 'node:fs';
import vm from 'node:vm';

const source = readFileSync(new URL('./cleaning_script.gs', import.meta.url), 'utf8');
function observe(rows) {
  const writes = {};
  const sheet = (name) => ({
    getLastRow: () => name === 'Input' ? rows.length + 1 : 1,
    getMaxRows: () => 2000,
    getRange: () => ({
      getValues: () => rows,
      getValue: () => 'REVIEW',
      clearContent: () => {},
      setValues: (values) => { writes[name] = values; },
    }),
  });
  const context = {
    SpreadsheetApp: {
      getActiveSpreadsheet: () => ({ getSheetByName: sheet }),
      getUi: () => ({ alert: () => {} }),
    },
    Session: { getScriptTimeZone: () => 'UTC' },
    Utilities: { formatDate: (date) => [date.getFullYear(),
      String(date.getMonth() + 1).padStart(2, '0'),
      String(date.getDate()).padStart(2, '0')].join('-') },
  };
  vm.createContext(context);
  vm.runInContext(source, context);
  context.runCleaning();
  return { kept: writes.Cleaned?.length ?? 0,
    summary: Object.fromEntries(writes['Change Log'].filter(([key]) => key !== 'Run at')) };
}
const row = (id, name = 'Synthetic Example') =>
  [id, '2026-09-05', name, 'sample@example.invalid', '', 'Test', 1, 10, 'USD', 'Completed'];
const cases = [
  ['TK-001', 'Nonblank row with blank ID and name', [row('', '')], 1],
  ['TK-002', 'Distinct prototype property IDs',
    [row('constructor'), row('toString'), row('__proto__')], 3],
  ['TK-003', 'One data row plus two formula-only blank rows',
    [row('SYN-001'), Array(10).fill(''), Array(10).fill('')], 1],
];
for (const [id, description, rows, expectedKept] of cases) {
  console.log(JSON.stringify({ id, description, expectedKept, observed: observe(rows) }));
}
console.log('Diagnostic completed; exit 0 means observations collected, not defects fixed.');
