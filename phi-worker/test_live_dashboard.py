from contextlib import closing
import hashlib
import http.client
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import threading
import time

import pytest

from live_dashboard import Dashboard, live_snapshot, make_server, read_events
from live_task import create_run, record, run_command


def test_missing_sources_are_not_created(tmp_path):
    root = tmp_path / 'absent'
    data = Dashboard(root/'ledger.sqlite3', root/'live.sqlite3', root/'events.md').read()
    assert data['live']['status'] == data['ledger']['status'] == data['events']['status'] == 'missing'
    assert not root.exists()


def test_live_state_heartbeat_stale_and_success(tmp_path):
    path = tmp_path/'live.sqlite3'
    key = create_run(path, 'quality', 'Actual command check')
    record(path, key, 'RUNNING', pid=123)
    data = live_snapshot(path, time.time())
    assert data['runs'][0]['state'] == 'RUNNING'
    assert live_snapshot(path, time.time()+25)['runs'][0]['state'] == 'STALE'
    record(path, key, 'SUCCEEDED', exit_code=0)
    row = live_snapshot(path, time.time())['runs'][0]
    assert row['state'] == 'SUCCEEDED' and row['finished'] and row['exit_code'] == 0
    with pytest.raises(ValueError):
        record(path, key, 'RUNNING')


@pytest.mark.parametrize('team,title', [('bad','task'), ('quality',''), ('quality','x'*141), ('quality','x\ny')])
def test_recorder_validates_metadata(tmp_path, team, title):
    with pytest.raises(ValueError):
        create_run(tmp_path/'live.sqlite3', team, title)


def test_success_requires_zero_exit(tmp_path):
    path=tmp_path/'live.sqlite3'
    key=create_run(path, 'development', 'task')
    with pytest.raises(ValueError):
        record(path, key, 'SUCCEEDED', exit_code=1)


def test_actual_command_lifecycle_and_heartbeat(tmp_path):
    path=tmp_path/'live.sqlite3'
    results=[]
    thread=threading.Thread(target=lambda: results.append(run_command(path, 'quality', 'A live child',
        [sys.executable,'-c','import time; time.sleep(1.5)'], interval=.05)))
    thread.start()
    seen=[]
    deadline=time.monotonic()+6
    while thread.is_alive() and time.monotonic()<deadline:
        data=live_snapshot(path,time.time())
        if data['status']=='ok' and data['runs'][0]['state']=='RUNNING':
            seen.append(data['runs'][0]['heartbeat'])
        time.sleep(.03)
    thread.join(timeout=5)
    assert not thread.is_alive()
    assert results == [0]
    assert len(set(seen))>=2
    assert live_snapshot(path,time.time())['runs'][0]['state']=='SUCCEEDED'


def test_failed_exit_and_failed_launch_are_observable(tmp_path):
    path=tmp_path/'live.sqlite3'
    assert run_command(path,'quality','Failure',[sys.executable,'-c','raise SystemExit(7)'])==7
    assert live_snapshot(path,time.time())['runs'][0]['exit_code']==7
    with pytest.raises(OSError):
        run_command(path,'quality','Cannot launch',[str(tmp_path/'not-an-executable')])
    data=live_snapshot(path,time.time())
    assert {r['state'] for r in data['runs']}=={'FAILED'}


def test_reader_does_not_mutate_live_data_or_echo_process_command(tmp_path):
    path=tmp_path/'live.sqlite3'
    key=create_run(path,'research','Review result')
    record(path,key,'RUNNING',pid=123)
    before=hashlib.sha256(path.read_bytes()).digest()
    data=live_snapshot(path,time.time())
    assert 'pid' not in data['runs'][0]
    assert 'command' not in data['runs'][0]
    assert hashlib.sha256(path.read_bytes()).digest()==before


def test_invalid_live_states_fail_visibly(tmp_path):
    path=tmp_path/'live.sqlite3'
    key=create_run(path,'quality','task')
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("UPDATE live_runs SET state='SUCCEEDED',exit_code=9 WHERE id=?",(key,))
    assert live_snapshot(path,time.time())['status']=='invalid'


def test_events_expose_only_observable_metadata(tmp_path):
    path=tmp_path/'events.md'
    path.write_text('# Events\n## 2026-09-20\n\n### 19:00 KST — MODIFIED\n'
        '- Task: dashboard\n- Summary: changed UI\n- Evidence: SECRET file content\n'
        '- Artifacts: C:/private/location\n\n### 19:02 KST — VERIFIED\n'
        '- Task: check\n- Summary: passed\n',encoding='utf-8')
    result=read_events(path)
    assert result['status']=='ok'
    assert [e['kind'] for e in result['items']]==['VERIFIED','MODIFIED']
    assert result['items'][0]['at']>result['items'][1]['at']
    assert 'SECRET' not in json.dumps(result)
    assert 'private' not in json.dumps(result)


@pytest.fixture
def server(tmp_path):
    dashboard=Dashboard(tmp_path/'ledger.sqlite3',tmp_path/'live.sqlite3',tmp_path/'events.md')
    srv=make_server(dashboard,0)
    thread=threading.Thread(target=srv.serve_forever,daemon=True)
    thread.start()
    yield srv,dashboard
    srv.shutdown();srv.server_close();thread.join(timeout=3)


def request(server,path='/',headers=None,method='GET'):
    conn=http.client.HTTPConnection('127.0.0.1',server.server_port,timeout=4)
    conn.request(method,path,headers=headers or {})
    response=conn.getresponse()
    result=response.status,dict(response.getheaders()),response.read()
    conn.close()
    return result


def test_http_readonly_localhost_headers_and_routes(server):
    srv,_=server
    assert srv.server_address[0]=='127.0.0.1'
    status,headers,body=request(srv)
    assert status==200 and '운영 관제실'.encode() in body
    assert headers['Cache-Control']=='no-store' and headers['X-Frame-Options']=='DENY'
    assert "default-src 'self'" in headers['Content-Security-Policy']
    assert request(srv,'/api/status')[0]==200
    assert request(srv,'/../AGENTS.md')[0]==404
    assert request(srv,'/%2e%2e/AGENTS.md')[0]==404
    assert request(srv,'/api/status',method='POST')[0]==405
    assert request(srv,'/api/status',headers={'Host':'attacker.invalid'})[0]==403
    assert request(srv,'/api/status',headers={'Origin':'https://attacker.invalid'})[0]==403


def test_http_reflects_new_command_state_without_restart(server):
    srv,dashboard=server
    assert json.loads(request(srv,'/api/status')[2])['live']['status']=='missing'
    key=create_run(dashboard.live,'development','A newly started command')
    record(dashboard.live,key,'RUNNING',pid=123)
    assert json.loads(request(srv,'/api/status')[2])['live']['runs'][0]['state']=='RUNNING'
    record(dashboard.live,key,'FAILED',exit_code=3)
    data=json.loads(request(srv,'/api/status')[2])
    assert data['live']['runs'][0]['state']=='FAILED'
    assert data['live']['runs'][0]['exit_code']==3


def test_large_collection_explicitly_reports_limit(tmp_path):
    path=tmp_path/'live.sqlite3'
    key=create_run(path,'quality','first')
    with closing(sqlite3.connect(path)) as db, db:
        db.executemany('INSERT INTO live_runs SELECT ?,team,title,state,started,heartbeat,finished,exit_code,pid FROM live_runs WHERE id=?',[(str(i),key) for i in range(505)])
    data=live_snapshot(path,time.time())
    assert data['limited'] and len(data['runs'])==500
