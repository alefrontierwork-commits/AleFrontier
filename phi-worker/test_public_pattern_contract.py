"""Offline public-pattern oracle and saved workbook regression checks."""

import runpy
from pathlib import Path

from openpyxl import load_workbook


PRODUCT = Path(__file__).resolve().parents[1] / "products" / "03-ecommerce-dashboard"


def test_synthetic_reference_results_are_frozen():
    reference = runpy.run_path(str(PRODUCT / "qa" / "reference_orders.py"))
    cases = reference["cases"]()
    assert len(cases) == 16
    assert len({case["name"] for case in cases}) == 16


def test_saved_order_counts_have_absolute_ranges_and_cached_totals():
    path = PRODUCT / "ecommerce_order_inventory_dashboard.xlsx"
    workbook = load_workbook(path, data_only=False)
    try:
        for row in range(7, 19):
            formula = workbook["Monthly Summary"][f"C{row}"].value
            assert "'Orders'!$L$7:$L$506" in formula
        assert workbook["Orders"]["L506"].data_type == "f"
        assert "capacity exceeded" in workbook["Dashboard"]["A8"].value
    finally:
        workbook.close()
    cached = load_workbook(path, data_only=True)
    try:
        assert [cached["Dashboard"][cell].value for cell in ("A6", "C6", "E6")] == [467, 7, 18]
    finally:
        cached.close()
