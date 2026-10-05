"""Recalculate the budget workbook in LibreOffice and check formulas, aggregates and boundary cases.

The saved workbook's cached values are compared against a fresh LibreOffice
recalculation and against an independent Python calculation from the raw
Transactions rows. Boundary cases are written as modified copies (openpyxl drops
cached values and charts, so copies are only used for recalculation) and checked
after recalculation. Output: a JSON summary on stdout; exit code 1 on any FAIL.

Usage: python recalc_boundary_check.py [--soffice PATH]
"""

import argparse
import calendar
import json
import shutil
import subprocess
import sys
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent
WORKBOOK = ROOT / "budget_expense_tracker.xlsx"
WORK = ROOT.parents[1] / ".test-tmp" / "b3-recalc"
FIRST, LAST = 7, 1005
REVIEW = "REVIEW: invalid transaction"
ERRORS = {"#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!", "Err:502", "Err:504"}

results = []


def check(case, name, ok, detail=None, kind="assert"):
    """kind: assert (must pass), finding (records known behaviour; FAIL = defect found)."""
    results.append({"case": case, "check": name, "status": "PASS" if ok else ("FINDING" if kind == "finding" else "FAIL"), "detail": detail})


def eom(d):
    d = d.date() if isinstance(d, datetime) else d
    return date(d.year, d.month, calendar.monthrange(d.year, d.month)[1])


def as_date(v):
    return v.date() if isinstance(v, datetime) else v


