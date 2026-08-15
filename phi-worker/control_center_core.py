"""Core data layer for the AleFrontier Control Center.

This is a local, JSON-backed foundation for the Control Center specification.
It separates customers, work, payments, settings, and audit metadata while
using an on-disk transaction journal plus atomic replacement for recoverable
writes. It never writes customer contacts, raw mail, secrets, or tokens to the
audit log.
"""

from __future__ import annotations

import json
import os
import shutil
import uuid
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any


WORK_STATUSES = {"DRAFT", "APPROVED", "PC_QUEUED", "PC_PROCESSING", "COMPLETED", "FAILED", "ON_HOLD"}
PAYMENT_STATUSES = {"PLANNED", "RECEIVED", "CANCELLED"}
DATA_FILES = {"customers": ("customers.json", 1), "work_items": ("work_items.json", 2), "payments": ("payments.json", 1)}


def now() -> str:
    return datetime.now(UTC).isoformat()


def default_data_root() -> Path:
    return Path(os.getenv("ALEFRONTIER_DATA_ROOT", Path.home() / "AleFrontier" / "Data"))


@dataclass(frozen=True)
class AppConfig:
    device_role: str = "LAPTOP"
    data_root: str = ""
    queue_root: str = ""
    ollama_url: str = "http://127.0.0.1:11434"
    pc_qwen_model: str = "qwen3:8b"
    gmail_poll_minutes: int = 15
    pc_worker_seconds: int = 5
    auto_sync_minutes: int = 5


