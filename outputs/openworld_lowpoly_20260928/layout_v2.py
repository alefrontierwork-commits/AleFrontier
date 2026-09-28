"""Deterministic original geometry; meters, X east, Y north, Z up."""
import json
import math
import random
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
R = random.Random(9282026)
GROUPS = defaultdict(list)
REGIONS = {
    'NorthWasteland': (0, 4600), 'NorthwestSlums': (-3600, 2200),
    'WestIndustry': (-4500, -400), 'SouthWasteland': (0, -4600),
    'EastIndustry': (4500, -400), 'NortheastSlums': (3600, 2200),
    'RuinedWealthyCore': (0, 0),
}
PALETTE = {
    'Earth': [.105,.09,.075], 'Rock':[.075,.085,.10],
    'Concrete':[.19,.20,.22], 'PaleStone':[.29,.29,.27],
    'Steel':[.055,.065,.08], 'Road':[.045,.05,.058],
    'Rust':[.20,.105,.065], 'RoofBlue':[.08,.13,.18],
    'RoofGrey':[.21,.22,.23], 'Water':[.022,.055,.075],
    'Amber':[.48,.22,.055], 'Glass':[.07,.12,.16],
    'BioGreen':[.07,.20,.09], 'BioGlow':[.25,.95,.35], 'CyberCyan':[.05,.60,.80],
}

def item(region, shape, material, xyz, size, yaw=0, pitch=0, roll=0):
    assert all(s > 0 for s in size), size
    GROUPS[(region, shape, material)].append([
        *[round(v,4) for v in xyz], *[round(v,4) for v in size],
        round(yaw,4),round(pitch,4),round(roll,4)])

def box(region, mat, xyz, size, yaw=0, pitch=0, roll=0):
    item(region,'Cube',mat,xyz,size,yaw,pitch,roll)

def beam(region, mat, a, b, width, depth=None):
    dx,dy,dz=[b[i]-a[i] for i in range(3)]
    length=math.sqrt(dx*dx+dy*dy+dz*dz)
    box(region,mat,tuple((a[i]+b[i])/2 for i in range(3)),
        (length+.08,width,depth or width),math.degrees(math.atan2(dy,dx)),
        math.degrees(math.atan2(dz,math.hypot(dx,dy))))

def highway(t):
    return (2400*math.sin(2*t),5500*math.sin(t),.2+16*max(0,math.cos(t))**16)

HIGHWAY=[highway(i*math.tau/2400) for i in range(2401)]
CONNECTORS=[]
for region,(x,y) in REGIONS.items():
    candidates=[(i,p) for i,p in enumerate(HIGHWAY[:-1]) if p[2]<.3]
    i,p=min(candidates,key=lambda it:(it[1][0]-x)**2+(it[1][1]-y)**2)
    start=(x,y,.2)
    CONNECTORS.append({'region':region,'points':[start,p],'highway_index':i})

