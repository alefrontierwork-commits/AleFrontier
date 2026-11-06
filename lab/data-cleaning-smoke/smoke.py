"""Check a small synthetic dataset without touching existing files."""

rows = [
    {"order_id": " A-1 ", "customer": "Ada"},
    {"order_id": "A-2", "customer": ""},
    {"order_id": "A-1", "customer": "Ada"},
    {"order_id": "", "customer": "Kim"},
]
seen = set()
duplicates = 0
missing_customer = 0
missing_order_id = 0
for row in rows:
    order_id = row["order_id"].strip()
    missing_customer += not row["customer"].strip()
    if not order_id:
        missing_order_id += 1
    elif order_id in seen:
        duplicates += 1
    else:
        seen.add(order_id)

result = (len(rows), missing_customer, duplicates, missing_order_id)
assert result == (4, 1, 1, 1), f"Unexpected result: {result}"
print(f"PASS: rows={result[0]}, missing_customer={result[1]}, "
      f"duplicate_order_id={result[2]}, missing_order_id={result[3]}")
