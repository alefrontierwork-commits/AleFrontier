"""최종수정본 보강: 상호작용 오브젝트 장·거상M 데이터 운영 장 추가, 5번 지도 번호 줄바꿈 수정, 반복 한계 고지 축약."""
import copy, sys
from pptx import Presentation
from pptx.util import Inches, Pt

SRC, OUT = sys.argv[1], sys.argv[2]
prs = Presentation(SRC)
S = list(prs.slides)

def find(slide, startswith):
    return next(sh for sh in slide.shapes if sh.has_text_frame and sh.text_frame.text.startswith(startswith))

def set_text(tf, lines):
    """첫 문단·첫 런 서식을 유지하며 여러 줄로 교체."""
    lines = lines if isinstance(lines, list) else [lines]
    p0 = tf.paragraphs[0]
    r0 = p0.runs[0]._r if p0.runs else None
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)
    for r in list(p0.runs)[1:]:
        r._r.getparent().remove(r._r)
    for br in p0._p.findall('{http://schemas.openxmlformats.org/drawingml/2006/main}br'):
        p0._p.remove(br)
    p0.runs[0].text = lines[0]
    for line in lines[1:]:
        np_ = copy.deepcopy(p0._p); tf._txBody.append(np_)
        tf.paragraphs[-1].runs[0].text = line

def clone(slide):
    new = prs.slides.add_slide(slide.slide_layout)
    for ph in list(new.placeholders):
        ph._element.getparent().remove(ph._element)
    for el in slide.shapes._spTree.iterchildren():
        if el.tag.endswith(('}sp', '}graphicFrame', '}grpSp', '}cxnSp', '}pic')):
            new.shapes._spTree.append(copy.deepcopy(el))
    bg = slide._element.find('{http://schemas.openxmlformats.org/presentationml/2006/main}cSld/{http://schemas.openxmlformats.org/presentationml/2006/main}bg')
    if bg is not None:
        new._element.cSld.insert(0, copy.deepcopy(bg))
    return new

def table(slide):
    return next(sh for sh in slide.shapes if sh.has_table).table

def trim_rows(tbl, keep):
    for tr in list(tbl._tbl.tr_lst)[keep:]:
        tbl._tbl.remove(tr)

# ---------- 새 장 A: 상호작용 오브젝트 (10번 복제) ----------
A = clone(S[9])
set_text(find(A, 'CASE 02').text_frame, 'CASE 02 · RUINED RELAY / 상호작용 오브젝트')
set_text(find(A, '조건·동작').text_frame, '문·장치·상자를 같은 데이터 구조로 정의합니다')
set_text(find(A, '설명용 개인').text_frame, '설명용 개인 설계 예시 · 보급 상자는 이 미션에 더하는 설계 제안입니다.')
t = table(A); trim_rows(t, 5)
rows = [('오브젝트', '상태값', '상호작용 조건', '이벤트 · 예외'),
        ('장치  RELAY_01', 'Locked → Ready → Activating ⇄ Paused → Done', 'Phase = DeviceReady · 홀드 1회', '30%·70% 증원 예약 / 연타는 무시'),
        ('문  EXIT_GATE', 'Closed → Opening → Open', 'Phase = Cleared (자동)', '출구 경로 활성 / 개방 중 끼임은 통과 허용'),
        ('상자  SUPPLY_CRATE', 'Sealed → Open → Empty', '웨이브 B 예고 시작 시 잠금 해제', '탄약·회복 1회 지급 / 협동은 인원별 1회'),
        ('공통 필드', 'ObjectID · State', 'Condition · OnInteract', 'OnStateChanged · 예외 규칙')]
for r, vals in enumerate(rows):
    for c, v in enumerate(vals):
        set_text(t.cell(r, c).text_frame, v)
set_text(find(A, '웨이브 B').text_frame, '상자 · JSON 예시')
set_text(find(A, '{ "id"').text_frame, ['{ "id": "SUPPLY_CRATE_01", "state": "Sealed",',
                                          '  "unlockOn": "EV_140.cue", "grant": ["Ammo", "Heal"],',
                                          '  "perPlayer": true, "placement": "WEST_RUBBLE" }'])
set_text(find(A, '데이터를 읽는').text_frame, '배치 의도')
set_text(find(A, '언제 발동').text_frame, ['상자는 동쪽 증원의 반대편 잔해 뒤에 둡니다.',
                                           '웨이브 B 직전에 열려, 보급을 챙길지',
                                           '방어 위치를 지킬지 선택하게 합니다.'])