def seg_dist(x,y,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]
    t=max(0,min(1,((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy or 1)))
    return math.hypot(x-a[0]-dx*t,y-a[1]-dy*t)

# Spatial buckets accelerate exclusion tests while retaining all highway segments.
ROAD_BUCKETS=defaultdict(list)
for a,b in zip(HIGHWAY,HIGHWAY[1:]):
    for gx in range(math.floor(min(a[0],b[0])/100)-1,math.floor(max(a[0],b[0])/100)+2):
        for gy in range(math.floor(min(a[1],b[1])/100)-1,math.floor(max(a[1],b[1])/100)+2):
            ROAD_BUCKETS[gx,gy].append((a,b))

def clear(x,y,r=25):
    if any(seg_dist(x,y,a,b)<r+24 for a,b in ROAD_BUCKETS[math.floor(x/100),math.floor(y/100)]):
        return False
    if any(seg_dist(x,y,*c['points'])<r+14 for c in CONNECTORS):
        return False
    # Traversable cardinal boulevards and perimeter cross-links.
    if abs(x)<30+r or abs(y)<30+r:
        return False
    if abs(abs(y)-2200)<12+r or abs(abs(y)-3800)<12+r:
        return False
    return True

def hut(region,x,y):
    w=R.uniform(7,14); d=R.uniform(7,17); h=R.uniform(3,7)
    yaw=R.choice([0,0,0,8,-7,90])
    box(region,'Concrete',(x,y,h/2),(w,d,h),yaw)
    box(region,R.choice(['RoofBlue','Rust','RoofGrey']),(x,y,h+.15),(w+1,d+1,.3),yaw,roll=R.choice([-3,3]))
    box(region,'Steel',(x,y-d/2-.08,1.3),(1.4,.18,2.6),yaw)
    if R.random()<.22:
        box(region,'Rust',(x+w*.6,y,1.5),(w*.5,d*.65,3))

def tower(x,y,index):
    region='RuinedWealthyCore'; w=R.uniform(36,64); d=R.uniform(32,58)
    h=R.uniform(120,300); levels=int(h/7)
    box(region,'PaleStone',(x,y,2),(w+18,d+18,4))
    box(region,'Steel',(x,y,h*.42),(w*.24,d*.24,h*.84))
    for sx in (-1,1):
        for sy in (-1,1):
            height=h*R.uniform(.6,1)
            box(region,'Concrete',(x+sx*w*.46,y+sy*d*.46,height/2),(2.2,2.2,height))
    for f in range(1,levels):
        z=f*7
        if f>levels*.5 and R.random()<.32:
            continue
        ratio=1 if f<levels*.55 else R.uniform(.4,1)
        box(region,'Concrete',(x,y,z),(w*ratio,d,.55))
        if f%3==0:
            box(region,'Glass',(x-w*.5,y,z+1.8),(.6,d*.5,3.6))
    for _ in range(12):
        dx=R.uniform(-w,w); dy=R.uniform(-d,d)
        box(region,'Concrete',(x+dx,y+dy,R.uniform(1,3)),
            (R.uniform(5,15),R.uniform(3,8),R.uniform(1,4)),R.uniform(0,180),R.uniform(-18,18))

# ---- v2: 비대칭 골목망·구역별 정체성·랜드마크 ----
def walk_street(x, y, heading, steps, step=38, wobble=18):
    pts = [(x, y)]
    for _ in range(steps):
        heading += math.radians(R.uniform(-wobble, wobble))
        x += math.cos(heading) * step; y += math.sin(heading) * step
        pts.append((x, y))
    return pts

def organic_district(region, cx, cy, rx, ry, mains, spurs, density=.85, plazas=2, avoid=None):
    """Winding main alleys + short spurs; huts face the street; density falls off to the edge."""
    streets = []
    for _ in range(mains):
        ang = R.uniform(0, math.tau)
        sx, sy = cx + math.cos(ang) * rx, cy + math.sin(ang) * ry
        head = math.atan2(cy - sy, cx - sx) + math.radians(R.uniform(-35, 35))
        streets.append(walk_street(sx, sy, head, int(2 * max(rx, ry) / 38)))
    for _ in range(spurs):
        base = R.choice(streets); i = R.randrange(1, len(base) - 1)
        (ax, ay), (bx, by) = base[i - 1], base[i]
        head = math.atan2(by - ay, bx - ax) + R.choice([-1, 1]) * math.radians(R.uniform(60, 110))
        streets.append(walk_street(base[i][0], base[i][1], head, R.randint(4, 9), 30, 25))
    open_spots = [(cx + R.uniform(-rx, rx) * .6, cy + R.uniform(-ry, ry) * .6, R.uniform(35, 55)) for _ in range(plazas)]
    # 경계를 흔든 타원: 가장자리가 들쭉날쭉하게
    lobes = [(R.uniform(0, math.tau), R.uniform(.08, .2), R.choice([2, 3, 5])) for _ in range(3)]
    def edge(x, y):
        a = math.atan2((y - cy) / ry, (x - cx) / rx)
        return ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 - sum(m * math.cos(f * a + p) for p, m, f in lobes)
    segs = defaultdict(list)
    for pts in streets:
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            if edge(ax, ay) > 1 and edge(bx, by) > 1:
                continue
            beam(region, 'Road', (ax, ay, .02), (bx, by, .02), 6, .04)
            for gx in range(math.floor(min(ax, bx) / 50) - 1, math.floor(max(ax, bx) / 50) + 2):
                for gy in range(math.floor(min(ay, by) / 50) - 1, math.floor(max(ay, by) / 50) + 2):
                    segs[gx, gy].append(((ax, ay), (bx, by)))
    # 구역 전체를 불규칙 격자로 채우고, 골목·광장 자리만 파낸다. 집 방향은 가장 가까운 골목을 따른다.
    step = 21
    for gx in range(int(cx - rx * 1.3), int(cx + rx * 1.3), step):
        for gy in range(int(cy - ry * 1.3), int(cy + ry * 1.3), step):
            x, y = gx + R.uniform(-6, 6), gy + R.uniform(-6, 6)
            e = edge(x, y)
            if e > 1 or R.random() > density * (1 - .5 * max(e, 0)):
                continue
            near = segs[math.floor(x / 50), math.floor(y / 50)]
            best = min(near, key=lambda s: seg_dist(x, y, *s), default=None)
            if best and seg_dist(x, y, *best) < 8:
                continue
            if any(math.hypot(x - px, y - py) < pr for px, py, pr in open_spots) or not clear(x, y, 8) or (avoid and avoid(x, y)):
                continue
            yaw = math.degrees(math.atan2(best[1][1] - best[0][1], best[1][0] - best[0][0])) if best else R.choice([0, 90, 15])
            hut_yaw(region, x, y, yaw + R.uniform(-7, 7))
    for px, py, pr in open_spots:          # 시장 광장: 좌판
        if not clear(px, py, pr * .5):
            continue
        box(region, 'PaleStone', (px, py, .04), (pr * 1.4, pr * 1.4, .08), R.uniform(0, 90))
        for _ in range(10):
            a = R.uniform(0, math.tau); d = R.uniform(8, pr * .6)
            box(region, 'Steel', (px + math.cos(a) * d, py + math.sin(a) * d, 1.1), (3, 2, 2.2), R.uniform(0, 180))
            box(region, R.choice(['Rust', 'RoofBlue']), (px + math.cos(a) * d, py + math.sin(a) * d, 2.35), (3.6, 2.6, .12), R.uniform(0, 180))
    return streets

def hut_yaw(region, x, y, yaw):
    w = R.uniform(6, 12); d = R.uniform(7, 14); h = R.uniform(3, 8)
    box(region, 'Concrete', (x, y, h / 2), (w, d, h), yaw)
    box(region, R.choice(['RoofBlue', 'Rust', 'RoofGrey']), (x, y, h + .15), (w + 1, d + 1, .3), yaw, roll=R.choice([-4, 4]))
    if R.random() < .18:                    # 덧댄 2층
        box(region, 'Rust', (x, y, h + 1.8), (w * .6, d * .6, 3.2), yaw + R.uniform(-8, 8))

def water_tower(region, x, y, h=42):
    for dx, dy in [(-4, -4), (4, -4), (-4, 4), (4, 4)]:
        beam(region, 'Steel', (x + dx, y + dy, 0), (x + dx * .5, y + dy * .5, h), .7)
    item(region, 'Cylinder', 'Rust', (x, y, h + 5), (14, 14, 10))

def antenna(region, x, y, h=95):
    for dx, dy in [(-6, -6), (6, -6), (0, 7)]:
        beam(region, 'Steel', (x + dx, y + dy, 0), (x, y, h), .8)
    item(region, 'Cylinder', 'Amber', (x, y, h + 1), (2.2, 2.2, 2))

def gantry_crane(region, x, y, span=60, h=48, yaw=0):
    a = math.radians(yaw); ux, uy = math.cos(a), math.sin(a)
    for s in (-1, 1):
        lx, ly = x - uy * span / 2 * s, y + ux * span / 2 * s
        box(region, 'Amber', (lx, ly, h / 2), (3, 3, h), yaw)
    box(region, 'Amber', (x, y, h), (6, span + 8, 4), yaw)
    box(region, 'Steel', (x + ux * 20, y + uy * 20, h - 6), (4, 6, 8), yaw)

# ---- 세력 기술: 서=생체·유전공학, 동=로봇·사이버네틱스 ----
def bio_spire(region, x, y, levels=42):
    """비틀려 올라가는 유기체 첨탑 + 땅을 기는 뿌리 (약 140m)."""
    for i in range(levels):
        r = 16 * (1 - i / (levels + 8)) + 3
        px, py = x + math.cos(i * .38) * 9, y + math.sin(i * .38) * 9
        item(region, 'Sphere', 'BioGreen', (px, py, i * 3.4), (r * 2, r * 2, r * 1.6))
        if i % 4 == 2:
            item(region, 'Sphere', 'BioGlow', (px + r * .9, py, i * 3.4), (4, 4, 4))
    for k in range(9):
        a0 = k * math.tau / 9 + R.uniform(-.2, .2); px, py = x, y
        for seg in range(6):
            a0 += R.uniform(-.35, .35); nx, ny = px + math.cos(a0) * 22, py + math.sin(a0) * 22
            beam(region, 'BioGreen', (px, py, 1.5 - seg * .2), (nx, ny, 1.3 - seg * .2), 4 - seg * .5)
            px, py = nx, ny

def culture_domes(region, x, y, yaw):
    """창고 대신 배양 돔: 반쯤 묻힌 돔 + 발광 배양 포드 줄."""
    for dx, dy, r in [(0, 0, 34), (48, 18, 22), (-40, 22, 18)]:
        a = math.radians(yaw); px, py = x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a)
        item(region, 'Sphere', 'BioGreen', (px, py, 0), (r * 2, r * 2, r * 1.3))
        item(region, 'Sphere', 'Glass', (px, py, r * .45), (r * .8, r * .8, r * .5))
    for k in range(10):
        item(region, 'Cylinder', 'BioGlow', (x - 60 + k * 12, y - 45, 2.5), (3, 3, 5))

