"""Build the Data Cleaning Toolkit workbook (Excel, imports cleanly into Google Sheets)."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter, column_index_from_string
from pathlib import Path
import os
import sys

sys.path.insert(0, str(Path(__file__).parent))
from qa_date_formula import formulas_for_row, ROLES

FONT = "Arial"
HEADER_FILL = PatternFill("solid", fgColor="305496")
HEADER_FONT = Font(name=FONT, bold=True, color="FFFFFF")
BODY_FONT = Font(name=FONT)
FLAG_FONT = Font(name=FONT, color="C00000", bold=True)
OK_FONT = Font(name=FONT, color="1B7A1B")
QA_MAX_DATA_ROWS = 1000
QA_LAST_ROW = QA_MAX_DATA_ROWS + 1

wb = Workbook()

# ---------------------------------------------------------------- Read Me
ws = wb.active
ws.title = "Read Me"
ws.column_dimensions["A"].width = 90
lines = [
    ("Data Cleaning Toolkit", Font(name=FONT, bold=True, size=16)),
    ("", BODY_FONT),
    ("What this is", Font(name=FONT, bold=True, size=12)),
    ("A self-serve workbook that flags and cleans messy order/customer data:", BODY_FONT),
    ("duplicate IDs, missing contact fields, inconsistent date formats, and quantity", BODY_FONT),
    ("values that don't match their order status.", BODY_FONT),
    ("", BODY_FONT),
    ("How to use (Google Sheets)", Font(name=FONT, bold=True, size=12)),
    ("1. Import this workbook into Google Sheets, then save a copy before editing.", BODY_FONT),
    ("2. Open the 'Input' tab. Row 2 onward is sample data - delete it and paste your own", BODY_FONT),
    ("   starting at row 2, keeping the same column headers in row 1.", BODY_FONT),
    ("3. Open Settings and choose REVIEW, MM/DD, or DD/MM once for slash/dash dates.", BODY_FONT),
    ("   REVIEW never guesses when both readings are possible; MM/DD or DD/MM applies", BODY_FONT),
    ("   your chosen convention consistently to the entire table.", BODY_FONT),
    ("4. Column K (QA Flag) updates automatically for up to 1,000 data rows.", BODY_FONT),
    ("   Do not edit or delete hidden helper columns L:AK; QA Flag depends on them.", BODY_FONT),
    ("5. Optional automation: Extensions > Apps Script > paste in cleaning_script.gs > Save.", BODY_FONT),
    ("6. Reload the sheet. A new menu 'Data Cleaning Toolkit' appears at the top.", BODY_FONT),
    ("7. Click Data Cleaning Toolkit > Run Cleaning. Results land in 'Cleaned'; a summary", BODY_FONT),
    ("   of what was changed lands in 'Change Log'.", BODY_FONT),
    ("8. Excel supports the workbook QA flags. The Run Cleaning menu requires Google Sheets.", BODY_FONT),
    ("9. YYYY-MM-DD is recommended. DD.MM.YYYY always uses day.month.year.", BODY_FONT),
    ("10. Your data stays in your own workbook. This toolkit does not send it to an external server.", BODY_FONT),
    ("", BODY_FONT),
    ("Tabs", Font(name=FONT, bold=True, size=12)),
    ("Input       - your raw data goes here (blue header = edit this)", BODY_FONT),
    ("Settings    - choose how slash/dash numeric dates are interpreted", BODY_FONT),
    ("Cleaned     - output after running the script", BODY_FONT),
    ("Change Log  - counts of what was fixed and why", BODY_FONT),
]
for i, (text, font) in enumerate(lines, start=1):
    c = ws.cell(row=i, column=1, value=text)
    c.font = font

# ---------------------------------------------------------------- Input
ws = wb.create_sheet("Input")
headers = ["OrderID", "OrderDate", "CustomerName", "Email", "Phone",
           "Product", "Quantity", "UnitPrice", "Currency", "Status", "QA Flag"]
for col, h in enumerate(headers, start=1):
    c = ws.cell(row=1, column=col, value=h)
    c.font = HEADER_FONT
    c.fill = HEADER_FILL
    c.alignment = Alignment(horizontal="center")

# Synthetic messy sample data - patterns modeled on UCI Online Retail
# (returns/cancellations, missing CustomerID-equivalent fields), Olist
# (multi-channel, mixed currency), and Superstore (clean baseline rows
# mixed in so not everything is broken).
rows = [
    ("ORD-1001", "2026-01-05", "  john smith", "john.smith@example.com", "010-1234-5678", "Wireless Mouse", 2, 15.99, "USD", "Completed"),
    ("ORD-1002", "01/06/2026", "Jane Doe ", "jane.doe@example.com", "+1 (555) 123-4567", "usb-c cable", 1, 9.5, "USD", "Completed"),
    ("ORD-1003", "6-Jan-26", "Maria Garcia", "", "5551234567", "Bluetooth Speaker", -1, 45.0, "EUR", "Returned"),
    ("ORD-1004", "2026-01-07", "Tom Lee", "tom.lee@example.com", "010-9876-5432", "Laptop Stand", 1, 32.0, "USD", "Completed"),
    ("ORD-1004", "2026-01-07", "Tom Lee", "tom.lee@example.com", "010-9876-5432", "Laptop Stand", 1, 32.0, "USD", "Completed"),
    ("ORD-1005", "2026.01.08", "SARA KIM", "sara.kim@example.com", "010-1111-2222", "  Phone Case", 3, 8.75, "KRW", "Completed"),
    ("ORD-1006", "2026-01-09", "", "n.patel@example.com", "010-3333-4444", "HDMI Cable", 2, 6.25, "USD", "Completed"),
    ("ORD-1007", "09/01/2026", "Chris Park", "chris.park@example.com", "010-5555-6666", "Webcam", -2, 55.0, "USD", "Completed"),
    ("ORD-1008", "2026-01-10", "Anna Novak", "anna.novak@example.com", "+44 20 7946 0958", "Keyboard", 1, 41.2, "EUR", "Completed"),
    ("ORD-1009", "10-Jan-2026", "david o'neil", "david.oneil@example.com", "010-7777-8888", "Monitor Arm", 1, 68.0, "USD", "Completed"),
    ("ORD-1010", "2026-01-11", "Grace Han", "grace.han@example.com", "010-2222-3333", "Desk Mat", 2, 12.5, "KRW", "Completed"),
    ("ORD-1011", "11/01/2026", "Peter Wu", "peter.wu@example.com", "010-4444-5555", "usb hub", 1, 19.99, "USD", "Cancelled"),
    ("ORD-1012", "2026-01-12", "Nina Alvarez", "", "010-6666-7777", "Mechanical Keyboard", 1, 89.0, "USD", "Completed"),
    ("ORD-1013", "2026-01-13", "Leo Fischer", "leo.fischer@example.com", "010-8888-9999", "Mouse Pad", 4, 5.5, "EUR", "Completed"),
    ("ORD-1014", "13.01.2026", "  Emma Ross  ", "emma.ross@example.com", "010-9999-0000", "Cable Organizer", 2, 7.0, "USD", "Completed"),
    ("ORD-1015", "2026-01-14", "Ravi Shah", "ravi.shah@example.com", "010-1212-3434", "Laptop Sleeve", 1, 24.0, "USD", "Completed"),
    ("ORD-1016", "2026-01-15", "Yuki Tanaka", "yuki.tanaka@example.com", "010-5656-7878", "Wireless Charger", -1, 22.5, "USD", "Returned"),
    ("ORD-1017", "15/01/2026", "OLIVIA BROWN", "olivia.brown@example.com", "010-3434-5656", "Bluetooth Adapter", 1, 14.0, "KRW", "Completed"),
    ("ORD-1018", "2026-01-16", "Ahmed Hassan", "ahmed.hassan@example.com", "010-7878-9090", "Screen Protector", 3, 4.25, "USD", "Completed"),
    ("ORD-1019", "2026-01-17", "sophie martin", "", "010-1010-2020", "Laptop Cooling Pad", 1, 27.5, "EUR", "Completed"),
    ("ORD-1020", "17-Jan-26", "Lucas Silva", "lucas.silva@example.com", "010-2020-3030", "Ergonomic Mouse", 2, 18.0, "USD", "Completed"),
    ("ORD-1021", "2026-01-18", "Hannah Kim", "hannah.kim@example.com", "010-3030-4040", "Docking Station", 1, 76.0, "USD", "Completed"),
    ("ORD-1022", "2026-01-19", "  Ben Turner", "ben.turner@example.com", "010-4040-5050", "Monitor Stand", -1, 39.0, "USD", "Completed"),
    ("ORD-1023", "19/01/2026", "Isabel Cruz", "isabel.cruz@example.com", "010-5050-6060", "usb flash drive", 5, 6.0, "KRW", "Completed"),
    ("ORD-1024", "2026-01-20", "Marco Rossi", "marco.rossi@example.com", "010-6060-7070", "Wireless Keyboard", 1, 34.5, "EUR", "Completed"),
    ("ORD-1025", "2026-01-21", "Ella Wright", "", "010-7070-8080", "Cable Ties (50pk)", 2, 3.5, "USD", "Completed"),
    ("ORD-1026", "21.01.2026", "Noah Clark", "noah.clark@example.com", "010-8080-9090", "Laptop Bag", 1, 45.0, "USD", "Completed"),
    ("ORD-1027", "2026-01-22", "AVA scott", "ava.scott@example.com", "010-9090-1010", "Portable SSD", 1, 99.0, "USD", "Completed"),
    ("ORD-1028", "22-Jan-2026", "Mia Chen", "mia.chen@example.com", "010-1111-3333", "Wireless Earbuds", -3, 58.0, "USD", "Completed"),
    ("ORD-1029", "2026-01-23", "Jack Wilson", "jack.wilson@example.com", "010-2222-4444", "Laptop Riser", 1, 21.0, "KRW", "Completed"),
    ("ORD-1030", "23/01/2026", "Zoe Adams", "zoe.adams@example.com", "010-3333-5555", "Cable Clips", 6, 2.75, "USD", "Completed"),
    ("ORD-1031", "2026-01-24", "Ethan Baker", "ethan.baker@example.com", "010-4444-6666", "USB-C Hub", 1, 29.99, "USD", "Completed"),
    ("ORD-1032", "2026-01-25", "Chloe Nelson", "chloe.nelson@example.com", "010-5555-7777", "Monitor Light Bar", 1, 52.0, "EUR", "Completed"),
]

# QA Flag's date check used to be a single DATEVALUE() call, but that
# disagreed with cleaning_script.gs's actual date parser on genuinely
# parseable formats (e.g. "13.01.2026", "15/01/2026") - it flagged them as
# bad here while Run Cleaning accepted them without complaint. That mismatch
# looks like a broken product to a buyer. These helper columns (hidden,
# starting at L) recompute the same yes/no answer as normalizeDateDetailed()
# in cleaning_script.gs using only cross-compatible spreadsheet functions
# (no REGEX - Excel doesn't have it), so QA Flag and the Apps Script always
# agree. test_formula_parity.py verifies the generated workbook formulas
# against the shipped Apps Script for sample rows and edge cases.
HELPER_START_COL = 12  # column L
col_map = {role: get_column_letter(HELPER_START_COL + i) for i, role in enumerate(ROLES)}
date_review_col = col_map["date_review_required"]

for r, row in enumerate(rows, start=2):
    for c, value in enumerate(row, start=1):
        cell = ws.cell(row=r, column=c, value=value)
        cell.font = BODY_FONT
        if c == 2:  # OrderDate stays literal text so mixed formats survive
            cell.number_format = "@"

for r in range(2, QA_LAST_ROW + 1):
    last = QA_LAST_ROW
    flag_core = (
        f'IF(AND(TRIM(A{r})<>"",COUNTIF($A$2:$A${last},A{r})>1),"Duplicate ID; ","")&'
        f'IF(OR(TRIM(C{r})="",TRIM(D{r})=""),"Missing contact; ","")&'
        f'IF(AND(G{r}<0,J{r}<>"Returned",J{r}<>"Cancelled"),"Neg qty; ","")&'
        f'IF({date_review_col}{r}=TRUE,"Review date; ","")'
    )
    formula = f'=IF(COUNTA(A{r}:J{r})=0,"",IF(LEN({flag_core})=0,"OK",{flag_core}))'
    qa_cell = ws.cell(row=r, column=11, value=formula)
    qa_cell.font = BODY_FONT

    for role, cell_formula in formulas_for_row(r, col_map, date_col="B").items():
        ws.cell(row=r, column=column_index_from_string(col_map[role]), value=cell_formula)

for role in ROLES:
    header_cell = ws.cell(row=1, column=column_index_from_string(col_map[role]), value=f"_{role}")
    header_cell.font = Font(name=FONT, italic=True, color="808080", size=8)
    ws.column_dimensions[col_map[role]].hidden = True

for col, width in enumerate([14, 15, 20, 30, 20, 24, 12, 14, 12, 14, 30], start=1):
    ws.column_dimensions[get_column_letter(col)].width = width
ws.freeze_panes = "A2"

# ---------------------------------------------------------------- Cleaned
ws = wb.create_sheet("Cleaned")
cleaned_headers = headers[:-1] + ["Date Note"]
for col, h in enumerate(cleaned_headers, start=1):
    c = ws.cell(row=1, column=col, value=h)
    c.font = HEADER_FONT
    c.fill = HEADER_FILL
note = ws.cell(row=3, column=1,
                value="Run Data Cleaning Toolkit > Run Cleaning in Google Sheets to populate this tab. Rows without an OrderID are kept for manual review.")
note.font = Font(name=FONT, italic=True, color="808080")
for col, width in enumerate([14, 15, 20, 30, 20, 24, 12, 14, 12, 14, 38], start=1):
    ws.column_dimensions[get_column_letter(col)].width = width

# ---------------------------------------------------------------- Change Log
ws = wb.create_sheet("Change Log")
log_headers = ["Metric", "Count"]
for col, h in enumerate(log_headers, start=1):
    c = ws.cell(row=1, column=col, value=h)
    c.font = HEADER_FONT
    c.fill = HEADER_FILL
note = ws.cell(row=3, column=1,
                value="Populated automatically after Run Cleaning in Google Sheets. Check ambiguous dates and rows without an OrderID before using the output.")
note.font = Font(name=FONT, italic=True, color="808080")
ws.column_dimensions["A"].width = 30
ws.column_dimensions["B"].width = 12

# ---------------------------------------------------------------- Settings
ws = wb.create_sheet("Settings")
ws["A1"] = "Date Settings"
ws["A1"].font = Font(name=FONT, bold=True, color="FFFFFF", size=12)
ws["A1"].fill = HEADER_FILL
ws["B1"].fill = HEADER_FILL
ws.merge_cells("A1:B1")
ws["A3"] = "Slash/dash convention"
ws["B3"] = "REVIEW"
ws["A3"].font = Font(name=FONT, bold=True)
ws["B3"].font = Font(name=FONT, bold=True)
ws["B3"].fill = PatternFill("solid", fgColor="FFF2CC")
validation = DataValidation(type="list", formula1='"REVIEW,MM/DD,DD/MM"', allow_blank=False)
validation.error = "Choose REVIEW, MM/DD, or DD/MM."
validation.errorTitle = "Invalid date convention"
validation.prompt = "Choose one rule for all slash/dash numeric dates."
validation.promptTitle = "Date convention"
ws.add_data_validation(validation)
validation.add(ws["B3"])
settings_lines = [
    "REVIEW: keep dates such as 09/01/2026 unchanged when both readings are valid.",
    "MM/DD: interpret 09/01/2026 as 2026-09-01.",
    "DD/MM: interpret 09/01/2026 as 2026-01-09.",
    "YYYY-MM-DD and DD.MM.YYYY do not depend on this setting.",
]
for row_number, text in enumerate(settings_lines, start=5):
    ws.cell(row=row_number, column=1, value=text).font = BODY_FONT
ws.column_dimensions["A"].width = 88
ws.column_dimensions["B"].width = 18

target = Path(__file__).with_name("data_cleaning_toolkit.xlsx")
temporary = target.with_name(f".{target.stem}.{os.getpid()}.tmp.xlsx")
try:
    wb.save(temporary)
    os.replace(temporary, target)
finally:
    if temporary.exists():
        temporary.unlink()
print("saved")
