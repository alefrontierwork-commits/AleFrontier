"""One-time, non-destructive snapshot of the approved 2026-09-18 migration."""
import hashlib
import json
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'reports/2026-09-18-status-sync'
VAULT = Path.home() / 'OneDrive/문서/Obsidian Vault/AleFrontier'
ARCHIVE = ROOT / 'docs/obsidian-archive/2026-09-18/AleFrontier'
SKIP = {'.git', '.obsidian', 'node_modules', '.venv', 'Library', 'Temp', '__pycache__'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def log(path, summary):
    subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File',
                    str(ROOT / 'scripts/log_obsidian_event.ps1'), '-Event', 'MODIFIED',
                    '-Task', 'STATUS-SOURCE-SYNC', '-Summary', summary,
                    '-Artifact', str(path)], check=True, stdout=subprocess.DEVNULL)


def write_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != data:
            raise RuntimeError(f'Refusing to overwrite snapshot: {path}')
        return
    path.write_bytes(data)
    log(path, '원문 또는 대조 기록 보존; 현재 사실로 자동 승격하지 않음')


def markdown_files(root):
    for parent, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP and d != 'obsidian-archive']
        for name in files:
            if name.lower().endswith('.md'):
                yield Path(parent) / name


def main():
    REPORT.mkdir(parents=True, exist_ok=True)
    # Capture before adding events for this snapshot.
    write_new(REPORT / 'local/work-event-log-before.md',
              (ROOT / 'docs/obsidian-updates/WORK_EVENT_LOG.md').read_bytes())
    status = ROOT / 'PROJECT_STATUS.md'
    history = ROOT / 'PROJECT_HISTORY_2026-09-18.md'
    write_new(history, status.read_bytes())
    repo_by_name = {}
    for path in markdown_files(ROOT):
        if 'reports' not in path.relative_to(ROOT).parts:
            repo_by_name.setdefault(path.name, []).append(path)
    records = []
    for path in sorted(markdown_files(VAULT)):
        relative = path.relative_to(VAULT)
        data = path.read_bytes()
        candidates = repo_by_name.get(path.name, [])
        identical = [str(p.relative_to(ROOT)) for p in candidates if sha(p.read_bytes()) == sha(data)]
        classification = 'IDENTICAL' if identical else 'CONFLICT' if candidates else 'HISTORICAL_IMPORT'
        target = ARCHIVE / relative
        write_new(target, data)
        assert target.read_bytes() == data
        records.append({'source': str(path), 'archive': str(target), 'sha256': sha(data),
                        'classification': classification, 'identical_to': identical,
                        'same_name_candidates': [str(p.relative_to(ROOT)) for p in candidates]})
    manifest = {'history_sha256': sha(history.read_bytes()), 'notes': records}
    write_new(REPORT / 'local/vault-manifest.json', json.dumps(manifest, ensure_ascii=False, indent=2).encode())
    counts = {kind: sum(r['classification'] == kind for r in records)
              for kind in ('IDENTICAL', 'CONFLICT', 'HISTORICAL_IMPORT')}
    text = '# 기존 Vault 대조와 병합\n\n'
    text += '원본 위치: 기존 Obsidian Vault/AleFrontier. 대상: 프로젝트의 로컬 이력 폴더.\n\n'
    text += f'Markdown {len(records)}개를 바이트 그대로 보존하고 SHA-256을 대조했다. 분류: {counts}.\n\n'
    text += '동일 노트는 중복으로, 동명 다른 노트는 충돌로, 전용 노트는 과거 지식으로 병합했다. '
    text += '현재 상태는 PROJECT_STATUS.md가 우선하며 과거 완료 주장을 승격하지 않는다. '
    text += '개별 원문·경로·해시는 local/vault-manifest.json에 있으며 개인 노트는 Git에서 제외한다.\n\n'
    text += '이력 열기: [가져온 기존 프로젝트](../../docs/obsidian-archive/2026-09-18/AleFrontier/0.%20AleFrontier/AleFrontier.md). '
    text += '이미지·실행 프로젝트는 복사하지 않았으므로 원래 Vault 경로를 사용한다. 원문 링크와 YAML은 변경하지 않았다.\n'
    write_new(REPORT / 'VAULT_RECONCILIATION.md', text.encode())
    print(json.dumps({'notes': len(records), 'classification': counts, 'history_sha256': manifest['history_sha256']}))


if __name__ == '__main__':
    main()
