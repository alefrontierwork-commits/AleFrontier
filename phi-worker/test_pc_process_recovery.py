"""Process-level crash test for the file queue (no system reboot required)."""

import json
import subprocess
import sys
import time
from pathlib import Path

from pc_sync import dispatch_to_pc, recover_stale_claims, retry_recovery


def test_terminated_worker_claim_is_recovered_and_requeued(tmp_path):
    data = tmp_path / "records.json"
    data.write_text(json.dumps([{"id": "crash-1", "task": "Agent 설계·구축", "status": "APPROVED", "result": {}}]), encoding="utf-8")
    dispatch_to_pc("crash-1", data, tmp_path)
    command = (
        "from pc_sync import pc_claim_next; import sys,time; "
        "pc_claim_next('crash-test-worker', sys.argv[1]); time.sleep(60)"
    )
    worker = subprocess.Popen([sys.executable, "-c", command, str(tmp_path)], cwd=str(Path(__file__).parent))
    try:
        processing = tmp_path / "processing" / "pc-crash-1.json"
        deadline = time.monotonic() + 10
        while not processing.exists() and time.monotonic() < deadline:
            time.sleep(0.05)
        assert processing.exists()
        worker.terminate()
        worker.wait(timeout=10)
        assert recover_stale_claims(tmp_path, stale_seconds=0)["recovered"] == 1
        assert retry_recovery(tmp_path)["retried"] == 1
        assert (tmp_path / "requests" / "pc-crash-1.json").exists()
    finally:
        if worker.poll() is None:
            worker.kill()
            worker.wait(timeout=10)
