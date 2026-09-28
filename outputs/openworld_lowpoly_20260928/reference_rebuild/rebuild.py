"""Rebuild city massing from the six supplied concept views; preserve validated primary routes."""
import json,math,random,importlib.util,shutil,datetime,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent;WORLD=ROOT.parent
sys.path.insert(0,str(WORLD/'territory_proposal'));from build_proposal import log
backup=WORLD/'backups'/('pre_reference_'+datetime.datetime.now().strftime('%Y%m%d_%H%M%S'));backup.mkdir()
for src in [WORLD/'layout.json',WORLD/'AshCity/Content/AshCity/Maps/L_AshCity.umap']:
    dest=backup/src.name;shutil.copy2(src,dest);log('MODIFIED','Backed up map before image-led lowpoly rebuild',dest)
for folder in ['territory_proposal','evidence']:
    for src in (WORLD/folder).glob('*.json'):
        dest=backup/(folder+'_'+src.name);shutil.copy2(src,dest)
    log('MODIFIED','Preserved previous validation evidence',backup)
m=json.loads((WORLD/'layout.json').read_text())
spec=importlib.util.spec_from_file_location('geo',WORLD/'layout_v2.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
r=random.Random(290926)
paths=[(p['a'],p['b']) for p in m['territory_paths']]
sites=m['territory_sites']
def free(x,y,rad=30):
    return g.clear(x,y,rad) and all(g.seg_dist(x,y,a,b)>rad+22 for a,b in paths) and all(math.hypot(x-s['x'],y-s['y'])>rad+110 for s in sites) and math.hypot(x,y+950)>rad+95
keep=[]
for group in m['groups']:
    reg=group['region']
    if reg in ('NorthwestSlums','NortheastSlums','RuinedWealthyCore','WestIndustry','EastIndustry','NorthWasteland','SouthWasteland'):continue
    if reg=='Boundary' and group['shape']=='Cone':continue
    if reg.startswith('Territory') and reg!='TerritoryRoads':
        # Remove artificial 200m white slabs and glowing perimeter stripes; retain identity structures.
        group['instances']=[v for v in group['instances'] if not (v[5]<.4 and (v[3]>100 or v[4]>100))]
    if group['instances']:keep.append(group)
m['groups']=keep
counts={'houses':0,'warehouses':0,'towers':0,'camps':0}
def house(reg,x,y,w,d,h,yaw=0):
    g.box(reg,'Concrete',(x,y,h/2),(w,d,h),yaw)
    g.box(reg,r.choice(['RoofBlue','RoofGrey','Rust']),(x,y,h+.6),(w+2,d+2,1.2),yaw)
    if r.random()<.35:g.box(reg,'Amber',(x,y-d/2-.3,2),(2,.4,2))
def district_road(reg,a,b,width=16):g.beam(reg,'Road',(*a,.025),(*b,.025),width,.05)
# Broad contiguous housing bands rather than isolated round scatter patches.
for side in (-1,1):
    reg='NorthwestSlums' if side<0 else 'NortheastSlums'
    for yy in range(-3400,3750,78):
        for xx in range(1450,5590,78):
            if 3150<xx and -1770<yy<1180:continue
            x=side*(xx+r.uniform(-9,9));y=yy+r.uniform(-9,9)
            if int(xx/78)%7==0 or int((yy+3400)/78)%8==0:continue
            if r.random()<.1 or not free(x,y,38):continue
            house(reg,x,y,r.uniform(26,43),r.uniform(25,45),r.uniform(8,20),r.choice([0,0,6,-5]));counts['houses']+=1
    for yy in (-3160,-2540,-1920,1320,1940,2560,3180):district_road(reg,(side*1450,yy),(side*5600,yy),20)
    for xx in (1700,2300,2900,3500,4100,4700,5300):
        for a,b in [(-3400,-1820),(1250,3700)]:district_road(reg,(side*xx,a),(side*xx,b),18)
# Warehouse districts share street scale with surrounding housing.
for side in (-1,1):
    reg='WestIndustry' if side<0 else 'EastIndustry'
    for xx in range(3300,5540,230):
        for yy in range(-1590,1070,190):
            x=side*xx;y=yy
            if not free(x,y,100):continue
            w=r.uniform(110,145);d=r.uniform(60,90);h=r.uniform(22,38)
            house(reg,x,y,w,d,h);counts['warehouses']+=1
            for j in range(3):g.box(reg,r.choice(['Steel','Rust','RoofBlue']),(x-w*.35+j*30,y+d*.7,5),(24,10,10))
    for yy in range(-1700,1250,380):district_road(reg,(side*3150,yy),(side*5650,yy),32)
    for xx in (3200,3660,4120,4580,5040,5500):district_road(reg,(side*xx,-1770),(side*xx,1230),26)
    if side<0:
        for k in range(5):
            y=-800+k*24
            for off in (-3,3):g.beam(reg,'Steel',(-5570,y+off,.16),(-3360,y+off,.16),.7,.3)
        for x,y in [(-4900,-1320),(-3700,200)]:
            if free(x,y,65):g.gantry_crane(reg,x,y,85,55)
    else:
        for x,y in [(5310,990),(5230,990),(5400,990),(5350,-1480)]:
            if free(x,y,32):g.item(reg,'Cylinder','PaleStone',(x,y,23),(48,48,46))
# Central ruins: wider building footprints, solid broken cores and open upper frames.
for x0 in range(-1370,1400,230):
    for y0 in range(-2420,2440,255):
        x=x0+r.uniform(-32,32);y=y0+r.uniform(-34,34)
        if not free(x,y,92) or r.random()<.1:continue
        w=r.uniform(75,115);d=r.uniform(65,110);h=r.uniform(260,560)
        reg='RuinedWealthyCore';counts['towers']+=1
        g.box(reg,'Steel',(x,y,h*.32),(w*.6,d*.6,h*.64))
        for xx in (-w/2,w/2):
            for yy in (-d/2,d/2):g.box(reg,'Concrete',(x+xx,y+yy,h/2),(5,5,h*r.uniform(.83,1.08)))
        for z in range(12,int(h),18):
            if z>h*.7 and r.random()<.3:continue
            g.box(reg,'RoofGrey',(x,y,z),(w,d,2))
            if z<h*.55:g.box(reg,'Concrete',(x-w*.5,y,z+7),(4,d,14))
        for j in range(4):g.box(reg,'Concrete',(x+r.uniform(-w*.5,w*.5),y+r.uniform(-d*.5,d*.5),3),(r.uniform(12,30),12,6),r.uniform(0,180))
    district_road('RuinedWealthyCore',(x0,-2520),(x0,2520),24)
for y in range(-2500,2600,510):district_road('RuinedWealthyCore',(-1460,y),(1460,y),24)
# Central navigation landmark, deliberately off the cardinal road.
g.item('RuinedWealthyCore','Cylinder','Concrete',(260,420,12),(135,135,24))
g.item('RuinedWealthyCore','Cone','Steel',(260,420,170),(70,70,320))
# Wasteland uses sparse building clusters; south crater is a lowpoly visual landform.
for reg,sign in [('NorthWasteland',1),('SouthWasteland',-1)]:
    for _ in range(330):
        x=r.uniform(-5100,5100);y=sign*r.uniform(3920,5600)
        if not free(x,y,45) or (sign<0 and math.hypot(x-3400,y+4660)<650):continue
        house(reg,x,y,r.uniform(15,32),r.uniform(15,30),r.uniform(4,12),r.uniform(-20,20));counts['camps']+=1
    for x,y in [(sign*900,sign*4550),(-sign*3200,sign*5050)]:
        if free(x,y,35):g.antenna(reg,x,y,110)
g.item('SouthWasteland','Cylinder','Water',(3400,-4660,.1),(850,850,.2))
for i in range(28):
    a=i*math.tau/28;x=3400+math.cos(a)*510;y=-4660+math.sin(a)*510
    if free(x,y,110):g.box('SouthWasteland','Rock',(x,y,45),(140,140,r.uniform(90,140)),math.degrees(a),pitch=18)
# Irregular rock silhouettes replace repeated cone mountains.
for i in range(130):
    x=r.uniform(-7800,7800);y=r.uniform(6600,7900);h=r.uniform(450,1500)
    g.box('Backdrop','Rock',(x,y,h*.28),(r.uniform(260,650),r.uniform(450,900),h),r.uniform(0,180),pitch=r.uniform(-24,24),roll=r.uniform(-22,22))
for side in (-1,1):
    for y in range(-6250,6400,240):
        g.box('Boundary','Rock',(side*r.uniform(6030,6350),y,-100),(r.uniform(130,300),r.uniform(180,350),r.uniform(250,430)),r.uniform(-30,30),pitch=r.uniform(-12,12))
m['groups'] += [dict(region=k[0],shape=k[1],material=k[2],instances=v) for k,v in g.GROUPS.items()]
m['reference_rebuild']={'source':'six user supplied concept aerials','scope':'lowpoly architectural massing and district continuity; existing primary routes and 20 site positions retained','counts':counts,'backup':str(backup)}
(WORLD/'layout.json').write_text(json.dumps(m,separators=(',',':')),encoding='utf-8');log('MODIFIED','Rebuilt lowpoly urban massing from provided concept images',WORLD/'layout.json')
report=ROOT/'generation.json';report.write_text(json.dumps(dict(status='GENERATED_NOT_ENGINE_VERIFIED',groups=len(m['groups']),instances=sum(len(g['instances']) for g in m['groups']),**m['reference_rebuild']),indent=2));log('MODIFIED','Saved rebuild generation evidence',report)
print(report.read_text())
