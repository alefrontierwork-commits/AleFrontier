"""Opt-in PC Execution Plane smoke test; uses the installed local Qwen model."""

import json
import os

import pytest

from pc_auto_worker import run_once
from pc_sync import dispatch_to_pc


@pytest.mark.skipif(os.getenv("ALEFRONTIER_RUN_PC_QWEN_SMOKE") != "1", reason="requires installed local Qwen")
def test_real_qwen_worker_writes_one_final_result_to_an_isolated_queue(tmp_path):
    data = tmp_path / "records.json"
    data.write_text(json.dumps([{
        "id": "pc-smoke-1", "task": "Agent 설계·구축", "status": "APPROVED",
        "result": {"objective": "Create a two-step Korean test checklist only.", "risk_level": "LOW"},
    }], ensure_ascii=False), encoding="utf-8")
    dispatch_to_pc("pc-smoke-1", data, tmp_path)
    result = run_once(worker_id="pc-smoke", root=tmp_path, heartbeat_seconds=1)
    assert result is not None
    assert result["status"] == "COMPLETED"
    saved = json.loads((tmp_path / "results" / "pc-pc-smoke-1.json").read_text(encoding="utf-8"))
    assert saved["task_id"] == "pc-pc-smoke-1"
    assert saved["status"] == result["status"]
    assert saved["result_fingerprint"]
