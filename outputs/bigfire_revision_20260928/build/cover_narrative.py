"""보강본 → 9장 내러티브 연출 추가, 1장 표지 전면 재구성."""
import copy, sys
from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

SRC, OUT = sys.argv[1], sys.argv[2]
BG, TEAL, ORANGE, WHITE, GRAY, PANEL = '0B1218', '2BD5BA', 'FF9B50', 'F1F5F7', 'B8C5CD', '16232D'
prs = Presentation(SRC)
S = list(prs.slides)

def rgb(h): return RGBColor.from_string(h)

def text(slide, x, y, w, h, lines, size, color, bold=False, align=PP_ALIGN.LEFT, spacing=None, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame
    tf.word_wrap = True; tf.vertical_anchor = anchor
    for m in ('margin_left', 'margin_right', 'margin_top', 'margin_bottom'): setattr(tf, m, 0)
    for i, line in enumerate(lines if isinstance(lines, list) else [lines]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
        if spacing: p.line_spacing = spacing
        for t, c in (line if isinstance(line, list) else [(line, color)]):
            r = p.add_run(); r.text = t; f = r.font
            f.name, f.size, f.bold, f.color.rgb = 'Malgun Gothic', Pt(size), bold, rgb(c)
    return tb

def find(slide, start):
    return next(sh for sh in slide.shapes if sh.has_text_frame and sh.text_frame.text.startswith(start))

def set_lines(sh, lines):
    tf = sh.text_frame; p0 = tf.paragraphs[0]
    for p in list(tf.paragraphs)[1:]: p._p.getparent().remove(p._p)
    for r in list(p0.runs)[1:]: r._r.getparent().remove(r._r)
    for br in p0._p.findall('{http://schemas.openxmlformats.org/drawingml/2006/main}br'): p0._p.remove(br)
    p0.runs[0].text = lines[0]
    for line in lines[1:]:
        tf._txBody.append(copy.deepcopy(p0._p)); tf.paragraphs[-1].runs[0].text = line

# ================= 9장: 상태마다 연출 한 줄 =================
s9 = S[8]
set_lines(find(s9, '릴레이 상태 전이'), ['릴레이 상태 전이 · 예외 처리 · 내러티브 연출'])
cues = [('무전 “신호를 켜면', '놈들이 몰려온다”'), ('경보가 멎고 광장 조명이', '장치 위치를 비춤'),
        ('릴레이 기동음', '도시 스피커에 잡음 시작'), ('30% 북쪽 사이렌·무전', '70% 동쪽 조명 점멸·무전'),
        ('신호 송출 · 게이트 조명이', '서쪽 출구로 시선 유도')]
for i, (a, b) in enumerate(cues):
    text(s9, 0.5 + i * 2.5, 3.5, 2.3, 0.5, [[('▶ ', ORANGE), (a, ORANGE)], '    ' + b], 11, ORANGE, spacing=1.0)
shift = Inches(.55)
for start in ('진행 중 30%', '각 임계값'):
    find(s9, start).top += shift
for start in ('구역 인원 0명', '진행도를 보존', '스폰 예외의', '동쪽 후보 위험'):
    find(s9, start).top += Inches(.33)
box = next(sh for sh in s9.shapes if not (sh.has_text_frame and sh.text_frame.text.strip()) and abs(sh.left - Inches(8.38)) < Inches(.05))
box.top += Inches(.33); box.height = Inches(1.2)
set_lines(find(s9, '각 임계값'), ['각 임계값에서 한 번만 증원 예약 → 3초 예고(사이렌·조명·무전) → 스폰',
                                  '예고 대사는 증원 방향을 알려 주는 플레이 정보입니다. 연타·재진입 중복은 상태 기록으로 막습니다.'])
for sh in (find(s9, '각 임계값'), find(s9, '진행도를 보존'), find(s9, '동쪽 후보 위험')):
    for p in sh.text_frame.paragraphs:
        for r in p.runs: r.font.size = Pt(14)
set_lines(find(s9, '30초 방어'), ['30초 방어 · 30/70% 증원은 초기 제안값 · 연출 대사는 설계 예시'])

# ================= 1장: 표지 전면 재구성 =================
s1 = S[0]
for sh in list(s1.shapes):
    sh._element.getparent().remove(sh._element)
src = r'C:\AleFrontier\outputs\ruined_city_20260928\Previews\streetview.png'
im = Image.open(src).convert('RGB'); W, H = im.size
tw = int(H * 7.43 / 7.5)                     # 오른쪽 7.43in × 7.5in 영역 비율
x0 = (W - tw) // 2 + 60
im.crop((x0, 0, x0 + tw, H)).save('cover_hero.png')
s1.shapes.add_picture('cover_hero.png', Inches(5.9), 0, Inches(7.43), Inches(7.5))
# 이미지 왼쪽 가장자리를 배경색으로 녹이는 그라데이션
g = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.88), 0, Inches(2.2), Inches(7.5)); g.line.fill.background()
spPr = g._element.spPr
for el in spPr.findall('{http://schemas.openxmlformats.org/drawingml/2006/main}solidFill'): spPr.remove(el)
grad = etree.fromstring(f'''<a:gradFill xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" rotWithShape="1">
<a:gsLst><a:gs pos="0"><a:srgbClr val="{BG}"><a:alpha val="100000"/></a:srgbClr></a:gs>
<a:gs pos="100000"><a:srgbClr val="{BG}"><a:alpha val="0"/></a:srgbClr></a:gs></a:gsLst><a:lin ang="0" scaled="0"/></a:gradFill>''')
spPr.insert(list(spPr).index(spPr.find('{http://schemas.openxmlformats.org/drawingml/2006/main}prstGeom')) + 1, grad)
# 하단 어둡게 (캡션 가독성)
b = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.9), Inches(6.55), Inches(7.43), Inches(.95)); b.line.fill.background()
spPr = b._element.spPr
for el in spPr.findall('{http://schemas.openxmlformats.org/drawingml/2006/main}solidFill'): spPr.remove(el)
spPr.insert(list(spPr).index(spPr.find('{http://schemas.openxmlformats.org/drawingml/2006/main}prstGeom')) + 1, etree.fromstring(
    f'<a:gradFill xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" rotWithShape="1"><a:gsLst>'
    f'<a:gs pos="0"><a:srgbClr val="{BG}"><a:alpha val="0"/></a:srgbClr></a:gs><a:gs pos="100000"><a:srgbClr val="{BG}"><a:alpha val="85000"/></a:srgbClr></a:gs>'
    f'</a:gsLst><a:lin ang="5400000" scaled="0"/></a:gradFill>'))
