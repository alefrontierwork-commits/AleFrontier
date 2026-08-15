import json
import tempfile
import unittest
from pathlib import Path

from control_center_core import ControlCenterRepository


class ControlCenterRepositoryTests(unittest.TestCase):
    def test_customer_work_payment_and_metadata_only_audit(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
            repo = ControlCenterRepository(directory)
            customer = repo.create_customer("A Company")
            work = repo.create_work("Lead automation", customer["id"], "AUTOMATION_DEVELOPMENT", "HIGH", description="private email body must not be logged", expected_amount=2000000)
            repo.transition_work(work["id"], "APPROVED")
            payment = repo.add_payment(work["id"], 1000000, "RECEIVED")
            self.assertEqual(payment["work_id"], work["id"])
            self.assertEqual(repo.collected_amount(work["id"]), 1000000)
            audit = (Path(directory) / "audit.jsonl").read_text(encoding="utf-8")
            self.assertNotIn("private email body", audit)
            self.assertNotIn("A Company", audit)

    def test_invalid_transition_does_not_mutate_work(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
            repo = ControlCenterRepository(directory)
            customer = repo.create_customer("A")
            work = repo.create_work("W", customer["id"], "AUTOMATION_DEVELOPMENT", "LOW")
            with self.assertRaises(ValueError):
                repo.transition_work(work["id"], "COMPLETED")
            self.assertEqual(repo.list_items("work_items")[0]["status"], "DRAFT")

    def test_migration_preview_never_mutates_source(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
            root = Path(directory)
            legacy = root / "agent_records.json"
            legacy.write_text(json.dumps([{ "id": "old-1", "task": "legacy" }]), encoding="utf-8")
            repo = ControlCenterRepository(root / "data")
            self.assertTrue(repo.migration_preview(legacy)["approval_required"])
            self.assertEqual(json.loads(legacy.read_text(encoding="utf-8"))[0]["id"], "old-1")


if __name__ == "__main__":
    unittest.main()
