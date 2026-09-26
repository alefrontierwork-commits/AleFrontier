"""Validate authored manuscripts and export Tistory body HTML, without publishing."""
from pathlib import Path
import hashlib
import html
import json
import re
import subprocess
import sys
import zipfile

import markdown2
from bs4 import BeautifulSoup

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
sys.path.insert(0, str(ROOT / 'phi-worker/blog_generator_app'))
from rule_checks import run_rule_checks

SOURCES = {
    'ml': ('머신러닝 입문 — Google Developers', 'https://developers.google.com/machine-learning/intro-to-ml/what-is-ml'),
    'tokens': ('tiktoken 공식 저장소', 'https://github.com/openai/tiktoken'),
    'prompt': ('Prompt engineering — OpenAI', 'https://developers.openai.com/api/docs/guides/prompt-engineering'),
    'optimization': ('Model optimization — OpenAI', 'https://developers.openai.com/api/docs/guides/model-optimization'),
    'context': ('Conversation state — OpenAI', 'https://developers.openai.com/api/docs/guides/conversation-state'),
    'models': ('Models overview — Anthropic', 'https://platform.claude.com/docs/en/models/overview'),
    'lost': ('Lost in the Middle — 연구 원문', 'https://arxiv.org/abs/2307.03172'),
    'selection': ('Model selection — OpenAI', 'https://developers.openai.com/api/docs/guides/model-selection'),
}
TOPICS = {
    'AI-D001-1': ('AI기초,인공지능,머신러닝,생성형AI,AI학습', ['ml']),
    'AI-D001-2': ('생성형AI,전통적AI,AI비교,번역기,머신러닝', ['ml']),
    'AI-D002-1': ('LLM,언어모델,GPT,Claude,Gemini', ['ml', 'prompt']),
    'AI-D002-2': ('AI모델,모델선택,Claude,AI비용,AI기초', ['models', 'selection']),
    'AI-D003-1': ('토큰,tiktoken,파이썬,LLM,토큰계산', ['tokens']),
    'AI-D003-2': ('한글토큰,영어토큰,토큰화,tiktoken,파이썬', ['tokens']),
    'AI-D004-1': ('컨텍스트윈도우,토큰예산,LLM,tiktoken,파이썬', ['context', 'tokens']),
    'AI-D004-2': ('AI대화,컨텍스트,프롬프트,대화요약,LLM', ['context', 'lost']),
    'AI-D005-1': ('파라미터,모델크기,토큰,LLM,AI기초', ['selection', 'tokens']),
    'AI-D005-2': ('AI모델선택,AI비용,모델평가,LLM,생산성', ['selection']),
    'AI-D006-1': ('LLM,파인튜닝,프롬프트,AI원리,README', ['optimization', 'prompt']),
    'AI-D006-2': ('프롬프트엔지니어링,프롬프트작성,AI활용,LLM,업무자동화', ['prompt']),
    'AI-D007-1': ('토큰계산기,파이썬프로젝트,tiktoken,테스트,AI학습', ['tokens']),
    'AI-D007-2': ('AI용어,LLM,토큰,컨텍스트,프롬프트', ['ml', 'tokens']),
}


def log(event, summary, path=None, evidence=None):
    args = ['powershell', '-ExecutionPolicy', 'Bypass', '-File', str(ROOT/'scripts/log_obsidian_event.ps1'),
            '-Event', event, '-Task', '티스토리 AI 730편 본문', '-Summary', summary]
    if path:
        args += ['-Artifact', str(path.relative_to(ROOT))]
    if evidence:
        args += ['-Evidence', evidence]
    subprocess.run(args, check=True, capture_output=True)


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_text(encoding='utf-8') == value:
        return
    path.write_text(value, encoding='utf-8')
    log('MODIFIED', '본문 제작 산출물 저장', path)


def validate(body):
    report = run_rule_checks(body)
    main, qa = body.split('## Q&A', 1)
    qa, _ = qa.split('## 정리:', 1)
    answers = re.split(r'^### Q\d\. .*\n', qa, flags=re.M)[1:]
    lengths = [len([s for s in a.strip().splitlines() if s.strip()]) for a in answers]
    critical = {
        'body_min_1500': len(re.sub(r'~~~.*?~~~', '', main, flags=re.S).replace('\n', '')) >= 1500,
        'exactly_three_questions': len(answers) == 3,
        'answers_five_lines': len(lengths) == 3 and all(n >= 5 for n in lengths),
        'one_exercise_heading': len(re.findall(r'^## 실습:', body, re.M)) == 1,
        'six_numbered_steps': all(c in body for c in '①②③④⑤⑥'),
        'intro_summary': '> 이 글에서 배울 내용:' in body,
        'no_banned_expression': next(c['passed'] for c in report['checks'] if c['name'] == '금지 표현'),
        'balanced_fences': len(re.findall(r'^~~~', body, re.M)) % 2 == 0,
    }
    return {'passed': all(critical.values()), 'checks': critical, 'qa_lines': lengths,
            'body_chars_before_qa': len(main.replace('\n', '')), 'legacy_rule_report': report,
            'legacy_exceptions': '연도는 사실 기준일을 보존한다. UI가 없는 개념·코드 실습에 가짜 메뉴 경로를 삽입하지 않는다.',
            'semantic_review': '형식 검사 결과이며 별도의 사실·설명·실습 검토가 필요함. 실제 게시 결과를 보증하지 않음.'}


