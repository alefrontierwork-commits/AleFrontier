from __future__ import annotations

import sys
from pathlib import Path

from docx import Document


def main() -> None:
    for raw_path in sys.argv[1:]:
        path = Path(raw_path)
        print(f"\n===== {path} =====")
        doc = Document(path)
        for paragraph in doc.paragraphs:
            text = paragraph.text.strip()
            if text:
                print(text)
        for table_no, table in enumerate(doc.tables, start=1):
            print(f"[TABLE {table_no}]")
            for row in table.rows:
                values = [cell.text.replace("\n", " / ").strip() for cell in row.cells]
                print(" | ".join(values))


if __name__ == "__main__":
    main()
