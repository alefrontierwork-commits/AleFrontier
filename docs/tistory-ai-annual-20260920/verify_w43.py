"""Verify W43 manuscripts and reviewed memory-only examples."""
import contextlib
import hashlib
import io
import json
import re
from copy import deepcopy
from package_manuscripts import BASE, log, save, validate

settings = [
('리팩터링,병목분석,파일럿,변경범위,검증기준','파일럿의 관찰과 원인 가설을 나누고 검증 가능한 리팩터링 후보 한 개를 고릅니다.'),
('코드구조,유지보수,공통화,변경경로,동작보존','동일한 규칙 변경을 두 구조에 대입해 보기 좋은 구조와 실제 유지보수 효과를 비교합니다.'),
('입력어댑터,Python,입력계약,호환성,원본보존','기존 필드를 새 입력 계약으로 변환하고 누락·자료형·추가 필드와 원본 보존을 검사합니다.'),
('시스템이관,단계전환,호환코드,복구계획,AI파이프라인','동시 변경과 단계 변경의 비용을 비교하고 결과 확인 경계와 복구 대상을 정합니다.'),
('실행기비교,Python,결과계약,회귀검사,모의실행','동일 합성 입력의 결과를 비교하고 결함 후보를 탐지해 비교 장치의 동작을 확인합니다.'),
('부수효과,비교실행,중복방지,모의도구,게시경계','비교용 모의 경로와 실제 적용을 분리해 외부 작업이 두 번 발생하는 상황을 점검합니다.'),
('호환성검사,결과계약,Python,상태보존,이관검증','잘못된 후보 결과를 적용 전에 거절하고 합성 메모리 상태가 유지되는지 검사합니다.'),
('기능회귀,문구변화,평가기준,정보보존,AI검수','표현 변화와 핵심 정보 변경, 근거 없는 추가를 나누어 이관 전후 결과를 판정합니다.'),
('전환계획,되돌리기,실행기록,중단조건,업무이관','전환 단계별 진입 조건과 확인 근거, 중단·복구 대상이 담긴 실행표를 작성합니다.'),
('호환코드,지원종료,호출자,복구의존성,이관완료','이전 호출자와 관찰 기간, 복구 의존성을 확인해 임시 호환 코드의 제거 조건을 정합니다.'),
('전환기록,권한범위,변경근거,결과확인,AI업무','허용 범위와 실제 변경·확인 결과를 연결하고 미실행과 결과 불명 상태를 구분합니다.'),
('리팩터링효과,코드줄수,동작보존,유지보수,성과평가','같은 코드 감소량의 다른 의미를 비교하고 원래 문제와 실제 검사 결과로 효과를 판단합니다.'),
('주간프로젝트,이관정리,검증기록,입력어댑터,AI구조','변경 이유부터 입력 변환·실행기 비교·결과 검사까지 연결하고 운영 미검증 범위를 남깁니다.'),
('셀프점검,이관판단,호환성,기능회귀,복구조건','다섯 가상 상황에서 계약·부수효과·관찰 범위·동작 보존의 근거를 찾아 판단을 연습합니다.'),
]
records, metadata = [], []
for index, (day, slot) in enumerate((d,s) for d in range(295,302) for s in (1,2)):
    article_id = f'AI-D{day:03d}-{slot}'
    raw = (BASE/'manuscripts'/f'{article_id}.md').read_text(encoding='utf-8')
    title, body = raw.split('\n\n',1)
    report = validate(body)
    assert report['passed'], (article_id, report['checks'])
    concepts = re.findall(r'^### [^\n]+\n(.+?)(?=\n### |\Z)',body.split('## 실습:',1)[0],re.M|re.S)
    counts = [len(re.findall(r'[.!?](?:\s|$)',c.strip())) for c in concepts]
    assert 3<=len(counts)<=5 and all(4<=n<=6 for n in counts), (article_id,counts)
    runs=[]
    for code in re.findall(r'~~~python\n(.*?)\n~~~',body,re.S):
        assert article_id in {'AI-D296-1','AI-D297-1','AI-D298-1'}
        out, scope = io.StringIO(), {}
        with contextlib.redirect_stdout(out):
            exec(compile(code,article_id,'exec'),scope)
        if article_id == 'AI-D296-1':
            bad={'subject':'x','memo':[]}; before=deepcopy(bad)
            try: scope['adapt'](bad)
            except ValueError: pass
            else: raise AssertionError('list accepted')
            assert bad == before
        elif article_id == 'AI-D297-1':
            assert scope['compare']({'title':'x','body':'y'},scope['new_runner'])['equal']
            assert not scope['compare']({'title':'x','body':'y'},scope['broken_runner'])['equal']
        else:
            state={'text':'old','revision':1}; before=deepcopy(state)
            for bad in (None,{'status':'draft','text':[]},{'status':'draft','text':'new','extra':1}):
                assert scope['apply_checked'](state,bad)!='applied'
                assert state==before
        runs.append({'passed':True,'code_sha256':hashlib.sha256(code.encode()).hexdigest(),'stdout':out.getvalue()})
    records.append({'id':article_id,'sha256':hashlib.sha256(raw.encode()).hexdigest(),'format':report,'concept_sentence_counts':counts,'code_runs':runs})
    tags, description=settings[index]
    assert len(description)<=150
    sources=[{'title':'Python copy 공식 문서','url':'https://docs.python.org/3/library/copy.html'}] if article_id in {'AI-D297-1','AI-D298-1'} else []
    metadata.append({'id':article_id,'title':title.removeprefix('# '),'tags':tags.split(','),'description':description,'sources':sources,'execution_status':('합성 메모리 코드 실제 실행·추가 경계 검사 통과. ' if runs else '설계·합성 판단 실습. ')+'실제 모델·저장소 이관·외부 적용·운영 성과 미검증. 2026-09-20 작성 기준.'})
save(BASE/'verification_w43.json',json.dumps({'articles':records,'scope':'Three reviewed memory-only examples; extra invalid type, mismatch and preserved-state cases; no live migrations.'},ensure_ascii=False,indent=2))
save(BASE/'metadata_w43.json',json.dumps(metadata,ensure_ascii=False,indent=2))
log('VERIFIED','W43 14편 구조·개념 문장·코드 3블록·경계 조건 통과',BASE/'verification_w43.json',evidence='python -X utf8 docs/tistory-ai-annual-20260920/verify_w43.py; 14 articles, 3 code blocks')
print(json.dumps({'week':43,'articles':len(records),'code_blocks':sum(len(r['code_runs']) for r in records),'passed':True}))
