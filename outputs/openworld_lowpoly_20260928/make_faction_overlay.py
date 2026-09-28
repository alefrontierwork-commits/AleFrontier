import base64, io, sys
EXT, N = 7200, 2400
k = N / (2 * EXT)
def P(x, y): return ((x + EXT) * k, (EXT - y) * k)
img = base64.b64encode(open(sys.argv[1], 'rb').read()).decode()
T, O, B, W, S = '#D5DCE3', '#38D6F0', '#7BE38A', '#F3F6F7', '#A7B2BA'
H = '#FF8A3D'
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{N}" height="{N}" viewBox="0 0 {N} {N}" font-family="Malgun Gothic, sans-serif">',
       '<defs><filter id="sh"><feDropShadow dx="0" dy="0" stdDeviation="5" flood-color="#000" flood-opacity="1"/></filter></defs>',
       f'<image href="data:image/png;base64,{img}" width="{N}" height="{N}"/>']
def rect(x0, y0, x1, y1, c, op):
    (a, b), (c2, d) = P(x0, y1), P(x1, y0)
    out.append(f'<rect x="{a:.0f}" y="{b:.0f}" width="{c2-a:.0f}" height="{d-b:.0f}" fill="{c}" fill-opacity="{op}"/>')
rect(-6000, -6000, -1500, 6000, B, .10)          # 서쪽 세력
rect(1500, -6000, 6000, 6000, O, .10)            # 동쪽 세력
rect(-1500, -6000, 1500, 6000, T, .06)           # 중립
for x, c in ((-1500, B), (1500, O)):
    (px, py0), (_, py1) = P(x, 6000), P(x, -6000)
    out.append(f'<line x1="{px:.0f}" y1="{py0:.0f}" x2="{px:.0f}" y2="{py1:.0f}" stroke="{c}" stroke-width="8" stroke-dasharray="30 18"/>')
out.append('<g filter="url(#sh)" font-weight="700">')
def label(x, y, t1, t2=None, c=W, anchor='middle', size=60):
    px, py = P(x, y)
    out.append(f'<text x="{px:.0f}" y="{py:.0f}" font-size="{size}" fill="{c}" text-anchor="{anchor}">{t1}</text>')
    if t2:
        out.append(f'<text x="{px:.0f}" y="{py+size*0.95:.0f}" font-size="{size*0.62:.0f}" fill="{S}" text-anchor="{anchor}">{t2}</text>')
label(-3750, 5450, '서쪽 세력', '생체 · 유전공학', B, size=76)
label(3750, 5450, '동쪽 세력', '로봇 · 사이버네틱스', O, size=76)
label(0, 5450, '중립 지대', '부촌 폐허 · 무소유', T, size=76)
label(-3500, 3850, '북서 빈민가', '미로형 골목 · 급수탑', size=48)
label(3550, 3850, '북동 빈민가', '수로변 판자촌 · 통신탑', size=48)
label(-4300, 1500, '생체 첨탑', '서쪽 대표 랜드마크 · 약 140m', B, size=50)
label(4150, 1500, '거대 로봇 팔', '동쪽 대표 랜드마크 · 약 95m', O, size=50)
label(-4550, -2150, '배양 돔 · 철도 조차장', None, B, size=44)
label(4450, -2150, '드론 격납고 · 에너지 탱크', None, O, size=44)
label(-2150, 250, '유전자 거목', None, B, 'end', 42)
label(2150, 250, '휴면 전투 기계', None, O, 'start', 42)
label(0, 2250, '중앙 부촌 폐허', '부러진 첨탑', T, size=56)
label(2600, -4350, '8자 고속도로', '무소유 · 양측 최대 쟁탈 동맥', H, 'start', 50)
label(0, 4250, '남북 황무지: 밀려난 군소 세력 캠프', None, S, size=38)

label(-1650, -5450, '서쪽 대치선', None, B, 'end', 42)
label(1650, -5450, '동쪽 대치선', None, O, 'start', 42)
rx, ry = P(70, -900)
out.append(f'<circle cx="{rx:.0f}" cy="{ry:.0f}" r="64" fill="none" stroke="{H}" stroke-width="11"/>')
label(0, -1230, '릴레이 거점', '양 세력이 다투는 중립 거점', H, size=44)
out.append('</g></svg>')
io.open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(out))
