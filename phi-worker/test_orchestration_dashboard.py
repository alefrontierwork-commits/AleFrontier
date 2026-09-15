import pytest

from orchestration import Conflict
from orchestration_dashboard import dashboard_snapshot, register_contract


def test_dashboard_shows_every_team_even_without_contracts(tmp_path):
    snapshot = dashboard_snapshot(tmp_path / "ledger")
    assert [team["code"] for team in snapshot["teams"]] == [
        "operations", "business", "cs", "discovery", "research", "rnd", "technical",
    ]
    assert snapshot["steps"] == []
    assert all(team["steps"] == 0 for team in snapshot["teams"])


def test_contract_registration_is_pending_and_idempotency_is_preserved(tmp_path):
    root = tmp_path / "ledger"
    register_contract(root, "RND-001", "rnd", "products/sample.json", "specs/tasks/example.md", 75)
    snapshot = dashboard_snapshot(root)
    steps = [step for step in snapshot["steps"] if step["run"] == "RND-001"]
    assert len(steps) == 5
    assert {step["state"] for step in steps} == {"PENDING"}
    assert {step["team"] for step in steps} == {"rnd"}
    register_contract(root, "RND-001", "rnd", "products/sample.json", "specs/tasks/example.md", 75)
    with pytest.raises(Conflict):
        register_contract(root, "RND-001", "rnd", "products/other.json", "specs/tasks/example.md", 75)