# ---------- 새 장 B: 거상M 데이터 운영 (12번 복제) ----------
B = clone(S[11])
set_text(find(B, 'CASE 03').text_frame, 'CASE 03 · 실무 경험 / 데이터 운영')
set_text(find(B, '거상M:').text_frame, '거상M: 스폰·포탈·퀘스트를 테이블과 JSON으로 운영했습니다')
set_text(find(B, '수락 →').text_frame, 'Unity 씬 배치 → 맵별 스폰 JSON → 엑셀 테이블 → XML 변환 → 빌드 대조')
t = table(B)
rows = [('데이터', '다룬 내용', '공고 업무와의 연결'),
        ('스폰 JSON', ['맵별 몬스터·포탈·전투·날씨 스폰', '위치·반경·트리거 타입'], '몬스터 스폰 연출 · 웨이브 기믹'),
        ('엑셀 → XML', ['맵·포탈·월드맵·마을·퀘스트·NPC·대사', '클라이언트·서버 구분 열'], '엑셀 테이블 기반 콘텐츠 데이터 작성·운영'),
        ('Unity 씬', ['몬스터·NPC·포탈 배치', '데이터 값과 실제 위치 대조'], '배경 아트 위의 레벨 설계')]
for r, vals in enumerate(rows):
    for c, v in enumerate(vals):
        set_text(t.cell(r, c).text_frame, v)
set_text(find(B, '입력 완료에서').text_frame, '데이터로 진행 흐름을 구성한 경험을 Ruined Relay의 이벤트·오브젝트 명세로 옮겼습니다.')
set_text(find(B, '기존 포트폴리오').text_frame, '설명용 정리입니다. 사내 데이터·도구 화면·내부 명칭은 포함하지 않았습니다.')

# ---------- 기존 장 수정 ----------
t2 = table(S[1])
set_text(t2.cell(3, 2).text_frame, ['스폰 JSON·엑셀 테이블 운영', '퀘스트 수락→완료 검증 · 음성 적용'])
set_text(t2.cell(2, 2).text_frame, ['전투 배치도 / 상태 전이', '이벤트·오브젝트 테이블·JSON 설계안'])
# 5번 지도: 범례 상자 제거(하단 캡션으로 이동), 번호를 각 원 중심에 맞춤
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
s5 = S[4]
legend = next(sh for sh in s5.shapes if sh.has_text_frame and sh.text_frame.text.startswith('번호: 거점 ID') and sh.top < Inches(6.2))
legend._element.getparent().remove(legend._element)
shapes = list(s5.shapes)
circles = [sh for sh in shapes if not (sh.has_text_frame and sh.text_frame.text.strip()) and Inches(.28) < sh.width < Inches(.34) and abs(sh.width - sh.height) < Inches(.02)]
for sh in shapes:
    if sh.has_text_frame and sh.text_frame.text.strip().isdigit() and len(sh.text_frame.text.strip()) == 2 and sh.width < Inches(.35):
        cx, cy = sh.left + sh.width / 2, sh.top + sh.height / 2
        c = min(circles, key=lambda k: (k.left + k.width / 2 - cx) ** 2 + (k.top + k.height / 2 - cy) ** 2)
        tf = sh.text_frame; tf.word_wrap = False; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'):
            setattr(tf, m, 0)
        sh.left, sh.top, sh.width, sh.height = c.left - Inches(.06), c.top, c.width + Inches(.12), c.height
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
        for r in tf.paragraphs[0].runs:
            r.font.size = Pt(9)
footers = {2: '플레이 규칙 설계 · 구현 범위는 06·12장에 정리했습니다.',
           3: 'AI 생성 콘셉트 이미지 · 색 영역은 세력 범위 설명용입니다.',
           4: '번호: 거점 ID · 주황 테두리: 관문 후보 · UE 맵 배치 데이터(20개 거점 좌표) 기반 개략도',
           5: '실제 UE 5.7 캡처 · 보행은 구역별 8초 표본',
           6: '독립 미션 블록 · 이미지는 Blender 렌더',
           7: 'Blender 렌더 위에 설계를 표시한 자료',
           8: '30초 방어 · 30/70% 증원은 초기 제안값',
           9: '설명용 개인 설계 예시'}
