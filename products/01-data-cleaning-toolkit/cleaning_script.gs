// Data Cleaning Toolkit - Apps Script
// Paste this whole file into Extensions > Apps Script, then reload the sheet.

function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('Data Cleaning Toolkit')
    .addItem('Run Cleaning', 'runCleaning')
    .addToUi();
}

function runCleaning() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var input = ss.getSheetByName('Input');
  var cleaned = ss.getSheetByName('Cleaned');
  var log = ss.getSheetByName('Change Log');
  var dateConvention = getDateConvention(ss);

  var headers = ['OrderID', 'OrderDate', 'CustomerName', 'Email', 'Phone',
                 'Product', 'Quantity', 'UnitPrice', 'Currency', 'Status', 'Date Note'];
  var lastRow = input.getLastRow();
  if (lastRow < 2) {
    SpreadsheetApp.getUi().alert('No data found in Input (row 2 onward).');
    return;
  }
  var data = input.getRange(2, 1, lastRow - 1, 10).getValues();

  var seenIds = new Set();
  var blankRows = 0;
  var duplicates = 0, missingIds = 0, missingContact = 0, negQtyFlagged = 0, badDates = 0, ambiguousDates = 0;
  var out = [];

  data.forEach(function (row) {
    var id = row[0], dateRaw = row[1], name = row[2], email = row[3],
        phone = row[4], product = row[5], qty = row[6], price = row[7],
        currency = row[8], status = row[9];

    if (row.every(function (value) { return value === '' || value === null; })) {
      blankRows++;
      return;
    }

    var idKey = String(id).trim();
    if (idKey === '') {
      missingIds++;
    } else if (seenIds.has(idKey)) {
      duplicates++;
      return;
    } else {
      seenIds.add(idKey);
    }

    name = titleCaseName(name);
    product = String(product).trim();
    email = String(email).trim().toLowerCase();
    phone = String(phone).trim();
    if (email === '' || name === '') missingContact++;

    var dateResult = normalizeDateDetailed(dateRaw, dateConvention);
    var isoDate = dateResult.value;
    var dateNote = '';
    if (dateResult.ambiguous) {
      ambiguousDates++;
      isoDate = dateRaw; // never choose a day/month interpretation silently
      dateNote = 'Ambiguous numeric date — use YYYY-MM-DD';
    } else if (isoDate === null) {
      badDates++;
      isoDate = dateRaw; // keep original if unparseable
      dateNote = 'Invalid or unsupported date — use YYYY-MM-DD';
    }

    if (qty < 0 && status !== 'Returned' && status !== 'Cancelled') negQtyFlagged++;

    out.push([id, isoDate, name, email, phone, product, qty, price, currency, status, dateNote]);
  });

  clearAndWrite(cleaned, out, headers.length);

  var summary = [
    ['Rows processed', data.length],
    ['Rows kept', out.length],
    ['Blank rows skipped', blankRows],
    ['Duplicate IDs removed', duplicates],
    ['Rows with a missing OrderID (kept for review)', missingIds],
    ['Missing name/email', missingContact],
    ['Negative qty without Returned/Cancelled status', negQtyFlagged],
    ['Dates that could not be parsed (kept as-is)', badDates],
    ['Ambiguous numeric dates kept as-is (use YYYY-MM-DD)', ambiguousDates],
    ['Slash/dash date convention', dateConvention],
    ['Run at', new Date().toISOString()]
  ];
  clearAndWrite(log, summary, 2);

  SpreadsheetApp.getUi().alert('Done. See Cleaned and Change Log tabs.');
}

// Reads the buyer's one-time choice. Missing or invalid settings always fall
// back to REVIEW so the script never guesses a slash/dash date silently.
function getDateConvention(ss) {
  var settings = ss.getSheetByName('Settings');
  if (!settings) return 'REVIEW';
  var value = String(settings.getRange('B3').getValue()).trim().toUpperCase();
  return value === 'MM/DD' || value === 'DD/MM' ? value : 'REVIEW';
}

// Expands an output sheet before clearing or writing. This lets a buyer paste
// more input rows than the template initially contains without a range error.
function clearAndWrite(sheet, rows, width) {
  var rowsToClear = Math.max(sheet.getLastRow() - 1, rows.length);
  var requiredRows = rowsToClear + 1; // header row + output rows
  if (sheet.getMaxRows() < requiredRows) {
    sheet.insertRowsAfter(sheet.getMaxRows(), requiredRows - sheet.getMaxRows());
  }
  if (rowsToClear > 0) sheet.getRange(2, 1, rowsToClear, width).clearContent();
  if (rows.length > 0) sheet.getRange(2, 1, rows.length, width).setValues(rows);
}

