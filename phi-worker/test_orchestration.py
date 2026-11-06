import hashlib
import json
import sqlite3
from concurrent.futures import ThreadPoolExecutor

import pytest

from automation_control import AutomationBlocked, set_state
from orchestration import Conflict, Coordinator, TEAMS


@pytest.fixture
def setup(tmp_path):
    now = [100.0]
    c = Coordinator(tmp_path / "state", tmp_path / "queue", lambda: now[0])
    evidence = tmp_path / "evidence.txt"
    evidence.write_text("Observed artifact or tool result", encoding="utf-8")
    return c, now, evidence


def add(c, key="a", **kwargs):
    return c.enqueue(key, "deqa", "synthetic-source", "test-authorization", **kwargs)


def done(c, evidence, role="codex"):
    work = c.claim("runner", role)
    c.finish(work["id"], work["token"], evidence)
    return work


def verification(evidence, skipped=0, exit_code=0):
    manifest = evidence.with_suffix(".json")
    manifest.write_text(json.dumps({"checks": [{"command": ["python", "test.py"],
        "exit_code": exit_code, "skipped": skipped, "log": str(evidence),
        "sha256": hashlib.sha256(evidence.read_bytes()).hexdigest()}]}), encoding="utf-8")
    return manifest


def quality(c, evidence):
    work = c.claim("independent-reviewer", "quality")
    report = evidence.with_name("quality.json")
    report.write_text(json.dumps({"reviewer": "independent-reviewer", "verdict": "PASS",
        "criteria": ["Expected result reproduced"], "unresolved": [],
        "inputs": {r["id"]: r["digest"] for r in c.snapshot()
                   if r["run"] == work["run"] and r["kind"] in ("build", "verify")}}), encoding="utf-8")
    c.finish(work["id"], work["token"], report)


def test_idempotency_and_dependency_validation(setup):
    c, _, _ = setup
    add(c)
    add(c)
    assert len(c.snapshot()) == 5
    with pytest.raises(Conflict):
        add(c, priority=99)
    with pytest.raises(ValueError):
        add(c, "b", prerequisites=["missing"])
    assert len(c.snapshot()) == 5


def test_business_team_has_actionable_responsibilities_and_model_routes():
    team = TEAMS["business"]
    assert team["workflows"] == ["business", "blog"]
    assert "제품 상품화" in team["responsibility"]
    assert team["models"]["production"] == "GPT-5.6 Terra (Codex 구독 CLI)"
    assert team["models"]["review"] == "Claude Sonnet 5.5 (구독 CLI)"
    assert "API 모드" in team["models"]["research"]
    assert "로컬" in team["models"]["local_qa"]


def test_concurrent_claims_allow_one_writer(setup):
    c, _, _ = setup
    add(c)
    add(c, "b")
    with ThreadPoolExecutor(max_workers=2) as pool:
        claims = list(pool.map(lambda n: c.claim(str(n), "codex"), range(2)))
    assert sum(x is not None for x in claims) == 1


def test_dependency_and_role_gate(setup):
    c, _, evidence = setup
    add(c)
    add(c, "b", prerequisites=["a"], priority=100)
    assert c.claim("runner", "verification") is None
    assert done(c, evidence)["run"] == "a"
    assert done(c, evidence)["kind"] == "build"
    assert c.claim("runner", "codex") is None


def test_expired_lease_fences_old_worker_and_blocks_other_work(setup):
    c, now, evidence = setup
    add(c)
    work = c.claim("old", "codex", lease=1)
    now[0] += 2
    assert c.claim("new", "codex") is None
    with pytest.raises(Conflict):
        c.finish(work["id"], work["token"], evidence)
    c.reconcile(work["id"], evidence)
    new = c.claim("new", "codex")
    assert new["token"] != work["token"]
    with pytest.raises(Conflict):
        c.finish(new["id"], work["token"], evidence)


def test_three_failures_hold_without_reset(setup):
    c, _, evidence = setup
    add(c)
    for _ in range(3):
        work = c.claim("runner", "codex")
        c.fail(work["id"], work["token"], evidence)
    assert c.claim("runner", "codex") is None
    with pytest.raises(Conflict):
        c.reconcile(work["id"], evidence)


