"""Verify preserved originals and the Notion readback against current local sources."""
import hashlib
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'reports/2026-09-18-status-sync'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    manifest = json.loads((REPORT / 'local/vault-manifest.json').read_text(encoding='utf-8'))
    assert digest(ROOT / 'PROJECT_HISTORY_2026-09-18.md') == manifest['history_sha256']
    for note in manifest['notes']:
        assert digest(Path(note['archive'])) == note['sha256'], note['archive']
        original = Path(note['source']).read_bytes()
        if hashlib.sha256(original).hexdigest() != note['sha256']:
            # The sole authorized legacy modification adds a notice to the old entry note.
            assert note['source'].endswith('0. AleFrontier\\AleFrontier.md'), note['source']
            assert original.endswith(Path(note['archive']).read_bytes())
            assert original.decode('utf-8').startswith('> 2026-09-18 원본 통일:')
    current = (ROOT / 'PROJECT_STATUS.md').read_text(encoding='utf-8')
    receipts = json.loads((REPORT / 'NOTION_RECEIPTS.json').read_text(encoding='utf-8'))['pages']
    assert len(receipts) == 13
    for row in receipts:
        for field in ('propertiesPreserved', 'oldBodyPreserved', 'currentBlockMatched',
                      'sourceURIPreserved', 'evidenceURIPreserved'):
            assert row[field] is True, (row['id'], field)
        for field in ('status', 'hold', 'next', 'evidence'):
            assert row[field] in current, (row['id'], field)
        assert (ROOT / row['evidence']).is_file(), row['evidence']
        if row['key'] == 'B2':
            assert row['complete'] == '__NO__'
        if row['id'] in ('3d5ae940862481d4a4e8d79400b553de', '3d5ae9408624817eb213c1eee9a03441'):
            assert row['complete'] == '__YES__'
        if row['id'] in ('3dfae94086248133a499e951029c20a8', '3dfae9408624819dbe1ef928b35f513a'):
            assert row['date'] == '2026-10-16'
    registration = json.loads((Path(os.environ['APPDATA']) / 'obsidian/obsidian.json').read_text(encoding='utf-8'))
    assert any(Path(v['path']).resolve() == ROOT.resolve() for v in registration['vaults'].values())
    hub = (ROOT / 'docs/obsidian-updates/00 AleFrontier 운영 허브.md').read_text(encoding='utf-8')
    assert '![[PROJECT_STATUS]]' in hub
    assert '2026-09-04 당시' in hub
    for label in ('harness-unrestricted.txt', 'verify-unrestricted.txt', 'd08-tests.txt'):
        assert (REPORT / label).stat().st_size > 0
    print(f'PASS: history hash; {len(manifest["notes"])} archived originals; 13 Notion readbacks; '
          'protected dates and checkboxes; same-file Obsidian vault; evidence paths.')


if __name__ == '__main__':
    main()
