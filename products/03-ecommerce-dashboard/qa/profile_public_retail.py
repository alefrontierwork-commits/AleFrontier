"""Read the local UCI workbook; emit aggregates only, never source records."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime
import hashlib
import json
from pathlib import Path
from openpyxl import load_workbook


def profile(path):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    workbook = load_workbook(path, read_only=True, data_only=True)
    rows = workbook.active.iter_rows(values_only=True)
    columns = list(next(rows))
    nulls, types, months = Counter(), defaultdict(Counter), Counter()
    invoices, products, seen = Counter(), defaultdict(set), set()
    count = duplicates = cancellations = negative = zero_price = 0
    dates = []
    for row in rows:
        count += 1
        duplicates += row in seen
        seen.add(row)
        for column, value in zip(columns, row):
            nulls[column] += value is None or value == ''
            types[column][type(value).__name__] += 1
        invoice, stock, _, quantity, date, price, *_ = row
        invoices[str(invoice)] += 1
        products[str(invoice)].add(str(stock))
        cancellations += str(invoice).upper().startswith('C')
        negative += isinstance(quantity, (int, float)) and quantity < 0
        zero_price += isinstance(price, (int, float)) and price == 0
        if isinstance(date, datetime):
            dates.append(date)
            months[date.strftime('%Y-%m')] += 1
    workbook.close()
    return dict(source='https://archive.ics.uci.edu/dataset/352/online+retail',
                doi='10.24432/C5BW33', licence='CC BY 4.0 (UCI page checked 2026-09-06)',
                sha256=digest, rows=count, columns=columns, null_counts=dict(nulls),
                types={k: dict(v) for k, v in types.items()},
                full_row_duplicate_excess=duplicates, invoice_count=len(invoices),
                invoices_with_multiple_rows=sum(v > 1 for v in invoices.values()),
                invoices_with_multiple_products=sum(len(v) > 1 for v in products.values()),
                cancellation_rows=cancellations, negative_quantity_rows=negative,
                zero_price_rows=zero_price, monthly_row_counts=dict(sorted(months.items())),
                date_min=min(dates).isoformat(), date_max=max(dates).isoformat(),
                representative_patterns=['multi-product invoices', 'missing customer IDs',
                                         'cancellation prefix', 'non-positive numeric values'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    print(json.dumps(profile(args.input), indent=2))
