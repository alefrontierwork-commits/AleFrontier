from pathlib import Path
import base64
import html
import json
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
OUT = Path('C:/AleFrontier/output/pdf')
OUT.mkdir(parents=True, exist_ok=True)
PDF = OUT / 'Ahn_Seongchan_Unity_Portfolio.pdf'
HTML = ROOT / 'Ahn_Seongchan_Unity_Portfolio.html'
REPO = 'https://github.com/RaphaelAhn/NexonPortfolio'
COMMIT = '7dbe53104ca9bbd7b4233d743f3d63f0a5797f93'
BASE = REPO + '/blob/' + COMMIT + '/'
SHOT = ROOT.parent / 'github-release/Media/screenshot.png'
W, H = 595.276, 841.89
INK, BLUE, MUTED, RULE, PALE = '#192735', '#245BC1', '#5B6877', '#DCE3EB', '#F2F5F9'
pdfmetrics.registerFont(TTFont('Malgun', 'C:/Windows/Fonts/malgun.ttf'))
pdfmetrics.registerFont(TTFont('MalgunBold', 'C:/Windows/Fonts/malgunbd.ttf'))
pdfmetrics.registerFontFamily('Malgun', normal='Malgun', bold='MalgunBold')
c = canvas.Canvas(str(PDF), pagesize=(W, H))
c.setTitle('안성찬 | Unity C# 게임 프로그래밍 학습 포트폴리오')
c.setAuthor('안성찬')
c.setSubject('NexonPortfolio 구현 기능, 기여 범위, 검증 근거')
pages, elements = [], []
positions = []

def box(x, top, w, h, color=PALE):
    c.setFillColor(HexColor(color))
    c.rect(x, H-top-h, w, h, fill=1, stroke=0)
    elements.append(f'<div style="position:absolute;left:{x}pt;top:{top}pt;width:{w}pt;height:{h}pt;background:{color}"></div>')

def text(s, x, top, w, size=10.5, color=INK, bold=False, leading=None):
    style = ParagraphStyle('p', fontName='MalgunBold' if bold else 'Malgun', fontSize=size,
        leading=leading or size*1.52, textColor=HexColor(color), wordWrap='CJK', spaceAfter=0)
    p = Paragraph(s, style)
    _, ht = p.wrap(w, H)
    assert top + ht < H-30, (s[:35], top, ht)
    p.drawOn(c, x, H-top-ht)
    elements.append(f'<div style="position:absolute;left:{x}pt;top:{top}pt;width:{w}pt;font-size:{size}pt;line-height:{style.leading}pt;color:{color};font-weight:{700 if bold else 400}">{s}</div>')
    positions.append({'page':len(pages)+1,'text':s,'top':top,'bottom':top+ht})
    return ht

def rule(top):
    box(48, top, W-96, .65, RULE)

def link(label, url, x, top, w=490, size=9):
    return text(f'<a href="{url}" color="{BLUE}">{label}</a>', x, top, w, size, BLUE)

def header(section, n):
    text('AHN SEONGCHAN  /  GAME PROGRAMMING',48,30,420,8, MUTED, True)
    text(section,48,68,490,10,BLUE,True)
    rule(784)
    text('안성찬 · NexonPortfolio · 개인 학습 프로젝트',48,795,430,8,MUTED)
    text(f'{n} / 3',505,795,50,8,MUTED)

def end_page():
    pages.append(''.join(elements))
    elements.clear()
    c.showPage()

def label_body(label, body, top):
    text(label,48,top,85,10,BLUE,True)
    return text(body,142,top,405,10.5)

