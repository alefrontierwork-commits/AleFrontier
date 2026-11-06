from collections import Counter
from pathlib import Path
import re

repo = Path(r'C:\AleFrontier\docs\obsidian-updates\WORK_EVENT_LOG.md')
vault = Path.home() / 'OneDrive' / '문서' / 'Obsidian Vault' / 'AleFrontier' / '자동 커밋 기록' / '2026-11-04' / 'WORK_EVENT_LOG.md'
backup = Path(r'C:\AleFrontier\lab\obsidian-recovery-20261104')


def events(text):
    day = None
    result = []
    for part in re.split(r'(?=^## \d{4}-\d{2}-\d{2}\s*$|^### \d{2}:\d{2} KST — )', text, flags=re.M):
        match = re.match(r'## (\d{4}-\d{2}-\d{2})', part)
        if match:
            day = match.group(1)
        elif day == '2026-11-04' and part.startswith('### '):
            result.append(part.strip())
    return result


original = vault.read_bytes()
repo_text = repo.read_text(encoding='utf-8-sig')
vault_text = original.decode('utf-8-sig').replace('\r\n', '\n')
available = Counter(events(vault_text))
missing = []
for entry in events(repo_text):
    if available[entry]:
        available[entry] -= 1
    else:
        missing.append(entry)
backup.mkdir(exist_ok=True)
snapshot = backup / 'vault-before.md'
with snapshot.open('xb') as f:
    f.write(original)
if vault.read_bytes() != original:
    raise SystemExit('Vault log changed during preparation; no write performed.')
if missing:
    with vault.open('ab') as f:
        f.write(('\r\n' + '\r\n\r\n'.join(x.replace('\n', '\r\n') for x in missing) + '\r\n').encode('utf-8'))
after = vault.read_bytes()
after_text = after.decode('utf-8-sig').replace('\r\n', '\n')
if not after.startswith(original) or Counter(events(repo_text)) - Counter(events(after_text)):
    raise SystemExit('Read-back verification failed; original snapshot is available.')
print(f'Appended {len(missing)} missing events; preserved {len(events(vault_text))} existing events; read-back passed.')
