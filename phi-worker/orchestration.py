"""Durable coordination for Codex-operated workflows; no model or network calls."""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import time
import uuid
from contextlib import contextmanager
from pathlib import Path

from automation_control import ensure_automation_allowed


TEAMS = {
    "operations": {"name": "운영팀", "workflows": ["operations"]},
    "business": {
        "name": "사업팀", "workflows": ["business", "blog"],
        "responsibility": "제품 상품화·채널·가격 가설·콘텐츠·성과·재무 관리",
        "roles": ["사업 리드·제품 기획", "상품·채널 담당", "콘텐츠·성과 담당", "재무·관리 담당"],
        "models": {
            "production": "GPT-5.6 Terra (Codex 구독 CLI)",
            "research": "Gemini 3.8 Flash (API 모드, 승인 및 키 필요)",
            "review": "Claude Sonnet 5.5 (구독 CLI)",
            "local_qa": "Qwen (로컬 STEP 4)",
        },
    },
    "cs": {"name": "CS팀", "workflows": ["cs"]},
    "discovery": {"name": "신사업 발굴팀", "workflows": ["discovery"]},
    "research": {"name": "연구팀", "workflows": ["research"]},
    "rnd": {"name": "R&D팀", "workflows": ["rnd"], "responsibility": "응용 기술 시제품·사업 적용 가능성"},
    "technical": {"name": "기술팀", "workflows": ["technical", "product", "deqa"], "responsibility": "보안"},
}
WORKFLOW_TEAMS = {workflow: team for team, spec in TEAMS.items() for workflow in spec["workflows"]}
WORKFLOWS = set(WORKFLOW_TEAMS)
STEPS = (
    ("plan", "codex", False),
    ("build", "codex", False),
    ("verify", "verification", False),
    ("quality", "quality", False),
    ("report", "codex", False),
    ("archive", "notion", True),
    ("mail", "gmail", True),
)


class Conflict(RuntimeError):
    pass


