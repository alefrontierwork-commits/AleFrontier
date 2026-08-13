"""Minimal metadata-only audit log; never logs mail/job bodies or model prompts."""
import json
from datetime import datetime, timezone
from pathlib import Path


def write_event(event: str, status: str, request_id: str | None = None, error_code: str | None = None,
                path: str | None = None, processed: int | None = None, registered: int | None = None) -> None:
    target = Path(path or (Path.home() / "AleFrontier" / "audit.jsonl")); target.parent.mkdir(parents=True, exist_ok=True)
    record = {"at": datetime.now(timezone.utc).isoformat(), "event": event, "status": status,
              "request_id": request_id, "error_code": error_code}
    if processed is not None:
        record["processed"] = processed
    if registered is not None:
        record["registered"] = registered
    with target.open("a", encoding="utf-8") as stream: stream.write(json.dumps(record, ensure_ascii=False) + "\n")