def gene_tree(region, x, y):
    """대치선의 유전자 거목(약 45m): 줄기 + 구체 수관 + 발광 포자낭."""
    beam(region, 'BioGreen', (x, y, 0), (x + 4, y + 2, 30), 7)
    for _ in range(14):
        item(region, 'Sphere', 'BioGreen', (x + R.uniform(-16, 16), y + R.uniform(-16, 16), R.uniform(28, 44)), (R.uniform(10, 18),) * 3)
    for _ in range(8):
        item(region, 'Sphere', 'BioGlow', (x + R.uniform(-18, 18), y + R.uniform(-18, 18), R.uniform(22, 40)), (2.5, 2.5, 3.5))

def robot_arm(region, x, y):
    """거대 산업 로봇 팔(약 95m): 받침 + 관절 3개 + 집게."""
    item(region, 'Cylinder', 'Steel', (x, y, 0), (30, 30, 8))
    joints = [(x, y, 8), (x, y + 4, 52), (x + 38, y + 14, 92), (x + 78, y + 20, 70)]
    for a, b in zip(joints, joints[1:]):
        beam(region, 'RoofGrey', a, b, 7, 9)
    for j in joints[1:]:
        item(region, 'Sphere', 'Steel', j, (12, 12, 12))
        item(region, 'Cylinder', 'CyberCyan', (j[0], j[1], j[2] + 6), (4, 4, 1))
    ex, ey, ez = joints[-1]
    for s in (-1, 1):
        beam(region, 'Steel', (ex, ey, ez), (ex + 10, ey + 6 * s, ez - 14), 2.2)

