// cleaning_script.gs의 normalizeDate()를 실제 소스 그대로 로드해서 검증한다.
// GAS 전역(Utilities, Session)만 로컬 시간 기준으로 최소 스텁 처리한다 —
// 이렇게 해야 별도로 복사한 로직이 아니라 실제 배포되는 .gs 파일을 테스트한다.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
import vm from 'node:vm';

const scriptPath = path.join(path.dirname(fileURLToPath(import.meta.url)), 'cleaning_script.gs');
const source = readFileSync(scriptPath, 'utf8');

function loadSandbox() {
  const sandbox = {
    Utilities: {
      formatDate(date) {
        const y = date.getFullYear();
        const m = String(date.getMonth() + 1).padStart(2, '0');
        const d = String(date.getDate()).padStart(2, '0');
        return `${y}-${m}-${d}`;
      },
    },
    Session: { getScriptTimeZone: () => 'UTC' },
  };
  vm.createContext(sandbox);
  vm.runInContext(source, sandbox, { filename: scriptPath });
  return sandbox;
}

const sandbox = loadSandbox();
const normalizeDate = sandbox.normalizeDate;
const normalizeDateDetailed = sandbox.normalizeDateDetailed;
const titleCaseName = sandbox.titleCaseName;

// Runs the real runCleaning() against mocked Input/Cleaned/Change Log sheets
// and returns what it wrote, so the end-to-end row transform (not just the
// helper functions in isolation) stays covered.
function runCleaningWithMockSheets(inputRows, outputMaxRows = 2, dateConvention = 'REVIEW') {
  function makeSheet(rows, maxRows = rows.length + 1) {
    let written = null;
    let currentMaxRows = maxRows;
    let insertedRows = 0;
    return {
      getLastRow: () => rows.length + 1,
      getMaxRows: () => currentMaxRows,
      insertRowsAfter: (afterPosition, howMany) => {
        assert.equal(afterPosition, currentMaxRows);
        currentMaxRows += howMany;
        insertedRows += howMany;
      },
      getRange: (startRow, startColumn, numRows, numColumns) => {
        if (startRow + numRows - 1 > currentMaxRows) throw new RangeError('rows are out of bounds');
        return {
        getValues: () => rows,
        clearContent: () => {},
        setValues: (v) => { written = v; },
        };
      },
      writtenValues: () => written,
      insertedRows: () => insertedRows,
    };
  }
  const inputSheet = makeSheet(inputRows);
  const cleanedSheet = makeSheet([], outputMaxRows);
  const logSheet = makeSheet([], outputMaxRows);
  const settingsSheet = {
    getRange: (address) => {
      assert.equal(address, 'B3');
      return { getValue: () => dateConvention };
    },
  };
  const runSandbox = {
    SpreadsheetApp: {
      getActiveSpreadsheet: () => ({
        getSheetByName: (name) => ({ Input: inputSheet, Settings: settingsSheet, Cleaned: cleanedSheet, 'Change Log': logSheet }[name]),
      }),
      getUi: () => ({ alert: () => {}, createMenu: () => ({ addItem: () => ({ addToUi: () => {} }) }) }),
    },
    Utilities: {
      formatDate(date) {
        const y = date.getFullYear();
        const m = String(date.getMonth() + 1).padStart(2, '0');
        const d = String(date.getDate()).padStart(2, '0');
        return `${y}-${m}-${d}`;
      },
    },
    Session: { getScriptTimeZone: () => 'UTC' },
  };
  vm.createContext(runSandbox);
  vm.runInContext(source, runSandbox, { filename: scriptPath });
  runSandbox.runCleaning();
  // JSON round-trip strips the vm context's realm identity so arrays compare
  // structurally against plain Node arrays instead of failing deepEqual on
  // cross-realm prototypes.
  return {
    cleaned: JSON.parse(JSON.stringify(cleanedSheet.writtenValues())),
    log: JSON.parse(JSON.stringify(logSheet.writtenValues())),
    cleanedInsertedRows: cleanedSheet.insertedRows(),
  };
}

test('dot separator parses as DD.MM.YYYY (European) and does not roll over the year', () => {
  assert.equal(normalizeDate('13.01.2026'), '2026-01-13');
});

test('REVIEW accepts the only calendar-valid slash interpretation', () => {
  assert.equal(normalizeDate('01/13/2026'), '2026-01-13');
});

test('REVIEW accepts DD/MM when MM/DD is calendar-invalid', () => {
  assert.equal(normalizeDate('13/01/2026'), '2026-01-13');
});

test('REVIEW accepts MM/DD when DD/MM is calendar-invalid', () => {
  assert.equal(normalizeDate('12/31/2025'), '2025-12-31');
});

test('ISO YYYY-MM-DD passes through unchanged', () => {
  assert.equal(normalizeDate('2026-01-13'), '2026-01-13');
});

