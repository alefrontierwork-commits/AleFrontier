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


if __name__ == "__main__":
    unittest.main()