// Title-cases a name, capitalizing after internal hyphens/apostrophes too
// (e.g. "mary-jane o'neil" -> "Mary-Jane O'Neil"), not just at word starts.
function titleCaseName(raw) {
  return String(raw).trim().replace(/\s+/g, ' ')
    .replace(/\w\S*/g, function (w) { return w[0].toUpperCase() + w.slice(1).toLowerCase(); })
    .replace(/([-'])([a-z])/g, function (_, sep, letter) { return sep + letter.toUpperCase(); });
}

// Thin wrapper kept for callers that only need the ISO string.
function normalizeDate(raw, convention) {
  return normalizeDateDetailed(raw, convention).value;
}

// Best-effort normalizer for the common messy formats: YYYY-MM-DD, MM/DD/YYYY,
// DD/MM/YYYY, D-Mon-YY, DD.MM.YYYY. Dot-separated dates always use DD.MM.YYYY.
// Slash/dash dates follow REVIEW, MM/DD, or DD/MM. REVIEW accepts a single
// calendar-valid reading but keeps two-valid-reading dates for manual review.
// Any
// combination that would silently roll over into a different day/month/year
// (e.g. 31.02.2026, or a bare "2026-13-01") is treated as unparseable rather
// than corrupted into a wrong date. Slash/dash pairs where both readings are
// calendar-valid (e.g. "09/01/2026") are genuinely ambiguous — `ambiguous`
// flags those so the caller can preserve the original value for correction.
function normalizeDateDetailed(raw, convention) {
  convention = String(convention || 'REVIEW').trim().toUpperCase();
  if (convention !== 'MM/DD' && convention !== 'DD/MM') convention = 'REVIEW';
  if (raw instanceof Date) {
    return { value: Utilities.formatDate(raw, Session.getScriptTimeZone(), 'yyyy-MM-dd'), ambiguous: false };
  }
  var s = String(raw).trim();

  // Handled explicitly (not via `new Date(s)`) because JS parses bare
  // "YYYY-MM-DD" strings as UTC midnight, which can shift a day in
  // non-UTC script timezones once formatted back to local calendar terms.
  var iso = s.match(/^(\d{4})-(\d{2})-(\d{2})$/);
  if (iso) {
    var isoCandidate = buildValidatedDate(Number(iso[1]), Number(iso[2]), Number(iso[3]));
    return {
      value: isoCandidate ? Utilities.formatDate(isoCandidate, Session.getScriptTimeZone(), 'yyyy-MM-dd') : null,
      ambiguous: false
    };
  }

  // Handled before the generic `new Date(s)` fallback below because V8 will
  // otherwise accept and silently roll over invalid numeric dates itself
  // (e.g. new Date("02/29/2026") silently becomes March 1).
  var m = s.match(/^(\d{1,2})([.\/-])(\d{1,2})\2(\d{2,4})$/);
  if (m) {
    var first = parseInt(m[1], 10), sep = m[2], second = parseInt(m[3], 10), yy = parseInt(m[4], 10);
    if (yy < 100) yy += 2000;

    var candidateA = buildValidatedDate(yy, first, second); // MM/DD
    var candidateB = buildValidatedDate(yy, second, first); // DD/MM
    var candidate = null;
    if (sep === '.') {
      candidate = candidateB;
    } else if (convention === 'MM/DD') {
      candidate = candidateA;
    } else if (convention === 'DD/MM') {
      candidate = candidateB;
    } else {
      if (candidateA && candidateB && first !== second) {
        return { value: null, ambiguous: true };
      }
      candidate = candidateA || candidateB;
    }
    return { value: candidate ? Utilities.formatDate(candidate, Session.getScriptTimeZone(), 'yyyy-MM-dd') : null, ambiguous: false };
  }

  var d = new Date(s);
  if (!isNaN(d.getTime())) {
    return { value: Utilities.formatDate(d, Session.getScriptTimeZone(), 'yyyy-MM-dd'), ambiguous: false };
  }
  return { value: null, ambiguous: false };
}

// Builds a local Date from (year, 1-based month, day) and returns null instead
// of a rolled-over date if the components don't survive the round trip
// (e.g. month 13, or day 30 in February).
function buildValidatedDate(yy, mm, dd) {
  var candidate = new Date(yy, mm - 1, dd);
  if (!isNaN(candidate.getTime()) && candidate.getFullYear() === yy &&
      candidate.getMonth() === mm - 1 && candidate.getDate() === dd) {
    return candidate;
  }
  return null;
}
