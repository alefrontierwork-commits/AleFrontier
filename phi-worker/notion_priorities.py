"""Read-only Notion task projection. Dates indicate plans, not deadlines."""
from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
import json
import math
from pathlib import Path
import re
import threading
import time
import urllib.request
import urllib.error
from urllib.parse import urlsplit
from uuid import UUID

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / '.dashboard/notion-priorities.json'
SOURCE_ID = '3697b636-3fc3-4f02-b197-6b9a1e3267a3'
SOURCE_URL = 'https://app.notion.com/p/129b80dd9d00470687ac961c7e7d4ad3'
KST = timezone(timedelta(hours=9))
INTERVAL = 300

# Reviewed evidence, not automated interpretations of arbitrary page bodies.
REVIEWED = {
    '3dfae94086248173a51deb00327d1ab8': ('review', '본문 확인: 참가 자격 확인·계정 생성·신청서 제출이 남아 있습니다. 노션에 신청 마감 9/26으로 기록돼 있습니다.'),
    '3dfae9408624814dbb5bf044d748420a': ('review', '본문 확인: 사람이 직접 로그인해 Read 토큰을 발급해야 다음 테스트를 진행할 수 있습니다.'),
    '3ddae94086248145b138fd50399e4759': ('review', '연결 기록 확인: 지갑·테스트넷 연결 등 대표의 환경 준비 여부를 확인해야 합니다.'),
    '3d7ae94086248123a2c6ec452030bcfc': ('review', '본문에는 완료 기록과 Docker 대기가 함께 있으나 완료 속성은 미체크입니다. 실제 남은 범위를 확인하세요.'),
}


def notion_url(value):
    if not isinstance(value, str):
        return ''
    try:
        url = urlsplit(value)
        if url.scheme != 'https' or url.hostname not in {'app.notion.com', 'www.notion.so', 'notion.so'} or url.username or url.password or url.port:
            return ''
        key = UUID(url.path.rstrip('/').split('/')[-1]).hex
        return 'https://app.notion.com/p/' + key
    except ValueError:
        return ''


def planned_day(value):
    if not value:
        return None
    if len(value) == 10:
        return date.fromisoformat(value)
    stamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if stamp.tzinfo is None:
        raise ValueError('Ambiguous date')
    return stamp.astimezone(KST).date()


def normalize(row):
    url = notion_url(row.get('url'))
    if not url or not isinstance(row.get('title'), str) or not row['title'].strip():
        raise ValueError('Invalid task')
    done = row.get('completed')
    completed = True if done is True or done == '__YES__' else False if done is False or done == '__NO__' else None
    start = planned_day(row.get('planned'))
    end = planned_day(row.get('end_date'))
    if start and end and end < start:
        raise ValueError('Reversed date range')
    return {'id': url.rsplit('/', 1)[-1], 'url': url, 'title': row['title'][:300],
            'category': str(row.get('category') or '미분류')[:120], 'completed': completed,
            'planned': start.isoformat() if start else None,
            'end_date': end.isoformat() if end else None}


def classify(rows, today):
    buckets = {key: [] for key in ('now', 'review', 'later', 'deferred')}
    completed = 0
    seen = set()
    for raw in rows:
        item = normalize(raw)
        if item['id'] in seen:
            continue
        seen.add(item['id'])
        if item['completed'] is True:
            completed += 1
            continue
        start = planned_day(item['planned'])
        end = planned_day(item['end_date']) or start
        title, category = item['title'], item['category']
        bucket, reason, tier = 'later', '예정일이 아직 오지 않았습니다. 본문 선행 조건은 착수 전에 확인하세요.', 3
        evidence = item['url']
        if category == '90일 DE·QA' or re.search(r'프로젝트 B-2(?:\s|$)|TK00[67]', title):
            bucket, tier = 'deferred', 4
            reason = '기존 결정: 10/15 이후 재개 검토 대상입니다. 날짜 경과만으로 다시 착수하지 않습니다.'
            if category == '90일 DE·QA':
                evidence = 'https://app.notion.com/p/3dfae94086248113a673d4310a5dc24a'
            else:
                reason += ' (로컬 PROJECT_STATUS.md의 보류 결정 적용)'
        elif any(word in category for word in ('제외', '보류')) or title.startswith(('[중복', '[제외', '제외된 일정')):
            bucket, reason, tier = 'deferred', '제외·보류·중복 표시가 있어 실행 추천에서 제외합니다.', 4
        elif item['completed'] is None:
            bucket, reason, tier = 'review', '완료 상태가 없거나 해석되지 않았습니다. 원본을 확인하세요.', 2
        elif item['id'] in REVIEWED:
            bucket, reason = REVIEWED[item['id']]
            tier = 0 if start is None or start <= today + timedelta(days=7) else 2
            reason += ' · 2026-09-20 확인한 본문/연결 기록 기준'
        elif end and end < today:
            bucket, reason, tier = 'review', '예정일이 지났지만 완료 속성이 미체크입니다. 수행 여부를 확인하세요.', 1
        elif start is None:
            bucket, reason, tier = 'review', '예정일이 없습니다. 실행 시점과 범위를 정해주세요.', 2
        elif category in {'종일', '전체 계획', '3개월 계획'}:
            bucket, reason, tier = 'review', '프로젝트 단위 일정입니다. 오늘 실행할 구체적인 업무를 확인하세요.', 2
        elif start <= today:
            bucket, reason, tier = 'now', '오늘 일정에 포함되며 완료 속성이 미체크입니다. 실행 후보이며 선행 조건·본문 보류 여부는 원본에서 확인하세요.', 0
        item.update(bucket=bucket, reason=reason, tier=tier, evidence=evidence,
                    priority='우선 확인' if bucket == 'review' and tier == 0 else '오늘 후보' if bucket == 'now' else '기록 확인' if bucket == 'review' else '보류' if bucket == 'deferred' else '예정')
        buckets[bucket].append(item)
    for key, items in buckets.items():
        items.sort(key=lambda x: (x['tier'], list(REVIEWED).index(x['id']) if key == 'review' and x['tier'] == 0 and x['id'] in REVIEWED else -(planned_day(x['planned']).toordinal()) if key == 'review' and x['tier'] == 1 and x['planned'] else (planned_day(x['planned']).toordinal() if x['planned'] else 9999999), x['title'], x['id']))
    return {**buckets, 'completed_excluded': completed, 'total': len(seen)}


