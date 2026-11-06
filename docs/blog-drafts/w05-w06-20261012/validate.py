import json
import re
import sqlite3
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[2] / 'phi-worker' / 'blog_generator_app'))
from rule_checks import run_rule_checks

data = json.loads((ROOT / 'final-manuscripts.json').read_text(encoding='utf-8'))
articles = data['articles']
assert len(articles) == 60
assert len({a['id'] for a in articles}) == 60
reports = []
for a in articles:
    text = a['content']
    body = text.split('---\n', 1)[1]
    report = run_rule_checks(body)
    assert report['passed'], (a['id'], report)
    assert len(a['meta']) <= 150
    assert '- 메타 설명 / Meta description:' in text and '- 라벨 / Labels:' in text
    assert len(re.findall(r'^### STEP \d', body, re.M)) == 5
    assert len(re.findall(r'^## 본문2', body, re.M)) == 1
    qa = body.split('## Q&A\n')[1].split('## 결론')[0]
    answers = re.split(r'### Q\d\. [^\n]+\n', qa)[1:]
    assert len(answers) == 3 and all(s.count('<br>') >= 4 for s in answers)
    actual = date.fromisoformat(a['date'])
    assert actual.weekday() == a['day'] - 1
    assert a['label'] in a['title'] and a['date'] in text
    reports.append({'id': a['id'], 'body_chars': len(body.split('## Q&A')[0].replace('\n','')), 'passed': True, 'warnings': report['issues']})
for channel in ['NV','AI','GAME','DE','GK','SEC']:
    rows = [a for a in articles if a['channel'] == channel]
    assert [(a['week'],a['day']) for a in rows] == [(w,d) for w in (5,6) for d in range(1,6)]
    assert [a['date'] for a in rows] == sorted(a['date'] for a in rows)

expected = [
 [(5,4,25000)],[(3,22000)], [('2026-11-02',2,15000),('2026-11-03',1,7000)],
 [('2026-11-02',15000)], [('2026-11-02',2,15000),('2026-11-03',1,7000)],
 [(1,1,'Seoul'),(2,2,'Busan'),(3,1,'Seoul'),(4,None,None),(5,3,None)],
 [(1,'Seoul',10000),(2,'Busan',5000),(3,'Seoul',7000)],[(4,None),(5,3)],
 [(1,2),(3,2)],[(1,'Seoul',2,17000),(2,'Busan',1,5000),(4,'Daegu',0,0)]
]
con = sqlite3.connect(':memory:')
for query, rows in zip(data['sqlQueries'], expected):
    assert con.execute(data['sqlFixture'] + query).fetchall() == rows
con.close()

checks = []
testdir = ROOT / '.validation-temp'
testdir.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=testdir) as temp:
    db = str(Path(temp) / 'tasks.sqlite3')
    def call(*args):
        return subprocess.run([sys.executable,str(ROOT/'todo.py'),'--db',db,*args],capture_output=True,text=True,encoding='utf-8')
    def check(name, ok):
        assert ok, name
        checks.append(name)
    r=call('add','  read  '); check('add trims title',r.returncode==0 and 'added 1' in r.stdout)
    r=call('list'); check('persistent list',r.returncode==0 and '1\topen\tread' in r.stdout)
    r=call('add',"O'Brien"); check('quoted title',r.returncode==0)
    r=call('done','1'); check('done existing',r.returncode==0)
    r=call('done','1'); check('done repeated',r.returncode==0)
    for args in [('add','   '),('add','x'*201),('done','0'),('done','abc'),('done','999999')]:
        r=call(*args); check('reject '+repr(args),r.returncode!=0)
    r=call('list'); check('failed commands preserve data',r.returncode==0 and r.stdout.splitlines()==['1\tdone\tread',"2\topen\tO'Brien"])
    broken=Path(temp)/'broken.sqlite3'; broken.write_text('not a sqlite database',encoding='utf-8')
    r=subprocess.run([sys.executable,str(ROOT/'todo.py'),'--db',str(broken),'list'],capture_output=True,text=True)
    check('corrupt file preserved',r.returncode!=0 and broken.read_text()=='not a sqlite database')

assert sum([12000,3000,8000]) == 23000
assert sum([12000,3000,8000,5000]) == 28000
assert 100000-28000 == 72000
routes=[(3,0),(2,1),(1,2)]
assert [[i for i,(t,h) in enumerate(routes) if time>=t and hp-h>=1] for hp,time in [(1,6),(2,2),(5,1)]] == [[0],[1],[2]]
assert 6-3==3 and 6-1-3==2
result={'articles':reports,'cli_checks':checks,'sql_checks':10,'sql_engine':'SQLite in-memory parity check, NOT PostgreSQL execution','arithmetic_checks':5,'scope':'No Excel/PowerPoint/Unity/Unreal/Linux/network/LLM comparison execution claimed'}
(ROOT/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'articles':60,'cli_checks':len(checks),'sql_parity_checks':10,'arithmetic_checks':5,'minimum_body_chars':min(r['body_chars'] for r in reports)},ensure_ascii=False))