def shift_months(d, n):
    m = d.year * 12 + d.month - 1 + n
    return eom(date(m // 12, m % 12 + 1, 1))


def clear_transactions(ws):
    for r in range(FIRST, LAST + 1):
        for c in "ABCDEFH":
            ws[f"{c}{r}"].value = None


def set_rows(ws, rows, start=FIRST):
    for i, (d, typ, cat, amt) in enumerate(rows):
        r = start + i
        ws[f"A{r}"], ws[f"B{r}"], ws[f"C{r}"], ws[f"D{r}"], ws[f"E{r}"], ws[f"F{r}"] = d, "Boundary case", typ, cat, "Card", amt


def recalc(paths, soffice):
    out = WORK / "out"
    out.mkdir(parents=True, exist_ok=True)
    profile = (WORK / "lo-profile").resolve().as_uri()
    subprocess.run([soffice, f"-env:UserInstallation={profile}", "--headless", "--calc", "--convert-to", "xlsx",
                    "--outdir", str(out), *map(str, paths)], check=True, capture_output=True, timeout=600)
    return {p.stem: load_workbook(out / p.name, data_only=True) for p in paths}


def independent(rows, categories):
    """rows: (date, type, category, amount) valid entries. Returns monthly totals and category spend by month."""
    monthly = defaultdict(lambda: [0, 0])
    by_cat = defaultdict(lambda: defaultdict(float))
    for d, typ, cat, amt in rows:
        if not isinstance(d, (date, datetime)) or not isinstance(amt, (int, float)):
            continue
        m = eom(d)
        if str(typ).lower() == "income":
            monthly[m][0] += amt
        elif str(typ).lower() == "expense":
            monthly[m][1] += amt
            by_cat[m][str(cat).lower()] += amt
    return monthly, by_cat


def close(a, b):
    return isinstance(a, (int, float)) and isinstance(b, (int, float)) and abs(a - b) < 1e-9


def scan_errors(case, wb):
    bad = [f"{ws.title}!{c.coordinate}={c.value}" for ws in wb for row in ws.iter_rows() for c in row if c.value in ERRORS]
    check(case, "no formula errors", not bad, bad[:10])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--soffice", default=shutil.which("soffice") or r"C:\Program Files\LibreOffice\program\soffice.exe")
    args = parser.parse_args()

    shutil.rmtree(WORK, ignore_errors=True)
    (WORK / "in").mkdir(parents=True)

    cached = load_workbook(WORKBOOK, data_only=True)
    source = load_workbook(WORKBOOK)
    tx = [tuple(source["Transactions"][f"{c}{r}"].value for c in "ACDF") for r in range(FIRST, LAST + 1)
          if source["Transactions"][f"A{r}"].value is not None]
    categories = [(source["Categories"][f"A{r}"].value, source["Categories"][f"B{r}"].value, source["Categories"][f"C{r}"].value) for r in range(7, 19)]
    expense_budget = sum(b for _, b, t in categories if t == "Expense")

    cases = {}

    def case(name, mutate):
        wb = load_workbook(WORKBOOK)
        mutate(wb)
        path = WORK / "in" / f"{name}.xlsx"
        wb.save(path)
        cases[name] = path

    case("baseline", lambda wb: None)
    case("empty", lambda wb: clear_transactions(wb["Transactions"]))
    case("single", lambda wb: (clear_transactions(wb["Transactions"]), set_rows(wb["Transactions"], [(datetime(2026, 5, 10), "Expense", "Groceries", 42.5)])))
    case("last_row", lambda wb: set_rows(wb["Transactions"], [(datetime(2026, 9, 15), "Income", "Salary", 100)], start=LAST))
    invalid = [(datetime(2026, 8, 20), "Expense", "Groceries", -10), (datetime(2026, 8, 20), "Expense", "Groceries", 0),
               (datetime(2026, 8, 20), "Expense", "Groceries", "12"), (datetime(2026, 8, 20), "Expense", "Pets", 30),
               (datetime(2026, 8, 20), "Transfer", "Groceries", 30), ("2026-08-20", "Expense", "Groceries", 30), (datetime(2026, 8, 20), "Expense", "", 30)]
    case("invalid", lambda wb: set_rows(wb["Transactions"], invalid, start=106))
    case("type_category_mismatch", lambda wb: set_rows(wb["Transactions"], [(datetime(2026, 8, 21), "Expense", "Salary", 70), (datetime(2026, 8, 21), "Income", "Groceries", 40)], start=106))
    case("zero_income", lambda wb: (clear_transactions(wb["Transactions"]), set_rows(wb["Transactions"], [(datetime(2026, 8, 3), "Expense", "Housing", 1800)])))
    year_rows = [(datetime(2026, 12, 31), "Expense", "Groceries", 11), (datetime(2027, 1, 1), "Income", "Salary", 22)]
    case("year_boundary", lambda wb: set_rows(wb["Transactions"], year_rows, start=106))
    case("leap_day", lambda wb: set_rows(wb["Transactions"], [(datetime(2028, 2, 29), "Expense", "Transport", 9)], start=106))
    case("summary_end_month", lambda wb: wb["Monthly Summary"].__setitem__("B4", datetime(2026, 3, 15)))
    case("dashboard_month_override", lambda wb: wb["Dashboard"].__setitem__("B3", datetime(2026, 7, 31)))
    case("zero_budget_spend", lambda wb: (wb["Categories"].__setitem__("B16", 0), set_rows(wb["Transactions"], [(datetime(2026, 8, 22), "Expense", "Other", 50)], start=106)))
    case("precision", lambda wb: set_rows(wb["Transactions"], [(datetime(2026, 8, 23), "Expense", "Shopping", 0.01), (datetime(2026, 8, 23), "Income", "Freelance & Other Income", 10_000_000.07)], start=106))
    case("lowercase_type", lambda wb: set_rows(wb["Transactions"], [(datetime(2026, 8, 24), "expense", "groceries", 5)], start=106))

    books = recalc(list(cases.values()), args.soffice)

    # 1. Baseline: LibreOffice recalculation equals the saved cached values for every formula cell.
    b = books["baseline"]
    mismatches, compared = [], 0
    for ws in source:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith("="):
                    compared += 1
                    saved, fresh = cached[ws.title][c.coordinate].value, b[ws.title][c.coordinate].value
                    if ws.title == "Monthly Summary" and c.column_letter == "H":
                        continue  # TEXT(...,"mmm yyyy") label depends on locale
                    if not (saved == fresh or close(saved, fresh) or (saved in (None, "") and fresh in (None, ""))):
                        mismatches.append(f"{ws.title}!{c.coordinate}: saved={saved!r} recalculated={fresh!r}")
    check("baseline", f"recalculated == saved cached values ({compared} formula cells)", not mismatches, mismatches[:10])
    scan_errors("baseline", b)

    # 2. Baseline: independent Python aggregation equals the recalculated sheets.
    monthly, by_cat = independent(tx, categories)
    ms = b["Monthly Summary"]
    latest = max(eom(d) for d, *_ in tx)
    for i in range(12):
        r = 7 + i
        m = shift_months(latest, i - 11)
        inc, exp = monthly.get(m, [0, 0])
        got = [as_date(ms[f"A{r}"].value), ms[f"B{r}"].value, ms[f"C{r}"].value, ms[f"D{r}"].value, ms[f"E{r}"].value, ms[f"F{r}"].value]
        want = [m, inc, exp, inc - exp, expense_budget, expense_budget - exp]
        check("baseline", f"Monthly Summary row {r} ({m:%Y-%m})", got[0] == m and all(close(g, w) for g, w in zip(got[1:], want[1:])), {"got": [str(got[0])] + got[1:], "want": [str(m)] + want[1:]})
    dash = b["Dashboard"]
    inc, exp = monthly[latest]
    check("baseline", "Dashboard KPIs", as_date(dash["B3"].value) == latest and close(dash["A6"].value, inc) and close(dash["C6"].value, exp)
          and close(dash["E6"].value, inc - exp) and close(dash["G6"].value, (inc - exp) / inc), [dash[x].value for x in ("A6", "C6", "E6", "G6")])
    cat_ok = []
    for i, (name, budget, typ) in enumerate(categories[:10]):
        r = 12 + i
        spent = by_cat[latest].get(name.lower(), 0)
        cat_ok.append(dash[f"A{r}"].value == name and close(dash[f"B{r}"].value, budget) and close(dash[f"C{r}"].value, spent)
                      and close(dash[f"D{r}"].value, budget - spent) and close(dash[f"E{r}"].value, spent / budget if budget else 0))
    check("baseline", "Dashboard category table (10 rows)", all(cat_ok), cat_ok)
    check("baseline", "category table total == dashboard expenses", close(sum(dash[f"C{r}"].value for r in range(12, 22)), dash["C6"].value))
    t = b["Transactions"]
    flags = [t[f"I{r}"].value for r in range(FIRST, FIRST + len(tx))]
    check("baseline", "no Entry QA flags on 99 synthetic rows", all(f in (None, "") for f in flags), [f for f in flags if f])

    # 3. Boundary cases.
    e = books["empty"]
    scan_errors("empty", e)
    check("empty", "Monthly Summary window blank", all(e["Monthly Summary"][f"A{r}"].value in (None, "") for r in range(7, 19)))
    check("empty", "Dashboard KPIs are 0 and Income Left says No income", [e["Dashboard"][x].value for x in ("A6", "C6", "E6", "G6")] == [0, 0, 0, "No income"],
          [e["Dashboard"][x].value for x in ("A6", "C6", "E6", "G6")])
    b3 = as_date(e["Dashboard"]["B3"].value)
    check("empty", "Dashboard month is blank (F1: not 1900-01)", b3 in (None, ""), str(b3))

    s = books["single"]
    scan_errors("single", s)
    check("single", "Dashboard month + expense", as_date(s["Dashboard"]["B3"].value) == date(2026, 5, 31) and close(s["Dashboard"]["C6"].value, 42.5) and s["Dashboard"]["A6"].value == 0)
    check("single", "Groceries row shows 42.5", close(s["Dashboard"]["C14"].value, 42.5))
    check("single", "Monthly Summary ends May 2026", as_date(s["Monthly Summary"]["A18"].value) == date(2026, 5, 31) and close(s["Monthly Summary"]["C18"].value, 42.5))

    lr = books["last_row"]
    check("last_row", "row 1005 counted (Sep 2026 income 100, month formula filled)", as_date(lr["Dashboard"]["B3"].value) == date(2026, 9, 30) and lr["Dashboard"]["A6"].value == 100
          and as_date(lr["Transactions"][f"G{LAST}"].value) == date(2026, 9, 30) and lr["Transactions"][f"I{LAST}"].value in (None, ""))
    check("last_row", "Income left 100% with no expenses", close(lr["Dashboard"]["G6"].value, 1))

    inv = books["invalid"]
    got = [inv["Transactions"][f"I{r}"].value for r in range(106, 106 + len(invalid))]
    labels = ["negative", "zero", "text amount", "unknown category", "bad type", "text date", "blank category"]
    for lab, g in zip(labels, got):
        check("invalid", f"Entry QA flags {lab}", g == REVIEW, g)
    scan_errors("invalid", inv)

    mm = books["type_category_mismatch"]
    got = [mm["Transactions"][f"I{r}"].value for r in (106, 107)]
    check("type_category_mismatch", "Entry QA flags Expense+Salary / Income+Groceries (F2)", all(g == REVIEW for g in got), got)
    d = mm["Dashboard"]
    check("type_category_mismatch", "category table gap == only the flagged Expense+Salary amount", close(d["C6"].value - sum(d[f"C{r}"].value for r in range(12, 22)), 70),
          {"table": sum(d[f"C{r}"].value for r in range(12, 22)), "C6": d["C6"].value})

    z = books["zero_income"]["Dashboard"]
    check("zero_income", "net cash flow negative", z["E6"].value == -1800)
    check("zero_income", "Income Left says No income when income is 0 (F3)", z["G6"].value == "No income", z["G6"].value)

    y = books["year_boundary"]
    ym = {as_date(y["Monthly Summary"][f"A{r}"].value): (y["Monthly Summary"][f"B{r}"].value, y["Monthly Summary"][f"C{r}"].value) for r in range(7, 19)}
    check("year_boundary", "window Feb 2026..Jan 2027", min(ym) == date(2026, 2, 28) and max(ym) == date(2027, 1, 31), [str(k) for k in sorted(ym)])
    check("year_boundary", "Dec 31 and Jan 1 in separate months", ym.get(date(2026, 12, 31)) == (0, 11) and ym.get(date(2027, 1, 31)) == (22, 0), {str(k): v for k, v in ym.items()})
    check("year_boundary", "Dashboard moves to Jan 2027", as_date(y["Dashboard"]["B3"].value) == date(2027, 1, 31) and y["Dashboard"]["A6"].value == 22)

    lp = books["leap_day"]
    check("leap_day", "2028-02-29 month = 2028-02-29", as_date(lp["Transactions"]["G106"].value) == date(2028, 2, 29) and lp["Transactions"]["I106"].value in (None, ""))
    check("leap_day", "Dashboard Feb 2028 expense 9", as_date(lp["Dashboard"]["B3"].value) == date(2028, 2, 29) and lp["Dashboard"]["C6"].value == 9)

    se = books["summary_end_month"]["Monthly Summary"]
    months = [as_date(se[f"A{r}"].value) for r in range(7, 19)]
    check("summary_end_month", "B4=2026-03-15 -> Apr 2025..Mar 2026", months[0] == date(2025, 4, 30) and months[-1] == date(2026, 3, 31), [str(m) for m in months])
    check("summary_end_month", "months before Jan 2026 are 0; Mar 2026 matches", all(se[f"B{r}"].value == 0 and se[f"C{r}"].value == 0 for r in range(7, 16))
          and close(se["B18"].value, monthly[date(2026, 3, 31)][0]) and close(se["C18"].value, monthly[date(2026, 3, 31)][1]))

    do = books["dashboard_month_override"]["Dashboard"]
    jul = date(2026, 7, 31)
    check("dashboard_month_override", "July KPIs match independent calc", close(do["A6"].value, monthly[jul][0]) and close(do["C6"].value, monthly[jul][1]),
          {"got": [do["A6"].value, do["C6"].value], "want": monthly[jul]})
    check("dashboard_month_override", "July category table total == expenses", close(sum(do[f"C{r}"].value for r in range(12, 22)), monthly[jul][1]))

    zb = books["zero_budget_spend"]["Dashboard"]
    check("zero_budget_spend", "variance negative when spending with 0 budget", zb["D21"].value == -50 - by_cat[latest].get("other", 0), zb["D21"].value)
    check("zero_budget_spend", "Used says No budget when budget is 0 and spending exists (F4)", zb["E21"].value == "No budget", zb["E21"].value)

    pr = books["precision"]["Dashboard"]
    check("precision", "cents and 10M amounts summed exactly", close(pr["C6"].value, exp + 0.01) and abs(pr["A6"].value - (inc + 10_000_000.07)) < 1e-6, [pr["A6"].value, pr["C6"].value])

    lc = books["lowercase_type"]
    check("lowercase_type", "lowercase type/category not flagged and counted", lc["Transactions"]["I106"].value in (None, "") and close(lc["Dashboard"]["C6"].value, exp + 5)
          and close(lc["Dashboard"]["C14"].value, by_cat[latest].get("groceries", 0) + 5), [lc["Transactions"]["I106"].value, lc["Dashboard"]["C6"].value])

    summary = {s: sum(r["status"] == s for r in results) for s in ("PASS", "FAIL", "FINDING")}
    print(json.dumps({"workbook": str(WORKBOOK), "engine": "LibreOffice headless", "summary": summary, "results": results}, ensure_ascii=False, indent=1, default=str))
    return 1 if summary["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
