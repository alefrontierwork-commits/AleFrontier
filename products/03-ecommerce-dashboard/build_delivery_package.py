"""Build the buyer-only Ecommerce Dashboard v1 ZIP."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).parent
OUTPUT = ROOT / "dist" / "ecommerce-order-inventory-dashboard-v1.zip"
BUYER_FILES = ("ecommerce_order_inventory_dashboard.xlsx", "QUICK_START.md")


def main() -> None:
    missing = [name for name in BUYER_FILES if not (ROOT / name).is_file()]
    if missing:
        raise FileNotFoundError(f"missing buyer deliverable(s): {', '.join(missing)}")
    OUTPUT.parent.mkdir(exist_ok=True)
    with ZipFile(OUTPUT, "w", ZIP_DEFLATED) as archive:
        for name in BUYER_FILES:
            archive.write(ROOT / name, arcname=name)
    with ZipFile(OUTPUT) as archive:
        if tuple(archive.namelist()) != BUYER_FILES:
            raise AssertionError("delivery ZIP contains unexpected files")
    print(f"Built buyer-only delivery ZIP: {OUTPUT}")


if __name__ == "__main__":
    main()