def drone_hangar(region, x, y, yaw):
    """창고 대신 드론 격납고: 각진 격납고 + 옥상 이착륙 패드 + 떠 있는 드론."""
    box(region, 'Steel', (x, y, 14), (170, 80, 28), yaw)
    box(region, 'CyberCyan', (x, y - 40.5, 22), (150, .5, 1.2), yaw)
    a = math.radians(yaw)
    for k in range(-3, 4):
        px, py = x + math.cos(a) * k * 22, y + math.sin(a) * k * 22
        item(region, 'Cylinder', 'Concrete', (px, py, 28.3), (14, 14, .6))
        item(region, 'Cylinder', 'CyberCyan', (px, py, 28.7), (15, 15, .15))
    for _ in range(9):
        dx, dy, dz = R.uniform(-90, 90), R.uniform(-70, 70), R.uniform(35, 70)
        box(region, 'RoofGrey', (x + dx, y + dy, dz), (3, 3, .8), R.uniform(0, 90))
        item(region, 'Cylinder', 'CyberCyan', (x + dx, y + dy, dz - .6), (1.2, 1.2, .3))

def dormant_mech(region, x, y, yaw):
    """대치선의 휴면 전투 기계(약 45m): 다리·몸통·팔·머리, 청록 바이저."""
    a = math.radians(yaw); ox, oy = -math.sin(a), math.cos(a)
    for s in (-1, 1):
        box(region, 'Steel', (x + ox * 7 * s, y + oy * 7 * s, 13), (7, 7, 26), yaw)
        box(region, 'RoofGrey', (x + ox * 16 * s, y + oy * 16 * s, 30), (6, 6, 22), yaw, roll=8 * s)
    box(region, 'RoofGrey', (x, y, 34), (12, 22, 16), yaw)
    box(region, 'Steel', (x, y, 44.5), (7, 7, 5), yaw)
    box(region, 'CyberCyan', (x + math.cos(a) * 3.6, y + math.sin(a) * 3.6, 45), (.4, 5, 1.2), yaw)

