"""Verify the locally deliverable Ecommerce Order & Inventory Dashboard v1."""
from pathlib import Path

from openpyxl import load_workbook


ROOT = Path(__file__).parent
REQUIRED = (
    "ecommerce_order_inventory_dashboard.xlsx",
    "QUICK_START.md",
    "PRODUCT_SCOPE.md",
    "LISTING.md",
    "build_workbook.mjs",
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    for name in REQUIRED:
        require((ROOT / name).is_file(), f"missing product artifact: {name}")
    workbook = load_workbook(ROOT / "ecommerce_order_inventory_dashboard.xlsx", data_only=False)
    require(tuple(workbook.sheetnames) == ("Dashboard", "Orders", "Inventory", "Monthly Summary", "Instructions"), "unexpected workbook tabs")
    require(
        tuple(cell.value for cell in workbook["Orders"][6]) == (
            "OrderID", "OrderDate", "Channel", "SKU", "Product", "Status", "Quantity", "UnitPrice", "Eligible Sales", "Eligible Units", "Order QA", "Order Count",
        ),
        "Orders headers do not match the input contract",
    )
    require(tuple(cell.value for cell in workbook["Inventory"][6]) == ("SKU", "Product", "OnHand", "ReorderPoint", "UnitCost", "Risk Flag"), "Inventory headers do not match the input contract")
    dashboard = workbook["Dashboard"]
    require([dashboard[cell].value for cell in ("A5", "C5", "E5", "G5", "I5")] == ["NET SALES", "FULFILLED ORDERS", "UNITS SOLD", "UNITS AT RISK", "LOW-STOCK SKUS"], "dashboard KPI labels changed")
    require(all(isinstance(dashboard[cell].value, str) and dashboard[cell].value.startswith("=") for cell in ("A6", "C6", "E6", "G6", "I6")), "dashboard KPIs must be formulas")
    orders = workbook["Orders"]
    order_qa = orders["K17"].value
    require(order_qa.startswith("=IF(COUNTA(A17:H17)"), "order QA formula missing")
    for required_message in (
        "REVIEW: identical order lines",
        "REVIEW: missing Channel",
        "REVIEW: missing SKU",
        "REVIEW: missing OrderID",
        "REVIEW: invalid status",
        "REVIEW: invalid OrderDate",
        "REVIEW: invalid quantity",
        "REVIEW: invalid UnitPrice",
    ):
        require(required_message in order_qa, f"order QA does not detect {required_message}")
    require(order_qa == orders["K18"].value.replace("18", "17"), "order QA formula is not filled consistently")
    require(orders['L506'].data_type == 'f', 'unique order count helper missing')
    require('capacity exceeded' in dashboard['A8'].value, 'overflow warning missing')
    require(workbook["Inventory"]["F7"].value.startswith("=IF(A7"), "stock-risk formula missing")
    for sheet in workbook.worksheets:
        for row in sheet.iter_rows():
            for cell in row:
                require(cell.value not in {"#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A"}, f"formula error literal at {sheet.title}!{cell.coordinate}")
    print("Product verification passed: 5 artifacts, 5 workbook tabs, 5 formula-driven KPIs, duplicate-order QA, and stock-risk formulas.")


if __name__ == "__main__":
    main()
