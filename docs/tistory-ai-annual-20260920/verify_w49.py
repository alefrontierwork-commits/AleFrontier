"""Check authored W49 manuscripts and three reviewed memory-only examples."""
import contextlib
import hashlib
import io
import json
import re
from package_manuscripts import BASE, log, save, validate

settings = [
('템플릿설계,입력계약,출력정의,재사용,실패조건','개인 자동화를 다른 사람이 실행할 단위로 나누고 입력·출력·실패 조건을 정의합니다.'),
('판매용템플릿,개인스크립트,실행안내,지원범위,수요검증','개인 환경의 성공과 전달 가능한 실행 경로를 비교하고 기술 준비와 수요 근거를 구분합니다.'),
('Python설정,기본값,자료형검사,오류처리,입력보존','기본값과 사용자 설정을 합치고 오타·잘못된 자료형·범위를 거절하는 함수를 실행합니다.'),
('설정설계,조합검사,기본경로,지원부담,기능판단','설정 조합의 증가와 충돌을 살펴보고 필요한 옵션과 검사 범위를 함께 결정합니다.'),
('합성예제,시작안내,기대출력,오류예제,패키지','작은 정상·실패 예제의 기대 결과를 시작 안내와 연결하고 파일 버전 일치를 점검합니다.'),
('합성샘플,중복검사,누락처리,배포자료,데이터구조','실제 업무 원본 없이 누락·중복 관계를 가진 합성 샘플을 설계하고 배포 범위를 기록합니다.'),
('첫실행,초기상태,Python,준비검사,오류복구','준비 상태를 판정하는 로컬 모형으로 오류와 수정 후 결과를 확인하고 실제 설치 검증과 구분합니다.'),
('설치안내,실행위치,환경설정,문서검토,원인가설','개발자에게 익숙한 실행 위치와 준비 파일을 드러내고 관찰과 원인 가설을 나눕니다.'),
('지원문서,확인환경,알려진제한,결함관리,재현정보','제공 기능·확인 환경·제한·결함을 구분하고 문의에 필요한 최소 재현 정보를 정리합니다.'),
('자동화범위,사람검토,예외처리,표현검토,실행근거','준비·생성·검토·공개 단계의 담당을 나누고 자동화 소개 문구를 실제 범위에 맞춥니다.'),
('패키지목록,Python,필수파일,품질점검,배포근거','필수 파일 이름과 중복을 검사하고 실제 파일·설치·배포 검증을 별도 점검표로 연결합니다.'),
('기능추가,사용자문제,관찰기록,원인가설,종료조건','합성 관찰 사례로 요청과 막힘을 나누고 문서 수정과 기능 추가의 확인 과제를 비교합니다.'),
('주간정리,재사용템플릿,검증기록,미완료,산출물연결','계약·설정·예제·지원 문서를 대조하고 실제 검사 근거와 남은 후속 작업을 연결합니다.'),
('셀프점검,설정오타,합성자료,설치검증,자동화표현','다섯 합성 상황에서 템플릿 준비 상태와 근거를 판단하고 수정 방향과 확인 과제를 적습니다.'),
]
records, metadata = [], []
for index, (day, slot) in enumerate((d, s) for d in range(337, 344) for s in (1, 2)):
    article_id = f'AI-D{day:03d}-{slot}'
    raw = (BASE / 'manuscripts' / f'{article_id}.md').read_text(encoding='utf-8')
    title, body = raw.split('\n\n', 1)
    report = validate(body)
    assert report['passed'], (article_id, report['checks'])
    concepts = re.findall(r'^### [^\n]+\n(.+?)(?=\n### |\Z)', body.split('## 실습:', 1)[0], re.M | re.S)
    counts = [len(re.findall(r'[.!?](?:\s|$)', c.strip())) for c in concepts]
    assert 3 <= len(counts) <= 5 and all(4 <= n <= 6 for n in counts), (article_id, counts)
    runs = []
    for code in re.findall(r'~~~python\n(.*?)\n~~~', body, re.S):
        assert article_id in {'AI-D338-1', 'AI-D340-1', 'AI-D342-1'}
        scope, output = {}, io.StringIO()
        with contextlib.redirect_stdout(output):
            exec(compile(code, article_id, 'exec'), scope)
        if article_id == 'AI-D338-1':
            assert scope['load_config']({'max_chars': 1, 'allow_empty': True}) == ({'max_chars': 1, 'allow_empty': True}, [])
            assert scope['load_config']({'max_chars': 1.5})[0] is None
            assert scope['load_config']({None: 1})[0] is None
        if article_id == 'AI-D340-1':
            ready = {'runtime_ready': True, 'config_ready': True, 'example_ready': True}
            assert scope['preflight']({**ready, 'extra': True})['status'] == 'invalid'
            assert scope['preflight']({**ready, 'runtime_ready': 1})['status'] == 'invalid'
            assert scope['preflight'](None)['status'] == 'invalid'
        if article_id == 'AI-D342-1':
            assert scope['check_manifest']([])['missing'] == sorted(scope['REQUIRED'])
            assert scope['check_manifest'](['   '])['status'] == 'invalid'
            # Deliberately exposes the documented lack of path/file validation.
            assert scope['check_manifest'](sorted(scope['REQUIRED']) + ['../outside'])['status'] == 'complete_names'
        runs.append({'passed': True, 'code_sha256': hashlib.sha256(code.encode()).hexdigest(), 'stdout': output.getvalue()})
    records.append({'id': article_id, 'sha256': hashlib.sha256(raw.encode()).hexdigest(), 'format': report, 'concept_sentence_counts': counts, 'code_runs': runs})
    tags, description = settings[index]
    assert len(description) <= 150
    metadata.append({'id': article_id, 'title': title.removeprefix('# '), 'tags': tags.split(','), 'description': description, 'sources': [], 'execution_status': ('원고 Python 메모리 예제 실제 실행 및 추가 경계 검사 통과. ' if runs else '합성 설계·판단 실습. ') + '실제 패키지 설치·외부 연결·배포·사용자 관찰·판매 성과는 검증하지 않음. 2026-09-21 검토 기준.'})
assert 2 ** 3 == 8 and 2 ** 5 == 32
assert [(len(s), len(s) > 4) for s in ['cat', 'banana', '']] == [(3, False), (6, True), (0, False)]
save(BASE / 'verification_w49.json', json.dumps({'articles': records, 'arithmetic_checks': ['8 vs 32 option combinations', 'synthetic string lengths 3,6,0'], 'scope': 'Three memory-only code blocks and extra boundaries executed; no installation, real files, external services, customer observation or deployment.'}, ensure_ascii=False, indent=2))
save(BASE / 'metadata_w49.json', json.dumps(metadata, ensure_ascii=False, indent=2))
log('VERIFIED', 'W49 14편 구조·개념 문장·코드 3블록·경계와 산술 검사 통과', BASE / 'verification_w49.json', evidence='python -X utf8 docs/tistory-ai-annual-20260920/verify_w49.py; 14 articles, 3 code blocks')
print(json.dumps({'week': 49, 'articles': len(records), 'code_blocks': sum(len(r['code_runs']) for r in records), 'passed': True}))
