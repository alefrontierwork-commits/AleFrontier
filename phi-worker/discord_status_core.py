"""Read-only, allowlisted status projection. No model, network or store writes."""
from __future__ import annotations

from collections import Counter
from contextlib import closing
from dataclasses import dataclass
from datetime import datetime, timezone, timedelta
import hashlib
import json
import math
from pathlib import Path
import sqlite3
import time

TEAMS = {
    'planning': '기획·리서치팀', 'research': '연구개발팀',
    'development': '제품·개발팀', 'quality': '품질·검수팀',
    'marketing': '마케팅·판매팀', 'operations': '운영·관리팀',
}
WORKFLOW_TEAM = {
    'discovery': 'planning', 'research': 'research', 'rnd': 'research',
    'technical': 'development', 'product': 'development', 'deqa': 'development',
    'blog': 'marketing', 'business': 'operations', 'cs': 'operations',
    'operations': 'operations',
}
STATES = {'PENDING', 'RUNNING', 'DONE', 'FAILED', 'HOLD', 'UNKNOWN'}
KINDS = {'plan', 'build', 'verify', 'quality', 'report', 'archive', 'mail'}
WORK_STATES = {'DRAFT', 'APPROVED', 'PC_QUEUED', 'PC_PROCESSING', 'COMPLETED', 'FAILED', 'ON_HOLD'}
STATE_NAMES = {'PENDING': '대기', 'RUNNING': '실행 중', 'DONE': '완료 기록',
               'FAILED': '실패', 'HOLD': '보류', 'UNKNOWN': '확인 필요', 'EXPIRED': '실행 임대 만료'}
SOURCE_NAMES = {'ok': '읽기 정상', 'missing': '연결할 파일 없음', 'invalid': '형식·읽기 오류',
                'disabled': '연결 안 함', 'oversize': '조회 한도 초과'}


@dataclass(frozen=True)
class Access:
    guild_id: int
    channel_id: int
    user_ids: frozenset[int]

    def __post_init__(self):
        if (not self.user_ids or any(type(x) is not int or not 0 < x < 2**64
                                    for x in (self.guild_id, self.channel_id, *self.user_ids))):
            raise ValueError('valid guild/channel/user IDs required')

    def allows(self, guild, channel, user):
        return guild == self.guild_id and channel == self.channel_id and user in self.user_ids


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def stamp(value):
    if not number(value) or not 0 < value < 253402200000:
        return '확인 불가'
    return datetime.fromtimestamp(value, timezone(timedelta(hours=9))).strftime('%Y-%m-%d %H:%M:%S KST')


def step_team(workflow, kind):
    if kind in {'verify', 'quality'}:
        return 'quality'
    return WORKFLOW_TEAM.get(workflow, 'unmapped')


def read_ledger(path: Path, now: float):
    result = {'status': 'missing', 'last_event': None, 'steps': []}
    if not path.is_file():
        return result
    try:
        # Do not use Coordinator: its constructor creates and migrates databases.
        with closing(sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True, timeout=1)) as db:
            db.execute('PRAGMA query_only=ON')
            db.execute('BEGIN')
            # Bound pathological queries as well as the returned row count.
            deadline = time.monotonic() + 2
            db.set_progress_handler(lambda: int(time.monotonic() > deadline), 1000)
            rows = db.execute('SELECT s.id,s.run,r.workflow,s.kind,s.state,s.expires,s.external '
                              'FROM steps s JOIN runs r ON r.id=s.run ORDER BY s.id LIMIT 10001').fetchall()
            latest = db.execute('SELECT MAX(at) FROM events').fetchone()[0]
            if len(rows) > 10000:
                return {**result, 'status': 'oversize'}
            steps = []
            for sid, run, workflow, kind, state, expires, external in rows:
                if not isinstance(sid, str) or not isinstance(run, str):
                    raise ValueError('invalid identifier')
                state = state if state in STATES else 'UNKNOWN'
                if state == 'RUNNING':
                    if not number(expires):
                        state = 'UNKNOWN'
                    elif expires <= now:
                        state = 'EXPIRED'
                steps.append({'ref': hashlib.sha256(sid.encode()).hexdigest()[:10],
                              'run_ref': hashlib.sha256(run.encode()).hexdigest()[:10],
                              'workflow': workflow if workflow in WORKFLOW_TEAM else 'unknown',
                              'team': step_team(workflow, kind),
                              'kind': kind if kind in KINDS else 'unknown',
                              'state': state, 'external': external == 1})
            if latest is not None and (not number(latest) or not 0 < latest <= now + 60):
                raise ValueError('invalid event timestamp')
            return {'status': 'ok', 'last_event': latest, 'steps': steps}
    except (OSError, sqlite3.Error, ValueError, TypeError):
        return {**result, 'status': 'invalid'}


