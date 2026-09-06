import fs from 'node:fs/promises';
import { SpreadsheetFile, Workbook } from '@oai/artifact-tool';

const root = 'C:/AleFrontier/products/03-ecommerce-dashboard';
const outputPath = `${root}/ecommerce_order_inventory_dashboard.xlsx`;
const lastRow = 506;
const p = { navy: '#17324D', teal: '#0F766E', sky: '#E8F3FA', mint: '#E7F5F1', cream: '#FFF8E7', red: '#B42318', redSoft: '#FDECEA', text: '#1F2937', muted: '#64748B', line: '#D8E1E8', white: '#FFFFFF' };

function title(s, range, text) {
  s.mergeCells(range); const r = s.getRange(range); r.values = [[text]];
  r.format = { fill: p.navy, font: { bold: true, color: p.white, size: 16 }, horizontalAlignment: 'left', verticalAlignment: 'center' }; r.format.rowHeight = 30;
}
function note(s, range, text) {
  s.mergeCells(range); const r = s.getRange(range); r.values = [[text]];
  r.format = { fill: p.cream, font: { color: p.text, italic: true }, wrapText: true, verticalAlignment: 'center' }; r.format.rowHeight = 32;
}
function header(s, range) {
  const r = s.getRange(range); r.format = { fill: p.teal, font: { bold: true, color: p.white }, horizontalAlignment: 'center', verticalAlignment: 'center', wrapText: true, borders: { preset: 'outside', style: 'thin', color: p.teal } }; r.format.rowHeight = 28;
}
function card(s, labelRange, valueRange, label, formula, fill, numberFormat = '#,##0') {
  s.mergeCells(labelRange); s.mergeCells(valueRange); const labelCell = s.getRange(labelRange); const valueCell = s.getRange(valueRange);
  labelCell.values = [[label]]; valueCell.formulas = [[formula]];
  labelCell.format = { fill, font: { bold: true, color: p.navy, size: 10 }, horizontalAlignment: 'center', verticalAlignment: 'center', borders: { preset: 'outside', style: 'thin', color: p.line } };
  valueCell.format = { fill, font: { bold: true, color: p.text, size: 16 }, horizontalAlignment: 'center', verticalAlignment: 'center', numberFormat, borders: { preset: 'outside', style: 'thin', color: p.line } };
  labelCell.format.rowHeight = 20; valueCell.format.rowHeight = 30;
}

const wb = Workbook.create();
const dashboard = wb.worksheets.add('Dashboard');
const orders = wb.worksheets.add('Orders');
const inventory = wb.worksheets.add('Inventory');
const monthly = wb.worksheets.add('Monthly Summary');
const instructions = wb.worksheets.add('Instructions');
for (const s of [dashboard, orders, inventory, monthly, instructions]) s.showGridLines = false;

