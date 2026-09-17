from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).parent))
from csv_intake import validate_csv


SAMPLES = Path(__file__).parent / "samples"


class CsvIntakeTests(unittest.TestCase):
    def test_valid_synthetic_input_is_accepted(self):
        self.assertEqual(
            validate_csv(SAMPLES / "valid_records.csv"),
            {"status": "ACCEPTED", "accepted_rows": 2, "issues": []},
        )

    def test_invalid_synthetic_input_stops_for_review(self):
        self.assertEqual(
            validate_csv(SAMPLES / "invalid_records.csv"),
            {
                "status": "REVIEW",
                "accepted_rows": 0,
                "issues": [
                    "line_2:blank_record_id",
                    "line_2:non_positive_amount",
                    "line_2:invalid_event_date",
                ],
            },
        )

    def test_reordered_required_columns_are_accepted(self):
        self.assertEqual(
            validate_csv(SAMPLES / "d03_reordered_columns.csv"),
            {"status": "ACCEPTED", "accepted_rows": 1, "issues": []},
        )

    def test_missing_required_column_stops_for_review(self):
        self.assertEqual(
            validate_csv(SAMPLES / "d03_missing_column.csv"),
            {"status": "REVIEW", "accepted_rows": 0, "issues": ["missing_columns:event_date"]},
        )

    def test_duplicate_column_stops_for_review_before_row_parsing(self):
        self.assertEqual(
            validate_csv(SAMPLES / "d03_duplicate_column.csv"),
            {"status": "REVIEW", "accepted_rows": 0, "issues": ["duplicate_columns:record_id"]},
        )

    def test_unexpected_column_stops_for_review_before_row_parsing(self):
        self.assertEqual(
            validate_csv(SAMPLES / "d03_unexpected_column.csv"),
            {"status": "REVIEW", "accepted_rows": 0, "issues": ["unexpected_columns:source_system"]},
        )

    def test_invalid_record_id_stops_for_review(self):
        self.assertEqual(
            validate_csv(SAMPLES / "d04_invalid_record_id.csv"),
            {"status": "REVIEW", "accepted_rows": 0, "issues": ["line_2:invalid_record_id"]},
        )

    def test_duplicate_record_id_stops_for_review_on_second_occurrence(self):
        self.assertEqual(
            validate_csv(SAMPLES / "d04_duplicate_record_id.csv"),
            {"status": "REVIEW", "accepted_rows": 0, "issues": ["line_3:duplicate_record_id"]},
        )

    def test_record_id_length_boundary_accepts_64_and_rejects_65_characters(self):
        self.assertEqual(
            validate_csv(SAMPLES / "d04_record_id_length_boundary.csv"),
            {"status": "REVIEW", "accepted_rows": 0, "issues": ["line_3:invalid_record_id"]},
        )

    def test_leap_day_is_accepted_in_a_leap_year(self):
        self.assertEqual(
            validate_csv(SAMPLES / "d08_valid_leap_day.csv"),
            {"status": "ACCEPTED", "accepted_rows": 1, "issues": []},
        )

    def test_non_leap_year_february_29_is_rejected(self):
        self.assertEqual(
            validate_csv(SAMPLES / "d08_non_leap_year_february_29.csv"),
            {"status": "REVIEW", "accepted_rows": 0, "issues": ["line_2:invalid_event_date"]},
        )

    def test_impossible_calendar_dates_are_rejected(self):
        self.assertEqual(
            validate_csv(SAMPLES / "d08_impossible_calendar_dates.csv"),
            {
                "status": "REVIEW",
                "accepted_rows": 0,
                "issues": ["line_2:invalid_event_date", "line_3:invalid_event_date"],
            },
        )

    def test_event_date_must_use_extended_iso_date_format(self):
        self.assertEqual(
            validate_csv(SAMPLES / "d08_compact_iso_date.csv"),
            {"status": "REVIEW", "accepted_rows": 0, "issues": ["line_2:invalid_event_date"]},
        )


if __name__ == "__main__":
    unittest.main()