for i, txt in footers.items():
    sh = next(sh for sh in S[i].shapes if sh.has_text_frame and abs(sh.top - Inches(6.81)) < Inches(.05))
    set_text(sh.text_frame, txt)
# 5번 지도: 동쪽 01~05를 비대칭 조정 후 좌표로 이동 (서쪽 거점으로 축척 역산)
import json
L = json.load(open(r'C:\AleFrontier\outputs\openworld_lowpoly_20260928\layout.json', encoding='utf-8'))
site = {s_['id']: (s_['x'], s_['y']) for s_ in L['territory_sites']}
shapes = list(s5.shapes)
nums = [sh for sh in shapes if sh.has_text_frame and sh.text_frame.text.strip().isdigit() and len(sh.text_frame.text.strip()) == 2 and sh.width < Inches(.5)]
half = Inches(3.4)
def center(sh): return (sh.left + sh.width / 2, sh.top + sh.height / 2)
west = [(site['W' + n.text_frame.text.strip()], center(n)) for n in nums if n.left < half]
import statistics as st
xs = [w[0][0] for w in west]; ys = [w[0][1] for w in west]; px = [w[1][0] for w in west]; py = [w[1][1] for w in west]
def fit(u, v):
    mu, mv = st.mean(u), st.mean(v); k = sum((a - mu) * (b - mv) for a, b in zip(u, v)) / sum((a - mu) ** 2 for a in u); return k, mv - k * mu
kx, bx = fit(xs, px); ky, by = fit(ys, py)
# 동쪽 01·02 등 검증: 변경 안 한 동쪽 06~10은 이 축척으로 원래 자리와 가까워야 함
err = max(abs(kx * site['E' + n.text_frame.text.strip()][0] + bx - center(n)[0]) + abs(ky * site['E' + n.text_frame.text.strip()][1] + by - center(n)[1]) for n in nums if n.left >= half and n.text_frame.text.strip() in ('06','07','08','09','10'))
print('fit check east 06-10 max error (in):', round(err / 914400, 2))
for n in nums:
    if n.left < half or n.text_frame.text.strip() not in ('01','02','03','04','05'): continue
    ox, oy = center(n); tx, ty = site['E' + n.text_frame.text.strip()]; nx, ny = kx * tx + bx, ky * ty + by
    if n.text_frame.text.strip() == '01': nx, ny = nx - Inches(.12), ny + Inches(.14)   # 개략도 표시상 07과 겹침 회피
    group = [sh for sh in shapes if sh is n or (not (sh.has_text_frame and sh.text_frame.text.strip()) and sh.width < Inches(.45) and abs(center(sh)[0] - ox) < Inches(.08) and abs(center(sh)[1] - oy) < Inches(.08))]
    for sh in group:
        sh.left = int(sh.left + nx - ox); sh.top = int(sh.top + ny - oy)
set_text(find(s5, '양쪽에 비대칭').text_frame, ['서쪽은 첨탑 중심의 둥지형, 동쪽은 남북으로 늘어선', '생산 라인형. 남북 황무지에는 진영 거점이 없습니다.'])
set_text(find(S[6], '경비를 처치한').text_frame, ['경비를 처치하고 장치를 작동한 뒤,', '릴레이를 지키며 진행도를 채웁니다.'])
# 14번 오브젝트 카드
set_text(find(S[13], '장치 상태와').text_frame, ['문·장치·상자를 같은 상태·조건 구조로', '테이블과 상태 전이로 전달합니다.'])

# ---------- 순서: ...10 이벤트 명세, [A], 11 검증, [B], 12 퀘스트, 13 협업, 14 마무리 ----------
lst = prs.slides._sldIdLst; ids = list(lst)
a_el, b_el = ids[-2], ids[-1]
lst.remove(a_el); lst.remove(b_el)
ids = list(lst)
ids[9].addnext(a_el)          # 10번 뒤
list(lst)[11].addnext(b_el)   # (새) 12번 = 기존 11번 검증 뒤
for n, sl in enumerate(prs.slides, 1):
    for sh in sl.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip().isdigit() and sh.left > Inches(12) and sh.top < Inches(.5):
            sh.text_frame.paragraphs[0].runs[0].text = f'{n:02d}'
prs.save(OUT)
print('slides', len(prs.slides))
