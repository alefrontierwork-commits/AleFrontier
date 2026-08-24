import json
from datetime import datetime, timedelta, timezone

import pytest
import pc_sync

from pc_sync import (
    acquire_worker_lock,
    dispatch_to_pc,
    pc_claim_next,
    pc_heartbeat,
    pc_submit_result,
    queue_health,
    recover_stale_claims,
    release_worker_lock,
    retry_recovery,
)


def _data(tmp_path):
    data = tmp_path / "records.json"
    data.write_text(json.dumps([{"id": "work-1", "task": "Agent 설계·구축", "status": "APPROVED", "result": {}}]), encoding="utf-8")
    return data


def test_claim_moves_request_to_processing_and_heartbeat_is_owned(tmp_path):
    data = _data(tmp_path)
    dispatch_to_pc("work-1", data, tmp_path)
    task = pc_claim_next("pc-a", tmp_path)
    assert not (tmp_path / "requests" / "pc-work-1.json").exists()
    assert (tmp_path / "processing" / "pc-work-1.json").exists()
    assert pc_heartbeat(task["task_id"], "pc-a", tmp_path)["status"] == "IN_PROGRESS"
    with pytest.raises(RuntimeError):
        pc_heartbeat(task["task_id"], "pc-b", tmp_path)


def test_stale_claim_is_recovered_then_retried_with_attempt_count(tmp_path):
    data = _data(tmp_path)
    dispatch_to_pc("work-1", data, tmp_path)
    pc_claim_next("pc-a", tmp_path)
    path = tmp_path / "processing" / "pc-work-1.json"
    envelope = json.loads(path.read_text(encoding="utf-8"))
    envelope["heartbeat_at"] = (datetime.now(timezone.utc) - timedelta(minutes=10)).isoformat()
    path.write_text(json.dumps(envelope), encoding="utf-8")
    recovered = recover_stale_claims(tmp_path, stale_seconds=1)
    assert recovered["recovered"] == 1
    assert recovered["locks_released"] == 0
    assert retry_recovery(tmp_path) == {"retried": 1, "failed": 0, "ignored": 0}
    retried = json.loads((tmp_path / "requests" / "pc-work-1.json").read_text(encoding="utf-8"))
    assert retried["attempt"] == 1


def test_stale_claim_exceeding_limit_is_retained_as_failed(tmp_path):
    data = _data(tmp_path)
    dispatch_to_pc("work-1", data, tmp_path)
    pc_claim_next("pc-a", tmp_path)
    path = tmp_path / "processing" / "pc-work-1.json"
    envelope = json.loads(path.read_text(encoding="utf-8"))
    envelope.update({"attempt": 3, "heartbeat_at": "2000-01-01T00:00:00+00:00"})
    path.write_text(json.dumps(envelope), encoding="utf-8")
    assert recover_stale_claims(tmp_path, stale_seconds=1, max_retries=3)["failed"] == 1
    assert (tmp_path / "failed" / "pc-work-1.json").exists()


def test_final_result_is_immutable_and_worker_lock_is_exclusive(tmp_path):
    data = _data(tmp_path)
    dispatch_to_pc("work-1", data, tmp_path)
    pc_claim_next("pc-a", tmp_path)
    first = pc_submit_result("pc-work-1", "COMPLETED", "done", root=tmp_path)
    with pytest.raises(RuntimeError):
        pc_submit_result("pc-work-1", "COMPLETED", "different", root=tmp_path)
    assert first["result_fingerprint"]
    lock = acquire_worker_lock("pc-a", tmp_path)
    assert lock is not None
    assert acquire_worker_lock("pc-a", tmp_path) is None
    release_worker_lock(lock)


def test_health_excludes_completed_claims_from_active_processing(tmp_path):
    data = _data(tmp_path)
    dispatch_to_pc("work-1", data, tmp_path)
    pc_claim_next("pc-a", tmp_path)
    pc_submit_result("pc-work-1", "COMPLETED", "done", root=tmp_path)

    health = queue_health(tmp_path)
    assert health["processing"] == 0
    assert health["stale_claims"] == 0


def test_health_reports_stale_claims_without_mutating_them(tmp_path):
    data = _data(tmp_path)
    dispatch_to_pc("work-1", data, tmp_path)
    pc_claim_next("pc-a", tmp_path)
    path = tmp_path / "processing" / "pc-work-1.json"
    envelope = json.loads(path.read_text(encoding="utf-8"))
    envelope["heartbeat_at"] = "2000-01-01T00:00:00+00:00"
    path.write_text(json.dumps(envelope), encoding="utf-8")
    assert queue_health(tmp_path, stale_seconds=1)["stale_claims"] == 1
    assert path.exists()


def test_health_returns_diagnosis_when_snapshot_cannot_be_written(tmp_path, monkeypatch):
    data = _data(tmp_path)
    dispatch_to_pc("work-1", data, tmp_path)
    monkeypatch.setattr("pc_sync._atomic_json", lambda *_args: (_ for _ in ()).throw(PermissionError()))
    assert queue_health(tmp_path)["health_snapshot_error"] == "PermissionError"


def test_recovery_releases_only_stale_worker_locks(tmp_path):
    lock = acquire_worker_lock("pc-a", tmp_path)
    lock.write_text(json.dumps({"worker_id": "pc-a", "acquired_at": "2000-01-01T00:00:00+00:00"}), encoding="utf-8")
    assert recover_stale_claims(tmp_path, stale_seconds=1)["locks_released"] == 1
    assert not lock.exists()


def test_atomic_json_retries_a_transient_windows_replace_lock(tmp_path, monkeypatch):
    target = tmp_path / "queue-record.json"
    original_replace = pc_sync.os.replace
    calls = 0

    def replace_with_one_transient_lock(source, destination):
        nonlocal calls
        calls += 1
        if calls == 1:
            raise PermissionError(5, "Access is denied")
        return original_replace(source, destination)

    monkeypatch.setattr(pc_sync.os, "replace", replace_with_one_transient_lock)
    pc_sync._atomic_json(target, {"status": "SAFE"})

    assert calls == 2
    assert json.loads(target.read_text(encoding="utf-8")) == {"status": "SAFE"}
    assert not list(tmp_path.glob("*.tmp"))