def read_work(path: Path | None):
    result = {'status': 'disabled' if path is None else 'missing', 'counts': {}, 'last_update': None}
    if path is None or not path.is_file():
        return result
    try:
        with path.open('rb') as stream:
            data = stream.read(2_000_001)
        if len(data) > 2_000_000:
            return {**result, 'status': 'oversize'}
        payload = json.loads(data.decode('utf-8-sig'))
        if (not isinstance(payload, dict) or type(payload.get('schema_version')) is not int
                or payload.get('schema_version') not in {1, 2}):
            raise ValueError('unsupported work schema')
        items = payload.get('items')
        if not isinstance(items, list) or len(items) > 10000:
            raise ValueError('invalid work collection')
        counts = Counter()
        dates = []
        for row in items:
            if not isinstance(row, dict) or row.get('status') not in WORK_STATES:
                raise ValueError('invalid work status')
            counts[row['status']] += 1
            date = row.get('updated_at')
            if isinstance(date, str):
                dt = datetime.fromisoformat(date.replace('Z', '+00:00'))
                if dt.tzinfo is None:
                    raise ValueError('missing time zone')
                dates.append(dt.timestamp())
        return {'status': 'ok', 'counts': dict(counts), 'last_update': max(dates, default=None)}
    except (OSError, ValueError, TypeError, OverflowError):
        return {**result, 'status': 'invalid'}


def snapshot(ledger: Path, work: Path | None = None, now=None):
    now = time.time() if now is None else now
    return {'observed': now, 'ledger': read_ledger(ledger, now), 'work': read_work(work)}


def tally(steps):
    counts = Counter(s['state'] for s in steps)
    return ' · '.join(f'{label} {counts[state]}' for state, label in STATE_NAMES.items() if counts[state]) or '등록 단계 0'


def render(data, mode='status', team=None):
    """Only fixed labels, counts, timestamps and hashed refs leave this boundary."""
    if mode == 'help':
        return ('/현황 전체 요약 · /팀 팀 선택 · /블로그 블로그 단계\n'
                '/승인대기 검토 후보 · /상태 연결 상태\n'
                '/관찰 15초 간격으로 10분 갱신 · /중지 관찰 종료\n'
                '명령을 실행한 본인에게만 표시됩니다. 승인·게시·업무 실행 기능은 없습니다.')
    ledger, work = data['ledger'], data['work']
    lines = ['**AleFrontier 관제**', f"조회 시각: {stamp(data['observed'])}",
             f"작업 장부: {SOURCE_NAMES[ledger['status']]}",
             f"최근 장부 이벤트: {stamp(ledger['last_event'])}"]
    if mode not in {'status', 'team', 'blog', 'approvals', 'health'} or (mode == 'team' and team not in TEAMS):
        raise ValueError('unknown status view')
    if ledger['status'] != 'ok':
        lines.append('장부를 읽을 수 없어 작업 수와 진행 상태를 확정할 수 없습니다.')
    else:
        steps = ledger['steps']
        if mode == 'blog':
            steps = [s for s in steps if s['workflow'] == 'blog']
            lines += [f"블로그 작업 {len({s['run_ref'] for s in steps})}건 / 단계 {len(steps)}건", tally(steps),
                      '블로그는 마케팅·판매팀 주관, 검증 단계는 품질·검수팀에 표시합니다.',
                      '작업 완료는 발행 완료를 의미하지 않습니다. 발행 URL·플랫폼 통계는 아직 연결하지 않았습니다.']
        elif mode == 'team':
            steps = [s for s in steps if s['team'] == team]
            lines += [f'**{TEAMS[team]}**', tally(steps)]
            active = sorted((s for s in steps if s['state'] != 'DONE'), key=lambda s: (s['state'], s['ref']))
            lines += [f"`{s['ref']}` {s['kind']} / {STATE_NAMES[s['state']]}" for s in active[:8]]
            if len(active) > 8:
                lines.append(f'그 외 {len(active)-8}단계는 합계에 포함')
        elif mode == 'approvals':
            count = sum(s['external'] and s['state'] == 'PENDING' for s in steps)
            lines.append(f'외부 실행 대기 단계 {count}건 (선행 작업·승인 여부 별도 확인)')
        else:
            lines.append(f"장부 작업 {len({s['run_ref'] for s in steps})}건 / 단계 {len(steps)}건")
            lines.extend(f"{name}: {tally([s for s in steps if s['team'] == key])}" for key, name in TEAMS.items())
            unmapped = sum(s['team'] == 'unmapped' for s in steps)
            if unmapped:
                lines.append(f'팀 미분류 {unmapped}단계')
        if ledger['last_event'] is None or data['observed'] - ledger['last_event'] > 300:
            lines.append('최근 5분 내 이벤트 없음: 작업자 생존 여부는 확인 불가')
    if mode in {'status', 'approvals', 'health'}:
        lines.append(f"관제실 업무 파일: {SOURCE_NAMES[work['status']]}")
        if work['status'] == 'ok':
            lines.append(f"관제실 업무 {sum(work['counts'].values())}건 / 초안 검토 후보 {work['counts'].get('DRAFT', 0)}건")
            lines.append(f"관제실 기록 갱신: {stamp(work['last_update'])}")
            lines.append('장부와 관제실은 별도 집계이며 중복을 합산하지 않습니다.')
    if mode == 'approvals':
        lines.append('현재 저장 형식에는 명시적 승인 요청 상태가 없습니다. 위 후보를 확정 승인 대기로 간주하지 않습니다.')
    lines.append('기록 기준 조회 · 업무 실행/발행/승인은 수행하지 않음')
    return '\n'.join(lines)
