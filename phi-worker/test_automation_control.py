import json

import pytest

from automation_control import AutomationBlocked, get_state, set_state
from pc_sync import dispatch_to_pc, pc_claim_next


def test_kill_switch_blocks_dispatch_and_pc_claim(tmp_path):
    data = tmp_path / "records.json"
    data.write_text(json.dumps([{"id": "work-1", "task": "Agent 설계·구축", "status": "APPROVED", "result": {}}]), encoding="utf-8")
    set_state("PAUSED", "maintenance", root=tmp_path)
    with pytest.raises(AutomationBlocked):
        dispatch_to_pc("work-1", data, tmp_path)
    with pytest.raises(AutomationBlocked):
        pc_claim_next("pc-1", tmp_path)


def test_emergency_stop_requires_recovery_before_normal(tmp_path):
    set_state("EMERGENCY_STOP", "incident", root=tmp_path)
    with pytest.raises(ValueError):
        set_state("NORMAL", "unsafe reset", root=tmp_path)
    recovery = set_state("RECOVERY_REQUIRED", "investigation complete", root=tmp_path)
    normal = set_state("NORMAL", "human verified recovery", root=tmp_path)
    assert recovery["state"] == "RECOVERY_REQUIRED"
    assert normal["state"] == "NORMAL"
    assert get_state(tmp_path)["state"] == "NORMAL"


def test_queue_layout_and_control_audit_are_created(tmp_path):
    set_state("PAUSED", "maintenance", root=tmp_path)
    for name in ("control",):
        assert (tmp_path / name).is_dir()
    audit = (tmp_path / "control" / "audit.jsonl").read_text(encoding="utf-8")
    assert '"kill_switch_changed"' in audit
