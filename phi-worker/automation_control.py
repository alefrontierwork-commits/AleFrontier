"""Small, file-backed automation safety controls for the shared queue."""

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path


NORMAL = "NORMAL"
PAUSED = "PAUSED"
EMERGENCY_STOP = "EMERGENCY_STOP"
RECOVERY_REQUIRED = "RECOVERY_REQUIRED"
BLOCKED_STATES = {PAUSED, EMERGENCY_STOP, RECOVERY_REQUIRED}


def _now():
    return datetime.now(timezone.utc).isoformat()


def _atomic_json(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temporary, path)


def _audit(root, event, **fields):
    path = Path(root) / "control" / "audit.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps({"at": _now(), "event": event, **fields}, ensure_ascii=False, separators=(",", ":")) + "\n")


def state_path(root):
    return Path(root) / "control" / "automation_state.json"


def get_state(root):
    path = state_path(root)
    if not path.exists():
        return {"schema_version": 1, "state": NORMAL, "updated_at": _now(), "requires_health_check": False}
    state = json.loads(path.read_text(encoding="utf-8"))
    if state.get("schema_version") != 1 or state.get("state") not in {NORMAL, *BLOCKED_STATES}:
        return {"schema_version": 1, "state": EMERGENCY_STOP, "reason_code": "CONTROL_FILE_INVALID", "requires_health_check": True}
    return state


def set_state(root, state, reason_code="MANUAL", note="", source_device="LAPTOP"):
    if state not in {NORMAL, *BLOCKED_STATES}:
        raise ValueError("invalid automation state")
    payload = {
        "schema_version": 1, "state": state, "updated_at": _now(), "reason_code": reason_code,
        "reason_note": note, "source_device": source_device, "requires_health_check": state != NORMAL,
    }
    _atomic_json(state_path(root), payload)
    _audit(root, f"KILL_SWITCH_{state}", reason_code=reason_code, source_device=source_device)
    return payload


def require_normal(root):
    control = get_state(root)
    if control["state"] != NORMAL:
        raise RuntimeError(f"AUTOMATION_BLOCKED:{control['state']}")
    return control


def resume(root, reason_code="MANUAL_RESUME", note=""):
    if list((Path(root) / "recovery").glob("*.json")):
        raise RuntimeError("RECOVERY_NOT_COMPLETED")
    health_files = list((Path(root) / "health").glob("*.json"))
    if health_files:
        statuses = [json.loads(path.read_text(encoding="utf-8")).get("status") for path in health_files]
        if any(status in {"FAILED", "OFFLINE", "RECOVERY_REQUIRED"} for status in statuses):
            raise RuntimeError("HEALTH_CHECK_FAILED")
    return set_state(root, NORMAL, reason_code, note)


def main():
    parser = argparse.ArgumentParser(description="AleFrontier automation control")
    parser.add_argument("action", choices=("status", "pause", "stop", "recovery", "resume"))
    parser.add_argument("--queue", required=True)
    parser.add_argument("--reason", default="MANUAL")
    parser.add_argument("--note", default="")
    args = parser.parse_args()
    root = Path(args.queue)
    if args.action == "status":
        result = get_state(root)
    elif args.action == "resume":
        result = resume(root, args.reason, args.note)
    else:
        state = {"pause": PAUSED, "stop": EMERGENCY_STOP, "recovery": RECOVERY_REQUIRED}[args.action]
        result = set_state(root, state, args.reason, args.note)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
