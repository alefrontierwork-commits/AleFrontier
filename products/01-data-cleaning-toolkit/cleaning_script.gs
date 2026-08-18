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
  var duplicates = 0, missingContact = 0, negQtyFlagged = 0, badDates = 0;
  var out = [];

  data.forEach(function (row) {
    var id = row[0], dateRaw = row[1], name = row[2], email = row[3],
        phone = row[4], product = row[5], qty = row[6], price = row[7],
        currency = row[8], status = row[9];

    if (id === '' && name === '') return; // skip fully blank rows

    if (seenIds[id]) { duplicates++; return; } // drop repeat, keep first
    seenIds[id] = true;

    name = String(name).trim().replace(/\s+/g, ' ')
      .replace(/\w\S*/g, function (w) { return w[0].toUpperCase() + w.slice(1).toLowerCase(); });
    product = String(product).trim();
    if (String(email).trim() === '' || name === '') missingContact++;

    var isoDate = normalizeDate(dateRaw);
    if (isoDate === null) { badDates++; isoDate = dateRaw; } // keep original if unparseable

    if (qty < 0 && status !== 'Returned' && status !== 'Cancelled') negQtyFlagged++;

    out.push([id, isoDate, name, email, phone, product, qty, price, currency, status]);
  });

  cleaned.getRange(2, 1, Math.max(cleaned.getMaxRows() - 1, out.length), 10).clearContent();
  if (out.length > 0) cleaned.getRange(2, 1, out.length, 10).setValues(out);

  var summary = [
    ['Rows processed', data.length],
    ['Rows kept', out.length],
    ['Duplicate IDs removed', duplicates],
    ['Missing name/email', missingContact],
    ['Negative qty without Returned/Cancelled status', negQtyFlagged],
    ['Dates that could not be parsed (kept as-is)', badDates],
    ['Run at', new Date().toISOString()]
  ];
  log.getRange(2, 1, Math.max(log.getMaxRows() - 1, summary.length), 2).clearContent();
  log.getRange(2, 1, summary.length, 2).setValues(summary);

  SpreadsheetApp.getUi().alert('Done. See Cleaned and Change Log tabs.');
}

// Best-effort normalizer for the common messy formats: YYYY-MM-DD, MM/DD/YYYY,
// DD/MM/YYYY, D-Mon-YY, DD.MM.YYYY. Ambiguous D/M vs M/D pairs default to
// MM/DD (US convention) since that's what most Fiverr buyers export from.
function normalizeDate(raw) {
  if (raw instanceof Date) return Utilities.formatDate(raw, Session.getScriptTimeZone(), 'yyyy-MM-dd');
  var s = String(raw).trim();
  var d = new Date(s);
  if (!isNaN(d.getTime())) return Utilities.formatDate(d, Session.getScriptTimeZone(), 'yyyy-MM-dd');

  var m = s.match(/^(\d{1,2})[.\/-](\d{1,2})[.\/-](\d{2,4})$/);
  if (m) {
    var mm = parseInt(m[1], 10), dd = parseInt(m[2], 10), yy = parseInt(m[3], 10);
    if (yy < 100) yy += 2000;
    var candidate = new Date(yy, mm - 1, dd);
    if (!isNaN(candidate.getTime())) return Utilities.formatDate(candidate, Session.getScriptTimeZone(), 'yyyy-MM-dd');
  }
  return null;
}