header('01  /  PROJECT & ROLE',1)
text('기획 규칙을 코드로 연결하는<br/>Unity 2D 미니 프로젝트',48,94,499,25,bold=True,leading=34)
text('안성찬  |  NexonPortfolio',48,177,490,12,BLUE,True)
text('레벨디자인 업무에서 다루던 배치와 게임 데이터의 흐름을 바탕으로,<br/>이동·습득·스폰·전투를 직접 코드로 연결하며 C#과 Unity를 학습했습니다.',48,203,499,11)
box(48,251,499,59)
text('Unity 2022.3.62f2  ·  C#  ·  2D Physics  ·  TextMeshPro',62,263,470,10.5,bold=True)
text('개인 학습 프로젝트 / 이동 → 아이템 습득 → 몬스터 생성 → 근접 공격',62,285,470,9.5,MUTED)
c.drawImage(str(SHOT),48,H-329-280.69,width=499,height=280.69)
b64=base64.b64encode(SHOT.read_bytes()).decode()
elements.append(f'<img src="data:image/png;base64,{b64}" style="position:absolute;left:48pt;top:329pt;width:499pt;height:280.69pt"/>')
text('실제 Unity 화면: 아이템 습득 후 Potion 1 표시. 자동 시연 캡처이며 입력은 스크립트로 재현했습니다.',48,619,499,8.5,MUTED)
label_body('담당 범위','개인 학습 코드와 씬 구성: 이동, 아이템 수량 관리, UI 표시, 스폰, HP·공격 처리. 최종 수정·검증 도구의 AI 활용 범위는 3쪽에 구분했습니다.',652)
link('공개 GitHub  ·  github.com/RaphaelAhn/NexonPortfolio',REPO,48,722,size=10)
text('주요 소스, README, 12초 자동 시연 GIF, 자동 검증 결과를 함께 공개했습니다.',48,744,499,9,MUTED)
end_page()

header('02  /  IMPLEMENTATION',2)
text('작은 기능을 데이터와 이벤트로 연결',48,97,499,22,bold=True)
text('공통 처리는 재사용하고, 기능별 책임은 파일 단위로 나누어 학습했습니다.',48,134,499,10.5,MUTED)
rule(165)
text('01  습득 → 수량 저장 → UI 표시',48,182,499,13,BLUE,True)
text('Item.OnTriggerEnter2D → Inventory.AddItem → InventoryUI.Update',48,211,499,9.3,bold=True)
text('Player 태그를 확인한 뒤 아이템을 수량 사전에 추가하고 씬에서 제거합니다. 같은 이름은 수량을 누적하고, 빈 이름은 무시합니다. UI는 현재 사전을 읽어 텍스트로 표시합니다.',48,236,499,10.5)
box(48,294,499,112)
code='''if (items.ContainsKey(name))
{
    items[name]++;
}
else
{
    items[name] = 1;
}'''
c.setFont('Courier',9)
c.setFillColor(HexColor(INK))
for i,line in enumerate(code.splitlines()): c.drawString(62,H-312-i*11,line)
elements.append(f'<pre style="position:absolute;left:62pt;top:301pt;margin:0;font:9pt/11pt monospace;color:{INK}">{html.escape(code)}</pre>')
link('소스 확인: Inventory.cs',BASE+'Assets/Scripts/Inventory.cs',48,417)
rule(444)
text('02  생성 규칙을 Inspector 값으로 분리',48,461,499,13,BLUE,True)
text('MonsterSpawner는 코루틴으로 대기한 뒤 Random.Range로 위치를 정하고 프리팹을 생성합니다. 기본값은 3초 간격, X ±6 / Y ±3입니다. 생성 간격과 위치 범위를 코드 흐름과 분리해 확인할 수 있습니다.',48,491,499,10.5)
link('소스 확인: MonsterSpawner.cs',BASE+'Assets/Scripts/MonsterSpawner.cs',48,549)
rule(576)
text('03  공통 HP 처리와 객체별 동작 구분',48,592,499,13,BLUE,True)
text('Entity가 HP 감소와 사망 처리를 제공하고 Player·Monster가 상속합니다. Player는 OverlapCircleAll로 주변 콜라이더를 조회해 몬스터 한 마리를 공격합니다. 공격력 20, 몬스터 프리팹 HP 30으로 두 번 공격 시 처치됩니다.',48,622,499,10.5)
link('소스 확인: Entity.cs',BASE+'Assets/Scripts/Entity.cs',48,694,235)
link('소스 확인: Player.cs',BASE+'Assets/Scripts/Player.cs',305,694,242)
text('구현 한계: 매 프레임 UI 갱신, 스폰 수 상한 미설정. 저장·불러오기, 추적 AI, 재시작 UI는 구현 범위에 포함하지 않았습니다.',48,730,499,9,MUTED)
end_page()

