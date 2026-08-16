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

    def test_customer_and_work_can_be_updated(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
            repo = ControlCenterRepository(directory)
            customer = repo.create_customer("기존 고객")
            work = repo.create_work("기존 업무", customer["id"], "OTHER", "LOW")
            changed_customer = repo.update_customer(customer["id"], "수정 고객", "REPEAT")
            changed_work = repo.update_work(work["id"], "수정 업무", "CONSULTING", "HIGH", expected_amount=300000)
            self.assertEqual(changed_customer["name"], "수정 고객")
            self.assertEqual(changed_work["expected_amount"], 300000)

    def test_boolean_amount_is_rejected_and_audit_values_are_scalar(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
            repo = ControlCenterRepository(directory)
            customer = repo.create_customer("고객")
            work = repo.create_work("업무", customer["id"], "OTHER", "LOW")
            with self.assertRaises(ValueError):
                repo.add_payment(work["id"], True)
            repo.audit("검증", {"unexpected_id": {"private": "value"}, "count": 1})
            last = json.loads((Path(directory) / "audit.jsonl").read_text(encoding="utf-8").splitlines()[-1])
            self.assertNotIn("unexpected_id", last["details"])

    def test_migration_preview_never_mutates_source(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
            root = Path(directory)
            legacy = root / "agent_records.json"
            legacy.write_text(json.dumps([{ "id": "old-1", "task": "legacy" }]), encoding="utf-8")
            repo = ControlCenterRepository(root / "data")
            self.assertTrue(repo.migration_preview(legacy)["approval_required"])
            self.assertEqual(json.loads(legacy.read_text(encoding="utf-8"))[0]["id"], "old-1")

    def test_legacy_import_is_sanitized_and_idempotent(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as directory:
            root = Path(directory)
            legacy = root / "agent_records.json"
            legacy.write_text(json.dumps([{
                "id": "old-1", "task": "기존 업무", "status": "APPROVED",
                "input": "person@example.com 원문은 가져오면 안 됨",
                "result": {"objective": "안전한 요약"},
            }], ensure_ascii=False), encoding="utf-8")
            repo = ControlCenterRepository(root / "data")
            first = repo.import_legacy_records(legacy)
            second = repo.import_legacy_records(legacy)
            stored = json.dumps(repo.list_items("work_items"), ensure_ascii=False)
            self.assertEqual(first["imported"], 1)
            self.assertEqual(second["imported"], 0)
            self.assertIn("안전한 요약", stored)
            self.assertNotIn("person@example.com", stored)


if __name__ == "__main__":
    unittest.main()
