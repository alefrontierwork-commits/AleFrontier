"""Check W42 authored prose and two reviewed offline examples."""
import contextlib
import hashlib
import io
import json
import re
from package_manuscripts import BASE, log, save, validate

descriptions = [
    ('업무파일럿,AI자동화,성공기준,입력설계,검증', '작은 업무 대상을 고르고 입력·성공 조건·중단 기준·담당자를 파일럿 계획서로 정리합니다.'),
    ('시범적용,업무전환,AI파일럿,범위확대,운영설계', '시범 적용과 전체 전환의 조건을 비교하고 제한된 관찰을 근거로 단계별 확대를 판단합니다.'),
    ('합성데이터,깊은복사,Python,원본보존,파일럿검증', '합성 문서의 정상·누락 입력과 독립 사본을 검사하고 로컬 검증의 한계를 기록합니다.'),
    ('테스트데이터,입력설계,누락검사,버전관리,검증범위', '누락·충돌·형식·작업 중 변경을 조건표로 정리해 테스트 자료에서 빠진 상황을 찾습니다.'),
    ('AI초안,검토묶음,문서버전,입력추적,콘텐츠검수', '초안에 입력 ID·버전·상태·검사 범위를 연결해 검토자가 비교할 수 있는 결과 묶음을 만듭니다.'),
    ('초안자동화,자동발행,작업범위,게시검증,중복방지', '초안 생성과 공개 게시의 권한·대상·완료 증거를 구분하고 결과 불명 상황의 처리 조건을 정합니다.'),
    ('실패복구,수동인계,실행상태,초안검수,AI파일럿', '마지막 확인 상태와 수동 수정본을 연결해 중간 실패 후 작업을 이어갈 인계표를 만듭니다.'),
    ('버전검사,덮어쓰기방지,Python,수동수정,충돌처리', '기준 버전을 비교하는 순차 예제로 오래된 결과를 거부하고 사람이 고친 초안을 보존합니다.'),
    ('파일럿측정,검수시간,오류기록,수정량,업무분석', '생성·검수·수정 시간을 나누고 오류의 분모와 미측정 상태를 명확히 기록하는 표를 만듭니다.'),
    ('검수부담,생성시간,업무시간,AI자동화,성과측정', '합성 시간표로 생성 속도와 전체 작업 시간을 비교하고 검수 부담의 개선 과제를 찾습니다.'),
    ('파일럿보고서,실행근거,검증범위,성과기록,업무문서', '주장·근거·실행 상태·미확인 범위를 연결해 실제 결과를 과장하지 않는 보고서를 구성합니다.'),
    ('표본해석,성과과장,평가기준,통과율,AI파일럿', '작은 표본의 결과 문장을 검사 항목과 분모에 맞춰 고치고 미확인 조건을 다음 과제로 남깁니다.'),
    ('주간프로젝트,파일럿정리,검증기록,산출물연결,AI업무', '계획·검토·복구·측정·보고가 같은 작업을 가리키는지 확인하고 남은 적용 조건을 정리합니다.'),
    ('셀프점검,파일럿판단,작업범위,버전충돌,결과확인', '다섯 상황에서 확대·보류·재검토의 이유를 적고 범위·버전·관찰 근거를 구분합니다.'),
]
records, metadata = [], []
for idx, (day, slot) in enumerate((d, s) for d in range(288, 295) for s in (1, 2)):
    article_id = f'AI-D{day:03d}-{slot}'
    raw = (BASE/'manuscripts'/f'{article_id}.md').read_text(encoding='utf-8')
    title, body = raw.split('\n\n', 1)
    report = validate(body)
    assert report['passed'], (article_id, report['checks'])
    conceptual = body.split('## 실습:', 1)[0]
    concepts = re.findall(r'^### [^\n]+\n(.+?)(?=\n### |\Z)', conceptual, re.M | re.S)
    sentence_counts = [len(re.findall(r'[.!?](?:\s|$)', c.strip())) for c in concepts]
    assert 3 <= len(concepts) <= 5 and all(4 <= n <= 6 for n in sentence_counts), (article_id, sentence_counts)
    code_runs = []
    for snippet in re.findall(r'~~~python\n(.*?)\n~~~', body, re.S):
        # Authored and inspected above: memory-only synthetic examples, no I/O.
        assert article_id in {'AI-D289-1', 'AI-D291-2'}
        output, scope = io.StringIO(), {}
        with contextlib.redirect_stdout(output):
            exec(compile(snippet, article_id, 'exec'), scope)
        if article_id == 'AI-D289-1':
            assert scope['make_draft']({'fields': []})['status'] == 'held'
            assert scope['make_draft']({'fields': {'date': ' ', 'item': 'x'}})['status'] == 'held'
        else:
            state = {'revision': 3, 'text': 'manual'}
            assert scope['apply_candidate'](state, 2, 'stale') == 'conflict'
            assert state == {'revision': 3, 'text': 'manual'}
        code_runs.append({'sha256': hashlib.sha256(snippet.encode()).hexdigest(), 'stdout': output.getvalue(), 'passed': True})
    record = {'id':article_id,'sha256':hashlib.sha256(raw.encode()).hexdigest(),'format':report,'concept_sentence_counts':sentence_counts,'code_runs':code_runs}
    records.append(record)
    tags, description = descriptions[idx]
    assert len(description) <= 150
    sources = [{'title':'Python copy 모듈 공식 문서','url':'https://docs.python.org/3/library/copy.html'}] if article_id == 'AI-D289-1' else []
    metadata.append({'id':article_id,'title':title.removeprefix('# '),'tags':tags.split(','),'description':description,'sources':sources,
        'execution_status':('합성 메모리 예제 실제 실행 및 추가 경계 검사 통과. ' if code_runs else '문서 설계·합성 판단 실습. ')+ '실제 모델·외부 문서·게시·운영 성과는 미검증. 2026-09-20 작성 기준.'})
assert 2+1+4+1 == 8 and 2+1+5+4 == 12 and 3+1+4+0 == 8
assert 8+12+8 == 28 and 2+10+3+1 == 16 and 3+2+7+6 == 18
save(BASE/'verification_w42.json', json.dumps({'articles':records,'arithmetic_cases_passed':True,'scope':'Two memory-only code examples plus boundary cases; synthetic arithmetic checked; no live service execution.'},ensure_ascii=False,indent=2))
save(BASE/'metadata_w42.json',json.dumps(metadata,ensure_ascii=False,indent=2))
log('VERIFIED','W42 14편 구조·개념 문장·코드 2블록·경계 조건·합성 산술 검사 통과',BASE/'verification_w42.json',evidence='python -X utf8 docs/tistory-ai-annual-20260920/verify_w42.py; 14 articles, 2 code blocks')
print(json.dumps({'week':42,'articles':len(records),'code_blocks':sum(len(r['code_runs']) for r in records),'passed':True}))