def test_kill_switch_applies_to_claim_and_heartbeat(setup):
    c, _, _ = setup
    add(c)
    work = c.claim("runner", "codex")
    set_state("PAUSED", "test", root=c.queue)
    with pytest.raises(AutomationBlocked):
        c.heartbeat(work["id"], work["token"])
    with pytest.raises(AutomationBlocked):
        c.claim("runner", "codex")


@pytest.mark.parametrize("skipped,exit_code", [(1, 0), (0, 1), (0, True)])
def test_verification_rejects_skipped_failed_or_fake_code(setup, skipped, exit_code):
    c, _, evidence = setup
    add(c)
    done(c, evidence)
    done(c, evidence)
    work = c.claim("runner", "verification")
    with pytest.raises(ValueError):
        c.finish(work["id"], work["token"], verification(evidence, skipped, exit_code))


def test_external_receipt_and_uncertain_recovery_without_resend(setup):
    c, _, evidence = setup
    add(c, deliver=True)
    done(c, evidence)
    done(c, evidence)
    done(c, verification(evidence), role="verification")
    quality(c, evidence)
    done(c, evidence)
    work = c.claim("runner", "notion")
    with pytest.raises(ValueError):
        c.finish(work["id"], work["token"], evidence)
    c.fail(work["id"], work["token"], evidence, uncertain=True)
    assert c.claim("runner", "notion") is None
    c.confirm_delivery(work["id"], evidence, "notion-receipt")
    assert c.claim("runner", "gmail")["kind"] == "mail"


def test_tampered_log_rejected_and_restart_preserves_state(setup):
    c, _, evidence = setup
    add(c)
    done(c, evidence)
    done(c, evidence)
    work = c.claim("runner", "verification")
    manifest = verification(evidence)
    evidence.write_text("changed", encoding="utf-8")
    with pytest.raises(ValueError):
        c.finish(work["id"], work["token"], manifest)
    reopened = Coordinator(c.root, c.queue, c.clock)
    assert reopened.snapshot()[2]["state"] == "RUNNING"


def test_future_run_and_missing_evidence(setup):
    c, _, evidence = setup
    add(c, due=200)
    assert c.claim("runner", "codex") is None
    add(c, "b")
    work = c.claim("runner", "codex")
    with pytest.raises(ValueError):
        c.finish(work["id"], work["token"], evidence.parent / "missing")


def test_incident_report_does_not_wait_for_failed_build_or_mark_it_done(setup):
    c, _, evidence = setup
    add(c)
    for _ in range(3):
        work = c.claim("runner", "codex")
        c.fail(work["id"], work["token"], evidence)
    add(c, "incident-a", incident_for="a", deliver=True)
    assert done(c, evidence)["kind"] == "report"
    archive = c.claim("runner", "notion")
    c.finish(archive["id"], archive["token"], evidence, "notion-incident")
    mail = c.claim("runner", "gmail")
    c.finish(mail["id"], mail["token"], evidence, "gmail-incident")
    assert c.snapshot()[0]["state"] == "HOLD"
    assert c.claim("runner", "codex") is None


def test_team_routing_and_filtered_claim_preserve_global_lock(setup):
    c, _, evidence = setup
    c.enqueue("cs-1", "cs", "redacted-ticket", "draft-only")
    c.enqueue("biz-1", "business", "approved-brief", "internal-only", priority=100)
    cs = c.claim("cs-lead", "codex", team="cs")
    assert cs["run"] == "cs-1" and cs["team"] == "cs"
    assert c.claim("business-lead", "codex", team="business") is None
    c.finish(cs["id"], cs["token"], evidence)
    assert c.claim("business-lead", "codex", team="business")["run"] == "biz-1"
    assert {r["run"] for r in c.snapshot(team="cs")} == {"cs-1"}
    with pytest.raises(ValueError):
        c.claim("runner", "codex", team="unknown")


