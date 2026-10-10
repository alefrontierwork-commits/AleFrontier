"""Contract checks using synthetic API responses; no credential or network."""

import importlib.util
import io
import json
import unittest
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


spec = importlib.util.spec_from_file_location("garak_collect", Path(__file__).with_name("collect.py"))
collector = importlib.util.module_from_spec(spec)
spec.loader.exec_module(collector)


class CollectorTests(unittest.TestCase):
    def test_paginated_collection_uses_assignment_filters_and_keeps_all_units(self):
        seen = []

        def opener(request, timeout):
            query = parse_qs(urlsplit(request.full_url).query)
            seen.append(query)
            self.assertEqual(timeout, 30)
            self.assertEqual(query["cond[exmn_ymd::GTE]"], ["20150101"])
            self.assertEqual(query["cond[exmn_ymd::LTE]"], ["20151231"])
            self.assertEqual(query["cond[se_cd::EQ]"], ["02"])
            self.assertEqual(query["cond[ctgry_cd::EQ]"], ["200"])
            self.assertEqual(query["cond[item_cd::EQ]"], ["211"])
            self.assertEqual(query["cond[grd_cd::EQ]"], ["04"])
            self.assertEqual(query["cond[sgg_cd::EQ]"], ["1101"])
            self.assertEqual(query["cond[mrkt_cd::EQ]"], ["0110211"])
            self.assertEqual(query["numOfRows"], ["200"])
            page = int(query["pageNo"][0])
            row = {
                "exmn_ymd": "20150102", "se_cd": "02", "ctgry_cd": "200",
                "item_cd": "211", "vrty_cd": "01", "mrkt_cd": "0110211",
                "grd_cd": "04", "sgg_cd": "1101", "exmn_dd_prc": str(page * 1000),
                "unit": f"{page}포기",
            }
            body = {"header": {"resultCode": "00"}, "body": {"totalCount": 2, "items": {"item": [row]}}}
            return io.BytesIO(json.dumps(body).encode())

        rows = collector.collect("a%2Fb", years=[2015], varieties={"01": "봄"}, opener=opener)
        self.assertEqual(len(rows), 2)
        self.assertEqual([x["unit"] for x in rows], ["1포기", "2포기"])
        self.assertEqual(len(seen), 2)
        self.assertEqual(seen[0]["serviceKey"], ["a/b"])
        self.assertEqual([x["pageNo"][0] for x in seen], ["1", "2"])

    def test_wrong_market_is_rejected_instead_of_saved(self):
        row = {
            "exmn_ymd": "20240102", "se_cd": "02", "ctgry_cd": "200",
            "item_cd": "211", "vrty_cd": "01", "mrkt_cd": "9999999",
            "grd_cd": "04", "sgg_cd": "1101",
        }
        with self.assertRaisesRegex(collector.CollectionError, "outside the requested filters"):
            collector.validate_row(row, 2024, "01")

    def test_other_grade_is_rejected_instead_of_saved(self):
        row = {
            "exmn_ymd": "20240102", "se_cd": "02", "ctgry_cd": "200",
            "item_cd": "211", "vrty_cd": "01", "mrkt_cd": "0110211",
            "grd_cd": "05", "sgg_cd": "1101",
        }
        with self.assertRaisesRegex(collector.CollectionError, "outside the requested filters"):
            collector.validate_row(row, 2024, "01")

    def test_other_region_is_rejected_instead_of_saved(self):
        row = {
            "exmn_ymd": "20240102", "se_cd": "02", "ctgry_cd": "200",
            "item_cd": "211", "vrty_cd": "01", "mrkt_cd": "0110211",
            "grd_cd": "04", "sgg_cd": "9999",
        }
        with self.assertRaisesRegex(collector.CollectionError, "outside the requested filters"):
            collector.validate_row(row, 2024, "01")

    def test_api_error_does_not_include_service_key(self):
        def opener(request, timeout):
            return io.BytesIO(json.dumps({"header": {"resultCode": "30"}}).encode())

        with self.assertRaises(collector.CollectionError) as captured:
            collector.request_page("private%2Fkey", 2024, "01", 1, opener)
        self.assertNotIn("private", str(captured.exception))


if __name__ == "__main__":
    unittest.main()
