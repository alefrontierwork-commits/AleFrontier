import json
from pathlib import Path

root = Path(__file__).resolve().parent
target = root / 'final-manuscripts.json'
data = json.loads(target.read_text(encoding='utf-8'))
data['articles'] = json.loads((root / 'corrections.json').read_text(encoding='utf-8'))
assert len(data['articles']) == 60
target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
print('Final snapshot updated: 60 manuscripts')