title(orders, 'A1:L1', 'Ecommerce Order & Inventory Dashboard | Orders');
note(orders, 'A3:L3', 'Replace the synthetic sample rows with one compatible export. Enter one order line per row; only Paid, Shipped, and Delivered rows with no QA flags count toward sales KPIs. Keep input within rows 7:506. Columns I:L are formula helpers.');
orders.getRange('A6:L6').values = [['OrderID', 'OrderDate', 'Channel', 'SKU', 'Product', 'Status', 'Quantity', 'UnitPrice', 'Eligible Sales', 'Eligible Units', 'Order QA', 'Order Count']]; header(orders, 'A6:L6');
const sampleOrders = [
  ['ORD-1001', new Date(2026, 4, 3), 'Shopify', 'SKU-ALPHA', 'Desk Organizer', 'Delivered', 2, 28],
  ['ORD-1002', new Date(2026, 4, 5), 'Etsy', 'SKU-BRAVO', 'Cable Tray', 'Shipped', 1, 19],
  ['ORD-1003', new Date(2026, 4, 8), 'Shopify', 'SKU-CHARLIE', 'Monitor Stand', 'Paid', 1, 64],
  ['ORD-1004', new Date(2026, 4, 10), 'Amazon', 'SKU-DELTA', 'Drawer Labels', 'Cancelled', 3, 8],
  ['ORD-1005', new Date(2026, 4, 12), 'Etsy', 'SKU-ALPHA', 'Desk Organizer', 'Returned', 1, 28],
  ['ORD-1006', new Date(2026, 5, 2), 'Shopify', 'SKU-BRAVO', 'Cable Tray', 'Delivered', 4, 19],
  ['ORD-1007', new Date(2026, 5, 9), 'Amazon', 'SKU-CHARLIE', 'Monitor Stand', 'Shipped', 2, 64],
  ['ORD-1008', new Date(2026, 5, 17), 'Shopify', 'SKU-DELTA', 'Drawer Labels', 'Paid', 5, 8],
  ['ORD-1009', new Date(2026, 6, 1), 'Etsy', 'SKU-ALPHA', 'Desk Organizer', 'Delivered', 3, 28],
  ['ORD-1010', new Date(2026, 6, 7), 'Amazon', 'SKU-BRAVO', 'Cable Tray', 'Cancelled', 2, 19],
  ['ORD-1011', new Date(2026, 6, 14), 'Shopify', 'SKU-CHARLIE', 'Monitor Stand', 'Delivered', 1, 64],
  ['ORD-1011', new Date(2026, 6, 14), 'Shopify', 'SKU-CHARLIE', 'Monitor Stand', 'Delivered', 1, 64],
];
orders.getRange(`A7:H${6 + sampleOrders.length}`).values = sampleOrders;
orders.getRange('I7').formulas = [['=IF(AND(K7="",A7<>"",OR(F7="Paid",F7="Shipped",F7="Delivered")),G7*H7,0)', '=IF(AND(K7="",A7<>"",OR(F7="Paid",F7="Shipped",F7="Delivered")),G7,0)', '=IF(COUNTA(A7:H7)=0,"",_xlfn.TEXTJOIN("; ",TRUE,IF(TRIM(A7&"")="","REVIEW: missing OrderID",""),IF(TRIM(C7&"")="","REVIEW: missing Channel",""),IF(TRIM(D7&"")="","REVIEW: missing SKU",""),IF(SUMPRODUCT(--($A$7:$A$506=A7),--($B$7:$B$506=B7),--($C$7:$C$506=C7),--($D$7:$D$506=D7),--($E$7:$E$506=E7),--($F$7:$F$506=F7),--($G$7:$G$506=G7),--($H$7:$H$506=H7))>1,"REVIEW: identical order lines",""),IF(COUNTIF({"Paid","Shipped","Delivered","Cancelled","Returned"},F7)=0,"REVIEW: invalid status",""),IF(NOT(ISNUMBER(B7)),"REVIEW: invalid OrderDate",""),IF(OR(NOT(ISNUMBER(G7)),G7<=0),"REVIEW: invalid quantity",""),IF(OR(NOT(ISNUMBER(H7)),H7<0),"REVIEW: invalid UnitPrice","")))', '=IF(J7<=0,0,IF(AND(SUMPRODUCT(--($A$7:$A$506=A7),--($C$7:$C$506=C7),--($J$7:$J$506>0),--($B$7:$B$506<B7))=0,SUMPRODUCT(--($A$7:A7=A7),--($C$7:C7=C7),--($J$7:J7>0),--($B$7:B7=B7))=1),1,0))']]; orders.getRange(`I7:L${lastRow}`).fillDown();
orders.getRange(`B7:B${lastRow}`).format.numberFormat = 'yyyy-mm-dd'; orders.getRange(`H7:I${lastRow}`).format.numberFormat = '$#,##0.00'; orders.getRange(`A7:L${lastRow}`).format.rowHeight = 20; orders.getRange(`A7:L${6 + sampleOrders.length}`).format.borders = { preset: 'insideHorizontal', style: 'thin', color: p.line };
orders.getRange(`F7:F${lastRow}`).dataValidation = { rule: { type: 'list', values: ['Paid', 'Shipped', 'Delivered', 'Cancelled', 'Returned'] } }; orders.getRange(`K7:K${lastRow}`).conditionalFormats.add('notContainsBlanks', { format: { fill: p.redSoft, font: { color: p.red, bold: true } } });
for (const [col, width] of [['A', 16], ['B', 13], ['C', 13], ['D', 15], ['E', 22], ['F', 14], ['G', 11], ['H', 13], ['I', 15], ['J', 14], ['K', 34], ['L', 14]]) orders.getRange(`${col}1:${col}${lastRow}`).format.columnWidth = width;
orders.tables.add(`A6:L${6 + sampleOrders.length}`, true, 'OrdersTable').style = 'TableStyleMedium2'; orders.freezePanes.freezeRows(6);

