"""Generate the public, synthetic CSV fixture for the data-cleaning example."""
from __future__ import annotations

import csv
from pathlib import Path


HEADERS = (
    "OrderID", "OrderDate", "CustomerName", "Email", "Phone", "Product",
    "Quantity", "UnitPrice", "Currency", "Status",
)

# All names, contacts, identifiers, and transactions below are invented. The
# distribution deliberately contains common first-pass cleaning cases only.
ROWS = (
    ("SYN-1001", "2026-01-05", "  joon kim", "joon.kim@example.test", "010-1111-2222", "Wireless Mouse", "2", "15.99", "USD", "Completed"),
    ("SYN-1002", "01/06/2026", "Mina Lee ", "mina.lee@example.test", "+1 (555) 010-0202", "usb-c cable", "1", "9.50", "USD", "Completed"),
    ("SYN-1003", "6-Jan-26", "Sora Park", "", "5550100303", "Bluetooth Speaker", "-1", "45.00", "EUR", "Returned"),
    ("SYN-1004", "2026-01-07", "Evan Choi", "evan.choi@example.test", "010-4444-5555", "Laptop Stand", "1", "32.00", "USD", "Completed"),
    ("SYN-1004", "2026-01-07", "Evan Choi", "evan.choi@example.test", "010-4444-5555", "Laptop Stand", "1", "32.00", "USD", "Completed"),
    ("SYN-1005", "2026.01.08", "SARA KIM", "sara.kim@example.test", "010-6666-7777", "  Phone Case", "3", "8.75", "KRW", "Completed"),
    ("SYN-1006", "2026-01-09", "", "nora.patel@example.test", "010-8888-9999", "HDMI Cable", "2", "6.25", "USD", "Completed"),
    ("SYN-1007", "09/01/2026", "Chris Han", "chris.han@example.test", "010-1010-2020", "Webcam", "-2", "55.00", "USD", "Completed"),
    ("SYN-1008", "2026-01-10", "Anna Novak", "anna.novak@example.test", "+44 20 7946 0958", "Keyboard", "1", "41.20", "EUR", "Completed"),
    ("SYN-1009", "10-Jan-2026", "david o'neil", "david.oneil@example.test", "010-3030-4040", "Monitor Arm", "1", "68.00", "USD", "Completed"),
    ("SYN-1010", "2026-01-11", "Grace Seo", "grace.seo@example.test", "010-5050-6060", "Desk Mat", "2", "12.50", "KRW", "Completed"),
    ("SYN-1011", "11/01/2026", "Peter Wu", "peter.wu@example.test", "010-7070-8080", "USB Hub", "1", "19.99", "USD", "Cancelled"),
    ("SYN-1012", "2026-01-12", "Nina Alvarez", "", "010-9090-1010", "Mechanical Keyboard", "1", "89.00", "USD", "Completed"),
    ("SYN-1013", "13.01.2026", "  Emma Ross  ", "emma.ross@example.test", "010-1212-3434", "Cable Organizer", "2", "7.00", "USD", "Completed"),
    ("SYN-1014", "2026-01-14", "Ravi Shah", "ravi.shah@example.test", "010-5656-7878", "Laptop Sleeve", "1", "24.00", "USD", "Completed"),
    ("SYN-1015", "15/01/2026", "Olivia Brown", "olivia.brown@example.test", "010-7878-9090", "Bluetooth Adapter", "1", "14.00", "KRW", "Completed"),
)


def main() -> None:
    target = Path(__file__).with_name("synthetic_messy_orders.csv")
    with target.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(HEADERS)
        writer.writerows(ROWS)
    print(f"Wrote {len(ROWS)} synthetic rows to {target}")


if __name__ == "__main__":
    main()
