"""Check W45 prose and authored local reproduction examples."""
import contextlib
import hashlib
import io
import json
import re
from package_manuscripts import BASE, log, save, validate

settings = [
('프로젝트인덱스,학습경로,목적분류,선행조건,저장소정리','학습 순서와 목적별 탐색을 함께 제공하고 프로젝트의 입력·출력·상태를 연결합니다.'),
('폴더구조,탐색경로,README,결과판정,프로젝트문서','실행 명령·입력·기대 결과를 찾는 과제로 저장소 구조와 대표 안내를 비교합니다.'),
('실행안내,입력계약,Python,기대출력,재현기록','문자열 검사 예제로 실행 위치·입력·명령·기대 결과와 토큰 계산의 차이를 정리합니다.'),
('환경가정,설치안내,런타임,환경변수,실행조건','설치 설명에서 빠진 런타임·경로·설정·외부 연결 조건을 찾아 기록합니다.'),
('의존성,공통패키지,버전조건,환경분리,실행검증','합성 요구 목록으로 공통 이름과 버전 조건의 차이를 확인하고 분리 계획을 작성합니다.'),
('의존성업데이트,재현성,호환검사,실패처리,버전기록','기록된 환경 재현과 새 버전 검증을 나누고 정상·실패 계약의 변화를 확인합니다.'),
('가상환경,venv,재현검사,Python,대표예제','추가 패키지 설치 없이 새 가상환경에서 합성 입력 검사를 실행하고 격리 범위를 구분합니다.'),
('재현실패,오류기록,환경조건,미실행,검증상태','실패 단계와 원인 가설, 수정 조건과 미실행 검사를 나누어 재현 기록을 작성합니다.'),
('유지상태,실행확인,프로젝트한계,지원범위,문서관리','구현·실행·유지 상태와 한계·결함·미검증을 구분해 프로젝트의 현재 범위를 표시합니다.'),
('실험보관,참조관계,저장소정리,재현근거,아카이브','오래된 실험의 참조와 유일성을 확인해 보관·노출 축소·제거 후보를 판단합니다.'),
('인덱스검사,Python,중복ID,README,실행근거','합성 인덱스의 필수 정보와 중복 ID를 검사하고 실제 경로·상태 근거 확인을 분리합니다.'),
('실행증거,스크린샷,코드버전,입력추적,검증기록','화면과 로그·입력·코드를 같은 실행으로 연결하고 각 증거가 확인하는 범위를 명시합니다.'),
('주간프로젝트,재현저장소,실행문서,환경기록,검증범위','인덱스에서 실행과 결과 판정까지 대표 경로를 점검하고 미확인 환경을 인계합니다.'),
('셀프점검,재현판단,실행상태,과거기록,증거범위','다섯 상황에서 파일 존재·실행 결과·환경 범위·과거 증거와 실제 변경을 구분합니다.'),
]
records,metadata=[],[]
for index,(day,slot) in enumerate((d,s) for d in range(309,316) for s in (1,2)):
    article_id=f'AI-D{day:03d}-{slot}'
    raw=(BASE/'manuscripts'/f'{article_id}.md').read_text(encoding='utf-8')
    title,body=raw.split('\n\n',1)
    report=validate(body)
    assert report['passed'],(article_id,report['checks'])
    concepts=re.findall(r'^### [^\n]+\n(.+?)(?=\n### |\Z)',body.split('## 실습:',1)[0],re.M|re.S)
    counts=[len(re.findall(r'[.!?](?:\s|$)',c.strip())) for c in concepts]
    assert 3<=len(counts)<=5 and all(4<=n<=6 for n in counts),(article_id,counts)
    runs=[]
    for code in re.findall(r'~~~python\n(.*?)\n~~~',body,re.S):
        assert article_id in {'AI-D310-1','AI-D312-1','AI-D314-1'}
        out,scope=io.StringIO(),{}
        with contextlib.redirect_stdout(out):
            exec(compile(code,article_id,'exec'),scope)
        if article_id=='AI-D310-1':
            for limit in (0,-1,True):
                try: scope['inspect_text']('x',limit)
                except ValueError: pass
                else: raise AssertionError('invalid limit accepted')
            assert scope['inspect_text']([])['status']=='invalid'
        if article_id=='AI-D314-1':
            assert scope['check_index']([])==[]  # no completeness guarantee
            assert scope['check_index']([{'id':'P','title':'x','purpose':'x','readme':'missing/path','status':'unverified'}])==[]
        runs.append({'passed':True,'code_sha256':hashlib.sha256(code.encode()).hexdigest(),'stdout':out.getvalue()})
    records.append({'id':article_id,'sha256':hashlib.sha256(raw.encode()).hexdigest(),'format':report,'concept_sentence_counts':counts,'code_runs':runs})
    tags,description=settings[index]
    assert len(description)<=150
    sources=[]
    if article_id=='AI-D312-1': sources=[{'title':'Python venv 공식 문서','url':'https://docs.python.org/3/library/venv.html'},{'title':'Python -I 옵션 공식 문서','url':'https://docs.python.org/3/using/cmdline.html#cmdoption-I'}]
    if article_id=='AI-D314-1': sources=[{'title':'Python copy 공식 문서','url':'https://docs.python.org/3/library/copy.html'}]
    metadata.append({'id':article_id,'title':title.removeprefix('# '),'tags':tags.split(','),'description':description,'sources':sources,'execution_status':('원고 Python 실제 실행 통과. ' if runs else '문서·합성 판단 실습. ')+('새 venv의 별도 Python에서 합성 3건 실행; 외부 패키지 설치·서비스·OS격리 미검증. ' if article_id=='AI-D312-1' else '실제 외부 서비스·전체 저장소 재현·공개 업로드는 미검증. ')+'2026-09-21 검토 기준.'})
save(BASE/'verification_w45.json',json.dumps({'articles':records,'scope':'Three authored blocks executed; one creates a temporary local venv with no network/package installation and runs a subprocess; other checks are memory-only.'},ensure_ascii=False,indent=2))
save(BASE/'metadata_w45.json',json.dumps(metadata,ensure_ascii=False,indent=2))
log('VERIFIED','W45 14편 구조·개념 문장·코드 3블록·새 가상환경 실행 통과',BASE/'verification_w45.json',evidence='python -X utf8 docs/tistory-ai-annual-20260920/verify_w45.py; 14 articles, 3 code blocks')
print(json.dumps({'week':45,'articles':len(records),'code_blocks':sum(len(r['code_runs']) for r in records),'passed':True}))
