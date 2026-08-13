"""File-based, approval-gated work exchange between the laptop and one PC."""

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from laptop_agent import DATA_FILE, _read, _write
from review_pipeline import sanitize

ALLOWED_STAGES = {"Agent 설계·구축", "테스트·데모", "운영·개선"}


def queue_root(root=None):
    return Path(root or os.getenv("ALEFRONTIER_PC_QUEUE", Path.home() / "AleFrontier" / "pc_queue"))


def _paths(root=None):
    base = queue_root(root)
    requests, results = base / "requests", base / "results"
    requests.mkdir(parents=True, exist_ok=True); results.mkdir(parents=True, exist_ok=True)
    return requests, results


def _now():
    return datetime.now(timezone.utc).isoformat()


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
    requests, _ = _paths(root)
    target = requests / f"{task_id}.json"
    payload = sanitize({
        "schema_version": 1, "task_id": task_id, "work_id": record_id,
        "stage": record["task"], "approval_status": "APPROVED",
        "risk_level": record.get("result", {}).get("risk_level", "REVIEW_REQUIRED"),
        "request": record.get("result", {}), "created_at": _now(),
        "sensitive_data_included": False,
    })
    temporary = target.with_suffix(".tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(target)
    record["pc_sync"] = {"task_id": task_id, "status": "SENT", "updated_at": _now()}
    _write(Path(data_file), records)
    return payload


def pc_claim_next(worker_id, root=None):
    """Claim the oldest unclaimed task. One PC worker is supported in this MVP."""
    requests, results = _paths(root)
    for request_file in sorted(requests.glob("*.json")):
        task = json.loads(request_file.read_text(encoding="utf-8"))
        result_file = results / request_file.name
        if result_file.exists():
            continue
        result = {"schema_version": 1, "task_id": task["task_id"], "work_id": task["work_id"],
                  "status": "IN_PROGRESS", "worker_id": worker_id, "updated_at": _now()}
        try:
            with result_file.open("x", encoding="utf-8") as stream:
                json.dump(result, stream, ensure_ascii=False, indent=2)
        except FileExistsError:
            continue
        return task
    return None


def pc_submit_result(task_id, status, summary, next_action="", root=None):
    if status not in {"COMPLETED", "FAILED"}:
        raise ValueError("PC result status must be COMPLETED or FAILED")
    requests, results = _paths(root)
    request_file = requests / f"{task_id}.json"
    if not request_file.exists():
        raise KeyError(task_id)
    task = json.loads(request_file.read_text(encoding="utf-8"))
    target = results / f"{task_id}.json"
    existing = json.loads(target.read_text(encoding="utf-8")) if target.exists() else {}
    result = sanitize({**existing, "schema_version": 1, "task_id": task_id, "work_id": task["work_id"],
                       "status": status, "summary": summary, "next_action": next_action, "updated_at": _now()})
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


def sync_pc_results(data_file=DATA_FILE, root=None):
    """Copy PC metadata/results to local work records; no raw inputs are read back."""
    records = _read(Path(data_file))
    _, results = _paths(root)
    by_work_id = {record.get("id"): record for record in records}
    changed = 0
    for result_file in results.glob("*.json"):
        result = json.loads(result_file.read_text(encoding="utf-8"))
        record = by_work_id.get(result.get("work_id"))
        if not record:
            continue
        safe = sanitize({key: result.get(key) for key in ("task_id", "status", "worker_id", "summary", "next_action", "updated_at") if key in result})
        if record.get("pc_sync") != safe:
            record["pc_sync"] = safe; changed += 1
    if changed:
        _write(Path(data_file), records)
    return {"updated": changed, "results_seen": len(list(results.glob("*.json")))}


def main():
    parser = argparse.ArgumentParser(description="Approved laptop-PC work synchronization")
    parser.add_argument("action", choices=("dispatch", "claim", "complete", "fail", "sync"))
    parser.add_argument("--work-id"); parser.add_argument("--task-id"); parser.add_argument("--worker-id", default="pc-1")
    parser.add_argument("--summary", default=""); parser.add_argument("--next-action", default="")
    parser.add_argument("--queue"); parser.add_argument("--data-file")
    args = parser.parse_args()
    if args.action == "dispatch": result = dispatch_to_pc(args.work_id, args.data_file or DATA_FILE, args.queue)
    elif args.action == "claim": result = pc_claim_next(args.worker_id, args.queue)
    elif args.action in {"complete", "fail"}: result = pc_submit_result(args.task_id, "COMPLETED" if args.action == "complete" else "FAILED", args.summary, args.next_action, args.queue)
    else: result = sync_pc_results(args.data_file or DATA_FILE, args.queue)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