def test_cross_team_handoff_waits_for_sender_and_is_idempotent(setup):
    c, _, evidence = setup
    c.enqueue("triage", "cs", "redacted-ticket", "internal-draft")
    args = dict(parent="triage", key="repair", workflow="operations",
                source="redacted-reproduction", authority="internal-repair")
    c.handoff(**args)
    c.handoff(**args)
    assert c.claim("ops", "codex", team="operations") is None
    done(c, evidence)
    done(c, evidence)
    done(c, verification(evidence), role="verification")
    quality(c, evidence)
    done(c, evidence)
    repair = c.claim("ops", "codex", team="operations")
    assert repair["run"] == "repair" and repair["team"] == "operations"
    assert len(c.snapshot()) == 10


def test_handoff_requires_existing_sender_and_does_not_add_customer_send(setup):
    c, _, _ = setup
    with pytest.raises(ValueError):
        c.handoff("missing", "repair", "operations", "source", "approval")
    c.enqueue("cs-draft", "cs", "redacted-ticket", "draft-only")
    assert [r["kind"] for r in c.snapshot()] == ["plan", "build", "verify", "quality", "report"]


def test_old_ledger_migrates_team_without_changing_record(tmp_path):
    root = tmp_path / "old"
    root.mkdir()
    with sqlite3.connect(root / "orchestration.sqlite3") as db:
        db.execute("CREATE TABLE runs (id TEXT PRIMARY KEY, workflow TEXT NOT NULL, source TEXT NOT NULL, "
                   "authority TEXT NOT NULL, due REAL NOT NULL, priority INTEGER NOT NULL, incident_for TEXT)")
        db.execute("INSERT INTO runs VALUES('legacy','product','source','authority',123,70,NULL)")
    c = Coordinator(root, tmp_path / "queue")
    with c.connect() as db:
        row = dict(db.execute("SELECT * FROM runs").fetchone())
    assert row == dict(id="legacy", workflow="product", source="source", authority="authority",
                       due=123, priority=70, incident_for=None, team="business", contract_version=1)
    Coordinator(root, tmp_path / "queue")
    with c.connect() as db:
        assert db.execute("SELECT count(*) FROM runs").fetchone()[0] == 1


@pytest.mark.parametrize("workflow,team", [("discovery", "discovery"), ("research", "research"),
    ("rnd", "rnd"), ("technical", "technical"), ("deqa", "technical"), ("product", "technical")])
def test_new_workflow_ownership(setup, workflow, team):
    c, _, _ = setup
    c.enqueue("new", workflow, "source", "authority")
    assert {r["team"] for r in c.snapshot()} == {team}
    assert [r["kind"] for r in c.snapshot()][3] == "quality"


@pytest.mark.parametrize("problem", ["same_reviewer", "FIX", "UNKNOWN", "unresolved", "wrong_inputs", "changed"])
def test_quality_gate_blocks_invalid_review(setup, problem):
    c, _, evidence = setup
    add(c)
    done(c, evidence)
    done(c, evidence)
    done(c, verification(evidence), role="verification")
    assert c.claim("runner", "codex") is None
    owner = "runner" if problem == "same_reviewer" else "reviewer"
    work = c.claim(owner, "quality")
    review = {"reviewer": owner, "verdict": "PASS", "criteria": ["reproduced"], "unresolved": [],
              "inputs": {r["id"]: r["digest"] for r in c.snapshot() if r["kind"] in ("build", "verify")}}
    if problem in ("FIX", "UNKNOWN"):
        review["verdict"] = problem
    if problem == "unresolved":
        review["unresolved"] = ["missing requirement"]
    if problem == "wrong_inputs":
        review["inputs"] = {}
    if problem == "changed":
        evidence.write_text("changed after testing", encoding="utf-8")
    path = evidence.with_name("review.json")
    path.write_text(json.dumps(review), encoding="utf-8")
    with pytest.raises(ValueError):
        c.finish(work["id"], work["token"], path)
    assert c.snapshot()[4]["state"] == "PENDING"


def test_legacy_contract_is_not_rewritten_or_duplicated(setup):
    c, _, _ = setup
    add(c)
    with c.connect() as db:
        db.execute("DELETE FROM steps WHERE kind='quality'")
        db.execute("UPDATE steps SET ordinal=3 WHERE kind='report'")
        db.execute("UPDATE runs SET team='operations',contract_version=1")
    reopened = Coordinator(c.root, c.queue, c.clock)
    add(reopened)
    assert len(reopened.snapshot()) == 4
    assert {r["team"] for r in reopened.snapshot()} == {"operations"}