title(inventory, 'A1:F1', 'Ecommerce Order & Inventory Dashboard | Inventory');
note(inventory, 'A3:F3', 'Replace the synthetic sample rows with the current stock list. The Risk Flag compares OnHand to ReorderPoint and does not create purchase orders or update any external system.');
inventory.getRange('A6:F6').values = [['SKU', 'Product', 'OnHand', 'ReorderPoint', 'UnitCost', 'Risk Flag']]; header(inventory, 'A6:F6');
inventory.getRange('A7:E11').values = [['SKU-ALPHA', 'Desk Organizer', 8, 10, 11], ['SKU-BRAVO', 'Cable Tray', 21, 8, 7], ['SKU-CHARLIE', 'Monitor Stand', 4, 6, 31], ['SKU-DELTA', 'Drawer Labels', 36, 12, 2], ['SKU-ECHO', 'Laptop Riser', 15, 5, 24]];
inventory.getRange('F7').formulas = [['=IF(A7="","",IF(C7<=D7,"REORDER","OK"))']]; inventory.getRange(`F7:F${lastRow}`).fillDown(); inventory.getRange(`E7:E${lastRow}`).format.numberFormat = '$#,##0.00'; inventory.getRange('A7:F11').format.borders = { preset: 'insideHorizontal', style: 'thin', color: p.line }; inventory.getRange(`F7:F${lastRow}`).conditionalFormats.add('containsText', { text: 'REORDER', format: { fill: p.redSoft, font: { color: p.red, bold: true } } });
for (const [col, width] of [['A', 15], ['B', 24], ['C', 12], ['D', 15], ['E', 13], ['F', 15]]) inventory.getRange(`${col}1:${col}${lastRow}`).format.columnWidth = width;
inventory.tables.add('A6:F11', true, 'InventoryTable').style = 'TableStyleMedium2'; inventory.freezePanes.freezeRows(6);

title(monthly, 'A1:D1', 'Ecommerce Order & Inventory Dashboard | Monthly Summary');
note(monthly, 'A3:D3', 'Rolling 12-month sales trend. B4 blank follows the latest order date; enter a date in B4 to review an earlier window.'); monthly.getRange('A6:D6').values = [['Month', 'Net Sales', 'Fulfilled Orders', 'Units Sold']]; header(monthly, 'A6:D6');
monthly.getRange('A4').values = [['End month (optional)']];
monthly.getRange('B4').format = { fill: p.cream, numberFormat: 'mmm yyyy' };
for (let i = 0; i < 12; i++) monthly.getRange(`A${7 + i}`).formulas = [[`=IF(AND($B$4="",COUNT('Orders'!$B$7:$B$${lastRow})=0),"",EOMONTH(IF($B$4="",MAX('Orders'!$B$7:$B$${lastRow}),$B$4),${i - 11}))`]];
monthly.getRange('A7:A18').format.numberFormat = 'mmm yyyy';
monthly.getRange('B7').formulas = [[`=SUMIFS('Orders'!$I$7:$I$${lastRow},'Orders'!$B$7:$B$${lastRow},">="&EOMONTH(A7,-1)+1,'Orders'!$B$7:$B$${lastRow},"<"&A7+1)`, `=SUMIFS('Orders'!$L$7:$L$${lastRow},'Orders'!$B$7:$B$${lastRow},">="&EOMONTH(A7,-1)+1,'Orders'!$B$7:$B$${lastRow},"<"&A7+1)`, `=SUMIFS('Orders'!$J$7:$J$${lastRow},'Orders'!$B$7:$B$${lastRow},">="&EOMONTH(A7,-1)+1,'Orders'!$B$7:$B$${lastRow},"<"&A7+1)`]]; monthly.getRange('B7:D7').formulas = [monthly.getRange('B7:D7').formulas[0].map(f => `=IF(A7="","",${f.slice(1)})`)]; monthly.getRange('B7:D18').fillDown(); monthly.getRange('B7:B18').format.numberFormat = '$#,##0.00'; monthly.getRange('A7:D18').format.borders = { preset: 'insideHorizontal', style: 'thin', color: p.line }; monthly.getRange('A1:A18').format.columnWidth = 16; monthly.getRange('B1:D18').format.columnWidth = 18;
monthly.getRange('F6:G6').values = [['Month Label', 'Net Sales']]; header(monthly, 'F6:G6'); monthly.getRange('F7').formulas = [['=IF(A7="","",TEXT(A7,"mmm yyyy"))', '=IF(A7="","",B7)']]; monthly.getRange('F7:G18').fillDown(); monthly.getRange('G7:G18').format.numberFormat = '$#,##0.00'; monthly.getRange('F1:F18').format.columnWidth = 14; monthly.getRange('G1:G18').format.columnWidth = 15;

