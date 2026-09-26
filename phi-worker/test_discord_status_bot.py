import asyncio
import hashlib
import json
import sqlite3
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from discord_status_core import Access, TEAMS, read_ledger, read_work, render, snapshot
from discord_status_bot import access_from_env, create_client


@pytest.fixture
def ledger(tmp_path):
    path = tmp_path / 'orchestration.sqlite3'
    with sqlite3.connect(path) as db:
        db.executescript('''
            CREATE TABLE runs(id TEXT, workflow TEXT, source TEXT);
            CREATE TABLE steps(id TEXT, run TEXT, kind TEXT, state TEXT, expires REAL, external INTEGER, token TEXT);
            CREATE TABLE events(at REAL);
        ''')
        db.executemany('INSERT INTO runs VALUES(?,?,?)', [
            ('secret-customer-blog', 'blog', 'private@example.invalid'), ('product', 'product', 'secret-source')])
        db.executemany('INSERT INTO steps VALUES(?,?,?,?,?,?,?)', [
            ('secret-one', 'secret-customer-blog', 'plan', 'DONE', None, 0, 'secret-token'),
            ('secret-two', 'secret-customer-blog', 'build', 'RUNNING', 1100, 0, 'secret-token'),
            ('secret-three', 'secret-customer-blog', 'verify', 'PENDING', None, 0, 'secret-token'),
            ('secret-four', 'secret-customer-blog', 'archive', 'PENDING', None, 1, 'secret-token'),
            ('secret-five', 'product', 'build', 'RUNNING', 999, 0, 'secret-token'),
            ('secret-six', 'product', 'quality', 'FAILED', None, 0, 'secret-token')])
        db.execute('INSERT INTO events VALUES(990)')
    return path


def test_missing_does_not_create_database_or_directory(tmp_path):
    path = tmp_path / 'absent' / 'orchestration.sqlite3'
    data = snapshot(path, now=1000)
    assert data['ledger']['status'] == 'missing'
    assert not path.parent.exists()
    assert '확정할 수 없습니다' in render(data)
    assert '작업 0건' not in render(data)


def test_projection_is_read_only_and_six_team(ledger):
    before = hashlib.sha256(ledger.read_bytes()).hexdigest()
    files = sorted(ledger.parent.iterdir())
    data = snapshot(ledger, now=1000)
    assert data['ledger']['status'] == 'ok'
    assert data['ledger']['last_event'] == 990
    assert {s['team'] for s in data['ledger']['steps']} == {'marketing', 'development', 'quality'}
    assert all(name in render(data) for name in TEAMS.values())
    assert '작업 2건 / 단계 6건' in render(data)
    assert hashlib.sha256(ledger.read_bytes()).hexdigest() == before
    assert sorted(ledger.parent.iterdir()) == files


def test_expired_claim_is_not_healthy_running(ledger):
    rows = read_ledger(ledger, 1000)['steps']
    assert sum(s['state'] == 'RUNNING' for s in rows) == 1
    assert sum(s['state'] == 'EXPIRED' for s in rows) == 1
    with sqlite3.connect(ledger) as db:
        assert db.execute("SELECT state FROM steps WHERE id='secret-five'").fetchone()[0] == 'RUNNING'


@pytest.mark.parametrize('expires', [None, 'invalid'])
def test_invalid_claim_expiry_is_unknown(ledger, expires):
    with sqlite3.connect(ledger) as db:
        db.execute("UPDATE steps SET expires=? WHERE id='secret-two'", (expires,))
    assert any(s['state'] == 'UNKNOWN' for s in read_ledger(ledger, 1000)['steps'])


def test_no_raw_identifiers_or_source_content_leaves_boundary(ledger):
    data = snapshot(ledger, now=1000)
    outputs = [render(data, mode) for mode in ('status', 'blog', 'approvals', 'health')]
    outputs += [render(data, 'team', team) for team in TEAMS]
    for text in outputs:
        assert len(text) < 1900
        assert not any(raw in text for raw in ('secret', 'private@example', str(ledger), '@everyone'))
    assert 'secret' not in json.dumps(data)


def test_unknown_values_cannot_be_echoed(ledger):
    with sqlite3.connect(ledger) as db:
        db.execute("UPDATE runs SET workflow='@everyone secret' WHERE id='product'")
        db.execute("UPDATE steps SET state='@everyone secret',kind='secret-kind' WHERE id='secret-five'")
    data = snapshot(ledger, now=1000)
    assert '팀 미분류 1단계' in render(data)
    assert '@everyone' not in json.dumps(data)


def test_blog_is_not_claimed_published(ledger):
    text = render(snapshot(ledger, now=1000), 'blog')
    assert '블로그 작업 1건 / 단계 4건' in text
    assert '작업 완료는 발행 완료를 의미하지 않습니다' in text
    assert '실행 임대 만료' not in text


def test_approval_candidates_are_not_approvals(ledger, tmp_path):
    work = tmp_path / 'work_items.json'
    work.write_text(json.dumps({'schema_version': 2, 'items': [
        {'status': 'DRAFT', 'title': 'SECRET', 'updated_at': '2026-09-20T03:00:00+00:00'},
        {'status': 'APPROVED'}]}), encoding='utf-8')
    text = render(snapshot(ledger, work, now=1000), 'approvals')
    assert '외부 실행 대기 단계 1건' in text
    assert '초안 검토 후보 1건' in text
    assert '확정 승인 대기로 간주하지 않습니다' in text
    assert 'SECRET' not in text


@pytest.mark.parametrize('payload', [[], {}, {'schema_version': True, 'items': []},
    {'schema_version': 2, 'items': [{'status': 'nonsense'}]},
    {'schema_version': 2, 'items': [{'status': 'DRAFT', 'updated_at': '2026-09-20'}]}])