test('D-Mon-YY text format still parses via the native fallback', () => {
  assert.equal(normalizeDate('5-Jan-26'), '2026-01-05');
});

test('two-digit year normalizes into the 2000s', () => {
  assert.equal(normalizeDate('1.1.26'), '2026-01-01');
});

test('impossible day-of-month (Feb 31) is rejected instead of rolling into March', () => {
  assert.equal(normalizeDate('31.02.2026'), null);
});

test('Feb 29 on a non-leap year is rejected instead of rolling into March 1', () => {
  assert.equal(normalizeDate('02/29/2026'), null);
});

test('Feb 29 on a leap year is accepted', () => {
  assert.equal(normalizeDate('02/29/2024'), '2024-02-29');
});

test('invalid ISO month is rejected instead of rolling into the next year', () => {
  assert.equal(normalizeDate('2026-13-01'), null);
});

test('unparseable text returns null', () => {
  assert.equal(normalizeDate('not a date'), null);
});

test('a real Date object is formatted directly', () => {
  assert.equal(normalizeDate(new Date(2026, 0, 13)), '2026-01-13');
});

test('genuinely ambiguous slash date is rejected rather than assigned a default', () => {
  // Could mean Jan 9 (DD/MM) or Sep 1 (MM/DD); a self-serve product must not guess.
  const result = normalizeDateDetailed('09/01/2026');
  assert.equal(result.value, null);
  assert.equal(result.ambiguous, true);
});

test('MM/DD resolves an ambiguous slash date consistently', () => {
  const result = normalizeDateDetailed('09/01/2026', 'MM/DD');
  assert.equal(result.value, '2026-09-01');
  assert.equal(result.ambiguous, false);
});

test('DD/MM resolves an ambiguous slash date consistently', () => {
  const result = normalizeDateDetailed('09/01/2026', 'DD/MM');
  assert.equal(result.value, '2026-01-09');
  assert.equal(result.ambiguous, false);
});

test('an invalid convention falls back to REVIEW', () => {
  const result = normalizeDateDetailed('09/01/2026', 'unexpected');
  assert.equal(result.value, null);
  assert.equal(result.ambiguous, true);
});

test('unambiguous slash date (day > 12) is not flagged even though it was swapped', () => {
  const result = normalizeDateDetailed('13/01/2026');
  assert.equal(result.value, '2026-01-13');
  assert.equal(result.ambiguous, false);
});

test('dot-separated DD.MM.YYYY is not flagged (fixed convention, not a guess)', () => {
  const result = normalizeDateDetailed('13.01.2026');
  assert.equal(result.value, '2026-01-13');
  assert.equal(result.ambiguous, false);
});

test('same day and month number is not ambiguous', () => {
  const result = normalizeDateDetailed('05/05/2026');
  assert.equal(result.value, '2026-05-05');
  assert.equal(result.ambiguous, false);
});

test('ISO dates are never flagged as ambiguous', () => {
  const result = normalizeDateDetailed('2026-01-13');
  assert.equal(result.value, '2026-01-13');
  assert.equal(result.ambiguous, false);
});

test('unparseable dates are not flagged as ambiguous', () => {
  const result = normalizeDateDetailed('not a date');
  assert.equal(result.value, null);
  assert.equal(result.ambiguous, false);
});

test('titleCaseName capitalizes after an apostrophe (surname prefix)', () => {
  assert.equal(titleCaseName("david o'neil"), "David O'Neil");
});

test('titleCaseName capitalizes after a hyphen', () => {
  assert.equal(titleCaseName('mary-jane smith'), 'Mary-Jane Smith');
});

test('titleCaseName normalizes all-caps input', () => {
  assert.equal(titleCaseName("d'angelo, JEAN-PAUL"), "D'Angelo, Jean-Paul");
});

test('titleCaseName collapses repeated internal whitespace', () => {
  assert.equal(titleCaseName('  jane   doe '), 'Jane Doe');
});

test('blank OrderIDs are kept rather than treated as duplicate records', () => {
  const blankIdRows = [
    ['', '2026-01-01', 'First Buyer', 'first@example.com', '', 'Item A', 1, 10, 'USD', 'Completed'],
    ['', '2026-01-02', 'Second Buyer', 'second@example.com', '', 'Item B', 1, 10, 'USD', 'Completed'],
  ];
  const result = runCleaningWithMockSheets(blankIdRows);
  assert.equal(result.cleaned.length, 2);
  assert.equal(JSON.stringify(result.log.find((row) => row[0] === 'Duplicate IDs removed')), JSON.stringify(['Duplicate IDs removed', 0]));
  assert.equal(JSON.stringify(result.log.find((row) => row[0] === 'Rows with a missing OrderID (kept for review)')), JSON.stringify(['Rows with a missing OrderID (kept for review)', 2]));
});

