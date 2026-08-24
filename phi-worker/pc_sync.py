"""File-based, approval-gated work exchange between the laptop and one PC."""

import argparse
import hashlib
import json
import os
import time
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

try:
    from automation_control import ensure_automation_allowed as _automation_allowed, queue_root as control_queue_root
except ImportError:
    from automation_control import require_normal as _automation_allowed, queue_root as control_queue_root


def _require_automation(action: str, root=None):
    """Compatibility helper for automation_control API drift."""
    try:
        return _automation_allowed(action, root)
    except TypeError:
        return _automation_allowed(root, action=action)

from laptop_agent import DATA_FILE, _read, _write
from review_pipeline import sanitize

ALLOWED_STAGES = {"Agent 설계·구축", "테스트·데모", "운영·개선"}
FINAL_STATUSES = {"COMPLETED", "FAILED"}


def queue_root(root=None):
    if root:
        return Path(root)
    configured = os.getenv("ALEFRONTIER_PC_QUEUE")
    if not configured and os.name == "nt":
        try:
            import winreg
            configured = winreg.QueryValueEx(winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment"), "ALEFRONTIER_PC_QUEUE")[0]
        except OSError:
            pass
    return Path(configured or Path.home() / "AleFrontier" / "pc_queue")


def _is_unc(path: Path) -> bool:
    return str(path).startswith("\\\\")


def _ensure_queue_root_accessible(base: Path) -> None:
    if not _is_unc(base):
        return
    if not base.exists():
        raise FileNotFoundError(
            "SMB 공유 폴더를 찾지 못했습니다. 공유 경로가 정확한지, 네트워크 연결/인증/방화벽(445) 상태,"
            f"그리고 공유 권한을 확인하세요. 현재 값={base!s}"
        )


def _queue_paths(root=None):
    base = queue_root(root)
    _ensure_queue_root_accessible(base)
    paths = {name: base / name for name in ("requests", "processing", "results", "failed", "dead_letter", "quarantine", "recovery", "control", "health")}
    for path in paths.values():
        path.mkdir(parents=True, exist_ok=True)
    return paths


def _paths(root=None):
    paths = _queue_paths(root)
    return paths["requests"], paths["results"]


def _now():
    return datetime.now(timezone.utc).isoformat()


def _atomic_json(path, payload):
    """Replace a queue record atomically, tolerating brief Windows file locks.

    Antivirus and indexers can hold a just-read JSON file briefly on Windows.
    Use a unique sibling temporary file so concurrent recovery paths cannot
    overwrite one another, and retry only the replace operation a few times.
    The original error is raised if the lock is not transient.
    """
    path = Path(path)
    temporary = path.with_name(f"{path.name}.{uuid.uuid4().hex}.tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    try:
        for attempt in range(3):
            try:
                os.replace(temporary, path)
                return
            except PermissionError:
                if attempt == 2:
                    raise
                time.sleep(0.05 * (attempt + 1))
    finally:
        temporary.unlink(missing_ok=True)


def _audit(root, event, **fields):
    """Store operational metadata only; task prompts and summaries never enter audit logs."""
    path = _queue_paths(root)["control"] / "audit.jsonl"
    payload = {"at": _now(), "event": event, **{key: value for key, value in fields.items() if value is not None}}
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n")


def record_audit(event, root=None, **fields):
    _audit(root, event, **fields)


def _quarantine(path, root, reason):
    paths = _queue_paths(root)
    target = paths["quarantine"] / path.name
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        payload = {"schema_version": 1, "status": "QUARANTINED", "source_file": path.name}
    payload.update({"status": "QUARANTINED", "quarantine_reason": reason, "quarantined_at": _now()})
    _atomic_json(target, payload)
    path.unlink(missing_ok=True)
    _audit(root, "PC_JOB_QUARANTINED", file=path.name, reason=reason)


def dispatch_to_pc(record_id, data_file=DATA_FILE, root=None):
    """Send only an approved, sanitized development task to the shared folder."""
    records = _read(Path(data_file))
    record = next((item for item in records if item.get("id") == record_id), None)
    if not record:
        raise KeyError(record_id)
    if record.get("status") != "APPROVED":
        raise RuntimeError("PC dispatch requires APPROVED work")
    if record.get("task") not in ALLOWED_STAGES:
        raise RuntimeError("This stage is not eligible for PC dispatch")
    task_id = f"pc-{record_id}"
    paths = _queue_paths(root)
    _require_automation("pc_dispatch", paths["control"].parent)
    requests = paths["requests"]
    target = requests / f"{task_id}.json"
    if target.exists():
        return json.loads(target.read_text(encoding="utf-8"))
    payload = sanitize({
        "schema_version": 1, "task_id": task_id, "work_id": record_id,
        "stage": record["task"], "approval_status": "APPROVED",
        "risk_level": record.get("result", {}).get("risk_level", "REVIEW_REQUIRED"),
        "request": record.get("result", {}), "created_at": _now(),
        "sensitive_data_included": False,
    })
    _atomic_json(target, payload)
    _audit(root, "PC_JOB_DISPATCHED", task_id=task_id, work_id=record_id)
    record["pc_sync"] = {"task_id": task_id, "status": "SENT", "updated_at": _now()}
    _write(Path(data_file), records)
    return payload


def pc_claim_next(worker_id, root=None):
    """Claim the oldest unclaimed task. One PC worker is supported in this MVP."""
    paths = _queue_paths(root)
    _require_automation("pc_claim", paths["control"].parent)
    requests, processing, results = paths["requests"], paths["processing"], paths["results"]
    for request_file in sorted(requests.glob("*.json")):
        result_file = results / request_file.name
        if result_file.exists():
            continue
        try:
            request_file.replace(processing / request_file.name)
        except FileNotFoundError:
            continue
        claimed_file = processing / request_file.name
        try:
            task = json.loads(claimed_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            _quarantine(claimed_file, root, "INVALID_REQUEST_JSON")
            continue
        task.update({"status": "CLAIMED", "worker_id": worker_id, "claimed_at": _now(), "last_heartbeat_at": _now(), "attempt": task.get("attempt", 1)})
        _atomic_json(claimed_file, task)
        _audit(root, "PC_JOB_CLAIMED", task_id=task["task_id"], worker_id=worker_id, attempt=task["attempt"])
        return task
    return None


def pc_submit_result(task_id, status, summary, next_action="", root=None):
    if status not in {"COMPLETED", "FAILED"}:
        raise ValueError("PC result status must be COMPLETED or FAILED")
    paths = _queue_paths(root)
    processing, results, failed = paths["processing"], paths["results"], paths["failed"]
    request_file = processing / f"{task_id}.json"
    if not request_file.exists():
        raise KeyError(task_id)
    task = json.loads(request_file.read_text(encoding="utf-8"))
    target = (results if status == "COMPLETED" else failed) / f"{task_id}.json"
    existing = json.loads(target.read_text(encoding="utf-8")) if target.exists() else {}
    result = sanitize({**existing, "schema_version": 1, "task_id": task_id, "work_id": task["work_id"],
                       "status": status, "summary": summary, "next_action": next_action, "updated_at": _now(),
                       "result_hash": hashlib.sha256((status + summary + next_action).encode("utf-8")).hexdigest()})
    _atomic_json(target, result)
    request_file.unlink()
    _audit(root, "PC_JOB_COMPLETED" if status == "COMPLETED" else "PC_JOB_FAILED", task_id=task_id, work_id=task["work_id"])
    return result


def update_pc_job(task_id, status, root=None):
    paths = _queue_paths(root)
    path = paths["processing"] / f"{task_id}.json"
    if not path.exists():
        raise KeyError(task_id)
    task = json.loads(path.read_text(encoding="utf-8"))
    task.update({"status": status, "last_heartbeat_at": _now(), "updated_at": _now()})
    _atomic_json(path, task)
    return task


def heartbeat_pc_job(task_id, root=None):
    paths = _queue_paths(root)
    path = paths["processing"] / f"{task_id}.json"
    if not path.exists():
        return None
    task = json.loads(path.read_text(encoding="utf-8"))
    task.update({"last_heartbeat_at": _now(), "updated_at": _now()})
    _atomic_json(path, task)
    return task


def record_worker_health(worker_id, status, root=None, current_task_id=None):
    paths = _queue_paths(root)
    payload = {"worker_id": worker_id, "status": status, "current_task_id": current_task_id, "last_heartbeat_at": _now()}
    _atomic_json(paths["health"] / f"{worker_id}.json", payload)
    return payload


def scan_stale_jobs(root=None, stale_seconds=60):
    paths = _queue_paths(root)
    now = datetime.now(timezone.utc)
    recovered = []
    for path in paths["processing"].glob("*.json"):
        try:
            task = json.loads(path.read_text(encoding="utf-8"))
            heartbeat = datetime.fromisoformat(task.get("last_heartbeat_at", "1970-01-01T00:00:00+00:00"))
        except (ValueError, json.JSONDecodeError):
            _quarantine(path, root, "INVALID_PROCESSING_JSON")
            continue
        if (now - heartbeat).total_seconds() <= stale_seconds:
            continue
        task.update({"status": "RECOVERY_REQUIRED", "stale_detected_at": _now()})
        target = paths["recovery"] / path.name
        _atomic_json(target, task)
        path.unlink()
        _audit(root, "PC_JOB_STALE_DETECTED", task_id=task.get("task_id"))
        recovered.append(task["task_id"])
    return recovered


def recover_job(task_id, action, root=None, reason="MANUAL_RECOVERY"):
    """Apply one explicit human recovery decision to a stale PC job."""
    if action not in {"retry", "fail", "quarantine"}:
        raise ValueError("invalid recovery action")
    paths = _queue_paths(root)
    source = paths["recovery"] / f"{task_id}.json"
    if not source.exists():
        raise KeyError(task_id)
    task = json.loads(source.read_text(encoding="utf-8"))
    if action == "quarantine":
        _quarantine(source, root, reason)
        return {"task_id": task_id, "status": "QUARANTINED"}
    if action == "fail":
        target = paths["failed"] / source.name
        task.update({"status": "FAILED", "error_code": reason, "updated_at": _now()})
        _atomic_json(target, task); source.unlink()
        _audit(root, "PC_JOB_RECOVERY_FAILED", task_id=task_id, reason=reason)
        return task
    attempt, maximum = int(task.get("attempt", 1)) + 1, int(task.get("max_attempts", 3))
    if attempt > maximum:
        target = paths["dead_letter"] / source.name
        task.update({"status": "RECOVERY_REQUIRED", "error_code": "PC_MAX_RETRY_EXCEEDED", "updated_at": _now()})
        _atomic_json(target, task); source.unlink()
        _audit(root, "PC_JOB_DEAD_LETTERED", task_id=task_id, attempt=attempt)
        return task
    task.update({"status": "QUEUED", "attempt": attempt, "retry_reason": reason, "retried_at": _now(), "last_heartbeat_at": None})
    _atomic_json(paths["requests"] / source.name, task); source.unlink()
    _audit(root, "PC_JOB_RETRIED", task_id=task_id, attempt=attempt, reason=reason)
    return task


def recover_partial_results(root=None):
    paths = _queue_paths(root)
    moved = []
    for folder in (paths["results"], paths["failed"]):
        for path in folder.glob("*.tmp"):
            _quarantine(path, root, "PC_RESULT_PARTIAL_WRITE")
            moved.append(path.name)
    return moved


def sync_pc_results(data_file=DATA_FILE, root=None):
    """Copy PC metadata/results to local work records; no raw inputs are read back."""
    records = _read(Path(data_file))
    paths = _queue_paths(root)
    _require_automation("pc_sync", paths["control"].parent)
    recover_partial_results(root)
    result_files = [*paths["results"].glob("*.json"), *paths["failed"].glob("*.json")]
    by_work_id = {record.get("id"): record for record in records}
    changed = 0
    for result_file in result_files:
        try:
            result = json.loads(result_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            _quarantine(result_file, root, "INVALID_RESULT_JSON")
            continue
        record = by_work_id.get(result.get("work_id"))
        if not record:
            continue
        safe = sanitize({key: result.get(key) for key in ("task_id", "status", "worker_id", "summary", "next_action", "updated_at", "result_hash") if key in result})
        if record.get("pc_sync", {}).get("result_hash") != safe.get("result_hash"):
            safe["applied_at"] = _now()
            record["pc_sync"] = safe; changed += 1
    if changed:
        _write(Path(data_file), records)
    return {"updated": changed, "results_seen": len(result_files)}


def queue_paths(root=None):
    """Public queue layout for the control center and operational tools."""
    return _queue_paths(root)


def _load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _move_unique(source, destination):
    source, destination = Path(source), Path(destination)
    target = destination / source.name
    if target.exists():
        target = destination / f"{source.stem}-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S%f')}{source.suffix}"
    source.replace(target)
    return target


def _parse_time(value):
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (AttributeError, ValueError):
        return None


def build_pc_request_payload(record):
    if not isinstance(record, dict) or record.get("status") != "APPROVED":
        raise RuntimeError("PC dispatch requires APPROVED work")
    stage = record.get("task") or record.get("stage")
    if stage not in ALLOWED_STAGES:
        raise RuntimeError("This stage is not eligible for PC dispatch")
    work_id = record.get("id") or record.get("work_id")
    if not work_id:
        raise RuntimeError("work id is required")
    return sanitize({"schema_version": 2, "task_id": f"pc-{work_id}", "work_id": work_id,
                     "idempotency_key": f"pc-{work_id}", "stage": stage, "approval_status": "APPROVED",
                     "risk_level": record.get("risk_level", "REVIEW_REQUIRED"),
                     "request": record.get("result", record.get("request", {})), "created_at": _now(),
                     "sensitive_data_included": False})


def dispatch_payload(payload, root=None):
    paths = _queue_paths(root)
    _require_automation("pc_dispatch", paths["control"].parent)
    request = build_pc_request_payload(payload)
    target = paths["requests"] / f"{request['task_id']}.json"
    if target.exists():
        existing = _load(target)
        if existing.get("work_id") != request["work_id"]:
            raise RuntimeError("Existing PC request does not match work item")
        return existing
    _atomic_json(target, request)
    return request


def list_dispatchable(data_file=DATA_FILE):
    return [{"id": row.get("id"), "task": row.get("task") or row.get("stage"), "status": row.get("status")}
            for row in _read(Path(data_file))
            if row.get("status") == "APPROVED" and (row.get("task") or row.get("stage")) in ALLOWED_STAGES]


def dispatch_to_pc(record_id, data_file=DATA_FILE, root=None):
    records = _read(Path(data_file))
    record = next((row for row in records if row.get("id") == record_id), None)
    if record is None:
        raise KeyError(record_id)
    task = dispatch_payload({"id": record_id, "status": record.get("status"), "task": record.get("task"),
                             "risk_level": record.get("result", {}).get("risk_level", "REVIEW_REQUIRED"),
                             "result": record.get("result", {})}, root)
    record["pc_sync"] = {"task_id": task["task_id"], "status": "SENT", "updated_at": _now()}
    _write(Path(data_file), records)
    return task


def pc_claim_next(worker_id, root=None):
    paths = _queue_paths(root)
    _require_automation("pc_claim", paths["control"].parent)
    for request_file in sorted(paths["requests"].glob("*.json")):
        try:
            task = _load(request_file)
        except (OSError, json.JSONDecodeError):
            _move_unique(request_file, paths["quarantine"]); continue
        if not isinstance(task, dict) or task.get("approval_status") != "APPROVED" or not task.get("task_id") or not task.get("work_id"):
            _move_unique(request_file, paths["quarantine"]); continue
        if (paths["results"] / request_file.name).exists():
            _move_unique(request_file, paths["quarantine"]); continue
        try:
            claimed = _move_unique(request_file, paths["processing"])
        except FileNotFoundError:
            continue
        envelope = {"schema_version": 2, "status": "IN_PROGRESS", "task": task, "worker_id": worker_id,
                    "claimed_at": _now(), "heartbeat_at": _now(), "attempt": int(task.get("attempt", 0)) + 1}
        _atomic_json(claimed, envelope)
        return task
    return None


def pc_heartbeat(task_id, worker_id, root=None):
    path = _queue_paths(root)["processing"] / f"{task_id}.json"
    if not path.exists(): raise KeyError(task_id)
    envelope = _load(path)
    if envelope.get("status") != "IN_PROGRESS" or envelope.get("worker_id") != worker_id:
        raise RuntimeError("heartbeat is not owned by this worker")
    envelope["heartbeat_at"] = _now(); _atomic_json(path, envelope)
    return envelope


def acquire_worker_lock(worker_id, root=None):
    lock = _queue_paths(root)["health"] / f"{worker_id}.lock"
    try:
        with lock.open("x", encoding="utf-8") as stream: json.dump({"worker_id": worker_id, "acquired_at": _now()}, stream)
    except FileExistsError: return None
    return lock


def release_worker_lock(lock):
    if lock: Path(lock).unlink(missing_ok=True)


def pc_submit_result(task_id, status, summary, next_action="", root=None):
    if status not in FINAL_STATUSES: raise ValueError("PC result status must be COMPLETED or FAILED")
    paths = _queue_paths(root); processing = paths["processing"] / f"{task_id}.json"
    if not processing.exists(): raise KeyError(task_id)
    envelope = _load(processing); task = envelope.get("task", {})
    if envelope.get("status") != "IN_PROGRESS" or task.get("task_id") != task_id: raise RuntimeError("task is not an active processing claim")
    fingerprint = hashlib.sha256(json.dumps({"task_id": task_id, "status": status, "summary": summary, "next_action": next_action}, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    target = paths["results"] / f"{task_id}.json"
    if target.exists():
        existing = _load(target)
        if existing.get("result_fingerprint") == fingerprint: return existing
        raise RuntimeError("duplicate final result conflicts with the result already recorded")
    result = sanitize({"schema_version": 2, "task_id": task_id, "work_id": task["work_id"], "status": status,
                       "worker_id": envelope.get("worker_id"), "summary": summary, "next_action": next_action,
                       "result_fingerprint": fingerprint, "updated_at": _now()})
    _atomic_json(target, result)
    envelope.update({"status": status, "completed_at": _now()}); _atomic_json(processing, envelope)
    if status == "FAILED": _atomic_json(paths["failed"] / target.name, {"task": task, "failure": result, "attempt": envelope["attempt"]})
    return result


def recover_stale_worker_locks(root=None, stale_seconds=300):
    paths = _queue_paths(root); released = ignored = 0; now = datetime.now(timezone.utc)
    for lock in paths["health"].glob("*.lock"):
        try: acquired = _parse_time(_load(lock).get("acquired_at"))
        except (OSError, json.JSONDecodeError): _move_unique(lock, paths["quarantine"]); ignored += 1; continue
        if acquired is None or now - acquired > timedelta(seconds=stale_seconds): lock.unlink(); released += 1
    return {"locks_released": released, "locks_ignored": ignored}


def recover_stale_claims(root=None, stale_seconds=300, max_retries=3):
    paths = _queue_paths(root); now = datetime.now(timezone.utc); recovered = failed = ignored = 0
    for path in paths["processing"].glob("*.json"):
        try: envelope = _load(path)
        except (OSError, json.JSONDecodeError): _move_unique(path, paths["quarantine"]); ignored += 1; continue
        if envelope.get("status") != "IN_PROGRESS": continue
        heartbeat = _parse_time(envelope.get("heartbeat_at"))
        if heartbeat is None or now - heartbeat <= timedelta(seconds=stale_seconds): continue
        recovery = {"schema_version": 2, "task": envelope.get("task", {}), "worker_id": envelope.get("worker_id"), "attempt": int(envelope.get("attempt", 1)), "recovery_reason": "STALE_HEARTBEAT", "recovered_at": _now()}
        target = paths["failed"] if recovery["attempt"] >= max_retries else paths["recovery"]
        _atomic_json(target / path.name, recovery); path.unlink()
        if target == paths["failed"]: failed += 1
        else: recovered += 1
    return {"recovered": recovered, "failed": failed, "ignored": ignored, **recover_stale_worker_locks(root, stale_seconds)}


def retry_recovery(root=None, max_retries=3):
    paths = _queue_paths(root); _require_automation("pc_retry", paths["control"].parent); retried = failed = ignored = 0
    for path in paths["recovery"].glob("*.json"):
        try: recovery = _load(path); task = recovery["task"]; attempt = int(recovery.get("attempt", 1))
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError): _move_unique(path, paths["quarantine"]); ignored += 1; continue
        if attempt >= max_retries: _move_unique(path, paths["failed"]); failed += 1; continue
        task["attempt"] = attempt; target = paths["requests"] / f"{task['task_id']}.json"
        if target.exists() or (paths["results"] / target.name).exists(): _move_unique(path, paths["quarantine"]); ignored += 1; continue
        _atomic_json(target, task); path.unlink(); retried += 1
    return {"retried": retried, "failed": failed, "ignored": ignored}


def queue_health(root=None, stale_seconds=300):
    paths = _queue_paths(root); now = datetime.now(timezone.utc); processing = stale = 0
    for path in paths["processing"].glob("*.json"):
        try:
            item = _load(path); active = item.get("status") == "IN_PROGRESS"; processing += int(active)
            heartbeat = _parse_time(item.get("heartbeat_at")); stale += int(active and (heartbeat is None or now - heartbeat > timedelta(seconds=stale_seconds)))
        except (OSError, json.JSONDecodeError): stale += 1
    report = {"at": _now(), "requests": len(list(paths["requests"].glob("*.json"))), "processing": processing, "results": len(list(paths["results"].glob("*.json"))), "recovery": len(list(paths["recovery"].glob("*.json"))), "failed": len(list(paths["failed"].glob("*.json"))), "quarantine": len(list(paths["quarantine"].glob("*.json"))), "stale_claims": stale}
    try:
        _atomic_json(paths["health"] / "queue_health.json", report)
    except OSError as exc:
        report["health_snapshot_error"] = type(exc).__name__
    return report


def sync_pc_results(data_file=DATA_FILE, root=None):
    records = _read(Path(data_file)); paths = _queue_paths(root); by_work = {row.get("id"): row for row in records}; changed = ignored = 0
    for result_file in paths["results"].glob("*.json"):
        try: result = _load(result_file)
        except (OSError, json.JSONDecodeError): ignored += 1; continue
        if result.get("status") not in FINAL_STATUSES: ignored += 1; continue
        record = by_work.get(result.get("work_id"))
        if record is None: continue
        safe = sanitize({key: result.get(key) for key in ("task_id", "status", "worker_id", "summary", "next_action", "updated_at", "result_fingerprint") if key in result})
        update = record.get("pc_sync") != safe
        record["pc_sync"] = safe
        note = "PC processing completed; human review required" if safe["status"] == "COMPLETED" else "PC worker failed; human review required"
        if record.get("status_note") != note: record["status_note"] = note; update = True
        if safe["status"] == "COMPLETED" and not record.get("pc_review_required"): record["pc_review_required"] = True; update = True
        changed += int(update)
    if changed: _write(Path(data_file), records)
    return {"updated": changed, "results_seen": len(list(paths["results"].glob("*.json"))), "ignored": ignored}


def main():
    parser = argparse.ArgumentParser(description="Approved laptop-PC work synchronization")
    parser.add_argument("action", choices=("dispatch", "claim", "complete", "fail", "sync", "scan-recovery", "recover"))
    parser.add_argument("--work-id"); parser.add_argument("--task-id"); parser.add_argument("--worker-id", default="pc-1")
    parser.add_argument("--summary", default=""); parser.add_argument("--next-action", default="")
    parser.add_argument("--decision", choices=("retry", "fail", "quarantine")); parser.add_argument("--reason", default="MANUAL_RECOVERY")
    parser.add_argument("--queue"); parser.add_argument("--data-file")
    args = parser.parse_args()
    if args.action == "dispatch": result = dispatch_to_pc(args.work_id, args.data_file or DATA_FILE, args.queue)
    elif args.action == "claim": result = pc_claim_next(args.worker_id, args.queue)
    elif args.action in {"complete", "fail"}: result = pc_submit_result(args.task_id, "COMPLETED" if args.action == "complete" else "FAILED", args.summary, args.next_action, args.queue)
    elif args.action == "sync": result = sync_pc_results(args.data_file or DATA_FILE, args.queue)
    elif args.action == "scan-recovery": result = {"stale": scan_stale_jobs(args.queue), "partial_results": recover_partial_results(args.queue)}
    else: result = recover_job(args.task_id, args.decision, args.queue, args.reason)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
