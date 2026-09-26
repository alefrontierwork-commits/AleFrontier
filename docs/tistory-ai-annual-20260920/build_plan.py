"""Build and validate the annual editorial plan; does not generate article bodies."""
from pathlib import Path
from datetime import date, timedelta
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
START = date(2026, 9, 14)
TASK = '티스토리 AI 연간 로드맵'


def save(path, content):
    path.write_text(content, encoding='utf-8')
    subprocess.run(['powershell', '-ExecutionPolicy', 'Bypass', '-File',
                    str(ROOT / 'scripts/log_obsidian_event.ps1'), '-Event', 'MODIFIED',
                    '-Task', TASK, '-Summary', '연간 편집 계획 산출물 저장',
                    '-Artifact', str(path.relative_to(ROOT))], check=True, capture_output=True)


def original_weeks():
    source = (ROOT / 'docs/content-calendar-tistory-ai.md').read_text(encoding='utf-8')
    sections = re.split(r'^### W(\d+): ', source, flags=re.M)
    weeks = []
    for i in range(1, len(sections), 2):
        number, body = int(sections[i]), sections[i+1]
        head = body.splitlines()[0]
        project = re.search(r'\*\*주간 프로젝트\*\*:\s*(.*?)(?=^\d+\.)', body, re.S | re.M).group(1)
        matches = list(re.finditer(r'^(\d+)(-2)?\. \(Day\d+-[12]편\) (.*)', body, re.M))
        articles = []
        for j, m in enumerate(matches):
            end = matches[j+1].start() if j+1 < len(matches) else len(body)
            text = body[m.start():end].split('\n## ')[0].strip()
            title = re.sub(r'^\d+(?:-2)?\. \(Day\d+-[12]편\) ', '', text)
            title = re.sub(r'\s+', ' ', title).strip()
            articles.append({'day': int(m[1]), 'slot': 2 if m[2] else 1, 'title': title})
        weeks.append({'week': number, 'theme': head.split(' (')[0],
                      'artifact': re.sub(r'\s+', ' ', project).strip(),
                      'check': '주간 산출물의 입력·출력과 실패 사례를 확인하고 실행 증거를 남긴다. 결과가 없으면 미실행으로 표시한다.',
                      'articles': articles})
    return weeks


def new_weeks():
    raw = (OUT / 'weekly-design.txt').read_text(encoding='utf-8')
    blocks = raw.split('\n\n')
    result = []
    for block in blocks:
        lines = [s for s in block.splitlines() if s.strip() and not s.startswith('#')]
        if not lines:
            continue
        assert len(lines) == 7, lines[0]
        theme, artifact, check = [s.strip() for s in lines[0].split('|')]
        week = 14 + len(result)
        articles = []
        for offset, line in enumerate(lines[1:]):
            pair = [s.strip() for s in line.split('|')]
            assert len(pair) == 2
            for slot, title in enumerate(pair, 1):
                articles.append({'day': (week-1)*7+offset+1, 'slot': slot, 'title': title})
        articles.extend([
            {'day': week*7, 'slot': 1, 'title': f'[W{week} 프로젝트 정리] {theme} — 산출물·검증 기록·남은 한계'},
            {'day': week*7, 'slot': 2, 'title': f'[W{week} 정리 퀴즈] {theme} — 상황별 판단 셀프 점검'},
        ])
        result.append({'week': week, 'theme': theme, 'artifact': artifact, 'check': check, 'articles': articles})
    assert len(result) == 39
    return result


STAGES = [
    ('문제와 성공 조건', '작업 입력 한 건을 고르고 기대 결과와 실패 조건을 정의하는 설계 실습', '선택한 입력, 기대 출력, 제외 범위'),
    ('최소 구현과 대안', '가장 작은 정상 입력으로 주제의 핵심 동작을 구현하거나 도구에서 재현하는 실습', '입력 예시, 최소 동작, 선택한 방식의 이유'),
    ('연결과 확장', '앞 단계 산출물에 오늘 기능을 연결하고 입력에서 출력까지 추적하는 실습', '연결 전후 차이, 전달 형식, 결과 확인'),
    ('실패와 검증', '정상 입력과 실패 입력을 대조하여 오류 재현·원인·수정을 확인하는 실습', '실패 입력, 관찰 결과, 수정 후 판정'),
    ('설명과 재사용', '주제의 제약과 사용 조건을 재사용 가능한 문서에 반영하는 실습', '사용 조건, 예시, 알려진 한계'),
    ('통합과 재현', '주간 산출물과 오늘 변경을 연결하고 재실행 절차를 정리하는 실습', '실행 절차, 확인 기준, 변경 이력'),
    ('주간 정리', '주간 산출물 한 건을 입력부터 결과까지 다시 확인하는 실습', '달성한 범위, 실제 증거, 미완료 항목'),
]


