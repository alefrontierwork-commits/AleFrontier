from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent
source = Document(ROOT.parent.parent / 'Git_portfolio/안성찬_토스증권_Data_Analyst_이력서_경력기술서_v3.docx')
contact = next(p.text for p in source.paragraphs if '@' in p.text)
doc = Document()
s = doc.sections[0]
s.page_width, s.page_height = Inches(8.5), Inches(11)
s.top_margin = s.bottom_margin = Inches(.65)
s.left_margin = s.right_margin = Inches(.75)
for name, size in [('Normal',11),('Title',25),('Subtitle',12),('Heading 1',15),('Heading 2',12)]:
    st=doc.styles[name]
    st.font.name='맑은 고딕'
    st.font.size=Pt(size)
    st.font.color.rgb=RGBColor(0,0,0)
    st.element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'맑은 고딕')
    st.paragraph_format.space_after=Pt(6)
    st.paragraph_format.line_spacing=1.15
for name in ['Heading 1','Heading 2']:
    doc.styles[name].paragraph_format.space_before=Pt(12)
    doc.styles[name].paragraph_format.keep_with_next=True
def p(text, style=None):
    x=doc.add_paragraph(text,style)
    x.paragraph_format.widow_control=True
    return x
def item(label,text):
    x=p('')
    x.add_run(label+'  ').bold=True
    x.add_run(text)
    return x
p('안성찬','Title')
p('에이블리 데이터 분석가 지원','Subtitle')
p(contact)
p('소개','Heading 1')
p('모바일 MMORPG 기획팀에서 5년간 사용자 동선과 콘텐츠 구조를 설계하고, Excel 데이터와 구현 결과를 대조하며 오류를 점검했습니다. 요구사항을 제작 단위와 검수 기준으로 구체화한 경험을 바탕으로 데이터 분석 직무에 지원합니다. 공개 커머스 데이터 프로젝트에서는 SQL·Python을 활용한 집계와 정제, 분석 결과의 해석 및 후속 검증 과제를 다루고 있습니다.')
p('분석 기술','Heading 1')
item('SQL','세션별 집계, 탐색 깊이 구간 분류, 카테고리별 비교 쿼리 작성')
item('Python','공개 거래 데이터 정제, 고객별 구매 특성 집계와 재구매 분석')
item('Excel','콘텐츠 데이터 및 수정 목록 관리, 데이터와 구현 결과 대조')
p('공개 데이터 분석 프로젝트','Heading 1')
p('고객 재구매 검토 우선순위 분석','Heading 2')
item('문제','CRM 검토 자원이 제한된 상황에서 어떤 고객군부터 살펴볼지 판단할 기준이 필요했습니다.')
item('분석','UCI Online Retail에서 취소 송장, 고객 ID 결측, 수량·가격이 0 이하인 행을 제외했습니다. 거래 397,884행과 고객 4,338명을 대상으로 최근 구매 시점, 주문 수, 매출 등 고객별 특성을 구성했습니다.')
item('결과와 활용','재구매 여부와 고객별 특성을 비교할 분석 기반을 마련했습니다. 구매 가능성 예측과 프로모션의 추가 효과를 구분하고, 실제 적용 전에는 미접촉 대조군을 둔 효과 검증이 필요하다고 정리했습니다.')
p('사용자 탐색 행동 분석','Heading 2')
item('문제','상품 탐색이 짧게 끝나는 세션의 규모와 카테고리별 탐색 차이를 파악하고자 했습니다.')
item('분석과 결과','UCI 클릭스트림 165,474건을 24,026세션으로 집계했습니다. 평균 클릭 수는 6.89회, 1회 클릭 세션은 21.0%였습니다. SQL·Node.js로 탐색 깊이와 카테고리별 차이를 요약했습니다.')
item('해석과 제안','구매 정보가 없어 짧은 탐색을 구매 실패로 단정하지 않았습니다. 구매 이벤트를 연결한 뒤 탐색 구조 변경의 효과를 검증하는 것을 후속 과제로 제안합니다.')

doc.add_page_break()
p('경력 및 학력','Title')
p('안성찬  데이터 분석가 지원','Subtitle')
p('경력','Heading 1')
p('캐럿  기획팀 레벨 디자이너','Heading 2')
p('2021.03 - 2026.03  |  모바일 MMORPG 개발·통합·테스트·폴리싱')
p('클로즈 베타 직전까지 콘텐츠 설계와 구현 검수를 담당했습니다. 라이브 서비스 지표 분석 경력과는 구분되는 게임 기획 실무입니다.')
item('담당 범위','5개 지역 필드와 층·구역·세부 맵 기준 약 40개 던전 레벨의 동선 및 공간을 설계했습니다. 필드 배틀맵 33개의 스폰 수정과 관련 데이터를 다뤘습니다.')
p('공간 문제를 제작 과제로 구체화','Heading 2')
item('문제 정의','상업 거점의 어두운 인상과 기능 분산을 동선, 가독성, 기능 배치 관점에서 구분했습니다.')
item('실행','공간을 4개 구역으로 나누고 삭제·이동·추가 항목을 정리했습니다. 재사용·수정·신규 제작 범위와 검수 기준을 개발·아트 등 담당 직군에 전달했습니다.')
item('검증','Unity 배치와 빌드에서 동선 및 기능 연결을 확인하고, 반영되지 않은 항목은 후속 수정 요청으로 이어갔습니다.')
p('연결 데이터와 사용자 진행 흐름 검수','Heading 2')
item('문제 정의','퀘스트 조건, NPC, 대화 키, 보상, 종료 노드의 연결이 어긋나면 진행 오류가 발생할 수 있었습니다.')
item('실행과 검증','Excel 데이터와 Unity 설정을 대조하고 수락부터 완료까지 빌드에서 점검했습니다. 포털·스폰·충돌·이동·표시 오류를 구분해 관련 직군과 수정 사항을 조율했습니다.')
p('이포커스  산업부 기자','Heading 2')
p('2020.09 - 2021.02')
p('이해관계자 인터뷰와 사실관계 교차 확인을 통해 복잡한 산업 정보를 기사로 구조화하고, 마감 내 전달했습니다.')
p('학력','Heading 1')
p('한국방송통신대학교  컴퓨터과학 전공 · 통계·데이터과학 복수전공\n졸업 예정')
p('서인천고등학교 졸업')
doc.core_properties.author='안성찬'
doc.core_properties.title='안성찬 에이블리 데이터 분석가 이력서'
doc.core_properties.subject='데이터 분석가 지원 이력서'
out=ROOT/'안성찬_에이블리_데이터분석가_이력서.docx'
doc.save(out)
assert len(doc.tables)==0
assert all((r.font.size is None or r.font.size.pt>=11) for x in doc.paragraphs for r in x.runs)
print(out)
