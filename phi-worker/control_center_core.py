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

from pc_sync import dispatch_payload, queue_paths


WORK_STATUSES = {"DRAFT", "APPROVED", "PC_QUEUED", "PC_PROCESSING", "COMPLETED", "FAILED", "ON_HOLD"}
PAYMENT_STATUSES = {"PLANNED", "RECEIVED", "CANCELLED"}
WORK_TRANSITIONS = {
    "DRAFT": {"APPROVED", "ON_HOLD"},
    "APPROVED": {"PC_QUEUED", "ON_HOLD"},
    "PC_QUEUED": {"PC_PROCESSING", "FAILED"},
    "PC_PROCESSING": {"COMPLETED", "FAILED"},
    "FAILED": {"ON_HOLD", "APPROVED"},
    "ON_HOLD": {"DRAFT", "APPROVED"},
    "COMPLETED": set(),
}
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
    auto_sync_enabled: bool = True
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
        self.settings_file = self.root / "settings.json"
        self.root.mkdir(parents=True, exist_ok=True)
        self.transactions.mkdir(exist_ok=True)
        self.backups.mkdir(exist_ok=True)
        self.recover_incomplete_transactions()
        self._ensure_files()

    def _read_json(self, path: Path):
        return json.loads(path.read_text(encoding="utf-8"))

    def _ensure_files(self) -> None:
        for key, (filename, version) in DATA_FILES.items():
            path = self.root / filename
            if not path.exists():
                self._atomic_write(path, {"schema_version": version, "items": []})
        config_path = self.settings_file
        if not config_path.exists():
            base = asdict(AppConfig(data_root=str(self.root)))
            self._atomic_write(config_path, base)
        else:
            payload = self._read_json(config_path)
            if not isinstance(payload, dict) or payload.get("schema_version") == "legacy":
                payload = asdict(AppConfig(data_root=str(self.root)))
            else:
                base = asdict(AppConfig(data_root=str(self.root)))
                payload = {**base, **payload}
            if os.getenv("ALEFRONTIER_DATA_ROOT"):
                payload["data_root"] = os.getenv("ALEFRONTIER_DATA_ROOT")
            if os.getenv("ALEFRONTIER_PC_QUEUE"):
                payload["queue_root"] = os.getenv("ALEFRONTIER_PC_QUEUE")
            if os.getenv("ALEFRONTIER_CONTROL_CENTER_DEVICE_ROLE"):
                payload["device_role"] = os.getenv("ALEFRONTIER_CONTROL_CENTER_DEVICE_ROLE")
            if payload != self._read_json(config_path):
                self._atomic_write(config_path, payload)

    @staticmethod
    def _coerce_positive_int(value, default: int) -> int:
        if not isinstance(value, int):
            try:
                value = int(value)
            except (TypeError, ValueError):
                return default
        if value < 0:
            return default
        return value

    @staticmethod
    def _coerce_bool(value, default: bool) -> bool:
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            return value.strip().lower() in {"1", "true", "yes", "on"}
        return default

    def read_settings(self) -> AppConfig:
        env_data_root = os.getenv("ALEFRONTIER_DATA_ROOT")
        env_queue_root = os.getenv("ALEFRONTIER_PC_QUEUE")
        env_device_role = os.getenv("ALEFRONTIER_CONTROL_CENTER_DEVICE_ROLE")
        payload = self._read_json(self.settings_file)
        if not isinstance(payload, dict):
            base = AppConfig(data_root=env_data_root or str(self.root), queue_root=env_queue_root or "")
            return base
        device_role = env_device_role or payload.get("device_role", "LAPTOP") or "LAPTOP"
        device_role = device_role.upper() if isinstance(device_role, str) else "LAPTOP"
        if device_role not in {"LAPTOP", "PC", "DESKTOP", "NOTEBOOK"}:
            device_role = "LAPTOP"
        queue_root = payload.get("queue_root", "") or ""
        if env_queue_root:
            queue_root = env_queue_root
        return AppConfig(
            device_role=device_role,
            data_root=env_data_root or payload.get("data_root", str(self.root)) or str(self.root),
            queue_root=queue_root,
            auto_sync_enabled=self._coerce_bool(payload.get("auto_sync_enabled"), True),
            ollama_url=payload.get("ollama_url", "http://127.0.0.1:11434"),
            pc_qwen_model=payload.get("pc_qwen_model", "qwen3:8b"),
            gmail_poll_minutes=self._coerce_positive_int(payload.get("gmail_poll_minutes"), 15),
            pc_worker_seconds=self._coerce_positive_int(payload.get("pc_worker_seconds"), 5),
            auto_sync_minutes=self._coerce_positive_int(payload.get("auto_sync_minutes"), 5),
        )

    def write_settings(self, **patch: Any) -> AppConfig:
        current = self.read_settings()
        updated = asdict(current)
        allowed_roles = {"LAPTOP", "PC", "DESKTOP", "NOTEBOOK"}
        if "device_role" in patch:
            updated["device_role"] = str(patch["device_role"] or "LAPTOP").upper() if patch["device_role"] else "LAPTOP"
            if updated["device_role"] not in allowed_roles:
                updated["device_role"] = "LAPTOP"
        if "data_root" in patch and isinstance(patch["data_root"], str):
            updated["data_root"] = patch["data_root"] if patch["data_root"] else str(self.root)
        if "queue_root" in patch and isinstance(patch["queue_root"], str):
            updated["queue_root"] = patch["queue_root"]
        if "auto_sync_enabled" in patch:
            updated["auto_sync_enabled"] = self._coerce_bool(patch["auto_sync_enabled"], current.auto_sync_enabled)
        if "ollama_url" in patch and isinstance(patch["ollama_url"], str):
            updated["ollama_url"] = patch["ollama_url"] or "http://127.0.0.1:11434"
        if "pc_qwen_model" in patch and isinstance(patch["pc_qwen_model"], str):
            updated["pc_qwen_model"] = patch["pc_qwen_model"] or "qwen3:8b"
        if "gmail_poll_minutes" in patch:
            updated["gmail_poll_minutes"] = self._coerce_positive_int(patch["gmail_poll_minutes"], current.gmail_poll_minutes)
        if "pc_worker_seconds" in patch:
            updated["pc_worker_seconds"] = self._coerce_positive_int(patch["pc_worker_seconds"], current.pc_worker_seconds)
        if "auto_sync_minutes" in patch:
            updated["auto_sync_minutes"] = self._coerce_positive_int(patch["auto_sync_minutes"], current.auto_sync_minutes)
        self._atomic_write(self.settings_file, updated)
        return AppConfig(**updated)

    def resolve_queue_root(self, override: str | None = None) -> Path:
        settings = self.read_settings()
        explicit = override or settings.queue_root
        if explicit:
            return Path(explicit)
        env = os.getenv("ALEFRONTIER_PC_QUEUE")
        if env:
            return Path(env)
        return Path.home() / "AleFrontier" / "pc_queue"

    def resolve_data_root(self) -> Path:
        settings = self.read_settings()
        return Path(settings.data_root) if settings.data_root else default_data_root()

    def sync_environment_health(self) -> dict[str, object]:
        queue_root = self.resolve_queue_root()
        required_folders = ["requests", "processing", "results", "failed", "quarantine", "recovery", "control", "health"]
        result: dict[str, object] = {
            "data_root": str(self.resolve_data_root()),
            "queue_root": str(queue_root),
            "ready": True,
            "errors": [],
        }
        try:
            if not queue_root.exists():
                result["ready"] = False
                result["errors"].append("큐 루트 폴더가 아직 없습니다.")
            else:
                for folder in required_folders:
                    if not (queue_root / folder).exists():
                        result["ready"] = False
                        result["errors"].append(f"큐 하위 폴더가 없습니다: {folder}")
        except OSError as exc:
            result["ready"] = False
            result["errors"].append(f"큐 경로를 읽을 수 없습니다: {type(exc).__name__}")
        return result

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

    def sync_pc_results(self, override_queue_root: str | None = None) -> dict[str, int]:
        """Synchronize CONTROL CENTER work items with finalized PC queue results."""
        roots = queue_paths(override_queue_root or str(self.resolve_queue_root()))
        results_folder = roots["results"]
        result_files = list(results_folder.glob("*.json"))
        work_items = self._read_collection("work_items")
        by_work = {item.get("id"): item for item in work_items["items"]}
        changed = ignored = 0
        for result_file in result_files:
            try:
                result = json.loads(result_file.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                ignored += 1
                continue
            if not isinstance(result, dict):
                ignored += 1
                continue
            work_id = result.get("work_id")
            if not work_id:
                ignored += 1
                continue
            status = result.get("status")
            if status not in {"COMPLETED", "FAILED"}:
                ignored += 1
                continue
            item = by_work.get(work_id)
            if not item:
                continue
            safe = {
                "task_id": result.get("task_id"),
                "status": status,
                "worker_id": result.get("worker_id"),
                "summary": result.get("summary"),
                "next_action": result.get("next_action"),
                "updated_at": result.get("updated_at"),
                "result_fingerprint": result.get("result_fingerprint"),
            }
            before = json.dumps(item.get("pc_sync", {}), sort_keys=True, ensure_ascii=False)
            if item.get("pc_sync") != safe:
                item["pc_sync"] = {key: value for key, value in safe.items() if value is not None}
            if status == "COMPLETED" and item.get("status_note") != "PC processing completed; human review required":
                item["status_note"] = "PC processing completed; human review required"
                item["pc_review_required"] = True
            elif status == "FAILED" and item.get("status_note") != "PC worker failed; human review required":
                item["status_note"] = "PC worker failed; human review required"
                item["pc_review_required"] = True
            after = json.dumps(item.get("pc_sync", {}), sort_keys=True, ensure_ascii=False)
            if before != after:
                changed += 1
        if changed:
            self._transaction(
                {DATA_FILES["work_items"][0]: work_items},
                "PC_RESULTS_SYNCED",
                {"changed": changed, "results_seen": len(result_files)},
            )
        return {"updated": changed, "results_seen": len(result_files), "ignored": ignored}

    def dispatch_work_to_pc(self, work_id: str, override_queue_root: str | None = None):
        """Send CONTROL CENTER work to the shared PC request queue."""
        work = next((entry for entry in self._read_collection("work_items")["items"] if entry["id"] == work_id), None)
        if not work:
            raise KeyError(work_id)
        if work.get("status") != "APPROVED":
            raise ValueError("only APPROVED work can be sent to PC")

        stage_map = {
            "AUTOMATION_DEVELOPMENT": "Agent 설계·구축",
            "AI_ANALYSIS": "테스트·데모",
            "MAINTENANCE": "운영·개선",
            "CONSULTING": "테스트·데모",
            "OTHER": "운영·개선",
        }
        payload = {
            "id": work_id,
            "status": work["status"],
            "task": stage_map.get(work.get("work_type"), "운영·개선"),
            "risk_level": "REVIEW_REQUIRED",
            "result": {
                "title": work.get("title"),
                "description": work.get("description"),
                "due_date": work.get("due_date"),
                "priority": work.get("priority"),
                "expected_amount": work.get("expected_amount"),
                "customer_id": work.get("customer_id"),
                "work_type": work.get("work_type"),
            },
        }
        request = dispatch_payload(payload, override_queue_root or str(self.resolve_queue_root()))
        work["pc_sync"] = {"task_id": request["task_id"], "status": "SENT", "updated_at": request.get("created_at")}
        work["status"] = "PC_QUEUED"
        work["updated_at"] = now()
        self._transaction(
            {DATA_FILES["work_items"][0]: self._read_collection("work_items")},
            "WORK_DISPATCHED_TO_PC",
            {"work_id": work_id, "queue_root": str(self.resolve_queue_root(override_queue_root)), "status": "PC_QUEUED"}
        )
        return request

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
        allowed_keys = {"status", "priority", "amount_present", "due_date_present", "count"}
        safe = {
            key: value
            for key, value in details.items()
            if (key.endswith("_id") or key in allowed_keys)
            and isinstance(value, (str, bool, int))
        }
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

    def update_customer(self, customer_id: str, name: str, relationship: str) -> dict:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("customer name is required")
        customers = self._read_collection("customers")
        customer = next((item for item in customers["items"] if item["id"] == customer_id), None)
        if not customer:
            raise KeyError(customer_id)
        customer["name"] = name.strip()
        customer["relationship"] = relationship
        customer["updated_at"] = now()
        self._transaction(
            {DATA_FILES["customers"][0]: customers},
            "CUSTOMER_UPDATED",
            {"customer_id": customer_id},
        )
        return customer

    def create_work(self, title: str, customer_id: str, work_type: str, priority: str, description: str = "", due_date: str | None = None, expected_amount: int | None = None) -> dict:
        if not isinstance(title, str) or not title.strip() or not customer_id or not work_type or priority not in {"LOW", "MEDIUM", "HIGH"}:
            raise ValueError("title, customer, work type, and valid priority are required")
        if expected_amount is not None and (isinstance(expected_amount, bool) or not isinstance(expected_amount, int) or expected_amount < 0):
            raise ValueError("expected amount cannot be negative")
        if customer_id not in {item["id"] for item in self.list_items("customers")}:
            raise KeyError("customer_id")
        work = self._read_collection("work_items")
        item = {"id": f"work-{uuid.uuid4().hex[:8]}", "title": title.strip(), "customer_id": customer_id, "work_type": work_type, "description": description, "priority": priority, "status": "DRAFT", "due_date": due_date, "expected_amount": expected_amount, "contracted_amount": None, "created_at": now(), "updated_at": now()}
        work["items"].append(item)
        self._transaction({DATA_FILES["work_items"][0]: work}, "WORK_CREATED", {"work_id": item["id"], "customer_id": customer_id, "priority": priority, "amount_present": expected_amount is not None, "due_date_present": due_date is not None})
        return item

    def update_work(self, work_id: str, title: str, work_type: str, priority: str, description: str = "", due_date: str | None = None, expected_amount: int | None = None) -> dict:
        if not isinstance(title, str) or not title.strip() or not work_type or priority not in {"LOW", "MEDIUM", "HIGH"}:
            raise ValueError("title, work type, and valid priority are required")
        if expected_amount is not None and (isinstance(expected_amount, bool) or not isinstance(expected_amount, int) or expected_amount < 0):
            raise ValueError("expected amount cannot be negative")
        work = self._read_collection("work_items")
        item = next((entry for entry in work["items"] if entry["id"] == work_id), None)
        if not item:
            raise KeyError(work_id)
        item.update({
            "title": title.strip(),
            "work_type": work_type,
            "description": description,
            "priority": priority,
            "due_date": due_date,
            "expected_amount": expected_amount,
            "updated_at": now(),
        })
        self._transaction(
            {DATA_FILES["work_items"][0]: work},
            "WORK_UPDATED",
            {"work_id": work_id, "priority": priority, "amount_present": expected_amount is not None, "due_date_present": due_date is not None},
        )
        return item

    def transition_work(self, work_id: str, target: str, note: str = "") -> dict:
        if target not in WORK_STATUSES:
            raise ValueError("unsupported work status")
        work = self._read_collection("work_items")
        item = next((entry for entry in work["items"] if entry["id"] == work_id), None)
        if not item:
            raise KeyError(work_id)
        allowed = WORK_TRANSITIONS.get(item["status"], set())
        if target not in allowed:
            raise ValueError(f"invalid transition {item['status']} -> {target}")
        item["status"] = target
        item["updated_at"] = now()
        self._transaction({DATA_FILES["work_items"][0]: work}, "WORK_STATUS_CHANGED", {"work_id": work_id, "status": target})
        return item

    def allowed_work_transitions(self, current_status: str) -> tuple[str, ...]:
        return tuple(WORK_TRANSITIONS.get(current_status, ()))

    def add_payment(self, work_id: str, amount: int, status: str = "PLANNED", planned_date: str | None = None, paid_date: str | None = None) -> dict:
        if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0 or status not in PAYMENT_STATUSES:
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

    def import_legacy_records(self, legacy_file: Path | str, customer_name: str = "기존 자료") -> dict:
        """기존 에이전트 업무를 본문·연락처 없이 현재 업무 저장소로 가져온다."""
        source = Path(legacy_file)
        legacy = json.loads(source.read_text(encoding="utf-8-sig"))
        if not isinstance(legacy, list):
            raise ValueError("legacy agent_records must be a JSON array")

        customers = self._read_collection("customers")
        work = self._read_collection("work_items")
        existing_sources = {item.get("legacy_source_id") for item in work["items"]}
        pending = [item for item in legacy if isinstance(item, dict) and item.get("id") not in existing_sources]
        if not pending:
            return {"imported": 0, "skipped": len(legacy), "customer_created": False}

        customer = next((item for item in customers["items"] if item.get("legacy_import_customer")), None)
        customer_created = customer is None
        if customer is None:
            customer = {
                "id": f"customer-{uuid.uuid4().hex[:8]}", "name": customer_name,
                "relationship": "NEW", "lifecycle_status": "ACTIVE",
                "legacy_import_customer": True, "created_at": now(), "updated_at": now(),
            }
            customers["items"].append(customer)

        imported = 0
        for record in pending:
            title = str(record.get("task") or "기존 업무").strip() or "기존 업무"
            status = record.get("status") if record.get("status") in WORK_STATUSES else "DRAFT"
            result = record.get("result") if isinstance(record.get("result"), dict) else {}
            pc_sync = record.get("pc_sync") if isinstance(record.get("pc_sync"), dict) else {}
            summary = pc_sync.get("summary") or result.get("summary") or result.get("objective") or ""
            item = {
                "id": f"work-{uuid.uuid4().hex[:8]}", "title": title,
                "customer_id": customer["id"], "work_type": "OTHER",
                "description": str(summary)[:2000], "priority": "MEDIUM", "status": status,
                "due_date": record.get("deadline"), "expected_amount": record.get("expected_value") if isinstance(record.get("expected_value"), int) and not isinstance(record.get("expected_value"), bool) else None,
                "contracted_amount": None, "legacy_source_id": record.get("id"),
                "created_at": record.get("created_at") or now(), "updated_at": now(),
            }
            work["items"].append(item)
            imported += 1

        self._transaction(
            {DATA_FILES["customers"][0]: customers, DATA_FILES["work_items"][0]: work},
            "LEGACY_RECORDS_IMPORTED",
            {"count": imported, "customer_id": customer["id"]},
        )
        return {"imported": imported, "skipped": len(legacy) - imported, "customer_created": customer_created}

    def backup(self, label: str = "manual") -> Path:
        target = self.backups / f"{label}-{datetime.now().strftime('%Y%m%d-%H%M%S-%f')}"
        target.mkdir()
        for filename, _ in DATA_FILES.values():
            shutil.copy2(self.root / filename, target / filename)
        shutil.copy2(self.root / "settings.json", target / "settings.json")
        if self.audit_file.exists():
            shutil.copy2(self.audit_file, target / "audit.jsonl")
        return target
