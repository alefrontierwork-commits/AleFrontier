"""Build explicit buyer-only local packages and verify their extracted bytes."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = {
    "budget-tracker-local-review": ("02-budget-tracker", ("budget_expense_tracker.xlsx", "budget_tracker_script.gs", "QUICK_START.md")),
    "automation-starter-local-review": ("04-ai-automation-starter", ("workflow_checker.py", "workflow_template.json", "QUICK_START.md", "PROMPT_LIBRARY.md", "EXAMPLES.md")),
}


def main():
    report = ROOT / "reports/2026-10-19-due-work"
    output = report / "packages"
    output.mkdir(parents=True, exist_ok=True)
    receipts = []
    for name, (folder, files) in PACKAGES.items():
        source = ROOT / "products" / folder
        for filename in files:
            if not (source / filename).is_file():
                raise FileNotFoundError(filename)
        archive_path = output / (name + ".zip")
        with ZipFile(archive_path, "x", ZIP_DEFLATED) as archive:
            for filename in files:
                archive.write(source / filename, filename)
        with ZipFile(archive_path) as archive:
            assert archive.namelist() == list(files)
            assert archive.testzip() is None
            extracted = output / name
            extracted.mkdir(exist_ok=False)
            for filename in files:
                payload = archive.read(filename)
                assert payload == (source / filename).read_bytes()
                with (extracted / filename).open("xb") as handle:
                    handle.write(payload)
                assert (extracted / filename).read_bytes() == payload
        receipts.append({"file": archive_path.name, "sha256": hashlib.sha256(archive_path.read_bytes()).hexdigest(), "members": list(files), "extraction": "BYTE_IDENTICAL", "delivery": "LOCAL_ONLY_NOT_SENT"})
    with (report / "package_receipts.json").open("x", encoding="utf-8") as handle:
        json.dump(receipts, handle, indent=2)
    print(json.dumps(receipts, indent=2))


if __name__ == "__main__":
    main()
