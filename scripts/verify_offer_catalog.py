"""Check catalog counts, tiers, bundle arithmetic and channel coverage."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
catalog = (ROOT / "docs/offer-catalog.md").read_text(encoding="utf-8")


def rows(section):
    return [tuple(cell.strip() for cell in line.strip("|").split("|"))
            for line in section.splitlines() if line.startswith("| ")]


individual = [r for r in rows(catalog.split("### Tier rule")[0])
              if re.fullmatch(r"(?:DC|BG|EC|AU)-0[1-4]", r[0])]
expected = {f"{prefix}-0{i}" for prefix in ("DC", "BG", "EC", "AU") for i in range(1, 5)}
assert len(individual) == 16 and {r[0] for r in individual} == expected
prices = {}
for row in individual:
    assert len(row) == 6 and all(row), row
    amounts = [int(n.replace(",", "")) for n in row[4].split(" / ")]
    assert len(amounts) == 3 and 0 < amounts[0] < amounts[1] < amounts[2], row
    prices[row[0]] = amounts[0]
tiers = [r for r in rows(catalog.split("### Bounded tier specifications")[1].split("## Purpose-based bundles")[0]) if r[0] in expected]
assert len(tiers) == 16 and {r[0] for r in tiers} == expected
assert all(len(r) == 4 and all(r) for r in tiers)
bundles = [r for r in rows(catalog.split("## Purpose-based bundles")[1].split("## Duplication review")[0]) if re.fullmatch(r"BU-0[1-4]", r[0])]
assert len(bundles) == 4 and len({r[0] for r in bundles}) == 4
for row in bundles:
    assert len(row) == 7 and all(row), row
    members = row[3].split(", ")
    assert len(members) == len(set(members)) and set(members) <= expected
    total = sum(prices[x] for x in members)
    price = int(row[5].replace(",", ""))
    assert 0 < price < total, row
    print(f"{row[0]}: Basic total {total}, bundle {price}, discount {(total-price)/total:.1%}")
overlay = catalog.split("### Current 13-channel allocation overlay")[1].split("### Product and offer readiness")[0]
channels = [r for r in rows(overlay) if len(r) == 3 and r[2].startswith(("HOLD:", "UNKNOWN:"))]
status = (ROOT / "docs/channel-account-status.md").read_text(encoding="utf-8")
status_names = {r[1] for r in rows(status) if r[0].isdigit()}
assert len(channels) == 13 and {r[0] for r in channels} == status_names
for row in channels:
    assert set(re.findall(r"(?:DC|BG|EC|AU|BU)-\d{2}", row[1])) <= expected | {r[0] for r in bundles}
print("PASS: 20 unique offers, 16 complete tier definitions, 4 discounted Basic bundles, 13 matched channels")