test('nonblank row with missing OrderID and customer name is retained for review', () => {
  const rows = [
    ['', '2026-01-01', '', 'buyer@example.com', '', 'Item A', 1, 10, 'USD', 'Completed'],
    ['', '', '', '', '', '', '', '', '', ''],
  ];
  const result = runCleaningWithMockSheets(rows);
  const summary = Object.fromEntries(result.log);
  assert.equal(result.cleaned.length, 1);
  assert.equal(result.cleaned[0][3], 'buyer@example.com');
  assert.equal(summary['Rows with a missing OrderID (kept for review)'], 1);
  assert.equal(summary['Blank rows skipped'], 1);
});

test('prototype-like OrderIDs remain distinct records instead of inherited object keys', () => {
  const rows = ['constructor', 'toString', '__proto__'].map((id) => [
    id, '2026-01-01', 'Buyer', 'buyer@example.com', '', 'Item', 1, 10, 'USD', 'Completed',
  ]);
  const result = runCleaningWithMockSheets(rows);
  const summary = Object.fromEntries(result.log);
  assert.equal(result.cleaned.length, 3);
  assert.equal(summary['Duplicate IDs removed'], 0);
});

test('runCleaning end-to-end: normalizes rows and tallies the Change Log correctly', () => {
  const rows = [
    ['ORD-1', '13.01.2026', 'david o\'neil', '  John@Example.COM ', '010-1', 'Widget', 1, 10, 'USD', 'Completed'],
    ['ORD-2', '09/01/2026', 'mary-jane smith', 'mary@example.com', '010-2', 'Gadget', 2, 20, 'USD', 'Completed'],
    ['ORD-2', '09/01/2026', 'mary-jane smith', 'mary@example.com', '010-2', 'Gadget', 2, 20, 'USD', 'Completed'], // duplicate ID
    ['ORD-3', 'not a date', 'Jane Doe', '', '010-3', 'Cable', -1, 5, 'USD', 'Completed'], // missing email + neg qty
    ['', '', '', '', '', '', '', '', '', ''], // blank row, skipped
  ];

  const { cleaned, log } = runCleaningWithMockSheets(rows);

  assert.equal(JSON.stringify(cleaned[0]), JSON.stringify(['ORD-1', '2026-01-13', "David O'Neil", 'john@example.com', '010-1', 'Widget', 1, 10, 'USD', 'Completed', '']));
  assert.equal(JSON.stringify(cleaned[1]), JSON.stringify(['ORD-2', '09/01/2026', 'Mary-Jane Smith', 'mary@example.com', '010-2', 'Gadget', 2, 20, 'USD', 'Completed', 'Ambiguous numeric date — use YYYY-MM-DD']));
  assert.equal(JSON.stringify(cleaned[2]), JSON.stringify(['ORD-3', 'not a date', 'Jane Doe', '', '010-3', 'Cable', -1, 5, 'USD', 'Completed', 'Invalid or unsupported date — use YYYY-MM-DD']));
  assert.equal(cleaned.length, 3); // duplicate + blank row dropped

  const asObject = Object.fromEntries(log.map(([label, value]) => [label, value]));
  assert.equal(asObject['Rows processed'], 5); // raw row count from the sheet, blank row included
  assert.equal(asObject['Rows kept'], 3);
  assert.equal(asObject['Duplicate IDs removed'], 1);
  assert.equal(asObject['Missing name/email'], 1);
  assert.equal(asObject['Negative qty without Returned/Cancelled status'], 1);
  assert.equal(asObject['Dates that could not be parsed (kept as-is)'], 1);
  assert.equal(asObject['Ambiguous numeric dates kept as-is (use YYYY-MM-DD)'], 1);
});

test('runCleaning expands a small Cleaned tab before writing a larger result', () => {
  const rows = Array.from({ length: 8 }, (_, index) => [
    `ORD-${index + 1}`, '2026-01-01', 'Buyer', 'buyer@example.com', '', 'Item', 1, 10, 'USD', 'Completed',
  ]);
  const result = runCleaningWithMockSheets(rows, 2);
  assert.equal(result.cleaned.length, 8);
  assert.equal(result.cleanedInsertedRows, 7);
});

test('runCleaning applies the Settings date convention to every row', () => {
  const rows = [
    ['ORD-1', '09/01/2026', 'Buyer One', 'one@example.com', '', 'Item', 1, 10, 'USD', 'Completed'],
    ['ORD-2', '10/02/2026', 'Buyer Two', 'two@example.com', '', 'Item', 1, 10, 'USD', 'Completed'],
  ];
  const result = runCleaningWithMockSheets(rows, 2, 'DD/MM');
  assert.equal(result.cleaned[0][1], '2026-01-09');
  assert.equal(result.cleaned[1][1], '2026-02-10');
  assert.equal(result.cleaned[0][10], '');
  assert.equal(result.cleaned[1][10], '');
  assert.equal(Object.fromEntries(result.log)['Slash/dash date convention'], 'DD/MM');
});
