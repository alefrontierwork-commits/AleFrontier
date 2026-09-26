"""Run an explicit local command while recording observable process status."""
from __future__ import annotations

import argparse
from contextlib import closing
from pathlib import Path
import sqlite3
import subprocess
import sys
import time
import uuid

from discord_status_core import TEAMS

DEFAULT_DB = Path(__file__).resolve().parents[1] / '.dashboard' / 'live.sqlite3'
LIVE_STATES = {'STARTING', 'RUNNING', 'SUCCEEDED', 'FAILED', 'CANCELLED'}


def connect(path):
    return sqlite3.connect(path, timeout=3)


def create_run(path, team, title):
    if team not in TEAMS or not isinstance(title, str) or not 1 <= len(title.strip()) <= 140:
        raise ValueError('Known team and title of 1..140 characters required')
    if any(ord(c) < 32 for c in title):
        raise ValueError('Title must be a single line')
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    key = uuid.uuid4().hex
    now = time.time()
    with closing(connect(path)) as db, db:
        db.execute('''CREATE TABLE IF NOT EXISTS live_runs (
            id TEXT PRIMARY KEY, team TEXT NOT NULL, title TEXT NOT NULL,
            state TEXT NOT NULL, started REAL NOT NULL, heartbeat REAL NOT NULL,
            finished REAL, exit_code INTEGER, pid INTEGER)''')
        db.execute('INSERT INTO live_runs VALUES(?,?,?,?,?,?,NULL,NULL,NULL)',
                   (key, team, title.strip(), 'STARTING', now, now))
    return key


def record(path, key, state, *, exit_code=None, pid=None):
    if state not in LIVE_STATES:
        raise ValueError('Unknown state')
    now = time.time()
    terminal = state in {'SUCCEEDED', 'FAILED', 'CANCELLED'}
    if state == 'SUCCEEDED' and exit_code != 0:
        raise ValueError('Success requires zero process exit')
    with closing(connect(path)) as db, db:
        row = db.execute('SELECT state FROM live_runs WHERE id=?', (key,)).fetchone()
        if row is None or row[0] not in {'STARTING', 'RUNNING'}:
            raise ValueError('Run is missing or already terminal')
        db.execute('UPDATE live_runs SET state=?,heartbeat=?,finished=?,exit_code=?,pid=COALESCE(?,pid) WHERE id=?',
                   (state, now, now if terminal else None, exit_code, pid, key))


def run_command(path, team, title, command, *, interval=5):
    if not command or not 0 < interval <= 5:
        raise ValueError('Command and heartbeat interval required')
    key = create_run(path, team, title)
    child = None
    try:
        kwargs = {'creationflags': subprocess.CREATE_NO_WINDOW} if sys.platform == 'win32' else {}
        child = subprocess.Popen(command, stdout=sys.stdout, stderr=sys.stderr, **kwargs)
        record(path, key, 'RUNNING', pid=child.pid)
        while True:
            try:
                code = child.wait(timeout=interval)
                break
            except subprocess.TimeoutExpired:
                record(path, key, 'RUNNING')
        record(path, key, 'SUCCEEDED' if code == 0 else 'FAILED', exit_code=code)
        return code
    except KeyboardInterrupt:
        if child and child.poll() is None:
            child.terminate()
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()
        record(path, key, 'CANCELLED', exit_code=130)
        return 130
    except Exception:
        if child and child.poll() is None:
            child.terminate()
            try:
                child.wait(timeout=5)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()
        try:
            record(path, key, 'FAILED', exit_code=125)
        except (OSError, sqlite3.Error, ValueError):
            pass
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', type=Path, default=DEFAULT_DB)
    parser.add_argument('--team', choices=list(TEAMS), required=True)
    parser.add_argument('--title', required=True)
    parser.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ['--'] else args.command
    if not command:
        parser.error('Provide a command after --')
    try:
        code = run_command(args.db, args.team, args.title, command)
    except Exception:
        print('Command launch or status recording failed.', file=sys.stderr)
        raise SystemExit(125) from None
    raise SystemExit(code)


if __name__ == '__main__':
    main()
