import json, pathlib, subprocess, re

posts = json.loads(pathlib.Path(__file__).with_name('first-3-weeks.json').read_text(encoding='utf-8'))
assert len(posts) == 42
assert len({p['id'] for p in posts}) == 42
assert posts[0]['date'] == '2026-09-28' and posts[-1]['date'] == '2026-10-18'
checked = 0
for p in posts:
    assert p['proseLength'] >= 1500, p['title']
    assert len(p['c']) == 4 and len(p['qa']) == 3
    assert all(len(q[1].split('|')) >= 5 for q in p['qa'])
    assert len(re.findall(r'^## ', p['body'], re.M)) == 5
    assert p['src'] and p['k'] and '메타 설명:' in p['body']
    if p.get('lang') != 'powershell':
        r = subprocess.run(['C:/Program Files/Git/bin/bash.exe', '--noprofile', '--norc', '-n'], input=p['code'], text=True, capture_output=True, encoding='utf-8')
        assert r.returncode == 0, (p['title'], r.stderr)
        checked += 1
print(f'PASS: 42 manuscripts, unique pages, dates, five sections, >=1500 prose characters, 3 Q&A with >=5 lines, metadata/sources; {checked} Bash snippets syntax-only PASS. Ubuntu runtime NOT executed.')
