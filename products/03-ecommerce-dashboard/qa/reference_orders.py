"""Independent Decimal oracle, not an implementation of Excel formulas."""
from collections import Counter, defaultdict
from datetime import datetime
from decimal import Decimal
import json
from pathlib import Path


def materialize(case):
    return case.get('rows') or [[f'SYN-CAP-{i}', '2028-01-01', 'Demo', 'SKU-A',
                               'Item', 'Paid', 1, 1] for i in range(case['generate'])]


def evaluate(rows):
    def key(row):
        return tuple(v.casefold() if isinstance(v, str) else v for v in row)
    copies = Counter(key(r) for r in rows)
    errors, eligible = [], []
    for index, row in enumerate(rows[:500]):
        if all(v is None or v == '' for v in row):
            continue
        oid, date, channel, sku, product, status, qty, price = row
        bad = copies[key(row)] > 1 or any(not str(v).strip() for v in (oid, channel, sku))
        try:
            parsed = datetime.fromisoformat(date)
        except (TypeError, ValueError):
            bad = True
        bad |= status not in ('Paid', 'Shipped', 'Delivered', 'Cancelled', 'Returned')
        bad |= not isinstance(qty, (int, float)) or isinstance(qty, bool) or qty <= 0
        bad |= not isinstance(price, (int, float)) or isinstance(price, bool) or price < 0
        if bad:
            errors.append(index + 7)
        elif status in ('Paid', 'Shipped', 'Delivered'):
            eligible.append((oid.casefold(), channel.casefold(), parsed, Decimal(str(qty)), Decimal(str(price))))
    if len(rows) > 500:
        return dict(totals=[None, None, None, len(errors)], errors=errors, monthly={}, overflow=True)
    months = defaultdict(lambda: [Decimal(0), 0, Decimal(0)])
    order_dates = {}
    for oid, channel, date, qty, price in eligible:
        month = date.strftime('%Y-%m')
        months[month][0] += qty * price
        months[month][2] += qty
        order_dates[(channel, oid)] = min(date, order_dates.get((channel, oid), date))
    for date in order_dates.values():
        months[date.strftime('%Y-%m')][1] += 1
    return dict(totals=[float(sum(q*p for _,_,_,q,p in eligible)), len(order_dates),
                        float(sum(q for _,_,_,q,_ in eligible)), len(errors)], errors=errors,
                monthly={m: [float(v[0]), v[1], float(v[2])] for m,v in months.items()}, overflow=False)


def cases():
    result = []
    for case in json.loads(Path(__file__).with_name('synthetic_cases.json').read_text()):
        rows = materialize(case)
        oracle = evaluate(rows)
        assert oracle['totals'] == case['expected'], (case['name'], oracle, case['expected'])
        result.append(dict(name=case['name'], rows=rows, **oracle))
    return result


if __name__ == '__main__':
    print(json.dumps(cases()))
