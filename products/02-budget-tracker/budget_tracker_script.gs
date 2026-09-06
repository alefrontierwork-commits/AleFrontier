// Budget & Expense Tracker - Apps Script
// Paste this file into Extensions > Apps Script, save, then reload the spreadsheet.

function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('Budget Tracker')
    .addItem('Add Transaction', 'addTransaction')
    .addItem('Refresh Dashboard', 'refreshDashboard')
    .addSeparator()
    .addItem('Clear Transaction Entries', 'clearTransactionEntries')
    .addToUi();
}

function addTransaction() {
  var ui = SpreadsheetApp.getUi();
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var transactions = ss.getSheetByName('Transactions');
  var categories = ss.getSheetByName('Categories');
  var categoryValues = categories.getRange(7, 1, Math.max(categories.getLastRow() - 6, 1), 1)
    .getDisplayValues().flat().filter(String);

  var dateResponse = ui.prompt('Transaction date', 'Use YYYY-MM-DD. Leave blank for today.', ui.ButtonSet.OK_CANCEL);
  if (dateResponse.getSelectedButton() !== ui.Button.OK) return;
  var dateValue = parseEntryDate_(dateResponse.getResponseText());
  if (!dateValue) {
    ui.alert('Enter a valid date in YYYY-MM-DD format.');
    return;
  }

  var descriptionResponse = ui.prompt('Description', 'Example: Weekly groceries', ui.ButtonSet.OK_CANCEL);
  if (descriptionResponse.getSelectedButton() !== ui.Button.OK) return;
  var description = descriptionResponse.getResponseText().trim();
  if (!description) {
    ui.alert('A description is required.');
    return;
  }

  var typeResponse = ui.prompt('Type', 'Enter Income or Expense.', ui.ButtonSet.OK_CANCEL);
  if (typeResponse.getSelectedButton() !== ui.Button.OK) return;
  var type = normalizeType_(typeResponse.getResponseText());
  if (!type) {
    ui.alert('Type must be Income or Expense.');
    return;
  }

  var categoryResponse = ui.prompt('Category', 'Available: ' + categoryValues.join(', '), ui.ButtonSet.OK_CANCEL);
  if (categoryResponse.getSelectedButton() !== ui.Button.OK) return;
  var category = categoryResponse.getResponseText().trim();
  if (categoryValues.indexOf(category) === -1) {
    ui.alert('Choose one of the categories shown in the prompt.');
    return;
  }

  var paymentResponse = ui.prompt('Payment method', 'Example: Card, Bank Transfer, Cash', ui.ButtonSet.OK_CANCEL);
  if (paymentResponse.getSelectedButton() !== ui.Button.OK) return;
  var paymentMethod = paymentResponse.getResponseText().trim() || 'Other';

  var amountResponse = ui.prompt('Amount', 'Enter a positive number only.', ui.ButtonSet.OK_CANCEL);
  if (amountResponse.getSelectedButton() !== ui.Button.OK) return;
  var amount = Number(String(amountResponse.getResponseText()).replace(/[$,\s]/g, ''));
  if (!isFinite(amount) || amount <= 0) {
    ui.alert('Amount must be a positive number.');
    return;
  }

  var notesResponse = ui.prompt('Notes (optional)', '', ui.ButtonSet.OK_CANCEL);
  if (notesResponse.getSelectedButton() !== ui.Button.OK) return;

  var entries = transactions.getRange(7, 1, 999, 8).getValues();
  var emptyIndex = entries.findIndex(function (entry) {
    return entry.every(function (value, index) {
      return index === 6 || value === '' || value === null;
    });
  });
  if (emptyIndex === -1) {
    ui.alert('Transaction capacity is full (999 entries, rows 7–1005). Archive entries in a backup copy before clearing space. No transaction was added.');
    return;
  }
  var row = emptyIndex + 7;
  transactions.getRange(row, 1, 1, 8).setValues([[
    dateValue, description, type, category, paymentMethod, amount,
    '=IF(A' + row + '="","",EOMONTH(A' + row + ',0))', notesResponse.getResponseText().trim()
  ]]);
  transactions.getRange(row, 1).setNumberFormat('yyyy-mm-dd');
  transactions.getRange(row, 6).setNumberFormat('$#,##0.00');
  transactions.getRange(row, 7).setNumberFormat('mmm yyyy');
  refreshDashboard();
  ui.alert('Transaction added. The dashboard has been refreshed.');
}

function refreshDashboard() {
  SpreadsheetApp.flush();
  SpreadsheetApp.getActiveSpreadsheet().toast('Dashboard formulas and charts are up to date.', 'Budget Tracker', 4);
}

function clearTransactionEntries() {
  var ui = SpreadsheetApp.getUi();
  var confirmation = ui.alert(
    'Clear all transactions?',
    'This permanently clears transaction entries from row 7 onward. The headers, formulas, budgets, and dashboard stay intact.',
    ui.ButtonSet.YES_NO
  );
  if (confirmation !== ui.Button.YES) return;

  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Transactions');
  var lastRow = sheet.getLastRow();
  if (lastRow >= 7) {
    sheet.getRange(7, 1, lastRow - 6, 6).clearContent();
    sheet.getRange(7, 8, lastRow - 6, 1).clearContent();
  }
  refreshDashboard();
  ui.alert('Transaction entries cleared.');
}

function parseEntryDate_(value) {
  var text = String(value).trim();
  if (!text) return new Date();
  if (!/^\d{4}-\d{2}-\d{2}$/.test(text)) return null;
  var parts = text.split('-').map(Number);
  var date = new Date(parts[0], parts[1] - 1, parts[2]);
  return date.getFullYear() === parts[0] && date.getMonth() === parts[1] - 1 && date.getDate() === parts[2] ? date : null;
}

function normalizeType_(value) {
  var type = String(value).trim().toLowerCase();
  if (type === 'income') return 'Income';
  if (type === 'expense') return 'Expense';
  return null;
}