title(dashboard, 'A1:N1', 'Ecommerce Order & Inventory Dashboard | Dashboard');
note(dashboard, 'A3:N3', 'All figures use synthetic sample data and update when compatible Orders and Inventory rows are replaced. This is an operational review template, not financial reconciliation.');
card(dashboard, 'A5:B5', 'A6:B7', 'NET SALES', `=SUM('Orders'!$I$7:$I$${lastRow})`, p.mint, '$#,##0.00');
card(dashboard, 'C5:D5', 'C6:D7', 'FULFILLED ORDERS', `=SUM('Orders'!$L$7:$L$${lastRow})`, p.sky);
note(dashboard, 'A8:N8', '');
const orderOverflow = "COUNTA('Orders'!A:H)>COUNTA('Orders'!A1:H506)";
dashboard.getRange('A8').formulas = [[`=IF(${orderOverflow},"BLOCK: Order input capacity exceeded (500 lines). Split the file before using totals.",IF(SUMPRODUCT(--('Orders'!$K$7:$K$506<>""))>0,"REVIEW: "&SUMPRODUCT(--('Orders'!$K$7:$K$506<>""))&" order lines excluded. Resolve Order QA before using totals.","Order QA: no flagged rows."))`]];
for (const cell of ['A6', 'C6']) {
  const formula = dashboard.getRange(cell).formulas[0][0];
  dashboard.getRange(cell).formulas = [[`=IF(${orderOverflow},NA(),${formula.slice(1)})`]];
}
monthly.getRange('B7:D18').formulas = monthly.getRange('B7:D18').formulas.map(row => row.map(f => `=IF(${orderOverflow},NA(),${f.slice(1)})`));
card(dashboard, 'E5:F5', 'E6:F7', 'UNITS SOLD', `=SUM('Orders'!$J$7:$J$${lastRow})`, p.cream);
dashboard.getRange('E6').formulas = [[`=IF(${orderOverflow},NA(),SUM('Orders'!$J$7:$J$506))`]];
card(dashboard, 'G5:H5', 'G6:H7', 'UNITS AT RISK', `=SUMIFS('Inventory'!$C$7:$C$${lastRow},'Inventory'!$F$7:$F$${lastRow},"REORDER")`, p.redSoft);
card(dashboard, 'I5:J5', 'I6:J7', 'LOW-STOCK SKUS', `=COUNTIF('Inventory'!$F$7:$F$${lastRow},"REORDER")`, p.redSoft);
dashboard.getRange('A10:D10').merge(); dashboard.getRange('A10:D10').values = [['Inventory watchlist']]; dashboard.getRange('A10:D10').format = { fill: p.sky, font: { bold: true, color: p.navy } }; dashboard.getRange('A11:D11').values = [['SKU', 'Product', 'On Hand', 'Reorder Point']]; header(dashboard, 'A11:D11');
dashboard.getRange('A12').formulas = [["='Inventory'!A7", "='Inventory'!B7", "='Inventory'!C7", "='Inventory'!D7"]]; dashboard.getRange('A12:D16').fillDown(); dashboard.getRange('A12:D16').format.borders = { preset: 'insideHorizontal', style: 'thin', color: p.line }; dashboard.getRange('C12:C16').conditionalFormats.add('cellIs', { operator: 'lessThanOrEqual', formula: '=D12', format: { fill: p.redSoft, font: { color: p.red, bold: true } } });
for (const [col, width] of [['A', 17], ['B', 23], ['C', 14], ['D', 16], ['E', 3], ['F', 14], ['G', 14], ['H', 14], ['I', 14], ['J', 14], ['K', 14], ['L', 14], ['M', 14], ['N', 14]]) dashboard.getRange(`${col}1:${col}24`).format.columnWidth = width;
const chart = dashboard.charts.add('line', monthly.getRange('F6:G18')); chart.title = 'Monthly Net Sales'; chart.hasLegend = false; chart.xAxis = { axisType: 'textAxis' }; chart.yAxis = { numberFormatCode: '$#,##0' }; chart.setPosition('F10', 'N24');

