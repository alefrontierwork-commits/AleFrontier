from pathlib import Path
from html import escape
import json
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

root=Path(__file__).parent
pages=[
[
('label','민트로켓 반쵸 더 셰프 시스템 및 콘텐츠 기획 지원'),
('title','안성찬 경력기술서'),
('lead','콘텐츠의 설계 의도를 문서와 데이터로 구체화하고,\nUnity에서 구현 상태와 플레이 흐름을 검증해 온 기획자입니다.'),
('h','경력 요약'),
('bold','KATKIT  |  2021.03–2026.03  |  게임 기획 경력 5년'),
('p','모바일 MMORPG 기획팀에서 레벨 디자인을 담당했습니다. 개발·통합·테스트·폴리싱 단계에 참여했으며, 클로즈 베타 직전까지 필드·던전·거점의 설계, Unity 에디터 배치, 데이터 연결과 빌드 검수를 수행했습니다.'),
('h','직접 담당한 범위'),
('p','공간의 목적과 이동·전투·기능 배치 조건을 기획서와 FBX 블록아웃으로 정리했습니다. Excel의 월드·맵·포털·스폰·퀘스트·날씨·사운드 데이터를 입력하고, 에디터와 빌드의 반영 상태를 대조했습니다.'),
('p','개발·아트·사운드 담당자에게 제작 조건을 전달하고, 요청 항목과 구현 결과를 비교해 후속 수정을 관리했습니다. 최종 배경 리소스와 이펙트 제작은 아트, 기능 구현은 개발 담당자와 협업했습니다.'),
('h','제작 범위와 완료 기준'),
('bold','5개 지역 필드  ·  약 40개 던전 레벨 단위  ·  33개 필드 배틀맵 스폰 수정'),
('small','약 40개는 던전명 수가 아니라 층·구역·세부 맵 단위의 제작 범위를 합산한 수치입니다.'),
('p','콘셉트와 동선 정리 → 블록아웃 → 제작 요구사항 → 포털·스폰 연결 → 빌드 검증 순서로 작업했습니다. 입출구, 이동과 충돌, 몬스터 위치, 미니맵·내비메시를 확인하고 수정 후 같은 진행 구간을 다시 점검했습니다.'),
('h','대표 사례  산악 던전 설계와 구현 연결'),
('p','입구부터 탐색·전투·출구로 이어지는 흐름을 기준으로 구역별 규모와 시야 전환, 오브젝트 배치 여유를 설계했습니다. 직접 제작한 FBX 목업으로 동선과 공간 조건을 전달하고, 완성 리소스 반영 후 포털 연결과 이동 가능 범위, 몬스터 스폰을 빌드에서 확인했습니다.'),
('small','주요 산출물  필드·던전 기획서, Unity 목업, FBX 블록아웃, Excel 데이터, 제작 요청 및 검수 기록')
],
[
('label','회사 협업 경력  |  KATKIT  |  Unity 기반 모바일 MMORPG'),
('title','데이터 연결과 협업 사례'),
('h','퀘스트를 수락부터 완료까지 연결하고 검증'),
('bold','판단 기준  데이터와 노드가 맞아도 실제 공간에서 진행되는지 확인'),
('p','선행 퀘스트, 시작·종료 NPC, 목표 유형, 대화·텍스트 키, 보상 코드의 대응 관계를 확인했습니다. 사내 퀘스트 노드 도구에서 조건·시퀀스·대화 액션·종료 흐름을 연결하고, Excel 데이터와 NPC 위치를 함께 점검했습니다.'),
('p','코드 불일치, 선행 조건 누락, NPC 위치 문제, 종료 노드 누락을 점검 항목으로 삼았습니다. 빌드에서는 수락부터 대화, 목표 수행, 보상과 완료까지 직접 진행해 정상 흐름을 확인했습니다.'),
('small','산출물  퀘스트 노드 구성, 데이터 대응 항목, NPC·공간 위치 확인 및 진행 테스트 기록'),
('h','상업 거점의 문제를 구역별 제작 항목으로 정리'),
('bold','판단 기준  기존 공간을 활용하면서 기능 접근과 구역 역할을 명확히'),
('p','어두운 인상, 분산된 기능 NPC, 반복 오브젝트, 불명확한 구역 역할을 진단했습니다. 중앙을 기준으로 4개 구역을 나누고 건물·NPC·프랍·연출의 변경 사항을 삭제·이동·추가 항목으로 구체화했습니다.'),
('p','리소스 재사용·베리에이션·신규 제작을 구분해 아트 요청을 정리하고, 기능 위치와 검수 조건을 작성했습니다. 요청 항목을 실제 구현 화면과 대조해 누락, 위치, 가독성 문제를 후속 수정 항목으로 관리했습니다.'),
('small','산출물  구역별 진단과 배치안, 리소스·애니메이션 요청, 변경 이력, 구현 결과 검수'),
('h','직군별 요청과 빌드 확인 방식'),
('p','개발에는 포털·스폰·퀘스트·미니맵·내비메시의 기능 조건과 문제 재현 절차를 전달했습니다. 아트에는 배치·가독성·연출 요구를, 사운드에는 BGM·환경음의 적용 위치와 조건을 정리하고 반영 결과를 확인했습니다.'),
('p','문서의 요구사항, 에디터와 데이터의 설정값, 빌드의 실제 동작을 함께 대조하는 방식으로 작업했습니다. 여러 직군의 변경 사항이 같은 콘텐츠 진행 흐름 안에서 작동하는지를 완료 기준으로 삼았습니다.')
],
[
('label','별도 개인 프로젝트  |  HTML 기반 웹 브라우저 게임'),
('title','개인 프로젝트와 기획 판단'),
('lead','Bob’s Steak House'),
('p','해커톤 제출용으로 만든 개인 요리·식당 운영 프로젝트입니다. HTML 기반 웹 게임으로 Phaser·TypeScript를 사용했으며, 코드와 이미지 제작에는 AI 보조를 활용했습니다. 식당 콘셉트, 재료 획득 과정, 행동 제한, 손님 구도, 재료 품질과 만족도 연결을 직접 결정했습니다.'),
('h','셰프의 재료 획득을 플레이 과정으로 구성'),
('p','좋은 식당을 운영하는 셰프는 좋은 재료를 직접 찾는다는 관점에서, 재료를 확보하는 과정도 플레이에 담고자 했습니다. 탐험과 재료 획득이 식당 운영으로 이어지는 구조를 기획했습니다.'),
('h','한정된 영업 준비와 손님을 대접하는 구도'),
('p','하루에 준비한 한정된 재료로 손님을 대접하는 고급 식당의 느낌을 목표로 행동 횟수를 제한했습니다. 준비 단계에서 확보할 재료를 선택하도록 하고, 손님이 정면에 보이는 화면 구도를 같은 콘셉트에 맞춰 결정했습니다.'),
('h','재료 관리와 손님 만족도의 연결'),
('p','재료 관리도 식당 운영의 중요한 부분이라고 보아, 재료 품질을 크게 3단계로 나누고 좋은 상태의 재료가 손님 만족도를 높이도록 설정했습니다. 재료를 획득하는 것뿐 아니라 어떤 상태의 재료를 사용할지 판단하게 하려는 의도입니다.'),
('small','설계 의도와 실제 플레이 효과는 구분합니다. 행동 제한이 준비 순서의 선택으로 이어지는지, 품질 차이가 재료 선택에 반영되는지는 추가 플레이테스트의 확인 항목입니다.'),
('h','지원 직무에 연결되는 경험'),
('p','회사에서는 콘텐츠를 문서·데이터·Unity 배치로 연결하고 여러 직군과 빌드를 검수했습니다. 개인 프로젝트에서는 요리와 식당 운영의 콘셉트를 행동 제약과 재료 관리 규칙으로 구체화했습니다. 이 경험을 바탕으로 시스템·콘텐츠의 요구사항과 데이터 조건을 정리하고, 프로토타입에서 실제 플레이 흐름을 반복 확인하는 업무에 기여하겠습니다.'),
('link','https://bobs-steak-house-seoul.aseongchan23.chatgpt.site/')
]
]

