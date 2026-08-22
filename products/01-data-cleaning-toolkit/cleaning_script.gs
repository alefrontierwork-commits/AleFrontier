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

  var headers = ['OrderID', 'OrderDate', 'CustomerName', 'Email', 'Phone',
                 'Product', 'Quantity', 'UnitPrice', 'Currency', 'Status'];
  var lastRow = input.getLastRow();
  if (lastRow < 2) {
    SpreadsheetApp.getUi().alert('No data found in Input (row 2 onward).');
    return;
  }
  var data = input.getRange(2, 1, lastRow - 1, 10).getValues();

  var seenIds = {};
  var duplicates = 0, missingIds = 0, missingContact = 0, negQtyFlagged = 0, badDates = 0, ambiguousDates = 0;
  var out = [];

  data.forEach(function (row) {
    var id = row[0], dateRaw = row[1], name = row[2], email = row[3],
        phone = row[4], product = row[5], qty = row[6], price = row[7],
        currency = row[8], status = row[9];

    if (id === '' && name === '') return; // skip fully blank rows

    var idKey = String(id).trim();
    if (idKey === '') {
      missingIds++;
    } else if (seenIds[idKey]) {
      duplicates++;
      return;
    } else {
      seenIds[idKey] = true;
    }

    name = titleCaseName(name);
    product = String(product).trim();
    email = String(email).trim().toLowerCase();
    phone = String(phone).trim();
    if (email === '' || name === '') missingContact++;

    var dateResult = normalizeDateDetailed(dateRaw);
    var isoDate = dateResult.value;
    if (isoDate === null) { badDates++; isoDate = dateRaw; } // keep original if unparseable
    else if (dateResult.ambiguous) { ambiguousDates++; }

    if (qty < 0 && status !== 'Returned' && status !== 'Cancelled') negQtyFlagged++;

    out.push([id, isoDate, name, email, phone, product, qty, price, currency, status]);
  });

  cleaned.getRange(2, 1, Math.max(cleaned.getMaxRows() - 1, out.length), 10).clearContent();
  if (out.length > 0) cleaned.getRange(2, 1, out.length, 10).setValues(out);

  var summary = [
    ['Rows processed', data.length],
    ['Rows kept', out.length],
    ['Duplicate IDs removed', duplicates],
    ['Rows with a missing OrderID (kept for review)', missingIds],
    ['Missing name/email', missingContact],
    ['Negative qty without Returned/Cancelled status', negQtyFlagged],
    ['Dates that could not be parsed (kept as-is)', badDates],
    ['Ambiguous D/M dates resolved via MM/DD default (verify manually)', ambiguousDates],
    ['Run at', new Date().toISOString()]
  ];
  log.getRange(2, 1, Math.max(log.getMaxRows() - 1, summary.length), 2).clearContent();
  log.getRange(2, 1, summary.length, 2).setValues(summary);

  SpreadsheetApp.getUi().alert('Done. See Cleaned and Change Log tabs.');
}

// Title-cases a name, capitalizing after internal hyphens/apostrophes too
// (e.g. "mary-jane o'neil" -> "Mary-Jane O'Neil"), not just at word starts.
function titleCaseName(raw) {
  return String(raw).trim().replace(/\s+/g, ' ')
    .replace(/\w\S*/g, function (w) { return w[0].toUpperCase() + w.slice(1).toLowerCase(); })
    .replace(/([-'])([a-z])/g, function (_, sep, letter) { return sep + letter.toUpperCase(); });
}

// Thin wrapper kept for callers that only need the ISO string.
function normalizeDate(raw) {
  return normalizeDateDetailed(raw).value;
}

// Best-effort normalizer for the common messy formats: YYYY-MM-DD, MM/DD/YYYY,
// DD/MM/YYYY, D-Mon-YY, DD.MM.YYYY. Dot-separated dates use the DD.MM.YYYY
// (European) convention; slash/dash defaults to MM/DD (US convention), since
// that's what most Fiverr buyers export from. When the assumed month is
// impossible (>12) the two numbers are swapped instead of guessed at, and any
// combination that would silently roll over into a different day/month/year
// (e.g. 31.02.2026, or a bare "2026-13-01") is treated as unparseable rather
// than corrupted into a wrong date. Slash/dash pairs where both readings are
// calendar-valid (e.g. "09/01/2026") are genuinely ambiguous — `ambiguous`
// flags those so the caller can surface them instead of trusting the default
// silently.
function normalizeDateDetailed(raw) {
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

    var mm, dd, ambiguous = false;
    if (sep === '.') { dd = first; mm = second; } // DD.MM.YYYY
    else {
      mm = first; dd = second; // MM/DD/YYYY or MM-DD-YYYY (default)
      ambiguous = mm <= 12 && dd <= 12 && mm !== dd; // both readings would be calendar-valid
    }
    if (mm > 12 && dd <= 12) { var t = mm; mm = dd; dd = t; ambiguous = false; } // unambiguous: the assumed month was impossible

    var candidate = buildValidatedDate(yy, mm, dd);
    return { value: candidate ? Utilities.formatDate(candidate, Session.getScriptTimeZone(), 'yyyy-MM-dd') : null, ambiguous: candidate ? ambiguous : false };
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
