"""East industry landmarks -> 'production line' layout so W/E positions are no longer mirrored.
Moves each TerritoryEnn group by the site delta, rebuilds east territory paths/roads, clears the new
landmark footprints and corridor centerlines (low geometry only, floors kept). layout.json is rewritten."""
import json, math
from pathlib import Path
ROOT = Path(__file__).resolve().parent; WORLD = ROOT.parent
P = WORLD / 'layout.json'; m = json.loads(P.read_text(encoding='utf-8'))

NEW = {'E01': (4400, 1700), 'E02': (5200, -900), 'E03': (3700, -300), 'E04': (5000, -2000), 'E05': (2300, -900)}
EAST_PATHS = [((900, 0), (1650, 0)), ((1650, 0), (2300, -900)), ((2300, -900), (3700, -300)), ((3700, -300), (4400, 1700)),
              ((900, -900), (1850, -2050)), ((1850, -2050), (2900, -2050)), ((2900, -2050), (5000, -2000)),
              ((5000, -2000), (5200, -900)), ((5200, -900), (4400, 1700)),
              ((5200, -900), (3700, -300)), ((5000, -2000), (2300, -900))]
FLOORS = {'Ground', 'Backdrop', 'Boundary', 'Highway', 'AccessRoads', 'TerritoryRoads'}

def seg_dist(x, y, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy or 1)))
    return math.hypot(x - a[0] - dx * t, y - a[1] - dy * t)

sites = {s['id']: s for s in m['territory_sites']}
old = {k: (sites[k]['x'], sites[k]['y']) for k in NEW}
# 1) 거점 좌표와 거점 구조물 이동
for k, (nx, ny) in NEW.items():
    ox, oy = old[k]; dx, dy = nx - ox, ny - oy
    sites[k]['x'], sites[k]['y'] = nx, ny
    sites[k]['basis'] = '비대칭 재배치(생산 라인형)'
    for g in m['groups']:
        if g['region'] == 'Territory' + k:
            for v in g['instances']:
                v[0] = round(v[0] + dx, 4); v[1] = round(v[1] + dy, 4)
# 2) 동쪽 경로 교체 (서쪽 경로는 그대로)
m['territory_paths'] = [p for p in m['territory_paths'] if p['a'][0] < 0 or p['b'][0] < 0] + \
                       [{'a': list(a), 'b': list(b)} for a, b in EAST_PATHS]
# 3) 거점 사이 도로 재생성
roads = next(g for g in m['groups'] if g['region'] == 'TerritoryRoads')
seen = set(); roads['instances'] = []
for p in m['territory_paths']:
    key = tuple(sorted((tuple(p['a']), tuple(p['b']))))
    if key in seen: continue
    seen.add(key); (ax, ay), (bx, by) = p['a'], p['b']
    L = math.hypot(bx - ax, by - ay)
    roads['instances'].append([(ax + bx) / 2, (ay + by) / 2, .1, round(L + .08, 4), 24, .1, round(math.degrees(math.atan2(by - ay, bx - ax)), 4), 0, 0])
# 4) 새 자리·새 통로 정리: 다른 구조물은 거점 반경 90m 안에서 제거, 통로 중심선의 낮은 구조물 제거
east_paths = [(a, b) for a, b in EAST_PATHS]
removed = []
for g in m['groups']:
    if g['region'] in FLOORS or g['material'] == 'Road': continue
    own = g['region'].startswith('Territory')
    keep = []
    for v in g['instances']:
        x, y, z, sx, sy, sz, yaw, pitch, roll = v
        vertical = abs(sz * math.cos(math.radians(pitch))) + abs(sx * math.sin(math.radians(pitch))) + abs(sy * math.sin(math.radians(roll)))
        low = z - vertical / 2 < 2.6 and z + vertical / 2 > .5
        r = math.hypot(sx, sy) / 2
        on_site = not own and any(math.hypot(x - nx, y - ny) < 90 + r for nx, ny in NEW.values())
        on_path = low and any(seg_dist(x, y, a, b) < r + 3 for a, b in east_paths)
        if on_site or on_path:
            removed.append({'group': g['region'], 'material': g['material'], 'pos': v[:3]})
        else:
            keep.append(v)
    g['instances'] = keep
m['groups'] = [g for g in m['groups'] if g['instances']]
P.write_text(json.dumps(m, separators=(',', ':')), encoding='utf-8')
(ROOT / 'asymmetric_east.json').write_text(json.dumps({'moved': {k: {'from': old[k], 'to': NEW[k]} for k in NEW},
    'east_paths': EAST_PATHS, 'removed_count': len(removed), 'removed_by_group': {}, 'removed': removed[:200]}, ensure_ascii=False, indent=1), encoding='utf-8')
from collections import Counter
print('moved', {k: (old[k], NEW[k]) for k in NEW}); print('removed', len(removed), Counter(r['group'] for r in removed).most_common(8))
# 대칭 점검: 서쪽 거점을 좌우 반전했을 때 가장 가까운 동쪽 거점까지 거리
W = [(-s['x'], s['y'], s['id']) for s in m['territory_sites'] if s['faction'] == 'west']
E = [(s['x'], s['y'], s['id']) for s in m['territory_sites'] if s['faction'] == 'east']
print('mirror gaps(m):', sorted(round(min(math.hypot(wx - ex, wy - ey) for ex, ey, _ in E)) for wx, wy, _ in W))