def enrich(week, item):
    day, slot = item['day'], item['slot']
    index = (day-1) % 7
    phase, exercise, points = STAGES[index]
    item.update(id=f'AI-D{day:03d}-{slot}', date=(START+timedelta(days=day-1)).isoformat(),
                week=week['week'], quarter=min(4, (day-1)//91+1),
                level=['초보', '중급', '고급', '초고급'][min(3, (day-1)//91)],
                status='작성 기획 — 본문 미생성', source='기존 Q1' if day <= 91 else '신규 기획')
    if day <= 91:
        item['outline'] = f"기존 제목의 범위와 예시를 유지한다. {week['theme']} 주간 프로젝트 안에서 개념·예시·실패 원인을 설명하고 독자가 확인할 결과를 제시한다."
    elif slot == 1:
        item['outline'] = f"{phase}: {points}. 주간 산출물 ‘{week['artifact']}’ 중 제목에 해당하는 부분을 다룬다."
    else:
        item['outline'] = '제목의 질문을 한 가지 상황으로 좁히고, 선택지의 차이 → 잘못 판단하는 사례 → 적용 조건과 한계 순으로 설명한다. 같은 날 1편의 구현 설명은 반복하지 않는다.'
    if slot == 2:
        exercise = ('주간 용어·실패 상황 5개를 스스로 판정하고 근거를 확인하는 단일 셀프 점검 실습' if index == 6 else
                    '제목과 관련된 두 상황을 하나의 비교표로 정리하고 선택 이유를 적는 단일 판단 실습')
    item['exercise'] = exercise + ' — 입력과 예시는 오늘 제목의 범위로 한정한다.'
    item['verification'] = week['check'] if slot == 1 else '선택 이유가 본문 개념과 일치하는지 확인하고, 적용되지 않는 반례 한 가지를 명시한다.'
    item['dependency'] = (f"AI-D{day:03d}-1" if slot == 2 else (f"AI-D{day-1:03d}-1" if day > 1 else '없음 — 완전 초보 진입점'))
    item['editor_note'] = ''
    if day == 5 and slot == 1:
        item['editor_note'] = '원제 보존. 토큰화 차이로 파라미터 수의 효과를 검증할 수는 없다. 본문 작성 시 토크나이저 비교와 모델 크기 비교를 분리하고 제목 교정안을 검토한다.'
    if day == 34 and slot == 1:
        item['editor_note'] = '원제의 플러그인이라는 명칭과 실제 제공 기능은 집필 시 공식 문서로 재확인한다.'
    if day in (18, 19, 20, 50, 58, 66):
        item['editor_note'] += ' 단정형 제목은 적용 조건과 예외를 본문에서 밝히고 필요하면 게시 제목을 교정한다.'
    if day == 91 and slot == 1:
        item['editor_note'] = '실제 독자 질문이 확보되지 않으면 예상 Q&A라고 명시하며 수신 경험을 꾸며내지 않는다.'
    return item


def page_content(weeks, closing=None):
    lines = ['상태: **제목·작성 개요·실습 방향이 있는 편집 계획**. 본문 원고 및 발행 완료 기록이 아닙니다.',
             '한국어 티스토리 연재. 1편은 주간 프로젝트, 2편은 비교·실수·한계입니다. 각 항목의 실습은 1개이며, 본문 작성 시 서론 → 개념 → 실습 → Q&A 3개 → 결론으로 전개합니다.',
             '실행 결과·성능·사용 경험은 실제 증거가 있을 때만 작성합니다. 미래 UI·가격·모델 명칭은 집필 시 공식 문서로 확인합니다.']
    for week in weeks:
        start = START + timedelta(days=(week['week']-1)*7)
        lines += [f"## W{week['week']:02d} · {week['theme']}",
                  f"기간: {start.isoformat()} ~ {(start+timedelta(days=6)).isoformat()} · 14편",
                  f"주간 산출물: {week['artifact']}", f"검증 기준: {week['check']}"]
        for item in week['articles']:
            lines += [f"### {item['id']} · {item['date']} · {item['title']}",
                      f"작성 개요: {item['outline']}\n실습 1개: {item['exercise']}\n확인 기준: {item['verification']}\n선행 글: {item['dependency']} · 난이도: {item['level']}"]
            if item['editor_note']:
                lines.append('편집 메모: ' + item['editor_note'])
    if closing:
        lines += ['## Day365 · 2027-09-13 · 연간 결산']
        for item in closing:
            lines += [f"### {item['id']} · {item['title']}", f"작성 개요: {item['outline']}\n실습 1개: {item['exercise']}\n확인 기준: {item['verification']}"]
    return '\n\n'.join(lines) + '\n'


def main():
    weeks = original_weeks() + new_weeks()
    assert len(weeks) == 52
    for week in weeks:
        assert len(week['articles']) == 14, week['week']
        week['articles'] = [enrich(week, item) for item in week['articles']]
    ending_week = {'week': 53, 'theme': '연간 결산', 'artifact': '연간 실적 대조표와 다음 해 실행 계획', 'check': '계획·생성·검증·발행 수를 분리하고 근거와 대조'}
    closing = [enrich(ending_week, {'day': 365, 'slot': s, 'title': t}) for s, t in [
        (1, '1년 AI 연재 결산 — 730편 계획과 실제 학습·구현·검증 기록을 대조하기'),
        (2, '다음 365일의 첫걸음 — 유지할 시스템과 첫 주에 해결할 문제 정하기')]]
    closing[0].update(outline='연초 계획과 실제 원고·실행 증거·발행 기록을 대조하고, 얻은 역량과 미완료를 구분한다.', exercise='연간 계획·원고·실행·발행 상태 대조표 한 개를 작성한다.')
    closing[1].update(outline='남길 자산과 종료할 실험을 구분하고, 다음 해 첫 주의 문제·입력·산출물·중단 조건을 정한다.', exercise='시간 예산을 포함한 다음 해 첫 주 실행 계획 한 개를 작성한다.')
    articles = [a for w in weeks for a in w['articles']] + closing
    assert len(articles) == 730
    assert len({a['id'] for a in articles}) == 730
    assert len({a['title'] for a in articles}) == 730
    assert [a['day'] for a in articles] == [d for d in range(1,366) for _ in (1,2)]
    assert articles[0]['date'] == '2026-09-14' and articles[-1]['date'] == '2027-09-13'
    originals = [a['title'] for w in original_weeks() for a in w['articles']]
    assert [a['title'] for a in articles[:182]] == originals
    pages = []
    for i in range(13):
        selected = weeks[i*4:(i+1)*4]
        content = page_content(selected, closing if i == 12 else None)
        name = f"part-{i+1:02d}-weeks-{i*4+1:02d}-{(i+1)*4:02d}.md"
        save(OUT/name, f"# 티스토리 AI 연재 상세 기획 {i+1:02d}\n\n"+content)
        pages.append({'properties': {'title': f"연간 상세 기획 {i+1:02d} · W{i*4+1}~W{(i+1)*4}" + (' + Day365' if i == 12 else '')}, 'content': content})
    save(OUT/'editorial-plan.json', json.dumps({'weeks': weeks, 'closing': closing, 'articles': articles}, ensure_ascii=False, indent=2))
    save(OUT/'notion-pages.json', json.dumps(pages, ensure_ascii=False, indent=2))
    report = {'dates':365, 'articles':len(articles), 'unique_titles':len({a['title'] for a in articles}),
              'q1_preserved':182, 'new_topics':548, 'weekly_projects':52, 'closing_articles':2,
              'per_quarter': [sum(a['quarter']==q for a in articles) for q in range(1,5)],
              'first_date':articles[0]['date'], 'last_date':articles[-1]['date'],
              'bodies_generated':0, 'status':'structural validation passed; editorial plan only'}
    save(OUT/'validation.json', json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps(report, ensure_ascii=False))


if __name__ == '__main__':
    main()
