"""Validate W44 authored articles and synthetic calculations."""
import contextlib
import hashlib
import io
import json
import re
from package_manuscripts import BASE, log, save, validate

settings = [
('자동화효과,비교단위,측정설계,완료기준,작업시간','입력과 완료 조건, 사람 시간과 경과 시간, 제외 항목을 정해 비교 단위를 맞춥니다.'),
('대상선택,자동화범위,효과해석,예외처리,업무분류','쉬운 작업의 제한적 성과와 전체 업무 효과를 구분하고 분류·예외 처리 부담을 기록합니다.'),
('난이도분석,Python,평균계산,작업구성,시간측정','합성 기록을 난이도와 처리 방식으로 묶어 건수·평균과 작업 구성 차이를 확인합니다.'),
('검수시간,오류대응,재작업,시간기록,비용범위','검수와 실패 대응 시간을 포함하고 통합 측정 구간의 중복 계산과 누락을 점검합니다.'),
('운영비용,시간환산,Decimal,민감도,계산가정','합성 비용과 사람 시간의 환산 가정에 따라 계산 결과가 달라지는지 확인합니다.'),
('API비용,재시도,완료단위,총비용,사용기록','호출 단가와 완료 한 건의 호출 수를 구분하고 미측정 검수 비용을 남깁니다.'),
('전후비교,누락데이터,측정단위,검토기준,효과평가','포함 상태·완료 기준·단위·미측정 처리의 차이를 찾아 비교 가능한 범위를 정합니다.'),
('숙련효과,원인해석,작업순서,관찰기록,자동화평가','사용 경험과 입력 준비의 변화를 기록하고 시간 감소의 관찰과 원인 해석을 분리합니다.'),
('측정한계,후속계획,평가설계,판단근거,업무효과','한계가 제한하는 결론을 찾아 필요한 자료와 재판정 조건으로 연결합니다.'),
('운영개선,성과표현,시간여유,사업성과,근거범위','시간 개선·실제 지출·처리 가능량·수익을 구분해 관찰 이상의 성과를 주장하지 않습니다.'),
('성과보고서,증거연결,원자료,계산재현,적용범위','원래 기록과 계산, 주장과 한계를 연결한 성과 보고서 초안을 작성합니다.'),
('실패기록,결과분류,평가분모,보류상태,개선기회','좋은 사례와 전체 요청의 상태를 구분하고 실패·보류·미검토의 다음 행동을 정합니다.'),
('주간프로젝트,효과평가,측정기록,비용가정,검증범위','비교 계약·난이도·비용·전후 점검·보고서의 연결과 미확인 범위를 확인합니다.'),
('셀프점검,효과해석,비교기준,미측정,성과과장','다섯 합성 상황에서 비교 단위·누락·환산·원인·분모의 잘못된 해석을 고칩니다.'),
]
records, metadata = [], []
for index,(day,slot) in enumerate((d,s) for d in range(302,309) for s in (1,2)):
    article_id=f'AI-D{day:03d}-{slot}'
    raw=(BASE/'manuscripts'/f'{article_id}.md').read_text(encoding='utf-8')
    title,body=raw.split('\n\n',1)
    report=validate(body)
    assert report['passed'], (article_id,report['checks'])
    concepts=re.findall(r'^### [^\n]+\n(.+?)(?=\n### |\Z)',body.split('## 실습:',1)[0],re.M|re.S)
    counts=[len(re.findall(r'[.!?](?:\s|$)',c.strip())) for c in concepts]
    assert 3<=len(counts)<=5 and all(4<=n<=6 for n in counts), (article_id,counts)
    runs=[]
    for code in re.findall(r'~~~python\n(.*?)\n~~~',body,re.S):
        assert article_id in {'AI-D303-1','AI-D304-1'}
        out,scope=io.StringIO(),{}
        with contextlib.redirect_stdout(out):
            exec(compile(code,article_id,'exec'),scope)
        runs.append({'passed':True,'code_sha256':hashlib.sha256(code.encode()).hexdigest(),'stdout':out.getvalue()})
    records.append({'id':article_id,'sha256':hashlib.sha256(raw.encode()).hexdigest(),'format':report,'concept_sentence_counts':counts,'code_runs':runs})
    tags,description=settings[index]
    assert len(description)<=150
    sources=[]
    if article_id=='AI-D303-1': sources=[{'title':'Python statistics.mean 공식 문서','url':'https://docs.python.org/3/library/statistics.html#statistics.mean'}]
    if article_id=='AI-D304-1': sources=[{'title':'Python decimal 공식 문서','url':'https://docs.python.org/3/library/decimal.html'}]
    metadata.append({'id':article_id,'title':title.removeprefix('# '),'tags':tags.split(','),'description':description,'sources':sources,'execution_status':('합성 계산 Python 실제 실행 통과. ' if runs else '합성 판단·측정 설계 실습. ')+'실제 서비스 가격·업무 시간·비용 절감·수익은 측정하지 않음. 2026-09-21 검토 기준.'})
assert 2+1+6+3==12
assert 2*2==4 and 1*5==5 and 1*1==1
assert 20-15==5 and (20-15)/20==0.25
assert (10-8)/10==0.2 and (8+12+10)/3==10
assert 2+1+1+1+1==6
save(BASE/'verification_w44.json',json.dumps({'articles':records,'arithmetic_cases_passed':True,'scope':'Two authored synthetic calculation blocks and narrative arithmetic; no measured service or business outcomes.'},ensure_ascii=False,indent=2))
save(BASE/'metadata_w44.json',json.dumps(metadata,ensure_ascii=False,indent=2))
log('VERIFIED','W44 14편 구조·개념 문장·코드 2블록·본문 산술 통과',BASE/'verification_w44.json',evidence='python -X utf8 docs/tistory-ai-annual-20260920/verify_w44.py; 14 articles, 2 code blocks')
print(json.dumps({'week':44,'articles':len(records),'code_blocks':sum(len(r['code_runs']) for r in records),'passed':True}))