def generate():
    box('Ground','Earth',(0,0,-130),(12000,12000,260))
    box('Backdrop','Water',(0,0,-275),(22000,22000,2))
    # A visible continuous 8 m retaining crest prevents leaving the sheer plateau.
    for sign in (-1,1):
        box('Boundary','Rock',(sign*5995,0,-126),(10,12000,268))
        box('Boundary','Rock',(0,sign*5995,-126),(12000,10,268))
        for along in range(-6000,6001,110):
            height=R.uniform(220,290)
            box('Boundary','Rock',(sign*6025,along,-height/2),(70,R.uniform(100,150),height),R.uniform(-8,8))
            box('Boundary','Rock',(along,sign*6025,-height/2),(R.uniform(100,150),70,height),R.uniform(-8,8))
    for x in range(-6800,7000,380):
        item('Boundary','Cone','Rock',(x,6500+R.uniform(0,350),400),(R.uniform(650,1000),800,R.uniform(900,1500)))
    for i,(a,b) in enumerate(zip(HIGHWAY,HIGHWAY[1:])):
        beam('Highway','Road',(a[0],a[1],a[2]-.3),(b[0],b[1],b[2]-.3),36,.6)
        dx=b[0]-a[0];dy=b[1]-a[1]; norm=math.hypot(dx,dy)
        midpoint=tuple((a[j]+b[j])/2 for j in range(3))
        exit_near=any(math.hypot(midpoint[0]-c['points'][1][0],midpoint[1]-c['points'][1][1])<65 for c in CONNECTORS)
        for sign in (-1,1):
            off=(-dy/norm*sign*17,dx/norm*sign*17)
            beam('Highway','Amber',(a[0]+off[0],a[1]+off[1],a[2]+.012),(b[0]+off[0],b[1]+off[1],b[2]+.012),.24,.035)
            if a[2]>2 and not exit_near:
                beam('Highway','Concrete',(a[0]+off[0],a[1]+off[1],a[2]+.5),(b[0]+off[0],b[1]+off[1],b[2]+.5),.5,1)
        if i%12==0 and midpoint[2]>2:
            box('Highway','Concrete',(midpoint[0],midpoint[1],(midpoint[2]-.7)/2),(2.5,10,midpoint[2]-.7))
    for connector in CONNECTORS:
        a,b=connector['points']
        beam('AccessRoads','Road',(a[0],a[1],a[2]-.10),(b[0],b[1],b[2]-.10),22,.2)
    for y in (-3800,-2200,0,2200,3800):
        box('AccessRoads','Road',(0,y,.08),(11600,24 if y else 50,.16))
    box('AccessRoads','Road',(0,0,.08),(50,11600,.16))
    # City districts are dispersed across the 12 km field; no miniature scale trick.
    # 북서 빈민가: 가장 크고 빽빽한 미로형 골목 + 시장 광장 3곳, 급수탑 랜드마크
    organic_district('NorthwestSlums', -3500, 2350, 1350, 1250, mains=6, spurs=26, density=.92, plazas=3)
    water_tower('NorthwestSlums', -3300, 2650, 48)
    # 북동 빈민가(동쪽 세력): 북서와 같은 규모. 수로가 관통하고 수로변에 판자촌이 붙는다
    canal = walk_street(2500, 3500, math.radians(-38), 60, 40, 9)
    canal_segs = list(zip(canal, canal[1:]))
    for (ax, ay), (bx, by) in canal_segs:
        beam('NortheastSlums', 'Water', (ax, ay, .03), (bx, by, .03), 16, .06)
    near_canal = lambda x, y: any(seg_dist(x, y, a, b) < 14 for a, b in canal_segs if abs(a[0] - x) < 80 and abs(a[1] - y) < 80)
    organic_district('NortheastSlums', 3550, 2350, 1300, 1250, mains=5, spurs=22, density=.88, plazas=3, avoid=near_canal)
    antenna('NortheastSlums', 3750, 2650, 110)
    # 서쪽 산업 지대: 철도 조차장 + 컨테이너 야적장 + 갠트리 크레인
    for k in range(-3, 4):
        beam('WestIndustry', 'Road', (-5350, -700 + k * 22, .02), (-3700, -700 + k * 22, .02), 8, .04)
        for s in (-1.8, 1.8):
            beam('WestIndustry', 'Steel', (-5350, -700 + k * 22 + s, .12), (-3700, -700 + k * 22 + s, .12), .3, .2)
        for _ in range(R.randint(3, 7)):             # 정차 화차
            x0 = R.uniform(-5250, -3850)
            for c in range(R.randint(4, 12)):
                box('WestIndustry', R.choice(['Rust', 'RoofBlue', 'Steel']), (x0 + c * 15, -700 + k * 22, 2.4), (14, 3.2, 3.6))
    for gx in range(-5250, -3800, 90):               # 컨테이너 블록: 열마다 높이·빈칸이 다름
        for gy in range(-1750, -1050, 36):
            if R.random() < .25 or not clear(gx, gy, 20): continue
            for lv in range(R.choice([1, 1, 2, 2, 3])):
                box('WestIndustry', R.choice(['Rust', 'RoofBlue', 'RoofGrey', 'Amber']), (gx, gy, 1.3 + lv * 2.6), (12.2, 2.5, 2.55))
    for gx, gy in [(-4900, -1400), (-4300, -1400)]:
        gantry_crane('WestIndustry', gx, gy, 70, 52, 90)
    for x, y in [(-5100, 200), (-4550, 250), (-3950, -250)]:   # 배양 돔 3기
        culture_domes('WestIndustry', x, y, R.uniform(-20, 20))
    bio_spire('WestIndustry', -4300, 950)                      # 서쪽 세력 대표 랜드마크
    # 동쪽 산업 지대: 정유 시설. 원통 탱크 군집 + 배관 + 불꽃 굴뚝(원거리 랜드마크)
    tanks = []
    for _ in range(400):
        if len(tanks) >= 45: break
        x = 4500 + R.uniform(-800, 700); y = -500 + R.uniform(-1200, 900)
        r = R.uniform(14, 32)
        if any(math.hypot(x - tx, y - ty) < r + tr + 12 for tx, ty, tr in tanks) or not clear(x, y, r): continue
        tanks.append((x, y, r))
        item('EastIndustry', 'Cylinder', R.choice(['Concrete', 'PaleStone', 'Rust']), (x, y, 0), (r * 2, r * 2, R.uniform(14, 26)))
    for (ax, ay, _), (bx, by, _) in zip(tanks, tanks[1:]):
        if math.hypot(bx - ax, by - ay) < 420:
            beam('EastIndustry', 'Steel', (ax, ay, 6), (bx, by, 6), 1.2)
    for x, y, h in [(4950, 300, 120), (5050, 380, 95), (4880, 420, 105)]:
        item('EastIndustry', 'Cylinder', 'Steel', (x, y, 0), (5, 5, h))
        item('EastIndustry', 'Cylinder', 'Amber', (x, y, h), (7, 7, 6))
    for x, y in [(4100, -1600), (4700, -1700)]:                 # 드론 격납고 2기
        drone_hangar('EastIndustry', x, y, 25)
    robot_arm('EastIndustry', 4150, 950)                        # 동쪽 세력 대표 랜드마크
    # 황무지: 균일 산포 대신 거점(POI) 군집과 빈 구간의 리듬
    def camp(region, x, y, n):
        for _ in range(n):
            px, py = x + R.uniform(-60, 60), y + R.uniform(-60, 60)
            if clear(px, py, 8): hut_yaw(region, px, py, R.uniform(0, 180))
        seg = R.randint(14, 20)                      # 밀려난 군소 세력: 고철 울타리, 입구 1~2곳은 비움
        gaps = set(R.sample(range(seg), R.randint(1, 2)))
        for j in range(seg):
            if j in gaps: continue
            if not (clear(x + math.cos(a0 := j * math.tau / seg) * 85, y + math.sin(a0) * 85, 3) and clear(x + math.cos((j + .8) * math.tau / seg) * 85, y + math.sin((j + .8) * math.tau / seg) * 85, 3)): continue
            a0 = j * math.tau / seg; a1 = (j + .8) * math.tau / seg
            beam(region, R.choice(['Rust', 'Steel']), (x + math.cos(a0) * 85, y + math.sin(a0) * 85, 1.4), (x + math.cos(a1) * 85, y + math.sin(a1) * 85, 1.4), .5, 2.8)
        for _ in range(n):
            item(region, 'Cone', 'Rock', (x + R.uniform(-120, 120), y + R.uniform(-120, 120), 2), (R.uniform(6, 20), R.uniform(6, 20), 5))
    for x, y, n in [(-4200, 4300, 22), (-3100, 5200, 8), (-900, 5000, 12), (-400, 4100, 6), (1900, 4200, 16), (3300, 5300, 7), (4600, 5000, 10), (5000, 4000, 5)]:
        camp('NorthWasteland', x, y, n)
    # 북쪽 랜드마크: 추락한 여객기 (동체·날개·꼬리)
    fx, fy = 1200, 4800
    item('NorthWasteland', 'Cylinder', 'PaleStone', (fx, fy, 3.5), (7, 7, 58), yaw=-25, pitch=90)
    box('NorthWasteland', 'PaleStone', (fx - 5, fy + 3, 2), (10, 46, .8), -25, roll=6)
    box('NorthWasteland', 'Rust', (fx + 26, fy - 12, 5), (6, .8, 9), -25)
    for _ in range(40):
        item('NorthWasteland', 'Cone', 'Rock', (fx + R.uniform(-120, 60), fy + R.uniform(-40, 80), 1), (R.uniform(2, 6), R.uniform(2, 6), 2))
    for x, y in [(-2800, 4500), (-2650, 4620), (-2500, 4480)]:   # 송신탑 3기만 군집
        antenna('NorthWasteland', x, y, 60)
    for x, y, n in [(-3900, -4400, 18), (-4800, -5200, 6), (-600, -5200, 10), (1200, -4000, 7), (2800, -4700, 14), (4700, -4100, 8), (3900, -5300, 5)]:
        camp('SouthWasteland', x, y, n)
    # 남쪽 랜드마크: 고속도로 옆 폐주유소 캐노피
    gx, gy = -1300, -4750
    box('SouthWasteland', 'PaleStone', (gx, gy, .05), (70, 45, .1))
    box('SouthWasteland', 'Amber', (gx, gy, 6.5), (40, 22, 1))
    for dx in (-12, 12):
        box('SouthWasteland', 'Steel', (gx + dx, gy, 3), (1, 1, 6))
    box('SouthWasteland', 'Concrete', (gx + 30, gy + 10, 3), (18, 12, 6))
    # 남쪽 빈민가 전이 구역: 서쪽만 크게, 동쪽은 작게 (비대칭)
    organic_district('SouthWasteland', -3300, -2900, 900, 520, mains=3, spurs=10, density=.8, plazas=1)
    organic_district('SouthWasteland', 3300, -2950, 880, 500, mains=3, spurs=10, density=.8, plazas=1)
    # 고속도로: 누구의 소유도 아닌 최대 쟁탈 동맥. 램프마다 무채색 톨게이트 잔해 + 양 세력 바리케이드 잔해가 뒤섞임
    def contested(x, y, yaw):
        box('Highway', 'Concrete', (x, y, 3.2), (36, 5, .8), yaw)                 # 톨게이트 지붕: 도로를 가로지름 (yaw = 도로 방향 + 90)
        for d in (-15, -6, 6, 15):                                             # 부스 사이 차선은 비움
            a = math.radians(yaw); px, py = x + math.cos(a) * d, y + math.sin(a) * d
            box('Highway', 'Concrete', (px, py, 1.5), (3, 2, 3), yaw)
        a = math.radians(yaw)
        def side_pt(lo, hi):                                                    # 도로 축에서 옆으로 비켜난 위치
            along = R.uniform(-40, 40); perp = R.choice([-1, 1]) * R.uniform(lo, hi)
            return x + math.cos(a) * perp - math.sin(a) * along, y + math.sin(a) * perp + math.cos(a) * along
        for _ in range(8):
            px, py = side_pt(20, 45)
            box('Highway', R.choice(['RoofBlue', 'Amber', 'Concrete']), (px, py, .6), (R.uniform(3, 7), 1, 1.2), R.uniform(0, 180), roll=R.uniform(-30, 30))
        for _ in range(2):                                                      # 뒤집힌 차량
            px, py = side_pt(22, 35)
            box('Highway', 'Steel', (px, py, .9), (4.5, 1.9, 1.5), R.uniform(0, 180), roll=R.choice([0, 90, 180]))
    for c in CONNECTORS:
        (ax, ay, _), (bx, by, _) = c['points']
        if math.hypot(bx - ax, by - ay) < 50: continue
        yaw = math.degrees(math.atan2(by - ay, bx - ax)) + 90
        contested(ax + (bx - ax) * .85, ay + (by - ay) * .85, yaw)
    for dx, dy in [(-60, -60), (60, 60)]:                                        # 중앙 교차부: 고가 가지 아래만 (지상 가지는 통행로)
        contested(dx, dy, 45)
    # 대치선: 중립 구역(|x|<1500) 양쪽 경계에 각 세력의 검문소·감시탑. 서쪽=청색, 동쪽=주황 표식
    gene_tree('WestIndustry', -2100, 650)
    dormant_mech('EastIndustry', 2100, 650, 180)
    for side, reg, flag in ((-1, 'WestIndustry', 'BioGlow'), (1, 'EastIndustry', 'CyberCyan')):
        bx = side * 1650
        for y in (-2200, 0, 2200):                       # 대로마다 검문소
            for k in (-1, 1):
                box(reg, 'Concrete', (bx, y + k * 22, 1.1), (3, 16, 2.2))
                box(reg, 'Steel', (bx + side * 12, y + k * 30, 1.2), (6, 1.2, 2.4), 45 * k)
            box(reg, 'Steel', (bx + side * 20, y + 40, 6), (5, 5, 12))
            box(reg, flag, (bx + side * 20, y + 40, 12.5), (6, 6, 1))
        for y in range(-3800, 3801, 760):                 # 감시탑 라인
            if abs(y) < 120 or abs(abs(y) - 2200) < 120 or not clear(bx + side * 60, y, 8): continue
            for dx, dy in [(-2, -2), (2, -2), (-2, 2), (2, 2)]:
                beam(reg, 'Steel', (bx + side * 60 + dx, y + dy, 0), (bx + side * 60 + dx * .6, y + dy * .6, 16), .4)
            box(reg, 'Concrete', (bx + side * 60, y, 16.5), (5, 5, 1))
            box(reg, flag, (bx + side * 60, y, 18.5), (1, 3, 2))
    # 중앙 부촌 폐허: 격자를 흐트러뜨리고, 남북 대로 양옆은 비워 시야 축을 만든다
    for ix, x in enumerate(range(-1300, 1301, 200)):
        for iy, y in enumerate(range(-1900, 1901, 240)):
            x2, y2 = x + R.uniform(-70, 70), y + R.uniform(-60, 60)
            if abs(x2) < 180 or R.random() < .18 or not clear(x2, y2, 100): continue
            tower(x2, y2, ix * 30 + iy)
    # 중심 랜드마크: 가장 높은 부러진 첨탑
    box('RuinedWealthyCore', 'Steel', (260, 420, 190), (22, 22, 380))
    for f in range(1, 40):
        if f > 30 and R.random() < .5: continue
        box('RuinedWealthyCore', 'Concrete', (260, 420, f * 9), (48, 44, .6), R.uniform(-2, 2))
    for x, y, s in [(-650, 0, 160), (650, 0, 160), (0, 900, 160), (0, -900, 230)]:
        box('RuinedWealthyCore', 'PaleStone', (x, y, .05), (s, s, .1))
        item('RuinedWealthyCore', 'Cylinder', 'Concrete', (x + 60, y + 45, 1), (18, 18, 2))
        item('RuinedWealthyCore', 'Cylinder', 'Water', (x + 60, y + 45, 2.02), (14, 14, .05))
    # 릴레이 거점 표식 (Ruined Relay 상세 설계 배치 위치): 남쪽 광장 중앙
    item('RuinedWealthyCore', 'Cylinder', 'Glass', (70, -900, 3), (6, 6, 6))           # 남북 대로(x=0)를 막지 않도록 옆으로
    item('RuinedWealthyCore', 'Cylinder', 'Amber', (70, -900, 6.2), (7, 7, .4))
    # External facilities are background assets, separated by deep water and crest.
    for x in range(-5700,-3800,160):
        box('Dam','Concrete',(x,7050,30),(170,90,560),yaw=8)
        box('Dam','PaleStone',(x,7050,313),(175,110,6),yaw=8)
    for x in (7000,7400,7800):
        item('PowerStation','Cylinder','Concrete',(x,800,0),(190,190,450))
        item('PowerStation','Cylinder','Steel',(x,800,228),(150,150,8))
        box('PowerStation','Concrete',(x,150,0),(280,400,110))
    box('PowerStation','Rock',(7350,400,-200),(1500,2000,150))
    box('WasteFacility','Rock',(-7300,-4400,-200),(1500,1900,150))
    for i in range(25):
        x=R.uniform(-7900,-6700);y=R.uniform(-5100,-3700)
        item('WasteFacility','Cone',R.choice(['Rock','Rust']),(x,y,-85),(R.uniform(100,220),R.uniform(100,220),80))
    for x in (-7500,-7150):
        box('WasteFacility','Concrete',(x,-3900,-70),(260,240,110))
        item('WasteFacility','Cylinder','Concrete',(x,-3900,80),(25,25,260))
    manifest={
        'units':'meters; engine centimeter transforms', 'seed':9282026,
        'width_m':12000,'height_m':12000,'walking_speed_mps':5,
        'world_loading':'one persistent resident map; no inter-region travel or load triggers',
        'regions':REGIONS,'palette':PALETTE,'highway':HIGHWAY,'connectors':CONNECTORS,
        'groups':[{'region':k[0],'shape':k[1],'material':k[2],'instances':v} for k,v in GROUPS.items()],
        'spawn':[-4500,-400,1.5],
        'cameras':{
            'Overview':[[11000,-15500,14500],[0,0,0]],
            'NorthWasteland':[[4400,1200,4800],[0,4600,0]],
            'NorthwestSlums':[[-5600,-200,2400],[-3600,2200,0]],
            'WestIndustry':[[-5800,-2600,1800],[-4500,-400,0]],
            'SouthWasteland':[[3700,-8200,3700],[0,-4600,0]],
            'EastIndustry':[[6100,-2500,1900],[4500,-400,0]],
            'NortheastSlums':[[5500,-500,2500],[3600,2200,0]],
            'RuinedWealthyCore':[[1900,-2600,1500],[0,0,80]]}}
    (ROOT/'layout_v2.json').write_text(json.dumps(manifest,separators=(',',':')))
    return manifest

if __name__=='__main__':
    result=generate()
    print(json.dumps({'groups':len(result['groups']),'instances':sum(len(g['instances']) for g in result['groups']),
        'highway_length_m':sum(math.dist(a,b) for a,b in zip(HIGHWAY,HIGHWAY[1:]))}))
