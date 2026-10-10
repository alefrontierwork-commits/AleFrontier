"""Collect 2015-2024 Garak wholesale cabbage prices from data.go.kr."""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlencode
from urllib.request import Request, urlopen


API_URL = "https://apis.data.go.kr/B552845/perDay/price"
CATEGORY_CODE = "200"  # vegetables
ITEM_CODE = "211"  # cabbage
WHOLESALE_CODE = "02"  # wholesale intermediary price
MARKET_CODE = "0110211"  # Garak wholesale market
REGION_CODE = "1101"  # Seoul
GRADE_CODE = "04"  # commercial grade
VARIETIES = {
    "01": "봄",
    "02": "여름(고랭지)",
    "03": "가을",
    "06": "월동",
}
PAGE_SIZE = 200  # assignment request format
FIELDS = (
    "exmn_ymd", "se_cd", "se_nm", "ctgry_cd", "ctgry_nm",
    "item_cd", "item_nm", "vrty_cd", "vrty_nm", "grd_cd", "grd_nm",
    "sgg_cd", "sgg_nm", "unit", "unit_sz", "mrkt_cd", "mrkt_nm",
    "exmn_dd_prc", "exmn_dd_cnvs_prc", "orgnl_reg_dt",
)


class CollectionError(Exception):
    """A safe-to-display error that does not contain the service key."""


def request_page(key: str, year: int, variety: str, page: int, opener=urlopen):
    params = {
        "serviceKey": unquote(key),  # accepts decoding or encoding key; urlencode encodes once
        "returnType": "JSON",
        "pageNo": page,
        "numOfRows": PAGE_SIZE,
        "cond[exmn_ymd::GTE]": f"{year}0101",
        "cond[exmn_ymd::LTE]": f"{year}1231",
        "cond[se_cd::EQ]": WHOLESALE_CODE,
        "cond[ctgry_cd::EQ]": CATEGORY_CODE,
        "cond[item_cd::EQ]": ITEM_CODE,
        "cond[grd_cd::EQ]": GRADE_CODE,
        "cond[sgg_cd::EQ]": REGION_CODE,
        "cond[vrty_cd::EQ]": variety,
        "cond[mrkt_cd::EQ]": MARKET_CODE,
    }
    request = Request(
        f"{API_URL}?{urlencode(params)}",
        headers={"Accept": "application/json", "User-Agent": "garak-cabbage-collector/1.0"},
    )
    for attempt in range(3):
        try:
            with opener(request, timeout=30) as response:
                payload = json.load(response)
            break
        except HTTPError as exc:
            if exc.code not in {429, 500, 502, 503, 504} or attempt == 2:
                raise CollectionError(f"API HTTP error {exc.code}") from None
        except (URLError, TimeoutError):
            if attempt == 2:
                raise CollectionError("API connection failed after three attempts") from None
        except (ValueError, UnicodeError):
            raise CollectionError("API response was not valid JSON") from None
        time.sleep(2**attempt)

    if not isinstance(payload, dict):
        raise CollectionError("API response root was not an object")
    root = payload.get("response", payload)
    if not isinstance(root, dict):
        raise CollectionError("API response wrapper was invalid")
    header = root.get("header") or {}
    code = str(header.get("resultCode", ""))
    if code not in {"0", "00", "0000", "NORMAL_SERVICE"}:
        raise CollectionError(f"API resultCode={code or 'missing'}")
    body = root.get("body") or {}
    try:
        total = int(str(body["totalCount"]).replace(",", ""))
        items = body.get("items") or {}
        rows = items.get("item", []) if isinstance(items, dict) else items
        if isinstance(rows, dict):
            rows = [rows]
        if not isinstance(rows, list) or total < 0:
            raise ValueError
    except (KeyError, TypeError, ValueError):
        raise CollectionError("API pagination fields were invalid") from None
    return rows, total, code


def validate_row(row: dict, year: int, variety: str) -> dict:
    if not isinstance(row, dict):
        raise CollectionError("API item was not an object")
    date_text = "".join(ch for ch in str(row.get("exmn_ymd", "")) if ch.isdigit())
    try:
        date = datetime.strptime(date_text, "%Y%m%d")
    except ValueError:
        raise CollectionError("API item had an invalid survey date") from None
    expected = {
        "se_cd": WHOLESALE_CODE,
        "ctgry_cd": CATEGORY_CODE,
        "item_cd": ITEM_CODE,
        "grd_cd": GRADE_CODE,
        "sgg_cd": REGION_CODE,
        "vrty_cd": variety,
        "mrkt_cd": MARKET_CODE,
    }
    if date.year != year or any(str(row.get(k, "")) != v for k, v in expected.items()):
        raise CollectionError("API returned an item outside the requested filters")
    return {field: row.get(field, "") for field in FIELDS}


def collect(key: str, years=range(2015, 2025), varieties=VARIETIES, opener=urlopen):
    all_rows = []
    for year in years:
        for variety, name in varieties.items():
            page = 1
            found = 0
            while True:
                rows, total, code = request_page(key, year, variety, page, opener)
                if not rows and found < total:
                    raise CollectionError("API pagination stopped before totalCount")
                all_rows.extend(validate_row(row, year, variety) for row in rows)
                found += len(rows)
                if found > total:
                    raise CollectionError("API returned more rows than totalCount")
                if found >= total:
                    print(f"API_CALL_SUCCESS year={year} variety={name} rows={found} resultCode={code}")
                    break
                page += 1
                time.sleep(0.2)
    if not all_rows:
        raise CollectionError("API returned no cabbage price rows for the requested period")
    return all_rows


def save_csv(rows: list[dict], destination: Path):
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8-sig", newline="", suffix=".tmp",
            dir=destination.parent, delete=False,
        ) as output:
            temporary = Path(output.name)
            writer = csv.DictWriter(output, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
        os.replace(temporary, destination)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start-year", type=int, default=2015)
    parser.add_argument("--end-year", type=int, default=2024)
    parser.add_argument(
        "--output", type=Path,
        default=Path(__file__).with_name("garak_cabbage_2015_2024.csv"),
    )
    args = parser.parse_args(argv)
    if not 2015 <= args.start_year <= args.end_year <= 2024:
        parser.error("years must be within 2015-2024 and start <= end")
    key = os.environ.get("DATA_GO_KR_SERVICE_KEY", "").strip()
    if not key:
        print("ERROR: set DATA_GO_KR_SERVICE_KEY locally; never paste the key into code or screenshots", file=sys.stderr)
        return 2
    try:
        rows = collect(key, range(args.start_year, args.end_year + 1))
        save_csv(rows, args.output)
    except CollectionError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"COLLECTION_COMPLETE years={args.start_year}-{args.end_year} rows={len(rows)} file={args.output}")
    print("All requested year-variety windows were checked; no missing survey day was invented.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