def read_cache(path=CACHE, now=None):
    now = time.time() if now is None else now
    result = {'status': 'missing', 'synced_at': None, 'mode': 'snapshot', 'source_url': SOURCE_URL,
              'scope_end': None, 'now': [], 'review': [], 'later': [], 'deferred': [], 'total': 0}
    if not path.is_file():
        return result
    try:
        if path.stat().st_size > 4_000_000:
            raise ValueError('Cache too large')
        data = json.loads(path.read_text(encoding='utf-8'))
        stamp = data['synced_at']
        if data['schema'] != 1 or type(stamp) not in (int, float) or not math.isfinite(stamp) or not 0 < stamp <= now + 60 or not isinstance(data['rows'], list):
            raise ValueError('Invalid cache')
        scope = date.fromisoformat(data['scope_end'])
        today = datetime.fromtimestamp(now, KST).date()
        return {**result, **classify(data['rows'], today), 'status': 'ok', 'synced_at': stamp,
                'mode': 'live' if data.get('mode') == 'live' else 'snapshot', 'scope_end': scope.isoformat(),
                'stale': now - stamp > INTERVAL * 2, 'scope_expired': today > scope}
    except (OSError, ValueError, TypeError, KeyError, OverflowError):
        return {**result, 'status': 'invalid'}


def query_all(call, scope_end):
    rows, cursor, seen = [], None, set()
    while True:
        body = {'page_size': 100, 'filter': {'and': [
            {'property': '완료', 'checkbox': {'equals': False}},
            {'or': [{'property': '날짜', 'date': {'on_or_before': scope_end}},
                    {'property': '날짜', 'date': {'is_empty': True}}]}]}}
        if cursor:
            body['start_cursor'] = cursor
        data = call('POST', f'data_sources/{SOURCE_ID}/query', body)
        for page in data['results']:
            if page.get('archived') or page.get('in_trash'):
                continue
            props = page['properties']
            def rich(name, kind):
                return ''.join(x.get('plain_text', x.get('text', {}).get('content', '')) for x in props.get(name, {}).get(kind, []))
            dates = props.get('날짜', {}).get('date') or {}
            row = {'url': page['url'], 'title': rich('일정', 'title'), 'category': rich('유형', 'rich_text'),
                   'completed': props.get('완료', {}).get('checkbox'), 'planned': dates.get('start'), 'end_date': dates.get('end')}
            normalize(row)
            rows.append(row)
        if not data.get('has_more'):
            return rows
        cursor = data.get('next_cursor')
        if not cursor or cursor in seen or len(rows) > 20000:
            raise ValueError('Incomplete pagination')
        seen.add(cursor)


class NotionSync:
    def __init__(self, path=CACHE):
        self.path = path
        self.state = 'disabled'
        self.stop = threading.Event()

    def refresh(self, call):
        scope = (datetime.now(KST).date() + timedelta(days=7)).isoformat()
        rows = query_all(call, scope)
        data = {'schema': 1, 'synced_at': time.time(), 'mode': 'live', 'scope_end': scope, 'rows': rows}
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temp = self.path.with_suffix('.tmp')
        temp.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
        temp.replace(self.path)
        self.state = 'ok'

    def run(self):
        from blog_generator_app.notion_sync import load_token
        token = load_token()
        if not token:
            self.state = 'no_token'
            return
        def call(method, endpoint, body):
            request = urllib.request.Request('https://api.notion.com/v1/' + endpoint,
                data=json.dumps(body).encode(), method=method,
                headers={'Authorization': 'Bearer ' + token, 'Notion-Version': '2025-09-03', 'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=15) as response:
                return json.load(response)
        while not self.stop.is_set():
            self.state = 'syncing'
            try:
                self.refresh(call)
            except urllib.error.HTTPError as exc:
                self.state = 'access_required' if exc.code in (401, 403, 404) else 'error'
                if self.state == 'access_required':
                    return  # Do not keep retrying unavailable permissions.
            except (OSError, ValueError, KeyError, TypeError):
                self.state = 'error'
            if self.stop.wait(INTERVAL):
                return

    def start(self):
        threading.Thread(target=self.run, name='notion-read-only', daemon=True).start()
