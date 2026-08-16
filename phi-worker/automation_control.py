"""Queue-scoped Kill Switch for AleFrontier automations.

The control file intentionally contains metadata only.  It is shared with the
queue so a laptop and a PC make the same admission decision.
"""

from __future__ import annotations

import json
import os
import argparse
from datetime import datetime, timezone
from pathlib import Path


STATES = {"NORMAL", "PAUSED", "EMERGENCY_STOP", "RECOVERY_REQUIRED"}
_TRANSITIONS = {
    "NORMAL": STATES,
    "PAUSED": {"PAUSED", "NORMAL", "EMERGENCY_STOP"},
    "EMERGENCY_STOP": {"EMERGENCY_STOP", "RECOVERY_REQUIRED"},
    "RECOVERY_REQUIRED": {"RECOVERY_REQUIRED", "NORMAL", "EMERGENCY_STOP"},
}
BLOCKED_STATES = STATES - {"NORMAL"}


class AutomationBlocked(RuntimeError):
    """Raised when a new automated action is blocked by the Kill Switch."""


def queue_root(root=None) -> Path:
    return Path(root or os.getenv("ALEFRONTIER_PC_QUEUE", Path.home() / "AleFrontier" / "pc_queue"))


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def control_paths(root=None) -> tuple[Path, Path]:
    control = queue_root(root) / "control"
    return control / "automation_state.json", control / "audit.jsonl"


def get_state(root=None) -> dict:
    state_file, _ = control_paths(root)
    if not state_file.exists():
        return {"schema_version": 1, "state": "NORMAL", "updated_at": None, "reason": "default"}
    try:
        state = json.loads(state_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise AutomationBlocked("Kill Switch state is unreadable; recovery is required") from exc
    if not isinstance(state, dict) or state.get("state") not in STATES:
        raise AutomationBlocked("Kill Switch state is invalid; recovery is required")
    return state


def _atomic_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(path)


def _audit(root, event: str, **details) -> None:
    _, audit_file = control_paths(root)
    audit_file.parent.mkdir(parents=True, exist_ok=True)
    entry = {"at": _now(), "event": event, **details}
    with audit_file.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(entry, ensure_ascii=False) + "\n")


def set_state(new_state: str, reason: str, actor: str = "human", root=None) -> dict:
    if new_state not in STATES:
        raise ValueError(f"unknown automation state: {new_state}")
    if not isinstance(reason, str) or not reason.strip():
        raise ValueError("a non-empty state-change reason is required")
    current = get_state(root)["state"]
    if new_state not in _TRANSITIONS[current]:
        raise ValueError(f"invalid Kill Switch transition: {current} -> {new_state}")
    state = {"schema_version": 1, "state": new_state, "updated_at": _now(), "reason": reason.strip(), "actor": actor}
    state_file, _ = control_paths(root)
    _atomic_json(state_file, state)
    _audit(root, "kill_switch_changed", previous_state=current, new_state=new_state, actor=actor)
    return state


def ensure_automation_allowed(action: str, root=None) -> dict:
    state = get_state(root)
    if state["state"] in BLOCKED_STATES:
        _audit(root, "automation_blocked", action=action, state=state["state"])
        raise AutomationBlocked(f"{action} blocked by Kill Switch state {state['state']}")
    return state


def require_normal(root=None, action: str = "pc_sync"):
    """Backward-compatible alias for older callers.

    Some older versions used `require_normal(path)` as an admission check while newer
    code uses `ensure_automation_allowed(action, root)`.
    """
    return ensure_automation_allowed(action, root)


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect or operate the AleFrontier Kill Switch.")
    parser.add_argument("action", choices=("status", "set"))
    parser.add_argument("--state", choices=sorted(STATES))
    parser.add_argument("--reason")
    parser.add_argument("--actor", default="human")
    parser.add_argument("--queue")
    args = parser.parse_args()
    if args.action == "status":
        result = get_state(args.queue)
    else:
        if not args.state or not args.reason:
            parser.error("set requires --state and --reason")
        result = set_state(args.state, args.reason, args.actor, args.queue)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
