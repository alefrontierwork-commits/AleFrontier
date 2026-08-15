"""Approval-gated, recoverable file queue between the laptop and a PC worker.

Delivery is at-least-once.  A task may be retried after a PC crash, but a
task-id is claimed once at a time and its final result is immutable.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

from automation_control import ensure_automation_allowed, queue_root as control_queue_root
from laptop_agent import DATA_FILE, _read, _write
from review_pipeline import sanitize


ALLOWED_STAGES = {"Agent 설계·구축", "테스트·데모", "운영·개선"}
QUEUE_FOLDERS = ("requests", "results", "processing", "failed", "quarantine", "recovery", "control", "health")
FINAL_STATUSES = {"COMPLETED", "FAILED"}


def _normalize_stage(value: str) -> str:
    if not isinstance(value, str):
        return value
    normalized = value.strip()
    normalized = re.sub(r"\s*·\s*", "·", normalized)
    return normalized


def queue_root(root=None):
    return control_queue_root(root)


def _layout(root=None):
    base = queue_root(root)
    paths = {name: base / name for name in QUEUE_FOLDERS}
    for path in paths.values():
        path.mkdir(parents=True, exist_ok=True)
    return paths


def _paths(root=None):
    paths = _layout(root)
    return paths["requests"], paths["results"]


def queue_paths(root=None):
    """Expose queue folder mapping for external callers."""
    return _layout(root)


def build_pc_request_payload(record: dict) -> dict:
    """Validate a payload-like record and build the sanitized queue request body."""
    if not isinstance(record, dict):
        raise RuntimeError("record must be a dictionary")
    if record.get("status") != "APPROVED":
        raise RuntimeError("PC dispatch requires APPROVED work")
    task_type = _normalize_stage(record.get("task") or record.get("stage"))
    if task_type not in ALLOWED_STAGES:
        allowed = ", ".join(sorted(ALLOWED_STAGES))
        raise RuntimeError(f"This stage is not eligible for PC dispatch (received='{task_type}', allowed='{allowed}')")
    work_id = record.get("id") or record.get("work_id")
    if not work_id:
        raise RuntimeError("work id is required")
    return sanitize({
        "schema_version": 2,
        "task_id": f"pc-{work_id}",
        "work_id": work_id,
        "idempotency_key": f"pc-{work_id}",
        "stage": task_type,
        "approval_status": "APPROVED",
        "risk_level": record.get("risk_level", "REVIEW_REQUIRED"),
        "request": record.get("result", record),
        "created_at": _now(),
        "sensitive_data_included": False,
    })


def dispatch_payload(payload: dict, root=None):
    """Write a validated payload directly into the shared queue request folder."""
    ensure_automation_allowed("pc_dispatch", root)
    request = build_pc_request_payload(payload)
    paths = _layout(root)
    target = paths["requests"] / f"{request['task_id']}.json"
    if target.exists():
        try:
            existing = _load(target)
        except (OSError, json.JSONDecodeError) as exc:
            raise RuntimeError(f"Existing PC request is unreadable: {target.name}") from exc
        if existing.get("work_id") != request["work_id"]:
            raise RuntimeError(f"Existing PC request does not match work item: {target.name}")
        return existing
    _atomic_json(target, request)
    return request


def list_dispatchable(data_file=DATA_FILE):
    """Return approved work items that satisfy dispatch-stage policy."""
    records = _read(Path(data_file))
    result = []
    for record in records:
        if record.get("status") != "APPROVED":
            continue
        task_type = _normalize_stage(record.get("task") or record.get("stage"))
        if task_type not in ALLOWED_STAGES:
            continue
        result.append({
            "id": record.get("id"),
            "task": task_type,
            "status": record.get("status"),
            "risk_level": record.get("risk_level", record.get("result", {}).get("risk_level")),
            "summary": (record.get("result") or {}).get("objective") or (record.get("result") or {}).get("summary"),
        })
    return result


def _now():
    return datetime.now(timezone.utc).isoformat()


def _atomic_json(path: Path, value: dict):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(path)


def _load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _move_unique(source: Path, destination_dir: Path) -> Path:
    target = destination_dir / source.name
    if target.exists():
        target = destination_dir / f"{source.stem}-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S%f')}{source.suffix}"
    os.rename(source, target)  # atomic within the shared queue volume; never overwrites another worker's claim
    return target


def _task_fingerprint(task_id: str, status: str, summary: str, next_action: str) -> str:
    canonical = json.dumps({"task_id": task_id, "status": status, "summary": summary, "next_action": next_action}, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def dispatch_to_pc(record_id, data_file=DATA_FILE, root=None):
    """Send only a human-approved, sanitized task to the shared queue."""
    ensure_automation_allowed("pc_dispatch", root)
    records = _read(Path(data_file))
    record = next((item for item in records if item.get("id") == record_id), None)
    if not record:
        raise KeyError(record_id)
    payload = dispatch_payload({
        "id": record_id,
        "status": record.get("status"),
        "task": record.get("task"),
        "risk_level": record.get("result", {}).get("risk_level", "REVIEW_REQUIRED"),
        "result": record.get("result", {}),
    }, root)
    task_id = payload["task_id"]
    record["pc_sync"] = {"task_id": task_id, "status": "SENT", "updated_at": _now()}
    try:
        _write(Path(data_file), records)
    except OSError as exc:
        raise RuntimeError(
            f"Cannot update work board data file: {exc} (possible lock/permission issue: {Path(data_file)})"
        ) from exc
    return payload


def pc_claim_next(worker_id, root=None):
    """Atomically move one approved request into processing and return its task."""
    ensure_automation_allowed("pc_claim", root)
    paths = _layout(root)
    for request_file in sorted(paths["requests"].glob("*.json")):
        try:
            task = _load(request_file)
        except (OSError, json.JSONDecodeError):
            _move_unique(request_file, paths["quarantine"])
            continue
        if not isinstance(task, dict) or task.get("approval_status") != "APPROVED" or not task.get("task_id") or not task.get("work_id"):
            _move_unique(request_file, paths["quarantine"])
            continue
        if (paths["results"] / request_file.name).exists():
            _move_unique(request_file, paths["quarantine"])
            continue
        try:
            claimed_file = _move_unique(request_file, paths["processing"])
        except FileNotFoundError:
            continue  # another worker won the race
        envelope = {"schema_version": 2, "status": "IN_PROGRESS", "task": task, "worker_id": worker_id,
                    "claimed_at": _now(), "heartbeat_at": _now(), "attempt": int(task.get("attempt", 0)) + 1}
        _atomic_json(claimed_file, envelope)
        return task
    return None


def pc_heartbeat(task_id, worker_id, root=None):
    paths = _layout(root)
    path = paths["processing"] / f"{task_id}.json"
    if not path.exists():
        raise KeyError(task_id)
    envelope = _load(path)
    if envelope.get("status") != "IN_PROGRESS" or envelope.get("worker_id") != worker_id:
        raise RuntimeError("heartbeat is not owned by this worker")
    envelope["heartbeat_at"] = _now()
    _atomic_json(path, envelope)
    return envelope


def acquire_worker_lock(worker_id, root=None):
    """Create a per-worker exclusive lock. Stale locks are handled by recovery."""
    lock = _layout(root)["health"] / f"{worker_id}.lock"
    try:
        with lock.open("x", encoding="utf-8") as stream:
            json.dump({"worker_id": worker_id, "acquired_at": _now()}, stream)
    except FileExistsError:
        return None
    return lock


def release_worker_lock(lock):
    if lock:
        Path(lock).unlink(missing_ok=True)


def recover_stale_worker_locks(root=None, stale_seconds=300):
    """Release only locks whose recorded owner heartbeat is no longer credible."""
    paths = _layout(root)
    now = datetime.now(timezone.utc)
    released = ignored = 0
    for lock in paths["health"].glob("*.lock"):
        try:
            data = _load(lock)
            acquired = _parse_time(data.get("acquired_at"))
        except (OSError, json.JSONDecodeError):
            _move_unique(lock, paths["quarantine"]); ignored += 1; continue
        if acquired is None or now - acquired > timedelta(seconds=stale_seconds):
            lock.unlink()
            released += 1
    return {"locks_released": released, "locks_ignored": ignored}


def pc_submit_result(task_id, status, summary, next_action="", root=None):
    """Atomically finalize an in-progress task; a final result cannot be replaced."""
    if status not in FINAL_STATUSES:
        raise ValueError("PC result status must be COMPLETED or FAILED")
    paths = _layout(root)
    processing = paths["processing"] / f"{task_id}.json"
    if not processing.exists():
        raise KeyError(task_id)
    envelope = _load(processing)
    task = envelope.get("task", {})
    if envelope.get("status") != "IN_PROGRESS" or task.get("task_id") != task_id:
        raise RuntimeError("task is not an active processing claim")
    target = paths["results"] / f"{task_id}.json"
    fingerprint = _task_fingerprint(task_id, status, summary, next_action)
    if target.exists():
        existing = _load(target)
        if existing.get("result_fingerprint") == fingerprint:
            return existing
        raise RuntimeError("duplicate final result conflicts with the result already recorded")
    result = sanitize({"schema_version": 2, "task_id": task_id, "work_id": task["work_id"],
                       "idempotency_key": task.get("idempotency_key", task_id), "status": status,
                       "worker_id": envelope.get("worker_id"), "summary": summary, "next_action": next_action,
                       "result_fingerprint": fingerprint, "updated_at": _now()})
    _atomic_json(target, result)
    envelope["status"] = status
    envelope["completed_at"] = _now()
    _atomic_json(processing, envelope)
    if status == "FAILED":
        _atomic_json(paths["failed"] / f"{task_id}.json", {"task": task, "failure": result, "attempt": envelope.get("attempt", 1)})
    return result


def _parse_time(value):
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (AttributeError, ValueError):
        return None


def recover_stale_claims(root=None, stale_seconds=300, max_retries=3):
    """Move abandoned claims to recovery or failed; never silently discard work."""
    paths = _layout(root)
    now = datetime.now(timezone.utc)
    recovered = failed = ignored = 0
    for path in paths["processing"].glob("*.json"):
        try:
            envelope = _load(path)
        except (OSError, json.JSONDecodeError):
            _move_unique(path, paths["quarantine"]); ignored += 1; continue
        if envelope.get("status") != "IN_PROGRESS":
            continue
        heartbeat = _parse_time(envelope.get("heartbeat_at"))
        if heartbeat is None or now - heartbeat <= timedelta(seconds=stale_seconds):
            continue
        task = envelope.get("task", {})
        attempt = int(envelope.get("attempt", 1))
        recovery = {"schema_version": 2, "task": task, "worker_id": envelope.get("worker_id"), "attempt": attempt,
                    "recovery_reason": "STALE_HEARTBEAT", "recovered_at": _now()}
        if attempt >= max_retries:
            _atomic_json(paths["failed"] / path.name, recovery)
            failed += 1
        else:
            _atomic_json(paths["recovery"] / path.name, recovery)
            recovered += 1
        path.unlink()
    locks = recover_stale_worker_locks(root, stale_seconds)
    return {"recovered": recovered, "failed": failed, "ignored": ignored, **locks}


def retry_recovery(root=None, max_retries=3):
    """Return recoverable tasks to requests, preserving their attempt count."""
    ensure_automation_allowed("pc_retry", root)
    paths = _layout(root)
    retried = failed = ignored = 0
    for path in paths["recovery"].glob("*.json"):
        try:
            recovery = _load(path); task = recovery["task"]
            attempt = int(recovery.get("attempt", 1))
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
            _move_unique(path, paths["quarantine"]); ignored += 1; continue
        if attempt >= max_retries:
            _move_unique(path, paths["failed"]); failed += 1; continue
        task["attempt"] = attempt
        target = paths["requests"] / f"{task['task_id']}.json"
        if target.exists() or (paths["results"] / target.name).exists():
            _move_unique(path, paths["quarantine"]); ignored += 1; continue
        _atomic_json(target, task)
        path.unlink()
        retried += 1
    return {"retried": retried, "failed": failed, "ignored": ignored}


def queue_health(root=None, stale_seconds=300):
    paths = _layout(root)
    processing = stale = 0
    now = datetime.now(timezone.utc)
    for path in paths["processing"].glob("*.json"):
        try:
            item = _load(path)
            is_in_progress = item.get("status") == "IN_PROGRESS"
            processing += int(is_in_progress)
            heartbeat = _parse_time(item.get("heartbeat_at"))
            stale += int(is_in_progress and (heartbeat is None or now - heartbeat > timedelta(seconds=stale_seconds)))
        except (OSError, json.JSONDecodeError):
            stale += 1
    report = {"at": _now(), "requests": len(list(paths["requests"].glob("*.json"))), "processing": processing,
              "results": len(list(paths["results"].glob("*.json"))), "recovery": len(list(paths["recovery"].glob("*.json"))),
              "failed": len(list(paths["failed"].glob("*.json"))), "quarantine": len(list(paths["quarantine"].glob("*.json"))), "stale_claims": stale}
    try:
        _atomic_json(paths["health"] / "queue_health.json", report)
    except OSError as exc:
        # Keep diagnosis available even when queue permission conflicts
        # or file-sync contention prevents publishing the health snapshot.
        report["health_snapshot_error"] = type(exc).__name__
    return report


def sync_pc_results(data_file=DATA_FILE, root=None):
    """Copy safe PC evidence to local records. Sync remains allowed while paused to prevent data loss."""
    records = _read(Path(data_file))
    _, results = _paths(root)
    by_work_id = {record.get("id"): record for record in records}
    changed = ignored = 0
    for result_file in results.glob("*.json"):
        try:
            result = _load(result_file)
        except (OSError, json.JSONDecodeError):
            ignored += 1; continue
        if not isinstance(result, dict) or result.get("status") not in {"IN_PROGRESS", *FINAL_STATUSES}:
            ignored += 1; continue
        record = by_work_id.get(result.get("work_id"))
        if not record:
            continue
        safe = sanitize({key: result.get(key) for key in ("task_id", "status", "worker_id", "summary", "next_action", "updated_at", "result_fingerprint") if key in result})
        record_changed = record.get("pc_sync") != safe
        if record_changed:
            record["pc_sync"] = safe
        if safe.get("status") == "COMPLETED" and record.get("status_note") != "PC processing completed; human review required":
            record["status_note"] = "PC processing completed; human review required"; record["pc_review_required"] = True; record_changed = True
        elif safe.get("status") == "FAILED" and record.get("status_note") != "PC worker failed; human review required":
            record["status_note"] = "PC worker failed; human review required"; record_changed = True
        changed += int(record_changed)
    if changed:
        try:
            _write(Path(data_file), records)
        except OSError as exc:
            raise RuntimeError(
                f"Cannot sync results to work board: {exc} (possible lock/permission issue: {Path(data_file)})"
            ) from exc
    return {"updated": changed, "results_seen": len(list(results.glob("*.json"))), "ignored": ignored}


def main():
    parser = argparse.ArgumentParser(description="Approved, recoverable laptop-PC work synchronization")
    parser.add_argument("action", choices=("dispatch", "claim", "complete", "fail", "sync", "heartbeat", "recover", "retry", "health", "scan-recovery", "eligible"))
    parser.add_argument("--work-id"); parser.add_argument("--task-id"); parser.add_argument("--worker-id", default="pc-1")
    parser.add_argument("--summary", default=""); parser.add_argument("--next-action", default=""); parser.add_argument("--stale-seconds", type=int, default=300); parser.add_argument("--max-retries", type=int, default=3)
    parser.add_argument("--queue"); parser.add_argument("--data-file")
    args = parser.parse_args()
    if args.action == "dispatch": result = dispatch_to_pc(args.work_id, args.data_file or DATA_FILE, args.queue)
    elif args.action == "eligible": result = list_dispatchable(args.data_file or DATA_FILE)
    elif args.action == "claim": result = pc_claim_next(args.worker_id, args.queue)
    elif args.action in {"complete", "fail"}: result = pc_submit_result(args.task_id, "COMPLETED" if args.action == "complete" else "FAILED", args.summary, args.next_action, args.queue)
    elif args.action == "sync": result = sync_pc_results(args.data_file or DATA_FILE, args.queue)
    elif args.action == "heartbeat": result = pc_heartbeat(args.task_id, args.worker_id, args.queue)
    elif args.action in {"recover", "scan-recovery"}: result = recover_stale_claims(args.queue, args.stale_seconds, args.max_retries)
    elif args.action == "retry": result = retry_recovery(args.queue, args.max_retries)
    else: result = queue_health(args.queue, args.stale_seconds)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