doc=Document()
s=doc.sections[0]; s.page_width=Mm(210); s.page_height=Mm(297)
s.top_margin=Mm(18); s.bottom_margin=Mm(17); s.left_margin=Mm(20); s.right_margin=Mm(20)
for name in ['Normal','Title','Heading 1']:
 st=doc.styles[name]; st.font.name='Malgun Gothic'; st._element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),'Malgun Gothic')
 st.font.color.rgb=RGBColor.from_string('172D36')
st=doc.styles['Normal']; st.font.size=Pt(10.5); st.paragraph_format.line_spacing=1.18; st.paragraph_format.space_after=Pt(7)
doc.styles['Title'].font.size=Pt(25); doc.styles['Title'].font.bold=True; doc.styles['Title'].font.color.rgb=RGBColor(0,0,0)
doc.styles['Title'].paragraph_format.space_after=Pt(15)
doc.styles['Heading 1'].font.size=Pt(13); doc.styles['Heading 1'].font.bold=True
doc.styles['Heading 1'].paragraph_format.space_before=Pt(12); doc.styles['Heading 1'].paragraph_format.space_after=Pt(6)
for i, page in enumerate(pages):
 if i: doc.add_page_break()
 for kind,txt in page:
  if kind=='link':
   p=doc.add_paragraph(); h=OxmlElement('w:hyperlink'); h.set(qn('r:id'),doc.part.relate_to(txt,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)); r=OxmlElement('w:r'); props=OxmlElement('w:rPr'); c=OxmlElement('w:color'); c.set(qn('w:val'),'17695C'); props.append(c); r.append(props); t=OxmlElement('w:t'); t.text='Bob’s Steak House 웹 플레이  |  '+txt; r.append(t); h.append(r); p._p.append(h); continue
  p=doc.add_paragraph(txt,style='Title' if kind=='title' else 'Heading 1' if kind=='h' else 'Normal')
  if kind in ['bold','lead']: p.runs[0].bold=True
  if kind=='lead': p.runs[0].font.size=Pt(12)
  if kind in ['label','small']:
   p.runs[0].font.size=Pt(9); p.runs[0].font.color.rgb=RGBColor.from_string('52676F')
  p.paragraph_format.widow_control=True