class ControlCenterRepository:
    def __init__(self, root: Path | str | None = None):
        self.root = Path(root) if root else default_data_root()
        self.transactions = self.root / "transactions"
        self.backups = self.root / "backups"
        self.audit_file = self.root / "audit.jsonl"
        self.root.mkdir(parents=True, exist_ok=True)
        self.transactions.mkdir(exist_ok=True)
        self.backups.mkdir(exist_ok=True)
        self.recover_incomplete_transactions()
        self._ensure_files()

    def _ensure_files(self) -> None:
        for key, (filename, version) in DATA_FILES.items():
            path = self.root / filename
            if not path.exists():
                self._atomic_write(path, {"schema_version": version, "items": []})
        config_path = self.root / "settings.json"
        if not config_path.exists():
            self._atomic_write(config_path, asdict(AppConfig(data_root=str(self.root))))

    @staticmethod
    def _atomic_write(path: Path, payload: Any) -> None:
        temporary = path.with_suffix(path.suffix + ".tmp")
        temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        temporary.replace(path)

    def _read_collection(self, key: str) -> dict:
        filename, version = DATA_FILES[key]
        payload = json.loads((self.root / filename).read_text(encoding="utf-8"))
        if not isinstance(payload, dict) or payload.get("schema_version") != version or not isinstance(payload.get("items"), list):
            raise ValueError(f"invalid {key} schema")
        return payload

    def _transaction(self, updates: dict[str, Any], event: str, details: dict[str, Any]) -> None:
        journal = self.transactions / f"txn-{uuid.uuid4().hex}.json"
        journal_payload = {"state": "PREPARED", "created_at": now(), "updates": updates, "event": event, "details": details}
        self._atomic_write(journal, journal_payload)
        for filename, payload in updates.items():
            self._atomic_write(self.root / filename, payload)
        journal_payload["state"] = "COMMITTED"
        self._atomic_write(journal, journal_payload)
        journal.unlink(missing_ok=True)
        self.audit(event, details)

    def recover_incomplete_transactions(self) -> None:
        for journal in self.transactions.glob("txn-*.json"):
            try:
                payload = json.loads(journal.read_text(encoding="utf-8"))
                if payload.get("state") == "PREPARED":
                    for filename, data in payload.get("updates", {}).items():
                        self._atomic_write(self.root / filename, data)
                journal.unlink(missing_ok=True)
            except (OSError, ValueError, json.JSONDecodeError):
                # Preserve unreadable journals for manual diagnosis.
                continue

    def audit(self, event: str, details: dict[str, Any]) -> None:
        # Callers may pass identifiers and booleans only. Enforce a small
        # metadata-only shape instead of trusting UI input.
        safe = {key: value for key, value in details.items() if key.endswith("_id") or key in {"status", "priority", "amount_present", "due_date_present", "count"} and isinstance(value, (str, bool, int))}
        with self.audit_file.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps({"at": now(), "event": event, "actor": "USER", "details": safe}, ensure_ascii=False) + "\n")

    def list_items(self, key: str) -> list[dict]:
        return self._read_collection(key)["items"]

    def create_customer(self, name: str, relationship: str = "NEW") -> dict:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("customer name is required")
        customers = self._read_collection("customers")
        customer = {"id": f"customer-{uuid.uuid4().hex[:8]}", "name": name.strip(), "relationship": relationship, "lifecycle_status": "ACTIVE", "created_at": now(), "updated_at": now()}
        customers["items"].append(customer)
        self._transaction({DATA_FILES["customers"][0]: customers}, "CUSTOMER_CREATED", {"customer_id": customer["id"]})
        return customer

    def create_work(self, title: str, customer_id: str, work_type: str, priority: str, description: str = "", due_date: str | None = None, expected_amount: int | None = None) -> dict:
        if not title.strip() or not customer_id or not work_type or priority not in {"LOW", "MEDIUM", "HIGH"}:
            raise ValueError("title, customer, work type, and valid priority are required")
        if expected_amount is not None and expected_amount < 0:
            raise ValueError("expected amount cannot be negative")
        if customer_id not in {item["id"] for item in self.list_items("customers")}:
            raise KeyError("customer_id")
        work = self._read_collection("work_items")
        item = {"id": f"work-{uuid.uuid4().hex[:8]}", "title": title.strip(), "customer_id": customer_id, "work_type": work_type, "description": description, "priority": priority, "status": "DRAFT", "due_date": due_date, "expected_amount": expected_amount, "contracted_amount": None, "created_at": now(), "updated_at": now()}
        work["items"].append(item)
        self._transaction({DATA_FILES["work_items"][0]: work}, "WORK_CREATED", {"work_id": item["id"], "customer_id": customer_id, "priority": priority, "amount_present": expected_amount is not None, "due_date_present": due_date is not None})
        return item

    def transition_work(self, work_id: str, target: str, note: str = "") -> dict:
        if target not in WORK_STATUSES:
            raise ValueError("unsupported work status")
        work = self._read_collection("work_items")
        item = next((entry for entry in work["items"] if entry["id"] == work_id), None)
        if not item:
            raise KeyError(work_id)
        allowed = {"DRAFT": {"APPROVED", "ON_HOLD"}, "APPROVED": {"PC_QUEUED", "ON_HOLD"}, "PC_QUEUED": {"PC_PROCESSING", "FAILED"}, "PC_PROCESSING": {"COMPLETED", "FAILED"}, "FAILED": {"ON_HOLD", "APPROVED"}, "ON_HOLD": {"DRAFT", "APPROVED"}, "COMPLETED": set()}
        if target not in allowed[item["status"]]:
            raise ValueError(f"invalid transition {item['status']} -> {target}")
        item["status"] = target
        item["updated_at"] = now()
        self._transaction({DATA_FILES["work_items"][0]: work}, "WORK_STATUS_CHANGED", {"work_id": work_id, "status": target})
        return item

    def add_payment(self, work_id: str, amount: int, status: str = "PLANNED", planned_date: str | None = None, paid_date: str | None = None) -> dict:
        if amount <= 0 or status not in PAYMENT_STATUSES:
            raise ValueError("payment amount/status invalid")
        if work_id not in {item["id"] for item in self.list_items("work_items")}:
            raise KeyError(work_id)
        payments = self._read_collection("payments")
        payment = {"id": f"payment-{uuid.uuid4().hex[:8]}", "work_id": work_id, "amount": amount, "status": status, "planned_date": planned_date, "paid_date": paid_date, "created_at": now()}
        payments["items"].append(payment)
        self._transaction({DATA_FILES["payments"][0]: payments}, "PAYMENT_RECORDED", {"payment_id": payment["id"], "work_id": work_id, "status": status})
        return payment

    def collected_amount(self, work_id: str) -> int:
        return sum(item["amount"] for item in self.list_items("payments") if item["work_id"] == work_id and item["status"] == "RECEIVED")

    def migration_preview(self, legacy_file: Path | str) -> dict:
        legacy = json.loads(Path(legacy_file).read_text(encoding="utf-8"))
        if not isinstance(legacy, list):
            raise ValueError("legacy agent_records must be a JSON array")
        return {"source_count": len(legacy), "work_items": len(legacy), "customers_created": 0, "amounts_missing": len(legacy), "approval_required": True}

    def backup(self, label: str = "manual") -> Path:
        target = self.backups / f"{label}-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
        target.mkdir()
        for filename, _ in DATA_FILES.values():
            shutil.copy2(self.root / filename, target / filename)
        shutil.copy2(self.root / "settings.json", target / "settings.json")
        if self.audit_file.exists():
            shutil.copy2(self.audit_file, target / "audit.jsonl")
        return target