def render_index(metadata, by_id):
    weeks = sorted({by_id[m['id']]['week'] for m in metadata})
    remaining_text = ('730편 전체 본문과 게시 정보가 준비되었습니다.' if len(metadata) == 730
                      else f'나머지 {730-len(metadata)}편은 작성 또는 검수 대기입니다.')
    sections = []
    for week in weeks:
        entries = [m for m in metadata if by_id[m['id']]['week'] == week]
        items = ''.join(f'<li data-week="{week}"><div class="detail">{html.escape(m["id"])} · {m["planned_date"]}</div><a href="{m["html"]}">{html.escape(m["title"])}</a> <a class="download" download href="{m["markdown"]}">Markdown</a></li>' for m in entries)
        sections.append(f'<section><h2>W{week} · {len(entries)}편</h2><ul>{items}</ul></section>')
    options = ''.join(f'<option value="{week}">W{week}</option>' for week in weeks)
    return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>티스토리 AI 본문 원고</title>
<style>body{{max-width:960px;margin:40px auto;padding:20px;font:17px/1.8 system-ui,sans-serif;color:#172b3a;background:#f7f8fa}}h1{{font-size:30px;line-height:1.4}}h2{{font-size:21px}}section{{background:white;border:1px solid #dbe2e8;border-radius:12px;padding:18px 24px;margin:20px 0}}ul{{list-style:none;padding:0}}li{{padding:12px 0;border-top:1px solid #edf0f3}}a{{color:#1b557e}}.detail,.download{{font-size:13px;color:#516677}}.download{{margin-left:8px}}input,select{{font:inherit;padding:10px;border:1px solid #bccad5;border-radius:6px;max-width:100%;box-sizing:border-box}}input{{width:70%}}[hidden]{{display:none!important}}@media(max-width:540px){{input{{width:100%;margin-bottom:8px}}section{{padding:14px}}}}</style></head>
<body><h1>티스토리 AI 본문 원고</h1><p>목표 730편 중 <strong>{len(metadata)}편</strong>의 본문·게시 정보·필수 형식 검사를 반영했습니다. {remaining_text} 실제 티스토리 발행 완료 목록은 아닙니다.</p>
<p>제목을 누르면 HTML 본문을 볼 수 있습니다. 게시 제목·태그·검색 설명은 <a href="publication-metadata.json">게시 정보</a>에서 확인하세요.</p>
<label for="search">원고 찾기</label><br><input id="search" type="search" placeholder="제목 또는 AI-D001-1 같은 원고 ID"><select id="week" aria-label="주차 선택"><option value="all">모든 주차</option>{options}</select><p id="matches" aria-live="polite"></p>
{''.join(sections)}
<script>const query=document.getElementById('search'),week=document.getElementById('week');function filter(){{let count=0;document.querySelectorAll('li').forEach(row=>{{row.hidden=!(row.textContent.toLowerCase().includes(query.value.toLowerCase())&&(week.value==='all'||row.dataset.week===week.value));if(!row.hidden)count++;}});document.querySelectorAll('section').forEach(group=>{{group.hidden=![...group.querySelectorAll('li')].some(row=>!row.hidden);}});document.getElementById('matches').textContent=count+'편 표시';}}query.addEventListener('input',filter);week.addEventListener('change',filter);filter();</script></body></html>'''


def main():
    plan = json.loads((BASE/'editorial-plan.json').read_text(encoding='utf-8'))['articles']
    by_id = {a['id']: a for a in plan}
    package = BASE/'tistory-package'
    pages, reports, metadata = [], [], []
    code_count = 0
    completed = {}
    reviewed_path = BASE/'reviewed-code-runs.json'
    reviewed_runs = {r['id']: r for r in json.loads(reviewed_path.read_text(encoding='utf-8'))} if reviewed_path.exists() else {}
    for meta_path in sorted(BASE.glob('metadata_w*.json')):
        for entry in json.loads(meta_path.read_text(encoding='utf-8-sig')):
            if entry['id'] in completed or entry['id'] not in by_id:
                raise ValueError(f'Duplicate or unknown metadata ID: {entry["id"]}')
            completed[entry['id']] = entry
    for path in sorted((BASE/'manuscripts').glob('AI-D*.md')):
        if path.stem not in TOPICS and path.stem not in completed:
            continue  # An unfinished week is not counted as packaged.
        source = path.read_text(encoding='utf-8')
        title, body = source.split('\n\n', 1)
        title = title.removeprefix('# ')
        report = validate(body)
        if not report['passed']:
            raise ValueError(f'{path.stem}: {report}')
        for n, code in enumerate(re.findall(r'~~~python\n(.*?)\n~~~', body, re.S), 1):
            if path.stem not in {'AI-D003-1', 'AI-D003-2', 'AI-D004-1', 'AI-D284-1'}:
                evidence = reviewed_runs.get(path.stem)
                if evidence and evidence['code_sha256'] == hashlib.sha256(code.encode()).hexdigest():
                    report.setdefault('reviewed_execution_evidence', []).append(evidence)
                else:
                    report.setdefault('code_not_executed_by_packager', []).append(n)
                continue  # New examples require review before execution.
            result = subprocess.run([sys.executable, '-X', 'utf8', '-c', code], capture_output=True, text=True,
                                    encoding='utf-8', timeout=30, cwd=BASE/'examples')
            log('VERIFIED' if result.returncode == 0 else 'VERIFY_FAILED', '본문 Python 코드 실행',
                evidence=f'{path.stem} snippet {n}: exit {result.returncode}; {result.stdout.strip()[:350]} {result.stderr.strip()[:150]}')
            if result.returncode:
                raise ValueError(result.stderr)
            report.setdefault('code_runs', []).append({'index': n, 'exit': result.returncode, 'stdout': result.stdout})
            code_count += 1
        if path.stem in TOPICS:
            tags, refs = TOPICS[path.stem]
            first = body.split('\n\n', 1)[0]
            description = first.split('요.')[0] + '요.'
            references = [{'title': SOURCES[k][0], 'url': SOURCES[k][1]} for k in refs]
        else:
            supplied = completed[path.stem]
            assert supplied['title'] == title, path.stem
            assert len(supplied['tags']) == 5, path.stem
            tags = ','.join(supplied['tags'])
            description = supplied['description']
            references = supplied['sources']
            assert all(r['url'].startswith('https://') for r in references)
            report['author_execution_status'] = supplied['execution_status']
        assert len(description) <= 150
        ref_block = '\n\n## 참고 자료\n\n' + ('\n'.join(f'- [{r["title"]}]({r["url"]})' for r in references) if references else '예제 코드·정책표·판단 사례는 설명을 위한 자체 설계입니다. 외부 운영 성과나 공식 제품 구현으로 제시하지 않습니다.')
        ref_block += '\n\n원고 작성 기준일: 2026-09-20. 미래 게시 시 변경 가능한 제품 정보는 다시 확인하세요.\n'
        publish_body = body + ref_block
        # Normalize standard fenced code blocks for markdown2.
        normalized = re.sub(r'^~~~', '```', publish_body, flags=re.M)
        fragment = str(markdown2.markdown(normalized, extras=['tables', 'fenced-code-blocks', 'break-on-newline']))
        soup = BeautifulSoup(fragment, 'html.parser')
        assert not soup.find(['script','iframe','h1'])
        assert len([h for h in soup.find_all('h3') if re.match(r'Q[123]\.', h.get_text())]) == 3
        # A BOM keeps standalone previews UTF-8 without adding editor markup.
        save(package/f'{path.stem}.html', '\ufeff' + fragment)
        save(package/f'{path.stem}.md', '# '+title+'\n\n'+publish_body)
        article = by_id[path.stem]
        meta = {'id':path.stem, 'title':title, 'original_planned_title':article['title'],
                'planned_date':article['date'], 'category':'AI', 'tags':tags.split(','),
                'description':description, 'status':'본문 초안 작성·형식 검사 통과·미발행',
                'html':f'{path.stem}.html', 'markdown':f'{path.stem}.md',
                'sha256':hashlib.sha256(source.encode()).hexdigest(),
                'next_planned_id': plan[plan.index(article)+1]['id'] if article != plan[-1] else None}
        metadata.append(meta)
        reports.append({'id':path.stem, **report})
        notion_content = f"원고 ID: {path.stem} · 예정일: {article['date']} · 한국어 · 티스토리\n상태: 본문 초안. 실제 발행 아님.\n\n"+publish_body
        # Notion rich text tables use explicit XML table blocks.
        def table_replace(match):
            lines=match.group(0).strip().splitlines()
            rows=[line for line in lines if not re.match(r'^\|[\s:|\-]+\|$',line)]
            return '<table header-row="true">\n'+'\n'.join('<tr>'+''.join('<td>'+html.escape(c.strip())+'</td>' for c in row.strip('|').split('|'))+'</tr>' for row in rows)+'\n</table>'
        notion_content = re.sub(r'(?:^\|.*\|\n)+', table_replace, notion_content, flags=re.M)
        notion_content = re.sub(r'^~~~', '```', notion_content, flags=re.M)
        notion_content += f"\n\n## 게시 설정\n\n제목: {title}\n카테고리: AI\n태그: {tags}\n검색 설명 초안: {description}\n예정일은 편집 일정이며 실제 게시일을 소급하지 않습니다. 관련 글은 실제 발행 URL을 확보한 뒤 연결합니다.\n"
        pages.append({'properties':{'title':f"{path.stem} | {title}"},'content':notion_content})
    for name, value in [('publication-metadata.json',metadata),('manuscript-validation.json',reports),('notion-manuscripts.json',pages)]:
        save(BASE/name,json.dumps(value,ensure_ascii=False,indent=2))
    packaged_ids = {m['id'] for m in metadata}
    draft_ids = {p.stem for p in (BASE/'manuscripts').glob('AI-D*.md')}
    manifest = [{'id':a['id'],'planned_date':a['date'],'status':'draft_written' if a['id'] in packaged_ids else 'awaiting_package' if a['id'] in draft_ids else 'pending'} for a in plan]
    save(BASE/'production-status.json',json.dumps({'target':730,'written':len(metadata),'written_definition':'본문 및 게시 정보가 함께 준비되어 필수 형식 검사를 통과한 패키지 편수', 'pending':730-len(metadata),'draft_files':len(draft_ids),'awaiting_package':len(draft_ids-packaged_ids),'not_started':730-len(draft_ids),'articles':manifest},ensure_ascii=False,indent=2))
    save(package/'index.html',render_index(metadata, by_id))
    progress_text = ('730편 전체 본문과 게시 정보가 준비되었다.' if len(metadata) == 730
                     else f'나머지 {730-len(metadata)}편은 작성 또는 검수 대기이며 730편 전체 완료가 아니다.')
    save(package/'README.md',f'# 티스토리 본문 패키지\n\n현재 {len(metadata)}편의 본문·게시 정보·형식 검사를 패키지에 반영했다. {progress_text} 원고별 상태는 production-status.json에서 확인한다.\n\n게시 제목과 태그는 publication-metadata.json에서 확인한다. 같은 ID의 HTML은 제목을 제외한 본문용이며 Markdown은 수정용이다. HTML에는 별도 스크립트·광고·가짜 링크를 넣지 않았다. 티스토리 HTML 편집에 붙여넣은 뒤 실제 스킨에서 확인한다. 기본·HTML 편집 중 Markdown 모드로 전환하면 모양이 달라질 수 있다.\n\n[티스토리 공식 편집 모드 안내](https://notice.tistory.com/2482)\n[Google의 유용한 콘텐츠 작성 기준](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)\n\n형식·분량·실행 검사 통과는 검색 순위나 수익 보장이 아니다.\n')
    save(package/'publication-metadata.json',json.dumps(metadata,ensure_ascii=False,indent=2))
    archive=BASE/'tistory-manuscripts-current.zip'
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
        for path in sorted(package.iterdir()):
            z.write(path, 'tistory-package/'+path.name)
        for path in sorted((BASE/'examples').glob('*.py')):
            z.write(path,'examples/'+path.name)
        z.write(BASE/'manuscript-validation.json','manuscript-validation.json')
        for pattern in ('verification_w*.json', 'validation_w*.json', 'execution_w*.json', 'reviewed-code-runs.json', 'production-status.json'):
            for path in sorted(BASE.glob(pattern)):
                z.write(path, 'verification/'+path.name)
    log('MODIFIED','현재 작성 원고 ZIP 저장',archive)
    log('VERIFIED','본문 패키지 검사 통과',evidence=f'{len(reports)} manuscripts passed; {code_count} Python snippets executed; HTML FAQ and unsafe-element checks passed')
    print(json.dumps({'written':len(metadata),'pending':730-len(metadata),'code_snippets':code_count,'all_format_checks':True}))


if __name__ == '__main__':
    main()
