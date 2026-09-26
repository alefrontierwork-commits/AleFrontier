from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).parent
OUT = ROOT / 'AleFrontier_organization_plan.html'

def p(text): return '<p>'+escape(text)+'</p>'
def table(headers, rows):
    return '<table><thead><tr>'+''.join('<th>'+escape(x)+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+escape(x)+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table>'

def diagram(nodes, edges, height, title):
    s=f'<svg role="img" aria-label="{escape(title)}" viewBox="0 0 960 {height}" xmlns="http://www.w3.org/2000/svg"><title>{escape(title)}</title><defs><marker id="arr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8" fill="#58738b"/></marker></defs>'
    for points,label,lx,ly in edges:
        s+=f'<polyline points="{points}" fill="none" stroke="#58738b" stroke-width="2" marker-end="url(#arr)"/>'
        if label: s+=f'<text x="{lx}" y="{ly}" text-anchor="middle" class="edge">{escape(label)}</text>'
    for x,y,w,h,lines,kind in nodes:
        s+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{dict(main="#e8f0f7",gate="#fff3d6",normal="#f6f8fa")[kind]}" stroke="#a3b5c4"/>'
        for i,line in enumerate(lines):
            yy=y+h/2+(i-(len(lines)-1)/2)*25+7
            s+=f'<text x="{x+w/2}" y="{yy}" text-anchor="middle" class="node">{escape(line)}</text>'
    return s+'</svg>'

def flow(labels, reject, title):
    nodes=[]; edges=[]
    for i,label in enumerate(labels):
        y=15+i*85
        nodes.append((95,y,550,62,label.split('|'),'gate' if i==3 else 'normal'))
        if i: edges.append((f'370,{y-23} 370,{y}', '',0,0))
    nodes.append((705,270,230,90,reject.split('|'),'gate'))
    edges.extend([('645,301 705,301','보완 필요',680,258),('820,270 820,131 645,131','재검토',740,118)])
    return diagram(nodes,edges,440,title)

sections=[]
def section(num,title,body):
    sections.append(f'<section id="s{num}"><div class="kicker">ALEFRONTIER · OPERATING PLAN / {num:02}</div><h2>{escape(title)}</h2>{body}</section>')

section(1,'회사 방향과 기획 범위',
    '<h1>AleFrontier 조직 및 운영 기획서</h1><div class="meta">2026년 9월 20일 · 버전 1.0 · 대표 검토용 제안</div>'
    +p('AleFrontier는 AI를 주요 제작 수단으로 활용하는 1인 디지털 제품·서비스 회사입니다. 대표가 사업 방향과 고객에 대한 책임을 맡고, 여섯 기능팀이 기획·연구·제작·검수·판매·운영을 수행합니다. 같은 AI가 여러 팀에 참여할 수 있으며, 팀은 인원 수가 아니라 책임과 산출물을 구분하는 단위입니다.')
    +'<div class="callout">핵심 구조　대표 1명 + 6개 기능팀 + 공통 작업·검증·기록 체계</div>'
    +table(['구분','내용'],[
        ['현재 합의','AI를 활용해 디지털 제품과 서비스를 제작하는 회사로 출발합니다. 연구팀을 포함해 여섯 기능팀을 둡니다.'],
        ['기존 사업 계획','11월 다운로드형 제품 판매 테스트, 12월부터 B2B 구축 서비스 제안을 진행하는 계획을 기준으로 합니다.'],
        ['이 문서의 제안','팀별 인계 방식, 업무 상태, 공통 기록 항목, 운영 주기와 단계별 구축 순서를 구체화합니다.'],
        ['구현 상태의 한계','기존 Harness 문서와 검증 스크립트는 존재합니다. 여섯 팀의 통합 자동 운영 여부는 이번 작업에서 검증하지 않았으며 구축 완료로 표현하지 않습니다.'],
        ['범위 밖','법인 설립 절차, 확정 인력 채용, 유료 도구 구매, 외부 게시·배포, 전체 자동화 구현은 포함하지 않습니다.']])
    +'<h3>사업과 조직의 연결</h3>'+p('디지털 제품 판매로 고객 문제를 확인하고, 제품만으로 해결되지 않는 요구를 맞춤 구축 서비스로 연결합니다. 지속 관리는 실제 수요를 확인한 후 추가합니다. 연구와 해커톤은 제품·서비스에 적용할 기술을 축적하는 활동으로 관리합니다. 매출 전망이나 새로운 예산을 확정하지 않습니다.'))

orgnodes=[(320,15,320,75,['대표 안성찬','방향 · 예산 · 최종 승인'],'main')]
names=[('기획·리서치팀','문제와 요구사항'),('연구개발팀','기술 실험과 근거'),('제품·개발팀','제품 구현과 테스트'),('품질·검수팀','독립 검토와 판정'),('마케팅·판매팀','고객 유입과 판매'),('운영·관리팀','상태와 기록 관리')]
edges=[('480,90 480,115','',0,0)]
for i,(a,b) in enumerate(names):
    x=15+i%3*320;y=150+i//3*145
    orgnodes.append((x,y,290,85,[a,b],'normal'))
    # Each team has its own route from the representative, not through another team.
    if i<3: edges.append((f'480,115 {x+145},115 {x+145},{y}','',0,0))
    else:
        route=5 if i==3 else (955 if i==5 else 315)
        edges.append((f'480,115 {route},115 {route},270 {x+145},270 {x+145},{y}','',0,0))
section(2,'전체 조직도',diagram(orgnodes,edges,400,'대표와 여섯 기능팀의 조직도')
    +p('모든 팀의 사업적 책임은 대표에게 연결됩니다. 제품 제작 담당과 독립 검수 담당은 같은 작업에서 역할을 분리합니다. 로컬 AI는 자료 요약과 초안 등 보조 역할을 맡으며, 검증 결과나 승인 권한을 대신하지 않습니다.')
    +table(['팀','주요 담당','책임 산출물'],[
        ['기획·리서치','Codex + Gemma4·Qwen 보조','고객 문제, 범위, 완료 기준'],
        ['연구개발','Codex + 로컬 AI / Astra·Claude 검토','실험 코드, 결과, 적용 조건'],
        ['제품·개발','Codex Sol 중심','제품, 사용 문서, 실행 결과'],
        ['품질·검수','Codex Astra / 필요 시 Claude','결함 목록, 검증 공백, 검수 판정'],
        ['마케팅·판매','Codex + 로컬 AI + 대표','콘텐츠, 상품 소개, 제안·답변 초안'],
        ['운영·관리','관리 도구·스크립트 + AI + 대표','일정, 작업 상태, 거래·검증 기록']]))

section(3,'운영 시스템 구조',diagram([
    (150,15,660,70,['의사결정 계층  |  대표','목표 · 우선순위 · 예산 · 외부 실행 승인'],'main'),
    (150,125,660,70,['업무 관리 계층  |  공통 작업 명세와 상태','작업 ID · 담당 · 완료 기준 · 승인 범위'],'normal'),
    (150,235,660,70,['실행 계층  |  여섯 팀과 AI·도구','조사 · 실험 · 제작 · 검수 · 판매 지원 · 운영'],'normal'),
    (150,345,660,70,['증거와 기록 계층','산출물 · 실행 로그 · 승인 기록 · 개선 후보'],'normal')],
    [('480,85 480,125','',0,0),('480,195 480,235','',0,0),('480,305 480,345','',0,0),('810,380 900,380 900,50 810,50','피드백',865,110)],440,'의사결정부터 기록까지의 운영 구조')
    +table(['구성 요소','사용 또는 구축 방향'],[
        ['기존 Harness','입력 경계, 작업 명세, 구현 검증, 독립 검수, 사람 승인 체계를 공통 기반으로 사용합니다.'],
        ['업무 보드','Notion 등에는 작업 상태와 링크를 두고, 실행 산출물과 검증 근거는 정해진 저장 위치에 연결합니다. 실제 동기화는 별도 구축·검증 대상입니다.'],
        ['산출물 저장','제품 파일, 연구 코드, 기획 문서의 버전과 정본 위치를 작업 ID로 연결합니다. 여러 도구의 같은 필드를 동시에 정본으로 두지 않습니다.'],
        ['이벤트 기록','관찰 가능한 수정·검증·외부 업로드 결과를 기록합니다. 상태 설명만으로 완료 처리하지 않습니다.']])
    +p('기존 문서의 Gemma4 → Qwen → 필요 시 승인된 Claude 검토 → Codex Sol → Codex Astra → 사람 승인 순서는 작업 절차 기준입니다. 회사의 여섯 기능팀을 이 모델 순서와 일대일로 묶지 않습니다. 작업별 단축 경로와 자동 배정은 별도 설계·승인 전까지 구현된 것으로 간주하지 않습니다.'))

section(4,'전체 업무 흐름',diagram([
    (30,20,260,65,['업무 접수','아이디어 · 요청 · 피드백'],'normal'),
    (350,20,260,65,['대표 우선순위 결정','기획팀 명세 작성'],'main'),
    (670,20,260,65,['기술 검증 필요 여부','기획팀 판단'],'gate'),
    (670,140,260,65,['연구개발팀','실험 · 적용 판단'],'normal'),
    (350,260,260,65,['제품·개발팀','구현 · 실행 검증'],'normal'),
    (30,260,260,65,['품질·검수팀','명세와 실제 증거 대조'],'normal'),
    (30,385,260,65,['대표 최종 승인','수정 · 보류 · 승인'],'gate'),
    (350,385,260,65,['승인 범위 내 실행','게시 · 판매 · 납품'],'normal'),
    (670,385,260,65,['운영 기록·성과 검토','다음 기획에 반영'],'normal')],
    [('290,52 350,52','',0,0),('610,52 670,52','',0,0),('800,85 800,140','필요',837,116),('670,72 635,72 635,230 480,230 480,260','불필요',568,219),('800,205 800,292 610,292','적용 가능',735,280),('350,292 290,292','',0,0),('160,325 160,385','통과',195,355),('290,418 350,418','승인',321,405),('610,418 670,418','',0,0),('80,260 80,220 390,220 390,260','결함 수정',226,208)],475,'전체 업무 흐름과 검수 반려 경로')
    +p('연구 결과가 적용에 부적합하면 기획팀과 대표가 범위 변경 또는 보류를 결정합니다. 대표가 출시에 동의하지 않으면 승인 요청 사유에 따라 기획 또는 개발로 반환합니다. 판매 이후 반응은 다음 기획 입력으로 돌아갑니다.')
    +'<h3>팀 간 인계에 필요한 공통 항목</h3>'+p('작업 ID, 목적과 대상, 범위와 제외 항목, 완료 기준, 산출물 위치와 버전, 실행 근거, 미해결 사항, 다음 담당, 승인 범위를 한 묶음으로 전달합니다. 다음 팀은 인수 조건을 확인한 뒤 작업을 시작합니다.'))

teams=[
('기획·리서치팀','고객 문제와 제작 범위를 명확히 정합니다. 시장 조사는 출처와 확인 날짜를 남기고, 확인된 사실과 가설을 구분합니다.',
 ['요청·목표 접수|고객과 원하는 결과 확인','자료 조사·문제 정의|사실과 가설 구분','상품 명세 작성|범위 · 제외 항목 · 완료 기준','대표의 범위·우선순위 판단','연구 또는 개발에 인계|명세와 미확정 사항 전달'],'정보 부족|추가 조사·확인',
 '대표 목표, 고객 요청, 판매 피드백','대상·문제·완료 기준이 구체적이고 대표의 진행 방향이 정해진 명세','기술 불확실성은 연구팀, 구현 가능한 요구는 개발팀으로 전달합니다. 가격과 납기를 고객에게 약속하는 일은 대표가 결정합니다.'),
('연구개발팀','제품·서비스와 연결되는 기술 질문을 실험으로 확인합니다. 해커톤과 내부 Harness 개선도 연구 과제로 관리할 수 있습니다.',
 ['기술 질문 접수|연구 가치와 적용 대상 확인','가설·실험 계획|지표 · 비교 대상 · 시간·비용 한도','프로토타입·실험 실행|조건과 결과 기록','독립 검토|재현성 · 비교 타당성 · 한계','적용·추가 연구·보류 결정|개발 인계 또는 결과 보관'],'근거 부족|한도 내 재실험',
 '기획 명세, 기술 불확실성, 내부 개선 과제','재현 가능한 코드·조건·결과와 적용 여부 판단','부정적인 결과도 이유와 한계가 기록되면 연구 성과입니다. 제품 효과나 고객 환경의 성능으로 확대 해석하지 않습니다. 추가 비용·범위는 대표에게 판단을 요청합니다.'),
('제품·개발팀','명세와 연구 결과를 실제 사용할 수 있는 제품으로 구현합니다. 구현과 문서, 관련 실행 검증을 함께 준비합니다.',
 ['명세·연구 결과 인수|의존성·제약 확인','구현·검증 계획|정상·오류 입력의 기대값 정의','제품·사용 문서 제작|버전과 변경 내역 기록','실행 검증|테스트 · 재계산 · 실제 동작','독립 검수 요청|산출물과 검증 패킷 전달'],'검증 실패|원인 분석·수정',
 '승인된 명세와 적용 가능한 연구 결과','필수 검증을 통과한 산출물, 문서, 실행 결과','같은 원인으로 세 번 실패하면 결과와 추정 원인을 정리해 대표 검토로 올립니다. 구현 불가능한 요구는 기획으로, 기술 불확실성은 연구로 반환합니다.'),
('품질·검수팀','제작자의 설명과 별개로 완료 기준과 실제 증거를 확인합니다. 코드 검토, 로컬 테스트, 실제 앱 검증의 범위를 구분합니다.',
 ['검수 패킷 인수|명세 · 버전 · 실행 기록','완료 기준과 증거 대조|누락과 범위 이탈 확인','핵심 검증 실행·검토|경계 조건 · 문서 · 사용성','판정|통과 · 수정 요청 · 명세 재검토','대표 승인 요청|통과 근거와 남은 위험 전달'],'결함·증거 부족|개발에 반환',
 '작업 명세, 변경 파일, 실행 로그와 산출물','기준별 판정과 검증 범위·공백을 밝힌 검수 보고서','검수 통과는 게시·배포·결제 권한이 아닙니다. 수정본은 변경 범위에 필요한 재검증을 거칩니다. 요구사항 자체의 문제는 기획팀으로 반환합니다.'),
('마케팅·판매팀','검증된 제품의 가치와 제공 범위를 고객에게 설명합니다. 콘텐츠는 제작·검수와 병행해 준비할 수 있으나 외부 실행은 승인 범위를 따릅니다.',
 ['상품 정보·고객군 인수|검증된 기능·제약 확인','메시지·채널·가격안 작성','콘텐츠·제안·답변 초안|주장과 근거 대조','대표 승인|가격 · 고객 약속 · 게시·발송 범위','승인된 외부 실행·반응 수집|거래는 운영 · 요구는 기획에 인계'],'표현·근거 불일치|초안 수정',
 '상품 명세, 검증 근거, 대상 고객과 채널','승인된 콘텐츠, 외부 실행 결과, 문의·구매·거절 사유','실제 전송·게시 성공은 URL이나 영수증 등으로 확인합니다. 맞춤 구축은 기획팀의 범위 정리 후 대표가 견적·납기·계약을 확정합니다.'),
('운영·관리팀','전 팀의 작업 상태와 증거를 연결합니다. 기록의 정합성을 관리하고 지연·비용·승인 대기·장애를 대표에게 알립니다.',
 ['각 팀의 이벤트 수신|작업 · 검증 · 거래 · 문의','작업 ID별 기록 연결|담당 · 일정 · 버전 · 증거','운영 점검|지연 · 비용 · 승인 대기 · 장애','조치 판단|담당 팀 처리 또는 대표 결정','결과 확인·상태 갱신|성과와 개선 과제 전달'],'미해결·근거 부족|담당 팀 재확인',
 '각 팀 산출물·실행 결과·대표 결정','증거와 연결된 작업 현황, 거래 기록, 운영 보고','새로운 우선순위·결제·권한 변경을 독자 결정하지 않습니다. 감사 기록에는 고객 원본 데이터, 자격 증명, 개인 연락처를 넣지 않습니다.')]
for i,(name,desc,labels,reject,inp,done,bound) in enumerate(teams,5):
    section(i,name+' 작동 방식',p(desc)+flow(labels,reject,name+' 업무 흐름')+table(['항목','인수·완료 기준'],[['입력',inp],['완료 산출물',done],['판단·권한 경계',bound]]))

section(11,'권한과 업무 상태',table(['주체','수행 범위','최종 결정 경계'],[
    ['대표','목표, 범위, 우선순위, 예산, 고객 약속 결정','외부·고위험 실행의 최종 승인'],
    ['팀의 AI 담당','승인 범위의 조사·초안·실험·제작·검토','스스로 고객 약속이나 외부 실행 권한 확대 불가'],
    ['검증 스크립트','정해진 입력과 기대값을 비교하고 결과 출력','통과가 사업적 승인이나 모든 환경의 품질 보장은 아님'],
    ['운영 도구','상태, 파일 링크, 이벤트와 승인 기록 연결','근거 없는 완료 처리 불가']])
    +'<h3>제안하는 업무 상태</h3>'+p('접수 → 명세 확정 → 진행 → 검수 대기 → 승인 대기 → 실행 → 완료를 기본으로 합니다. 수정 필요, 보류, 차단은 별도 상태로 표시하고 사유·다음 담당·재개 조건을 기록합니다. 연구 과제는 적용·추가 연구·보류 결론과 근거가 남으면 해당 연구 범위의 완료를 판단할 수 있습니다.')
    +'<h3>승인과 데이터 경계</h3>'+p('외부 메시지, 배포, 고객 데이터 변경, 결제, 권한 변경, 삭제, 검증된 교훈의 신뢰 메모리 반영은 명시적 사람 승인을 따릅니다. 승인에는 대상·내용 또는 버전·비용·유효 범위를 남깁니다. 범위를 벗어나면 다시 판단받습니다.')
    +p('비밀정보, 자격 증명, 원본 고객 기록은 모델 입력·감사 기록·신뢰 메모리에 넣지 않습니다. 공개·합성·허용된 비식별 자료를 사용합니다. Claude 검토에는 승인된 검토 패킷만 전달하며, 미확정 정보는 UNKNOWN으로 남깁니다.')
    +'<h3>대표 업무가 몰릴 때</h3>'+p('승인 요청을 작업별 목적·선택지·근거·영향으로 묶어 제출합니다. 제안하는 기본 운영은 매일 작업·장애 확인, 매주 우선순위·성과 검토, 매월 상품별 매출·비용·지원 부담 검토입니다. 실제 주기는 대표의 가용 시간에 맞춰 확정합니다.'))

section(12,'단계별 구축과 성과 확인',table(['단계','구축 내용','다음 단계로 넘어가는 근거'],[
    ['1 역할·기록 확정','팀 책임, 작업 명세, 정본 위치, 상태·인계 양식 결정','대표 검토와 샘플 작업의 인수 기준 확인'],
    ['2 수동 운영 검증','대표가 배정하고 AI를 호출해 내부 과제 1건을 끝까지 수행','기획부터 독립 검수까지 산출물·실행 근거·반려 이력 연결'],
    ['3 반복 내부 업무 자동화','기록 취합, 상태 알림, 명세 검사 등 반복 작업부터 연결','정상·오류·중복·재시작 조건에서 기록 누락과 오작동 점검'],
    ['4 승인된 외부 실행 연결','게시·납품 도구에 승인 범위와 실행 결과 확인 절차 적용','승인 없는 실행 차단, 중복 실행 방지, 실패 기록 확인'],
    ['5 고객 피드백으로 개선','판매·지원 데이터를 기획과 연구 우선순위에 반영','고객 문제·개선 과제·변경 결과의 연결 확인']])
    +p('구체적인 일정·인원·월 예산은 이 문서에서 새로 확정하지 않습니다. 첫 시범 과제는 합성 데이터로 만든 소규모 내부 산출물을 권장하며, 연기된 기존 제품의 출시 검증 일정을 자동으로 앞당기지 않습니다.')
    +'<h3>초기 관리 지표</h3>'+table(['관점','측정할 값'],[
        ['납기','명세 확정부터 검수 통과까지 걸린 시간, 승인 대기 시간'],
        ['품질','검수 반려 사유, 출시 후 결함, 재작업 시간'],
        ['연구','실험 재현 여부, 적용·보류 근거, 제품 인계 결과'],
        ['사업','상품별 매출·직접 비용·지원 시간, 문의와 구매 전환'],
        ['운영','근거 없는 완료 건수, 누락된 인계·실행 기록']])
    +p('목표 수치는 첫 운영 결과를 측정한 후 설정합니다. 모델 응답량이나 실행 횟수만으로 팀 성과를 판단하지 않습니다.'))

section(13,'시범 과제와 결정 사항',
    '<h3>내부 시범 과제 예시</h3>'+p('합성 주문 데이터의 품질 점검 보고서를 내부 시범 과제로 사용합니다. 기획팀이 탐지할 오류와 완료 기준을 정하고, 연구팀이 새로운 탐지 방법이 필요한지 확인합니다. 개발팀이 검사와 보고서 생성을 구현하고, 검수팀은 독립 기대값으로 정상·오류 사례를 확인합니다. 대표가 결과를 검토한 뒤 마케팅팀이 소개 초안을 준비하고 운영팀이 모든 기록을 연결합니다. 외부 게시와 실제 고객 데이터 사용은 포함하지 않습니다.')
    +'<h3>대표가 다음에 확정할 항목</h3>'+table(['결정 항목','이 문서의 제안'],[
        ['조직 기준','대표 1명과 여섯 기능팀의 책임을 운영 기준으로 채택'],
        ['첫 시범 과제','합성 데이터 기반 내부 과제 1건으로 전체 흐름 검증'],
        ['업무 정본','작업별 명세·상태·산출물·증거의 정본 위치 지정'],
        ['가용 자원','주간 대표 투입 시간, 연구 한도, 도구 비용 상한 결정'],
        ['구현 착수','설계 검토 후 별도 작업 명세로 도구 연결·자동화 구현 시작']])
    +'<h3>참조 기준</h3>'+p('조직과 여섯 팀의 역할은 2026년 9월 20일 본 대화에서 논의한 구성을 정리했습니다. 운영 경계는 저장소의 AGENTS.md, docs/architecture.md, docs/ai-workflow.md, docs/security.md, docs/runbook.md를 기준으로 했습니다. 사업 단계는 PROJECT_STATUS.md와 현재 사용자 지침을 참고했습니다.')
    +p('폐기된 AI_WORKFORCE_ARCHITECTURE.md의 초기 장비별 업무 분담은 현재 구현 기준으로 사용하지 않습니다. 이 기획서는 기존 운영 정책을 자동으로 변경하지 않습니다. 회사 조직 설계, 기존 문서에 명시된 절차, 실제 실행으로 확인된 상태를 구분해 관리합니다.'))

css='''*{box-sizing:border-box}body{margin:0;background:#e9edf1;color:#182b3a;font-family:"Malgun Gothic",sans-serif;font-size:15px;line-height:1.75}nav{position:sticky;top:0;background:#142d42;color:white;padding:13px 24px;z-index:3;display:flex;gap:22px;align-items:center}nav a{color:#e2eaf1;text-decoration:none;font-size:13px}main{max-width:1040px;margin:28px auto}section{background:white;padding:48px 58px;margin:24px 0;box-shadow:0 4px 20px #20354b12;scroll-margin-top:65px}h1{font-size:33px;color:#000;line-height:1.4;margin:22px 0}h2{font-size:25px;color:#000;margin:10px 0 22px}h3{font-size:18px;color:#000;margin:25px 0 8px}.kicker{font-size:11px;letter-spacing:1.5px;color:#516c82}.meta{color:#617589;font-size:13px;margin:15px 0 25px}.callout{background:#e8f0f7;border-left:4px solid #355e7d;padding:17px;margin:24px 0;font-weight:bold}table{border-collapse:collapse;width:100%;font-size:13px;margin:20px 0}th{background:#e7eef4;text-align:left;font-weight:700;color:#172d40}td,th{padding:12px 14px;border:1px solid #d8e0e7;vertical-align:top}td:first-child{width:20%;font-weight:600}svg{width:100%;height:auto;display:block;margin:18px 0 22px}.node{font-family:"Malgun Gothic",sans-serif;font-size:19px;fill:#172d40}.edge{font-family:"Malgun Gothic",sans-serif;font-size:16px;fill:#435d73;paint-order:stroke;stroke:white;stroke-width:5px;stroke-linejoin:round}footer{text-align:center;padding:25px;color:#617589;font-size:12px}@page{size:A4;margin:14mm 14mm} @media print{body{background:white;font-size:10pt;line-height:1.65}nav,footer{display:none}main{margin:0;max-width:none}section{padding:0;margin:0;box-shadow:none;break-before:page}section:first-child{break-before:auto}h1{font-size:25pt}h2{font-size:19pt}h3{font-size:13pt}table{font-size:9pt}td,th{padding:8px 9px}svg{max-height:115mm}tr{break-inside:avoid}h2,h3{break-after:avoid}p{orphans:3;widows:3}.kicker{font-size:8pt}.callout{padding:12px;margin:16px 0}}@media(max-width:700px){section{padding:25px 20px}nav{position:static;flex-wrap:wrap}h1{font-size:26px}table{font-size:12px}td,th{padding:8px}}'''
html='<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AleFrontier 조직 및 운영 기획서</title><style>'+css+'</style></head><body><nav><b>AleFrontier</b><a href="#s2">조직도</a><a href="#s3">구조도</a><a href="#s4">전체 흐름</a><a href="#s5">팀별 흐름</a><a href="#s12">구축 계획</a></nav><main>'+''.join(sections)+'</main><footer>AleFrontier · 2026.09.20 · 조직 및 운영 기획</footer></body></html>'
OUT.write_text(html,encoding='utf-8')
print(json.dumps({'output':str(OUT),'sections':len(sections),'diagrams':html.count('<svg'),'tables':html.count('<table>')},ensure_ascii=False))
