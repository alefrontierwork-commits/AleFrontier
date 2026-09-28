import json, math
from PIL import Image, ImageDraw

import sys
L = json.load(open(sys.argv[1], encoding='utf-8'))
N = 2400                      # px
EXT = 7200                    # 표시 반경(m): 월드 ±6000 + 경계 시설
k = N / (2 * EXT)
def P(x, y): return ((x + EXT) * k, (EXT - y) * k)

COL = {'Earth': (26, 24, 22), 'Water': (12, 22, 34), 'Rock': (58, 60, 66), 'Concrete': (120, 124, 130),
       'PaleStone': (170, 170, 164), 'Steel': (70, 80, 90), 'Road': (40, 44, 50), 'Rust': (140, 80, 50),
       'RoofBlue': (70, 100, 130), 'RoofGrey': (130, 134, 140), 'Amber': (255, 138, 61), 'Glass': (60, 110, 140),
       'BioGreen': (60, 150, 70), 'BioGlow': (123, 227, 138), 'CyberCyan': (56, 214, 240)}
im = Image.new('RGB', (N, N), (10, 15, 20))
d = ImageDraw.Draw(im)
order = ['Water', 'Earth', 'Road', 'Rock', 'Concrete', 'Steel', 'Rust', 'RoofBlue', 'RoofGrey', 'PaleStone', 'Glass', 'BioGreen', 'Amber', 'BioGlow', 'CyberCyan']
groups = sorted(L['groups'], key=lambda g: (g['region'] == 'Highway', order.index(g['material']) if g['material'] in order else 99))
for g in groups:
    c = COL.get(g['material'], (90, 90, 90))
    if g['region'] == 'Backdrop':
        continue
    for x, y, z, sx, sy, sz, yaw, pitch, roll in g['instances']:
        if sx * k < 0.5 and sy * k < 0.5:
            d.point(P(x, y), fill=c); continue
        a = math.radians(yaw)
        ca, sa = math.cos(a), math.sin(a)
        pts = []
        for ux, uy in ((-sx/2, -sy/2), (sx/2, -sy/2), (sx/2, sy/2), (-sx/2, sy/2)):
            pts.append(P(x + ux*ca - uy*sa, y + ux*sa + uy*ca))
        d.polygon(pts, fill=c)
# 8자 고속도로 중심선 강조
hw = [P(p[0], p[1]) for p in L['highway']]
d.line(hw, fill=(255, 138, 61), width=5)
for c in L['connectors']:
    d.line([P(*p[:2]) for p in c['points']], fill=(78, 161, 255), width=4)
im.save(sys.argv[2])
print('ok', im.size)
