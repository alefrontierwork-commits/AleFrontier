"""Loopback-only read-only operations dashboard, using standard library HTTP."""
from __future__ import annotations

import argparse
from contextlib import closing
from datetime import datetime, timezone, timedelta
from functools import partial
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import sqlite3
import time
from urllib.parse import urlsplit

from discord_status_core import TEAMS, snapshot, number
from live_task import LIVE_STATES, DEFAULT_DB
from notion_priorities import CACHE, NotionSync, read_cache

ROOT = Path(__file__).resolve().parents[1]
ASSETS = Path(__file__).with_name('live_dashboard_web')


def live_snapshot(path, now):
    result = {'status': 'missing', 'runs': [], 'limited': False}
    if not path.is_file():
        return result
    try:
        with closing(sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True, timeout=1)) as db:
            db.execute('PRAGMA query_only=ON')
            deadline = time.monotonic() + 2
            db.set_progress_handler(lambda: int(time.monotonic() > deadline), 1000)
            rows = db.execute('SELECT id,team,title,state,started,heartbeat,finished,exit_code '
                              'FROM live_runs ORDER BY started DESC LIMIT 501').fetchall()
        runs = []
        for key, team, title, state, started, heartbeat, finished, code in rows[:500]:
            if (not isinstance(key, str) or len(key) > 80 or team not in TEAMS or state not in LIVE_STATES
                    or not isinstance(title, str) or not 1 <= len(title) <= 140
                    or not all(number(x) and 0 < x <= now + 60 for x in (started, heartbeat))
                    or heartbeat < started or (finished is not None and not number(finished))
                    or (code is not None and type(code) is not int)):
                raise ValueError('Invalid live record')
            if state == 'SUCCEEDED' and code != 0:
                raise ValueError('Invalid successful exit')
            effective = 'STALE' if state in {'STARTING', 'RUNNING'} and now-heartbeat > 20 else state
            runs.append({'id': key, 'team': team, 'title': title, 'state': effective,
                         'started': started, 'heartbeat': heartbeat, 'finished': finished, 'exit_code': code})
        return {'status': 'ok', 'runs': runs, 'limited': len(rows) > 500}
    except (OSError, sqlite3.Error, ValueError, TypeError):
        return {**result, 'status': 'invalid'}


def read_events(path):
    result = {'status': 'missing', 'items': []}
    if not path.is_file():
        return result
    try:
        with path.open('rb') as stream:
            stream.seek(0, 2)
            length = stream.tell()
            stream.seek(max(0, length-262144))
            text = stream.read(262144).decode('utf-8', errors='replace')
        day = None
        items = []
        item = None
        for line in text.splitlines():
            match = re.fullmatch(r'## (\d{4}-\d{2}-\d{2})', line)
            if match:
                day = match[1]
            match = re.fullmatch(r'### (\d{2}:\d{2}) KST — (MODIFIED|VERIFIED|VERIFY_FAILED|UPLOAD_ATTEMPTED|UPLOADED)', line)
            if match:
                at = None
                if day:
                    at = datetime.fromisoformat(day+'T'+match[1]+':00+09:00').timestamp()
                item = {'at': at, 'kind': match[2], 'task': '', 'summary': ''}
                items.append(item)
            elif item is not None and line.startswith('- Task: '):
                item['task'] = line[8:168]
            elif item is not None and line.startswith('- Summary: '):
                item['summary'] = line[11:291]
        return {'status': 'ok', 'items': list(reversed(items[-40:]))}
    except (OSError, ValueError):
        return {**result, 'status': 'invalid'}


class Dashboard:
    def __init__(self, ledger=None, live=None, events=None, notion=None, notion_sync=None):
        self.ledger = Path(ledger) if ledger is not None else ROOT / '.orchestration/orchestration.sqlite3'
        self.live = Path(live) if live is not None else DEFAULT_DB
        self.events = Path(events) if events is not None else ROOT / 'docs/obsidian-updates/WORK_EVENT_LOG.md'
        self.notion = Path(notion) if notion is not None else CACHE
        self.notion_sync = notion_sync

    def read(self, now=None):
        now = time.time() if now is None else now
        source = snapshot(self.ledger, now=now)
        priorities = read_cache(self.notion, now)
        priorities['sync_state'] = self.notion_sync.state if self.notion_sync else 'disabled'
        return {'observed': now, 'teams': TEAMS, 'live': live_snapshot(self.live, now),
                'ledger': source['ledger'], 'events': read_events(self.events), 'poll_ms': 2000,
                'notion': priorities}


class Handler(BaseHTTPRequestHandler):
    def __init__(self, *args, dashboard, **kwargs):
        self.dashboard = dashboard
        super().__init__(*args, **kwargs)

    def log_message(self, *args):
        pass

    def allowed(self):
        port = self.server.server_port
        hosts = {f'127.0.0.1:{port}', f'localhost:{port}'}
        if self.headers.get('Host') not in hosts:
            return False
        origin = self.headers.get('Origin')
        return origin is None or origin in {f'http://{host}' for host in hosts}

    def send(self, code, body, mime='text/plain; charset=utf-8'):
        if isinstance(body, str):
            body = body.encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('X-Frame-Options', 'DENY')
        self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'")
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_GET(self):
        if not self.allowed():
            return self.send(403, 'Local access only')
        path = urlsplit(self.path).path
        if path == '/api/status':
            try:
                data = self.dashboard.read()
                return self.send(200, json.dumps(data, ensure_ascii=False, allow_nan=False), 'application/json; charset=utf-8')
            except Exception:
                return self.send(503, '{"error":"Status unavailable"}', 'application/json')
        assets = {'/': ('index.html', 'text/html; charset=utf-8'),
                  '/app.js': ('app.js', 'text/javascript; charset=utf-8'),
                  '/style.css': ('style.css', 'text/css; charset=utf-8'),
                  '/favicon.svg': ('favicon.svg', 'image/svg+xml')}
        if path not in assets:
            return self.send(404, 'Not found')
        filename, mime = assets[path]
        try:
            return self.send(200, (ASSETS/filename).read_bytes(), mime)
        except OSError:
            return self.send(503, 'Asset unavailable')

    def do_POST(self):
        return self.send(405, 'Read only')


def make_server(dashboard, port=8778):
    server = ThreadingHTTPServer(('127.0.0.1', port), partial(Handler, dashboard=dashboard))
    server.daemon_threads = True
    return server


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8778)
    parser.add_argument('--ledger', type=Path)
    parser.add_argument('--live', type=Path)
    parser.add_argument('--events', type=Path)
    parser.add_argument('--notion-live', action='store_true', help='Read Notion every 5 minutes using existing local connection')
    args = parser.parse_args()
    if not 0 < args.port <= 65535:
        parser.error('Port must be 1..65535')
    notion_sync = NotionSync() if args.notion_live else None
    server = make_server(Dashboard(args.ledger, args.live, args.events, notion_sync=notion_sync), args.port)
    if notion_sync:
        notion_sync.start()
    print(f'AleFrontier dashboard: http://127.0.0.1:{server.server_port}', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        if notion_sync:
            notion_sync.stop.set()
        server.server_close()


if __name__ == '__main__':
    main()
