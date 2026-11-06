"""Local, read-only business team dashboard. Binds only to loopback."""
from __future__ import annotations

from datetime import datetime
from functools import partial
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import sqlite3
import tomllib
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[2]
ASSETS = Path(__file__).resolve().parent / "web"
AUTOMATION = Path.home() / ".codex" / "automations" / "24" / "automation.toml"
TEAM_REPORTS = ROOT / "docs" / "business-team"
LEDGER = ROOT / ".orchestration" / "orchestration.sqlite3"
QUEUE = Path(os.environ.get("ALEFRONTIER_PC_QUEUE", str(Path.home() / "AleFrontier" / "pc_queue")))
AUTOMATION_FIELDS = {"id", "kind", "name", "status", "rrule", "model", "reasoning_effort"}
REPORT_PREFIXES = ("runs/", "discovery/")


def _automation() -> dict:
    try:
        data = tomllib.loads(AUTOMATION.read_text(encoding="utf-8"))
        selected = {key: data.get(key) for key in AUTOMATION_FIELDS}
        match = re.search(r"INTERVAL=(\d+)", selected.get("rrule") or "")
        selected["interval_hours"] = int(match.group(1)) if match else None
        selected["source_status"] = "ok"
        return selected
    except (OSError, ValueError, tomllib.TOMLDecodeError):
        return {"source_status": "unavailable"}


def _kill_switch() -> dict:
    try:
        state_file = QUEUE / "control" / "automation_state.json"
        if not state_file.exists():
            return {"status": "NORMAL", "source": "default"}
        data = json.loads(state_file.read_text(encoding="utf-8"))
        state = data.get("state") if isinstance(data, dict) else None
        if state not in {"NORMAL", "PAUSED", "EMERGENCY_STOP", "RECOVERY_REQUIRED"}:
            raise ValueError("invalid state")
        return {"status": state, "source": "configured"}
    except (OSError, ValueError, json.JSONDecodeError):
        return {"status": "UNAVAILABLE", "source": "unreadable"}


def _ledger() -> dict:
    if not LEDGER.is_file():
        return {"status": "missing", "runs": []}
    try:
        uri = LEDGER.resolve().as_uri() + "?mode=ro"
        with sqlite3.connect(uri, uri=True, timeout=1) as db:
            db.execute("PRAGMA query_only=ON")
            rows = db.execute(
                "SELECT r.id,r.workflow,r.team,r.due,r.priority,s.kind,s.state "
                "FROM runs r JOIN steps s ON s.run=r.id "
                "WHERE r.team IN ('business','discovery') ORDER BY r.due,r.id,s.ordinal"
            ).fetchall()
        grouped: dict[str, dict] = {}
        for run_id, workflow, team, due, priority, kind, state in rows:
            run = grouped.setdefault(run_id, {"id": run_id, "workflow": workflow,
                                                "team": team, "due": due,
                                                "priority": priority, "steps": []})
            run["steps"].append({"kind": kind, "state": state})
        return {"status": "ok", "runs": list(grouped.values())[-100:]}
    except (OSError, sqlite3.Error, ValueError):
        return {"status": "invalid", "runs": []}


def _reports() -> list[dict]:
    reports = []
    for folder, category in ((TEAM_REPORTS / "runs", "사업팀 실행"),
                             (TEAM_REPORTS / "discovery", "신사업 발굴")):
        if not folder.is_dir():
            continue
        for file in folder.rglob("*.md"):
            try:
                rel = file.relative_to(TEAM_REPORTS).as_posix()
                if file.is_file() and file.stat().st_size <= 200_000:
                    reports.append({"path": rel, "name": file.name, "category": category,
                                    "updated": datetime.fromtimestamp(file.stat().st_mtime).astimezone().isoformat(timespec="minutes"),
                                    "bytes": file.stat().st_size})
            except OSError:
                continue
    return sorted(reports, key=lambda row: row["updated"], reverse=True)[:50]


def snapshot() -> dict:
    return {
        "observed": datetime.now().astimezone().isoformat(timespec="seconds"),
        "automation": _automation(),
        "kill_switch": _kill_switch(),
        "ledger": _ledger(),
        "reports": _reports(),
        "models": {
            "production": "GPT-5.6 Terra · Codex 구독",
            "research": "Gemini 3.8 Flash · API 승인 및 키 필요",
            "review": "Claude Sonnet 5.5 · 구독",
            "local_qa": "Qwen · 로컬 STEP 4",
        },
    }


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_args):
        pass

    def _allowed(self) -> bool:
        port = self.server.server_port
        hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}
        if self.headers.get("Host") not in hosts:
            return False
        origin = self.headers.get("Origin")
        return origin is None or origin in {f"http://{host}" for host in hosts}

    def _send(self, status: int, body: bytes, mime: str):
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; img-src 'self'; base-uri 'none'; frame-ancestors 'none'")
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_GET(self):
        if not self._allowed():
            return self._send(403, b"Local access only", "text/plain; charset=utf-8")
        parsed = urlsplit(self.path)
        if parsed.path == "/api/status":
            try:
                body = json.dumps(snapshot(), ensure_ascii=False, allow_nan=False).encode("utf-8")
                return self._send(200, body, "application/json; charset=utf-8")
            except Exception:
                return self._send(503, b'{"error":"Status unavailable"}', "application/json")
        if parsed.path == "/api/report":
            rel = parse_qs(parsed.query).get("path", [""])[0]
            if (not isinstance(rel, str) or ".." in Path(rel).parts
                    or not rel.startswith(REPORT_PREFIXES) or not rel.endswith(".md")):
                return self._send(404, b"Not found", "text/plain; charset=utf-8")
            target = (TEAM_REPORTS / rel).resolve()
            try:
                target.relative_to(TEAM_REPORTS.resolve())
                if not target.is_file() or target.stat().st_size > 200_000:
                    raise OSError
                body = target.read_bytes()
                return self._send(200, body, "text/plain; charset=utf-8")
            except (OSError, ValueError):
                return self._send(404, b"Not found", "text/plain; charset=utf-8")
        assets = {"/": ("index.html", "text/html; charset=utf-8"),
                  "/app.js": ("app.js", "text/javascript; charset=utf-8"),
                  "/style.css": ("style.css", "text/css; charset=utf-8")}
        asset = assets.get(parsed.path)
        if not asset:
            return self._send(404, b"Not found", "text/plain; charset=utf-8")
        try:
            body = (ASSETS / asset[0]).read_bytes()
            return self._send(200, body, asset[1])
        except OSError:
            return self._send(503, b"UI unavailable", "text/plain; charset=utf-8")

    def do_POST(self):
        if not self._allowed():
            return self._send(403, b"Local access only", "text/plain; charset=utf-8")
        return self._send(405, b"Read-only dashboard", "text/plain; charset=utf-8")


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 8780), Handler)
    server.daemon_threads = True
    print("Business Team Dashboard: http://127.0.0.1:8780", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