def test_invalid_work_file_never_looks_empty(tmp_path, payload):
    path = tmp_path / 'work.json'
    path.write_text(json.dumps(payload), encoding='utf-8')
    assert read_work(path)['status'] == 'invalid'


def test_empty_work_is_distinct_from_absent(tmp_path):
    path = tmp_path / 'work.json'
    assert read_work(None)['status'] == 'disabled'
    assert read_work(path)['status'] == 'missing'
    path.write_text('{"schema_version":2,"items":[]}', encoding='utf-8')
    assert read_work(path) == {'status': 'ok', 'counts': {}, 'last_update': None}
    path.write_bytes(b'x' * 2_000_001)
    assert read_work(path)['status'] == 'oversize'


def test_corrupt_ledger_and_schema_are_invalid(tmp_path):
    path = tmp_path / 'bad.sqlite3'
    path.write_text('not a sqlite file')
    assert read_ledger(path, 1000)['status'] == 'invalid'
    other = tmp_path / 'empty.sqlite3'
    with sqlite3.connect(other):
        pass
    assert read_ledger(other, 1000)['status'] == 'invalid'


def test_oversized_ledger_is_explicit(ledger):
    with sqlite3.connect(ledger) as db:
        db.executemany('INSERT INTO steps VALUES(?,?,?,?,?,?,?)',
                       [(f'x{i}', 'product', 'build', 'PENDING', None, 0, '') for i in range(10000)])
    assert read_ledger(ledger, 1000)['status'] == 'oversize'


def test_stale_events_do_not_imply_worker_is_online(ledger):
    assert '작업자 생존 여부는 확인 불가' in render(snapshot(ledger, now=2000))
    with sqlite3.connect(ledger) as db:
        db.execute('UPDATE events SET at=999999')
    assert read_ledger(ledger, 1000)['status'] == 'invalid'


@pytest.mark.parametrize('guild,channel,user,expected', [
    (1, 2, 3, True), (None, 2, 3, False), (4, 2, 3, False), (1, 5, 3, False), (1, 2, 6, False)])
def test_allowlist(guild, channel, user, expected):
    assert Access(1, 2, frozenset({3})).allows(guild, channel, user) is expected


def test_invalid_access_fails_closed():
    with pytest.raises(ValueError):
        access_from_env({})
    with pytest.raises(ValueError):
        Access(1, 2, frozenset())
    with pytest.raises(ValueError):
        Access(True, 2, frozenset({3}))


def interaction(user=3, guild=1, channel=2):
    return SimpleNamespace(user=SimpleNamespace(id=user), guild_id=guild, channel_id=channel,
        response=SimpleNamespace(defer=AsyncMock(), send_message=AsyncMock()),
        edit_original_response=AsyncMock())


def test_adapter_commands_auth_and_ephemeral_reply(ledger):
    async def check():
        client = create_client(Access(1, 2, frozenset({3})), ledger)
        commands = client.tree.get_commands(guild=client.guild_scope)
        assert {c.name for c in commands} == {'현황', '팀', '블로그', '승인대기', '상태', '도움말', '관찰', '중지'}
        assert all(c.to_dict(client.tree)['description'] for c in commands)
        assert client.intents.value == 0
        assert client.allowed_mentions.to_dict() == {'parse': []}
        denied = interaction(user=99)
        assert not await client.tree.interaction_check(denied)
        assert denied.response.send_message.call_args.kwargs['ephemeral'] is True
        allowed = interaction()
        assert await client.tree.interaction_check(allowed)
        await client.show(allowed, 'blog')
        allowed.response.defer.assert_awaited_once_with(ephemeral=True, thinking=True)
        assert '블로그' in allowed.edit_original_response.call_args.kwargs['content']
        await client.close()
    asyncio.run(check())


def test_registration_is_opt_in_and_upserts_only_own_commands(ledger):
    async def check():
        for register in (False, True):
            client = create_client(Access(1, 2, frozenset({3})), ledger, register=register)
            client.http.upsert_guild_command = AsyncMock()
            await client.setup_hook()
            assert client.http.upsert_guild_command.await_count == (8 if register else 0)
            await client.close()
    asyncio.run(check())


def test_observation_refreshes_and_expires(ledger):
    async def check():
        client = create_client(Access(1, 2, frozenset({3})), ledger)
        elapsed = [0]
        async def simulated_wait(seconds):
            elapsed[0] += seconds
        client.get_text = AsyncMock(return_value='변경된 상태')
        event = interaction()
        task = asyncio.create_task(client.observe(event, clock=lambda: elapsed[0], sleep=simulated_wait))
        client.watchers[3] = task
        await task
        assert client.get_text.await_count == 39
        assert elapsed[0] == 600
        assert '관찰 종료' in event.edit_original_response.call_args.kwargs['content']
        assert client.watchers == {}
        await client.close()
    asyncio.run(check())


def test_stop_cancels_observation_and_concurrent_starts_do_not_leak(ledger):
    async def check():
        client = create_client(Access(1, 2, frozenset({3})), ledger)
        commands = {c.name: c for c in client.tree.get_commands(guild=client.guild_scope)}
        await asyncio.gather(*(commands['관찰'].callback(interaction()) for _ in range(3)))
        assert len(client.watchers) == 1
        event = interaction()
        await commands['중지'].callback(event)
        assert client.watchers == {}
        assert '중지했습니다' in event.edit_original_response.call_args.kwargs['content']
        assert not [t for t in asyncio.all_tasks() if t is not asyncio.current_task() and not t.done()]
        await client.close()
    asyncio.run(check())