# 왼쪽 텍스트
text(s1, 0.62, 0.62, 5.3, 0.3, '빅파이어게임즈  ·  콘텐츠 디자이너 지원', 11, TEAL, True)
text(s1, 0.62, 1.35, 5.6, 2.2, [[('빼앗고 지키는 전투를', WHITE)], [('공간과 데이터로', TEAL)], [('설계합니다', WHITE)]], 34, WHITE, True, spacing=1.08)
bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(.62), Inches(3.78), Inches(.5), Inches(.05)); bar.fill.solid(); bar.fill.fore_color.rgb = rgb(ORANGE); bar.line.fill.background()
text(s1, 0.62, 4.0, 5.2, 0.5, '안성찬', 24, WHITE, True)
text(s1, 0.62, 4.52, 5.2, 0.3, '콘텐츠·레벨 디자이너  ·  모바일 MMORPG 거상M 5년', 12.5, GRAY)
text(s1, 0.62, 5.05, 4.9, 0.7, ['스폰·오브젝트·이벤트를 데이터로 설계해 온 경험을,', '신더시티의 오픈월드 슈터 전투로 넓히고 싶습니다.'], 13, WHITE, spacing=1.12)
for i, (t, c) in enumerate([('스폰·웨이브', TEAL), ('상호작용 오브젝트', ORANGE), ('이벤트·데이터', TEAL)]):
    w = [1.3, 1.75, 1.45][i]; x = 0.62 + sum([1.3, 1.75, 1.45][:i]) + i * .12
    pill = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(5.98), Inches(w), Inches(.38))
    pill.fill.solid(); pill.fill.fore_color.rgb = rgb(PANEL); pill.line.color.rgb = rgb(c); pill.line.width = Pt(1.25); pill.adjustments[0] = .5
    tf = pill.text_frame; tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = t
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = 'Malgun Gothic', Pt(11), True, rgb(c)
text(s1, 0.62, 6.95, 5.2, 0.3, '실무 엔진 Unity  ·  개인 프로젝트 UE5 (AI 생성·구현 보조)', 9, GRAY)
text(s1, 6.3, 6.98, 6.7, 0.3, 'Ruined Relay · 폐허 대로에서 릴레이 광장을 바라본 전투 공간 (Blender 렌더)', 9.5, GRAY, align=PP_ALIGN.RIGHT)
prs.save(OUT); print('ok', len(prs.slides))
