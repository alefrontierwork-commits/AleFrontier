"""Audit article identity, duplicate prose and saved Notion receipts."""
from collections import defaultdict
import hashlib
import json
import re

from package_manuscripts import BASE, log, save


def main():
    plan = json.loads((BASE / 'editorial-plan.json').read_text(encoding='utf-8'))['articles']
    planned = {a['id'] for a in plan}
    metadata = json.loads((BASE / 'publication-metadata.json').read_text(encoding='utf-8'))
    packaged = {a['id'] for a in metadata}
    assert len(packaged) == len(metadata), 'duplicate package ID'
    assert packaged <= planned, 'unknown package ID'
    titles, hashes, paragraphs = defaultdict(list), defaultdict(list), defaultdict(list)
    for article in metadata:
        path = BASE / 'manuscripts' / (article['id'] + '.md')
        content = path.read_text(encoding='utf-8')
        digest = hashlib.sha256(content.encode()).hexdigest()
        assert digest == article['sha256'], f'stale package: {article["id"]}'
        body = content.split('\n\n', 1)[1]
        titles[article['title']].append(article['id'])
        hashes[hashlib.sha256(body.encode()).hexdigest()].append(article['id'])
        prose = re.sub(r'~~~.*?~~~', '', body, flags=re.S)
        for paragraph in prose.split('\n\n'):
            normalized = re.sub(r'\s+', ' ', paragraph).strip()
            if len(normalized) >= 120 and not normalized.startswith(('#', '|')):
                paragraphs[normalized].append(article['id'])
    duplicate_titles = [ids for ids in titles.values() if len(ids) > 1]
    duplicate_bodies = [ids for ids in hashes.values() if len(ids) > 1]
    assert not duplicate_titles and not duplicate_bodies, 'duplicate authored article'
    uploaded, confirmed, weeks = {}, set(), []
    for path in sorted(BASE.glob('manuscript-notion-receipts-w*.json')):
        receipt = json.loads(path.read_text(encoding='utf-8-sig'))
        reads = receipt.get('readback', receipt.get('checks', []))
        reads = [r.get('value', r) for r in reads if r.get('status') != 'rejected']
        passed_page_ids = {r.get('id') for r in reads if r.get('qa') == 3
                           and ((r.get('exercise') and r.get('settings') and r.get('conclusion'))
                                or (r.get('ok') is True and r.get('hasSettings') is True))
                           and not r.get('truncated', False)}
        for page in receipt['pages']:
            match = re.search(r'AI-D\d{3}-[12]', page['properties']['title'])
            assert match, f'unknown receipt title: {path.name}'
            article_id = match.group()
            assert article_id in packaged, f'unpackaged upload: {article_id}'
            assert article_id not in uploaded, f'duplicate uploaded ID: {article_id}'
            uploaded[article_id] = page['url']
            if page['id'] in passed_page_ids:
                confirmed.add(article_id)
        weeks.append({'receipt': path.name, 'hub': receipt['hub']['url'],
                      'uploaded': len(receipt['pages']), 'readback_confirmed': len(passed_page_ids)})
    report = {'target': 730, 'packaged': len(packaged), 'uploaded': len(uploaded),
              'readback_confirmed': len(confirmed), 'not_packaged': 730-len(packaged),
              'packaged_not_uploaded': sorted(packaged-uploaded.keys()),
              'uploaded_not_readback': sorted(uploaded.keys()-confirmed),
              'duplicate_titles': duplicate_titles, 'duplicate_bodies': duplicate_bodies,
              'repeated_long_paragraphs': [{'ids': sorted(set(ids)), 'text': text}
                 for text, ids in paragraphs.items() if len(set(ids)) > 1],
              'weeks': weeks,
              'scope': 'Exact duplicate and receipt audit only; not proof of factual accuracy or actual Tistory publication.'}
    save(BASE / 'integration-audit.json', json.dumps(report, ensure_ascii=False, indent=2))
    log('VERIFIED', '원고 ID·본문 중복·Notion 영수증 통합 검사',
        evidence=f"packaged={len(packaged)}, uploaded={len(uploaded)}, readback={len(confirmed)}, exact duplicates=0")
    print(json.dumps({k: report[k] for k in ('packaged','uploaded','readback_confirmed','not_packaged')}, ensure_ascii=False))


if __name__ == '__main__':
    main()
