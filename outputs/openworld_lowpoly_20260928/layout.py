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
    for region,cx in [('NorthwestSlums',-3600),('NortheastSlums',3600)]:
        for x in range(int(cx-1300),int(cx+1300),65):
            box(region,'Road',(x+32.5,2300,.025),(7,2800,.05))
        for y in range(900,3700,65):
            box(region,'Road',(cx,y+32.5,.025),(2600,7,.05))
        for x in range(int(cx-1300),int(cx+1300),65):
            for y in range(900,3700,65):
                if not clear(x,y,22): continue
                for dx,dy in [(-14,-14),(14,-14),(-14,14),(14,14)]:
                    if R.random()<.83: hut(region,x+dx+R.uniform(-2,2),y+dy+R.uniform(-2,2))
    for region,cx in [('WestIndustry',-4500),('EastIndustry',4500)]:
        for x in range(int(cx-850),int(cx+850),220):
            box(region,'Road',(x+95,-550,.03),(14,2500,.06))
        for y in range(-1800,650,190):
            box(region,'Road',(cx,y-80,.03),(1780,14,.06))
        for x in range(int(cx-850),int(cx+850),220):
            for y in range(-1800,650,190):
                if not clear(x,y,90):continue
                box(region,'Rock',(x,y,.015),(150,135,.03))
                box(region,'Concrete',(x,y,9),(110,65,18))
                box(region,'RoofGrey',(x,y,18.2),(113,68,.5))
                for k in (-2,-1,0,1,2):
                    box(region,'Steel',(x+k*18,y-32.7,4),(10,.6,8))
                    box(region,'Rust',(x+k*18,y-55,2),(6,12,4))
                for _ in range(4):
                    box(region,R.choice(['RoofBlue','Rust']),(x+R.uniform(-45,45),y+55,2.6),(12,3,5.2))
    for region,cy in [('NorthWasteland',4700),('SouthWasteland',-4700)]:
        for _ in range(650):
            x=R.uniform(-5400,5400); y=cy+R.uniform(-850,850)
            if not clear(x,y,25):continue
            if R.random()<.62:hut(region,x,y)
            else:
                item(region,'Cone','Rock',(x,y,2),(R.uniform(5,18),R.uniform(5,18),4))
        for x in range(-4400,4600,550):
            y=cy+R.uniform(-300,300)
            if not clear(x,y,20):continue
            for dx,dy in [(-5,-5),(-5,5),(5,-5),(5,5)]:
                beam(region,'Steel',(x+dx,y+dy,0),(x+dx*.25,y+dy*.25,45),.6)
            box(region,'Steel',(x,y,35),(24,1.2,1.2))
    for cx in (-3300,3300):
        for x in range(cx-900,cx+900,65):
            for y in range(-3500,-2350,65):
                if clear(x,y,25):
                    for dx,dy in [(-14,-14),(14,-14),(-14,14),(14,14)]:
                        if R.random()<.8:hut('SouthWasteland',x+dx,y+dy)
    for ix,x in enumerate(range(-1300,1301,200)):
        for iy,y in enumerate(range(-1900,1901,240)):
            if not clear(x,y,100):continue
            tower(x+R.uniform(-15,15),y+R.uniform(-15,15),ix*30+iy)
    for x,y in [(-650,0),(650,0),(0,-900),(0,900)]:
        box('RuinedWealthyCore','PaleStone',(x,y,.05),(160,160,.1))
        item('RuinedWealthyCore','Cylinder','Concrete',(x+60,y+45,1),(18,18,2))
        item('RuinedWealthyCore','Cylinder','Water',(x+60,y+45,2.02),(14,14,.05))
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
    (ROOT/'layout.json').write_text(json.dumps(manifest,separators=(',',':')))
    return manifest

if __name__=='__main__':
    result=generate()
    print(json.dumps({'groups':len(result['groups']),'instances':sum(len(g['instances']) for g in result['groups']),
        'highway_length_m':sum(math.dist(a,b) for a,b in zip(HIGHWAY,HIGHWAY[1:]))}))
