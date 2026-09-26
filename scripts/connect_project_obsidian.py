"""Register this repository as a vault without changing or removing existing vaults."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
BACKUP = ROOT / 'reports/2026-09-18-status-sync/local'
CONFIG = Path(os.environ['APPDATA']) / 'obsidian/obsidian.json'
OLD_HUB = Path.home() / 'OneDrive/문서/Obsidian Vault/AleFrontier/0. AleFrontier/AleFrontier.md'
MARKER = '> 2026-09-18 원본 통일:'


def log(path):
    subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File',
                    str(ROOT / 'scripts/log_obsidian_event.ps1'), '-Event', 'MODIFIED',
                    '-Task', 'STATUS-SOURCE-SYNC', '-Summary', '원본 Vault 연결 및 기존 진입 노트 이력 보존',
                    '-Artifact', str(path)], check=True)


def backup(path, name):
    target = BACKUP / name
    if not target.exists():
        target.write_bytes(path.read_bytes())
        log(target)


def main():
    # Avoid racing a running app's preference write.
    running = subprocess.run(['powershell', '-NoProfile', '-Command',
                              'if (Get-Process -Name Obsidian -ErrorAction SilentlyContinue) { exit 1 }'],
                             capture_output=True)
    if running.returncode:
        raise RuntimeError('Obsidian is running; close it before changing vault registration.')
    assert (ROOT / 'PROJECT_STATUS.md').is_file()
    manifest = json.loads((BACKUP / 'vault-manifest.json').read_text(encoding='utf-8'))
    for entry in manifest['notes']:
        assert hashlib.sha256(Path(entry['archive']).read_bytes()).hexdigest() == entry['sha256']
    original = OLD_HUB.read_bytes()
    entry = next(x for x in manifest['notes'] if Path(x['source']) == OLD_HUB)
    if MARKER not in original.decode('utf-8-sig'):
        assert hashlib.sha256(original).hexdigest() == entry['sha256'], 'Old hub changed after inspection'
    BACKUP.mkdir(parents=True, exist_ok=True)
    config = json.loads(CONFIG.read_text(encoding='utf-8-sig'))
    backup(CONFIG, 'obsidian-registration-before.json')
    vaults = config.setdefault('vaults', {})
    matching = [key for key, val in vaults.items() if Path(val['path']) == ROOT]
    vault_id = matching[0] if matching else hashlib.sha256(str(ROOT).encode()).hexdigest()[:16]
    if not matching:
        import time
        vaults[vault_id] = {'path': str(ROOT), 'ts': int(time.time() * 1000), 'open': False}
        temporary = CONFIG.with_name('obsidian.status-sync.tmp')
        temporary.write_text(json.dumps(config, ensure_ascii=False), encoding='utf-8')
        temporary.replace(CONFIG)
        log(CONFIG)
    if MARKER not in original.decode('utf-8-sig'):
        backup(OLD_HUB, 'old-vault-hub-before.md')
        url = 'obsidian://open?vault=AleFrontier&file=PROJECT_STATUS.md'
        notice = (MARKER + ' 현재 상태와 이후 수정은 [프로젝트 원본](' + url + ')에서 관리합니다. '
                  '이 Vault의 기존 내용은 과거 기록으로 보존하며 별도 복사본을 갱신하지 않습니다.\n\n')
        # The inspected hub has no YAML. Preserve all original bytes after the notice.
        assert not original.decode('utf-8-sig').startswith('---'), 'Unexpected YAML; inspect before modifying'
        OLD_HUB.write_bytes(notice.encode('utf-8') + original)
        log(OLD_HUB)
    actual = json.loads(CONFIG.read_text(encoding='utf-8'))
    assert Path(actual['vaults'][vault_id]['path']).resolve() == ROOT.resolve()
    baseline = json.loads((BACKUP / 'obsidian-registration-before.json').read_text(encoding='utf-8-sig'))
    for key, value in baseline['vaults'].items():
        assert actual['vaults'][key] == value
    assert OLD_HUB.read_bytes().endswith((BACKUP / 'old-vault-hub-before.md').read_bytes())
    receipt = ROOT / 'reports/2026-09-18-status-sync/OBSIDIAN_RECEIPT.json'
    receipt.write_text(json.dumps({'vault_path': str(ROOT), 'vault_id': vault_id,
        'source': str(ROOT / 'PROJECT_STATUS.md'), 'existing_vaults_preserved': True,
        'old_hub_original_preserved': True, 'archive_hashes_verified': len(manifest['notes'])},
        ensure_ascii=False, indent=2), encoding='utf-8')
    log(receipt)
    print(receipt.read_text(encoding='utf-8'))


if __name__ == '__main__':
    main()
