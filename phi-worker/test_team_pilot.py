import json
import sys

import pytest

import team_pilot
from automation_control import set_state
from orchestration import Coordinator


def configure(monkeypatch, code="print('2 passed')"):
    monkeypatch.setattr(team_pilot, "commands", lambda: {
        "build": [[sys.executable, "-c", code]],
        "verify": [[sys.executable, "-c", "print('3 passed')"]],
    })


def test_real_commands_stop_at_quality_and_do_not_repeat(tmp_path, monkeypatch):
    configure(monkeypatch)
    result, folder = team_pilot.run(tmp_path / "state", "PILOT-test", tmp_path / "queue")
    assert result["status"] == "QUALITY_PENDING"
    assert [r["state"] for r in result["steps"]] == ["DONE"] * 3 + ["PENDING"] * 2
    assert len(result["checks_this_invocation"]) == 2
    assert (folder / "report.md").is_file()
    repeated, _ = team_pilot.run(tmp_path / "state", "PILOT-test", tmp_path / "queue")
    assert repeated["checks_this_invocation"] == []


@pytest.mark.parametrize("code", ["raise SystemExit(7)", "print('1 passed, 1 skipped')"])
def test_failure_or_skip_blocks_and_no_automatic_retry(tmp_path, monkeypatch, code):
    configure(monkeypatch, code)
    result, _ = team_pilot.run(tmp_path / "state", "PILOT-test", tmp_path / "queue")
    assert result["status"] == "BLOCKED"
    assert result["steps"][1]["state"] == "FAILED"
    again, _ = team_pilot.run(tmp_path / "state", "PILOT-test", tmp_path / "queue")
    assert again["checks_this_invocation"] == []


def test_pilot_never_claims_another_contract(tmp_path, monkeypatch):
    configure(monkeypatch)
    c = Coordinator(tmp_path / "state", tmp_path / "queue")
    c.enqueue("other", "product", "source", "authority", priority=100)
    team_pilot.run(tmp_path / "state", "PILOT-test", tmp_path / "queue")
    assert all(r["state"] == "PENDING" for r in c.snapshot() if r["run"] == "other")


def test_build_evidence_records_product_digest_provenance_and_assertions(tmp_path, monkeypatch):
    configure(monkeypatch)
    monkeypatch.setattr(team_pilot, "product_artifacts", lambda: [{"path": "products/example.xlsx", "sha256": "a" * 64}])
    monkeypatch.setattr(team_pilot, "verify_product_artifacts", lambda _items: {"verified_at": "test", "files_checked": 1, "verdict": "PASS"})
    monkeypatch.setattr(team_pilot, "evidence_provenance", lambda: {"source_revision": "b" * 40})
    result, _ = team_pilot.run(tmp_path / "state", "PILOT-proof", tmp_path / "queue")
    rows = {row["kind"]: row for row in result["steps"]}
    build = json.loads(open(rows["build"]["evidence"], encoding="utf-8").read())
    verify = json.loads(open(rows["verify"]["evidence"], encoding="utf-8").read())
    assert build["product_artifacts"][0]["sha256"] == "a" * 64
    assert build["provenance"]["source_revision"] == "b" * 40
    assert build["provenance"] == verify["provenance"]
    assert "Single source snapshot" in build["provenance_scope"]
    assert build["product_artifact_integrity"]["verdict"] == "PASS"
    assert build["checks"][0]["assertion"]
    assert verify["checks"][0]["assertion"]


def test_evidence_provenance_labels_uncommitted_source_changes(monkeypatch):
    class Result:
        def __init__(self, stdout, returncode=0):
            self.stdout = stdout
            self.returncode = returncode

    responses = iter([Result("a" * 40 + "\n"), Result(b"diff --git a/example b/example\n"), Result("M\texample\n")])
    monkeypatch.setattr(team_pilot.subprocess, "run", lambda *args, **kwargs: next(responses))
    provenance = team_pilot.evidence_provenance()
    assert provenance["source_revision"] == "a" * 40
    assert provenance["working_tree_dirty"] is True
    assert len(provenance["working_tree_diff_sha256"]) == 64
    assert provenance["working_tree_changes"] == ["M\texample"]


def test_kill_switch_preserves_pending_and_reports(tmp_path, monkeypatch):
    configure(monkeypatch)
    set_state("PAUSED", "test", root=tmp_path / "queue")
    result, folder = team_pilot.run(tmp_path / "state", "PILOT-test", tmp_path / "queue")
    assert result["status"] == "BLOCKED"
    assert all(r["state"] == "PENDING" for r in result["steps"])
    assert json.loads((folder / "result.json").read_text())["error"]


def test_timeout_stops_child_and_records_failure(tmp_path):
    c = Coordinator(tmp_path / "state", tmp_path / "queue")
    c.enqueue("test", "product", "source", "authority")
    work = c.claim("pilot", "codex", run="test")
    result = team_pilot.execute([sys.executable, "-c", "import time; time.sleep(60)"],
                               tmp_path / "timeout.log", c, work, .1)
    assert result["exit_code"] == 124
    assert "TimeoutError" in result["reason"]


@pytest.mark.parametrize("key,minutes", [("../escape", 90), ("PILOT-a", 91), ("PILOT-a", 0)])
def test_invalid_contract_rejected_before_execution(tmp_path, key, minutes):
    with pytest.raises(ValueError):
        team_pilot.run(tmp_path / "state", key, minutes=minutes)
    assert not (tmp_path / "state").exists()
