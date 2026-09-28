import json
from datetime import date, datetime, timezone
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).parent))
from notion_priorities import classify, normalize, notion_url, planned_day, read_cache, query_all, NotionSync

TODAY = date(2026, 9, 20)
URL = 'https://app.notion.com/11111111111111111111111111111111'


def row(**changes):
    return {'url': URL, 'title': '실행 검증', 'category': '테스트', 'planned': '2026-09-20',
            'completed': '__NO__', **changes}


def test_today_overdue_and_future_are_distinct():
    assert len(classify([row()], TODAY)['now']) == 1
    assert len(classify([row(planned='2026-09-19')], TODAY)['review']) == 1
    assert len(classify([row(planned='2026-09-21')], TODAY)['later']) == 1


def test_complete_unknown_and_duplicates():
    assert classify([row(completed='__YES__')], TODAY)['completed_excluded'] == 1
    assert classify([row(completed=None)], TODAY)['review'][0]['completed'] is None
    assert classify([row(), row()], TODAY)['total'] == 1


def test_deferral_overrides_today_and_overdue():
    for planned in ('2026-09-20', '2026-09-10'):
        assert classify([row(category='90일 DE·QA', planned=planned)], TODAY)['deferred']
    assert classify([row(title='프로젝트 B-2')], TODAY)['deferred']
    assert classify([row(title='프로젝트 B-20')], TODAY)['now']
    assert classify([row(category='제외')], TODAY)['deferred']
    # No automatic resume when October arrives.
    assert classify([row(category='90일 DE·QA')], date(2026, 10, 16))['deferred']


def test_reviewed_human_action_ranks_before_overdue():
    result = classify([row(planned='2026-09-01'), row(url='https://app.notion.com/3dfae9408624814dbb5bf044d748420a', planned='2026-09-23')], TODAY)
    assert result['review'][0]['id'] == '3dfae9408624814dbb5bf044d748420a'
    assert '본문 확인' in result['review'][0]['reason']


def test_range_not_overdue_until_end():
    assert classify([row(planned='2026-09-18', end_date='2026-09-22')], TODAY)['now']
    assert classify([row(category='전체 계획', planned='2026-09-14', end_date='2027-09-13')], TODAY)['review']
    with pytest.raises(ValueError):
        normalize(row(planned='2026-09-22', end_date='2026-09-18'))


def test_kst_date_and_invalid_date():
    assert planned_day('2026-09-19T16:00:00Z') == TODAY
    with pytest.raises(ValueError):
        planned_day('2026-09-20T01:00:00')
    with pytest.raises(ValueError):
        planned_day('2026-02-30')
    assert classify([row(planned=None)], TODAY)['review']


@pytest.mark.parametrize('url', ['javascript:alert(1)', 'https://app.notion.com.evil/p/'+ '1'*32,
                                'https://app.notion.com@evil/p/'+'1'*32, 'http://app.notion.com/'+'1'*32])
def test_reject_unsafe_links(url):
    assert notion_url(url) == ''


def test_missing_corrupt_and_stale_cache(tmp_path):
    cache = tmp_path/'cache.json'
    assert read_cache(cache)['status'] == 'missing'
    cache.write_text('{}')
    assert read_cache(cache)['status'] == 'invalid'
    stamp = datetime(2026, 9, 20, tzinfo=timezone.utc).timestamp()
    cache.write_text(json.dumps({'schema': 1, 'synced_at': stamp-700, 'scope_end': '2026-09-27', 'rows': [row()]}))
    result = read_cache(cache, stamp)
    assert result['stale'] and result['mode'] == 'snapshot' and result['now']


def page():
    return {'url': URL, 'properties': {'일정': {'title': [{'plain_text': '검증'}]},
            '유형': {'rich_text': []}, '완료': {'checkbox': False}, '날짜': {'date': {'start': '2026-09-20'}}}}


def test_pagination_continues_on_short_page():
    calls = []
    def call(method, endpoint, body):
        calls.append(body)
        return {'results': [page()], 'has_more': len(calls) == 1, 'next_cursor': 'next'}
    assert len(query_all(call, '2026-09-27')) == 2
    assert calls[1]['start_cursor'] == 'next'
    assert calls[0]['filter']['and'][0]['property'] == '완료'


def test_broken_pagination_preserves_last_snapshot(tmp_path):
    cache = tmp_path/'cache.json'
    cache.write_text('prior-snapshot')
    sync = NotionSync(cache)
    def call(*args):
        return {'results': [page()], 'has_more': True, 'next_cursor': 'same'}
    with pytest.raises(ValueError):
        sync.refresh(call)
    assert cache.read_text() == 'prior-snapshot'


def test_sync_atomic_and_archived_excluded(tmp_path):
    cache = tmp_path/'cache.json'
    sync = NotionSync(cache)
    sync.refresh(lambda *args: {'results': [{**page(), 'archived': True}, page()], 'has_more': False})
    data = json.loads(cache.read_text(encoding='utf-8'))
    assert len(data['rows']) == 1
    assert data['mode'] == 'live' and sync.state == 'ok'