class Coordinator:
    def __init__(self, root, queue=None, clock=time.time):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.queue = queue
        self.clock = clock
        self.db = self.root / "orchestration.sqlite3"
        with self.connect() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS runs (
                    id TEXT PRIMARY KEY, workflow TEXT NOT NULL,
                    source TEXT NOT NULL, authority TEXT NOT NULL,
                    due REAL NOT NULL, priority INTEGER NOT NULL, incident_for TEXT REFERENCES runs(id));
                CREATE TABLE IF NOT EXISTS steps (
                    id TEXT PRIMARY KEY, run TEXT NOT NULL REFERENCES runs(id),
                    ordinal INTEGER NOT NULL, kind TEXT NOT NULL, role TEXT NOT NULL,
                    external INTEGER NOT NULL, state TEXT NOT NULL DEFAULT 'PENDING',
                    attempts INTEGER NOT NULL DEFAULT 0, owner TEXT, token TEXT,
                    expires REAL, evidence TEXT, digest TEXT, receipt TEXT,
                    UNIQUE(run, ordinal));
                CREATE TABLE IF NOT EXISTS dependencies (
                    run TEXT NOT NULL REFERENCES runs(id),
                    prerequisite TEXT NOT NULL REFERENCES runs(id),
                    PRIMARY KEY(run, prerequisite));
                CREATE TABLE IF NOT EXISTS events (
                    seq INTEGER PRIMARY KEY, at REAL NOT NULL,
                    step TEXT NOT NULL, event TEXT NOT NULL, evidence TEXT);
            """)
            # Upgrade existing ledgers in place without changing claims or receipts.
            db.execute("BEGIN IMMEDIATE")
            columns = {row[1] for row in db.execute("PRAGMA table_info(runs)")}
            if "team" not in columns:
                db.execute("ALTER TABLE runs ADD COLUMN team TEXT")
            if "contract_version" not in columns:
                db.execute("ALTER TABLE runs ADD COLUMN contract_version INTEGER NOT NULL DEFAULT 1")
            for workflow, team in WORKFLOW_TEAMS.items():
                if workflow in ("deqa", "product"):
                    team = "operations" if workflow == "deqa" else "business"
                db.execute("UPDATE runs SET team=? WHERE workflow=? AND team IS NULL", (team, workflow))

    @contextmanager
    def connect(self):
        db = sqlite3.connect(self.db, timeout=10)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys=ON")
        try:
            with db:
                yield db
        finally:
            db.close()

    def event(self, db, step, event, evidence=None):
        db.execute("INSERT INTO events(at,step,event,evidence) VALUES(?,?,?,?)",
                   (self.clock(), step, event, evidence))

    def enqueue(self, key, workflow, source, authority, due=0, priority=50,
                prerequisites=(), deliver=False, incident_for=None):
        if (workflow not in WORKFLOWS or not all(isinstance(x, str) and x.strip()
                for x in (key, source, authority)) or len(key) > 160):
            raise ValueError("workflow, stable key, source reference and authority reference required")
        if type(deliver) is not bool or type(priority) is not int or not 0 <= priority <= 100:
            raise ValueError("invalid delivery flag or priority")
        if not isinstance(due, (float, int)) or not 0 <= due < 1e12:
            raise ValueError("due must be a finite nonnegative Unix timestamp")
        prerequisites = sorted(set(prerequisites))
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            old = db.execute("SELECT * FROM runs WHERE id=?", (key,)).fetchone()
            if old:
                deps = [r[0] for r in db.execute(
                    "SELECT prerequisite FROM dependencies WHERE run=? ORDER BY prerequisite", (key,))]
                count = db.execute("SELECT count(*) FROM steps WHERE run=?", (key,)).fetchone()[0]
                expected = (key, workflow, source, authority, due, priority, incident_for)
                base_count = 5 if old["contract_version"] >= 2 else 4
                step_count = (3 if deliver else 1) if incident_for else base_count + (2 if deliver else 0)
                actual = tuple(old[name] for name in ("id", "workflow", "source", "authority", "due", "priority", "incident_for"))
                if actual != expected or deps != prerequisites or count != step_count:
                    raise Conflict("key already exists with another contract")
                return key
            for dependency in prerequisites:
                if dependency == key or not db.execute("SELECT 1 FROM runs WHERE id=?", (dependency,)).fetchone():
                    raise ValueError("prerequisites must be existing runs; cycles are forbidden")
            if incident_for and (prerequisites or not db.execute(
                    "SELECT 1 FROM runs WHERE id=?", (incident_for,)).fetchone()):
                raise ValueError("incident report requires an existing run and no prerequisites")
            db.execute("INSERT INTO runs(id,workflow,source,authority,due,priority,incident_for,team,contract_version) VALUES(?,?,?,?,?,?,?,?,2)",
                       (key, workflow, source, authority, due, priority, incident_for, WORKFLOW_TEAMS[workflow]))
            selected = (STEPS[4:] if deliver else STEPS[4:5]) if incident_for else (STEPS if deliver else STEPS[:5])
            for i, (kind, role, external) in enumerate(selected):
                db.execute("INSERT INTO steps(id,run,ordinal,kind,role,external) VALUES(?,?,?,?,?,?)",
                           (f"{key}/{kind}", key, i, kind, role, int(external)))
            db.executemany("INSERT INTO dependencies VALUES(?,?)", [(key, p) for p in prerequisites])
            self.event(db, key, "ENQUEUED")
        return key

    def claim(self, owner, role, lease=900, team=None, run=None):
        if team is not None and team not in TEAMS:
            raise ValueError("unknown team")
        if not owner or role not in {s[1] for s in STEPS} or not 1 <= lease <= 7200:
            raise ValueError("owner, known role and lease 1..7200 seconds required")
        ensure_automation_allowed("orchestration_claim", self.queue)
        now = self.clock()
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            for row in db.execute("SELECT id FROM steps WHERE state='RUNNING' AND expires<=?", (now,)).fetchall():
                db.execute("UPDATE steps SET state='HOLD' WHERE id=?", (row[0],))
                self.event(db, row[0], "LEASE_EXPIRED")
            # One writer across all workflows, including unresolved expired work.
            if db.execute("SELECT 1 FROM steps WHERE state='RUNNING'").fetchone():
                return None
            blocked = bool(db.execute("SELECT 1 FROM steps WHERE state IN ('HOLD','UNKNOWN')").fetchone())
            row = db.execute("""
                SELECT s.*, r.source, r.authority, r.workflow, r.team FROM steps s JOIN runs r ON r.id=s.run
                WHERE s.state IN ('PENDING','FAILED') AND s.attempts<3 AND s.role=? AND r.due<=?
                AND (?=0 OR r.incident_for IS NOT NULL)
                AND (? IS NULL OR r.team=?)
                AND (? IS NULL OR r.id=?)
                AND NOT EXISTS (SELECT 1 FROM steps p WHERE p.run=s.run AND p.ordinal<s.ordinal AND p.state!='DONE')
                AND NOT EXISTS (SELECT 1 FROM dependencies d JOIN steps p ON p.run=d.prerequisite
                                WHERE d.run=s.run AND p.state!='DONE')
                ORDER BY r.priority DESC, r.due, r.id, s.ordinal LIMIT 1
            """, (role, now, int(blocked), team, team, run, run)).fetchone()
            if row is None:
                return None
            token = uuid.uuid4().hex
            db.execute("UPDATE steps SET state='RUNNING',attempts=attempts+1,owner=?,token=?,expires=? WHERE id=?",
                       (owner, token, now + lease, row["id"]))
            self.event(db, row["id"], "CLAIMED")
            return {**dict(row), "state": "RUNNING", "attempts": row["attempts"] + 1,
                    "owner": owner, "token": token, "expires": now + lease}

    def active(self, db, step, token):
        row = db.execute("SELECT * FROM steps WHERE id=?", (step,)).fetchone()
        if row is None or row["state"] != "RUNNING" or row["token"] != token or row["expires"] <= self.clock():
            raise Conflict("claim is missing, expired or owned by another execution")
        return row

    def heartbeat(self, step, token, lease=900):
        if not 1 <= lease <= 7200:
            raise ValueError("invalid lease")
        ensure_automation_allowed("orchestration_heartbeat", self.queue)
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            self.active(db, step, token)
            db.execute("UPDATE steps SET expires=? WHERE id=?", (self.clock() + lease, step))

    def artifact(self, filename):
        path = Path(filename).resolve()
        if not path.is_file() or path.stat().st_size == 0:
            raise ValueError("nonempty evidence file required")
        return str(path), hashlib.sha256(path.read_bytes()).hexdigest()

    def finish(self, step, token, evidence, receipt=None):
        path, digest = self.artifact(evidence)
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = self.active(db, step, token)
            if row["external"] and (not isinstance(receipt, str) or not receipt.strip()):
                raise ValueError("external success receipt required")
            if row["kind"] == "verify":
                result = json.loads(Path(path).read_text(encoding="utf-8"))
                checks = result.get("checks") if isinstance(result, dict) else None
                if (not isinstance(checks, list) or not checks or
                        any(not isinstance(c, dict) or not c.get("command") or
                            type(c.get("exit_code")) is not int or c["exit_code"] != 0 or
                            type(c.get("skipped")) is not int or c["skipped"] != 0
                            for c in checks)):
                    raise ValueError("verification requires successful actual commands and no skipped checks")
                for check in checks:
                    _, actual = self.artifact(check["log"])
                    if check.get("sha256") != actual:
                        raise ValueError("verification log hash mismatch")
            if row["kind"] == "quality":
                review = json.loads(Path(path).read_text(encoding="utf-8"))
                inputs = db.execute("SELECT id,owner,evidence,digest FROM steps WHERE run=? AND kind IN ('build','verify')",
                                    (row["run"],)).fetchall()
                if (not isinstance(review, dict) or review.get("verdict") != "PASS" or
                        review.get("reviewer") != row["owner"] or
                        not isinstance(review.get("criteria"), list) or not review["criteria"] or
                        any(not isinstance(x, str) or not x.strip() for x in review["criteria"]) or
                        review.get("unresolved") != [] or len(inputs) != 2 or
                        any(item["owner"] == row["owner"] for item in inputs)):
                    raise ValueError("quality requires another reviewer, criteria, PASS and no unresolved findings")
                expected = {item["id"]: item["digest"] for item in inputs}
                if review.get("inputs") != expected:
                    raise ValueError("quality must reference exact build and verification evidence")
                for item in inputs:
                    if self.artifact(item["evidence"])[1] != item["digest"]:
                        raise ValueError("reviewed evidence has changed")
            db.execute("UPDATE steps SET state='DONE',evidence=?,digest=?,receipt=?,token=NULL,expires=NULL WHERE id=?",
                       (path, digest, receipt, step))
            self.event(db, step, "DONE", path)

    def fail(self, step, token, evidence, uncertain=False):
        path, digest = self.artifact(evidence)
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = self.active(db, step, token)
            state = "UNKNOWN" if uncertain else ("HOLD" if row["attempts"] >= 3 else "FAILED")
            db.execute("UPDATE steps SET state=?,evidence=?,digest=?,token=NULL,expires=NULL WHERE id=?",
                       (state, path, digest, step))
            self.event(db, step, state, path)

    def reconcile(self, step, evidence):
        """Only after the operator proved the old process stopped and no external effect occurred."""
        path, _ = self.artifact(evidence)
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT * FROM steps WHERE id=?", (step,)).fetchone()
            if row is None or row["state"] not in ("HOLD", "UNKNOWN") or row["attempts"] >= 3:
                raise Conflict("only reconciled interrupted work below the retry limit can resume")
            db.execute("UPDATE steps SET state='FAILED',token=NULL,expires=NULL WHERE id=?", (step,))
            self.event(db, step, "RECONCILED_NO_EFFECT", path)

    def confirm_delivery(self, step, evidence, receipt):
        """Record a read-back receipt after an interrupted external call; never resend."""
        path, digest = self.artifact(evidence)
        if not isinstance(receipt, str) or not receipt.strip():
            raise ValueError("read-back receipt required")
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT * FROM steps WHERE id=?", (step,)).fetchone()
            if row is None or not row["external"] or row["state"] not in ("HOLD", "UNKNOWN"):
                raise Conflict("only interrupted external delivery can be confirmed")
            db.execute("UPDATE steps SET state='DONE',evidence=?,digest=?,receipt=?,token=NULL,expires=NULL WHERE id=?",
                       (path, digest, receipt, step))
            self.event(db, step, "DELIVERY_CONFIRMED", path)

    def handoff(self, parent, key, workflow, source, authority, due=0, priority=50,
                deliver=False):
        """New receiving-team contract waits for the sender's completed evidence."""
        return self.enqueue(key, workflow, source, authority, due, priority,
                            prerequisites=[parent], deliver=deliver)

    def snapshot(self, team=None):
        if team is not None and team not in TEAMS:
            raise ValueError("unknown team")
        with self.connect() as db:
            return [dict(row) for row in db.execute(
                "SELECT s.*,r.workflow,r.source,r.authority,r.team FROM steps s JOIN runs r ON r.id=s.run "
                "WHERE (? IS NULL OR r.team=?) ORDER BY r.due,r.id,s.ordinal", (team, team))]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--queue", type=Path)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("teams")
    status = sub.add_parser("status")
    status.add_argument("--team", choices=sorted(TEAMS))
    add = sub.add_parser("enqueue")
    add.add_argument("manifest", type=Path)
    handoff = sub.add_parser("handoff")
    handoff.add_argument("manifest", type=Path)
    claim = sub.add_parser("claim")
    claim.add_argument("--owner", required=True)
    claim.add_argument("--role", required=True)
    claim.add_argument("--team", choices=sorted(TEAMS))
    claim.add_argument("--run")
    for action in ("finish", "fail", "heartbeat", "reconcile", "confirm_delivery"):
        p = sub.add_parser(action)
        p.add_argument("--step", required=True)
        if action not in ("reconcile", "confirm_delivery"):
            p.add_argument("--token", required=True)
        if action != "heartbeat":
            p.add_argument("--evidence", required=True)
        if action in ("finish", "confirm_delivery"):
            p.add_argument("--receipt")
        if action == "fail":
            p.add_argument("--uncertain", action="store_true")
    args = vars(parser.parse_args())
    coordinator = Coordinator(args.pop("root"), args.pop("queue"))
    action = args.pop("action")
    if action == "teams":
        result = TEAMS
    elif action == "status":
        result = coordinator.snapshot(**args)
    elif action in ("enqueue", "handoff"):
        result = getattr(coordinator, action)(**json.loads(args["manifest"].read_text(encoding="utf-8-sig")))
    else:
        result = getattr(coordinator, action)(**args)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