footer=s.footer.paragraphs[0]; footer.alignment=2
r=footer.add_run('안성찬 경력기술서  |  '); r.font.size=Pt(8)
f=OxmlElement('w:fldSimple'); f.set(qn('w:instr'),'PAGE'); footer._p.append(f)
for st in doc.styles:
 if st.type==1:
  props=st._element.get_or_add_rPr()
  fonts=props.find(qn('w:rFonts'))
  if fonts is None: fonts=OxmlElement('w:rFonts'); props.append(fonts)
  for key in list(fonts.attrib): del fonts.attrib[key]
  for key in ['ascii','hAnsi','eastAsia','cs']: fonts.set(qn('w:'+key),'맑은 고딕')
  for border in st._element.findall('.//'+qn('w:pBdr')): border.getparent().remove(border)
for p in list(doc.paragraphs)+list(s.footer.paragraphs):
 for r in p.runs:
  r.font.name='맑은 고딕'
  fonts=r._element.get_or_add_rPr().rFonts
  for key in list(fonts.attrib): del fonts.attrib[key]
  for key in ['ascii','hAnsi','eastAsia','cs']: fonts.set(qn('w:'+key),'맑은 고딕')
 for border in p._p.findall('.//'+qn('w:pBdr')): border.getparent().remove(border)
doc.core_properties.title='안성찬 민트로켓 경력기술서'; doc.core_properties.author='안성찬'
doc.save(root/'안성찬_민트로켓_경력기술서.docx')
(root/'content.json').write_text(json.dumps(pages,ensure_ascii=False,indent=2),encoding='utf-8')
css='''*{box-sizing:border-box}body{margin:0;background:#e5e9e8;font-family:"Malgun Gothic",sans-serif;color:#172d36}section{width:794px;height:1123px;background:white;padding:65px 76px;margin:20px auto;position:relative}p{font-size:14px;line-height:1.52;margin:0 0 11px}.title{font-size:32px;font-weight:700;color:black;margin:8px 0 21px}.label,.small{font-size:12px;color:#52676f}.h{font-size:17px;font-weight:700;margin:18px 0 8px}.lead{font-size:16px;font-weight:700}.bold{font-weight:700}a{font-size:12px;color:#17695c}.foot{position:absolute;bottom:37px;right:76px;font-size:11px;color:#52676f}'''
html=['<!doctype html><html lang="ko"><meta charset="utf-8"><title>안성찬 민트로켓 경력기술서</title><style>'+css+'</style>']
for i,page in enumerate(pages):
 html.append('<section data-document-role="page" data-label="경력기술서 '+str(i+1)+'">')
 for kind,txt in page:
  html.append('<a href="'+escape(txt)+'">Bob’s Steak House 웹 플레이</a>' if kind=='link' else '<p class="'+kind+'">'+escape(txt).replace('\n','<br>')+'</p>')
 html.append('<div class="foot">안성찬 경력기술서  |  '+str(i+1)+'</div></section>')
html.append('</html>'); (root/'career-canva.html').write_text(''.join(html),encoding='utf-8')
print('Created DOCX and Canva import HTML with 3 planned pages')