header('03  /  VERIFICATION & CONTRIBUTION',3)
text('실행 결과로 확인하고, 검증 범위를 구분',48,97,499,21,bold=True)
box(48,143,499,58)
text('11 PASS / 0 FAIL',62,155,230,18,BLUE,True)
text('Unity Play Mode 자동 검사<br/>2026-09-05 · 격리한 프로젝트 복사본',300,157,230,9.5,MUTED)
rows=[('씬·이동','필수 컴포넌트 존재, 스포너 활성 상태, 이동 경계 제한'),('습득·UI','물리 Trigger로 습득·제거, TMP 표시, 중복 수량·빈 이름 처리'),('스폰·전투','새 몬스터 수 증가, 위치 범위, 접촉 피해, 공격 피해, 처치')]
for i,(a,b) in enumerate(rows):
    top=218+i*35
    text(a,48,top,83,10,BLUE,True)
    text(b,142,top,405,9.5)
link('실행 기록: Verification/results.txt',BASE+'Verification/results.txt',48,328)
text('공격은 리플렉션으로 호출했습니다. 자동 시연 역시 이동·공격을 스크립트로 재현했습니다. 실제 키보드 입력을 통한 전체 플레이와 별도 Player 빌드는 미검증입니다.',48,351,499,9.5,MUTED)
rule(402)
text('최종 점검에서 발견한 문제와 반영',48,418,499,13,BLUE,True)
text('<b>스폰 중단:</b> 프리팹 null 조건이 반대로 되어 있고 씬 스포너가 비활성화된 상태를 확인했습니다. 조건 수정과 컴포넌트 활성화 후 새 몬스터 수가 증가하는지 검사했습니다.',48,447,499,10)
text('<b>검사 보강:</b> 기존 배치 몬스터의 존재를 생성 성공으로 오인하지 않도록, 대기 전후 개체 수 증가를 검사 조건으로 사용했습니다.',48,501,499,10)
rule(549)
text('기여와 도구 활용',48,565,499,13,BLUE,True)
text('<b>개인 학습 범위:</b> 이동·습득·인벤토리·스폰·전투 코드와 씬을 구성하며 Dictionary, 코루틴, 상속·재정의를 적용했습니다.',48,594,499,10)
text('<b>Codex 활용:</b> 최종 스폰 조건 수정, 씬 스포너 활성화, 불필요한 Editor 참조 제거, 자동 검증·시연 도구, README 및 본 문서 정리에 활용했습니다. 위 개선을 독립적으로 수행한 성과로 표기하지 않습니다.',48,637,499,10)
link('저장소 및 재현 안내',REPO,48,707,230,10)
link('자동 시연 GIF',BASE+'Media/automated-demo.gif',305,707,242,10)
text('확인 기준: 공개 저장소 커밋 7dbe531. 링크를 눌러 해당 소스와 실행 근거를 확인할 수 있습니다.',48,739,499,8.7,MUTED)
end_page()
c.save()
HTML.write_text('<!doctype html><html lang="ko"><meta charset="utf-8"><title>안성찬 Unity 포트폴리오</title><style>body{margin:0;background:#eee;font-family:"Malgun Gothic",sans-serif}section{position:relative;background:white;overflow:hidden;margin:16px auto;page-break-after:always}a{color:'+BLUE+';text-decoration:none}@page{size:A4;margin:0}@media print{body{background:white}section{margin:0}}</style>'+''.join(f'<section data-document-role="page" data-label="Portfolio {i+1}" style="width:{W}pt;height:{H}pt">{s}</section>' for i,s in enumerate(pages))+'</html>',encoding='utf-8')
r=PdfReader(PDF)
assert len(r.pages)==3
alltext='\n'.join(p.extract_text() for p in r.pages)
assert all(x in alltext for x in ['안성찬','NexonPortfolio','Codex','11 PASS / 0 FAIL','미검증'])
links=[]
for p in r.pages:
    for a in p.get('/Annots',[]):
        action=a.get_object().get('/A',{})
        if '/URI' in action: links.append(str(action['/URI']))
assert len(links)>=8 and REPO in links
assert PDF.stat().st_size<100_000_000
qa={'pages':len(r.pages),'bytes':PDF.stat().st_size,'link_count':len(links),'links':links,'text_extraction':'PASS','layout_render_review':'PENDING'}
(ROOT/'qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'pdf':str(PDF),'html':str(HTML),**qa},ensure_ascii=False))