title(instructions, 'A1:F1', 'Ecommerce Order & Inventory Dashboard | Start Here');
note(instructions, 'A3:F3', 'The workbook uses synthetic data only. Clear or replace sample rows before use; do not send buyer data to AleFrontier.'); instructions.getRange('A6:B6').values = [['Step', 'What to do']]; header(instructions, 'A6:B6');
instructions.getRange('A7:B12').values = [[1, 'In Orders, retain the eight input headers and replace the synthetic rows with one compatible export.'], [2, 'Use only Paid, Shipped, Delivered, Cancelled, or Returned in Status. Cancelled and Returned rows are excluded from sales KPIs.'], [3, 'In Inventory, update SKU, Product, OnHand, ReorderPoint, and UnitCost from one inventory list.'], [4, 'Review Dashboard for the five fixed KPIs, low-stock watchlist, and monthly net-sales trend.'], [5, 'Same order, different lines are valid. Identical input rows need review. Order Count counts each channel + OrderID once; Monthly Summary B4 selects the trend window.'], [6, 'Scope limit: no API connections, marketplace logins, multi-source merge, forecasting, purchase orders, or accounting reconciliation.']];
instructions.getRange('A7:A12').format = { horizontalAlignment: 'center', font: { bold: true, color: p.teal } }; instructions.getRange('A7:B12').format = { wrapText: true, verticalAlignment: 'center', borders: { preset: 'insideHorizontal', style: 'thin', color: p.line } }; instructions.getRange('A7:B12').format.rowHeight = 36; instructions.getRange('A1:A12').format.columnWidth = 10; instructions.getRange('B1:B12').format.columnWidth = 95;

await fs.mkdir(root, { recursive: true });
const output = await SpreadsheetFile.exportXlsx(wb); await output.save(outputPath);
const check = await wb.inspect({ kind: 'table', range: 'Dashboard!A1:N24', include: 'values,formulas', tableMaxRows: 24, tableMaxCols: 14 });
const errors = await wb.inspect({ kind: 'match', searchTerm: '#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A', options: { useRegex: true, maxResults: 100 }, summary: 'formula error scan' });
console.log(check.ndjson); console.log(errors.ndjson);
for (const [name, range] of [['Dashboard', 'A1:N24'], ['Orders', 'A1:L20'], ['Inventory', 'A1:F16'], ['Monthly Summary', 'A1:G18'], ['Instructions', 'A1:F12']]) { const image = await wb.render({ sheetName: name, range, scale: 1, format: 'png' }); await fs.writeFile(`${root}/preview_${name.replace(/ /g, '_')}.png`, new Uint8Array(await image.arrayBuffer())); }
