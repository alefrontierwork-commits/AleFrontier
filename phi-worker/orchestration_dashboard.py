"""Read-only summaries and bounded contract intake for the local team ledger."""
from __future__ import annotations

from pathlib import Path

from orchestration import TEAMS, Coordinator


def dashboard_snapshot(root: Path | str) -> dict:
    """Return only ledger metadata needed by the Control Center."""
    coordinator = Coordinator(root)
    steps = coordinator.snapshot()
    teams = []
    for code, specification in TEAMS.items():
        owned = [step for step in steps if step["team"] == code]
        states: dict[str, int] = {}
        for step in owned:
            states[step["state"]] = states.get(step["state"], 0) + 1
        teams.append({
            "code": code,
            "name": specification["name"],
            "workflows": list(specification["workflows"]),
            "steps": len(owned),
            "states": states,
        })
    return {"root": str(Path(root).resolve()), "teams": teams, "steps": steps}


def register_contract(root: Path | str, key: str, workflow: str, source: str,
                      authority: str, priority: int = 50) -> str:
    """Register a PENDING internal contract; this function never claims or runs it."""
    return Coordinator(root).enqueue(key, workflow, source, authority, priority=priority)
