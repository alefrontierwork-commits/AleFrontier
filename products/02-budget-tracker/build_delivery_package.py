"""Build and check the buyer-only Budget & Expense Tracker v1 ZIP."""
import argparse
import sys
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from openpyxl import load_workbook


ROOT = Path(__file__).parent
OUTPUT = ROOT / "dist" / "budget-expense-tracker-v1.zip"
BUYER_FILES = (
    "budget_expense_tracker.xlsx",
    "budget_tracker_script.gs",
    "QUICK_START.md",
)
EXPECTED_SHEETS = ["Dashboard", "Transactions", "Categories", "Monthly Summary", "Instructions"]
INTERNAL_MARKERS = (".py", ".mjs", ".png", "LISTING", "BUYER_SUPPORT", "RECORD", "backups/", "DELIVERY_PACKAGE")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def build(output: Path = OUTPUT) -> Path:
    missing = [name for name in BUYER_FILES if not (ROOT / name).is_file()]
    if missing:
        raise FileNotFoundError(f"missing buyer deliverable(s): {', '.join(missing)}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", ZIP_DEFLATED) as archive:
        for name in BUYER_FILES:
            archive.write(ROOT / name, arcname=name)
    return output


def check(zip_path: Path, extract_to: Path) -> None:
    require(zip_path.is_file(), f"missing buyer delivery ZIP: {zip_path}")
    with ZipFile(zip_path) as archive:
        require(archive.testzip() is None, "delivery ZIP failed its CRC check")
        names = tuple(archive.namelist())
        require(names == BUYER_FILES, f"delivery ZIP contents do not match the buyer-file contract: {names}")
        require(not [n for n in names if any(m in n for m in INTERNAL_MARKERS)], "delivery ZIP contains internal files")
        for name in BUYER_FILES:
            require(archive.read(name) == (ROOT / name).read_bytes(), f"delivery ZIP contains a stale copy of {name}")
        archive.extractall(extract_to)
    workbook = load_workbook(extract_to / "budget_expense_tracker.xlsx", read_only=True)
    try:
        require(workbook.sheetnames == EXPECTED_SHEETS, f"extracted workbook has unexpected tabs: {workbook.sheetnames}")
    finally:
        workbook.close()
    script = (extract_to / "budget_tracker_script.gs").read_text(encoding="utf-8")
    require("function onOpen" in script, "extracted Apps Script is missing onOpen")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT, help="ZIP path (default: dist/budget-expense-tracker-v1.zip)")
    parser.add_argument("--extract-dir", type=Path, help="empty folder used to re-open the ZIP (default: a temporary folder)")
    args = parser.parse_args()

    zip_path = build(args.output)
    if args.extract_dir:
        args.extract_dir.mkdir(parents=True, exist_ok=True)
        require(not any(args.extract_dir.iterdir()), f"extract folder is not empty: {args.extract_dir}")
        check(zip_path, args.extract_dir)
    else:
        with tempfile.TemporaryDirectory(prefix="budget-tracker-zip-") as folder:
            check(zip_path, Path(folder))
    print(f"Built and re-opened buyer-only delivery ZIP: {zip_path} ({len(BUYER_FILES)} files, {len(EXPECTED_SHEETS)} workbook tabs)")


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, FileNotFoundError) as error:
        sys.exit(f"Budget tracker delivery check failed: {error}")
