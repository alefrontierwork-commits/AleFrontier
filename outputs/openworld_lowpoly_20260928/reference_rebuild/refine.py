import json,math,random,importlib.util,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent;W=ROOT.parent
sys.path.insert(0,str(W/'territory_proposal'));from build_proposal import log
spec=importlib.util.spec_from_file_location('geo',W/'layout_v2.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
m=json.loads((W/'layout.json').read_text());r=random.Random(829)
def halfwidth(y):return 6000 if abs(y)<=3850 else 6000-(abs(y)-3850)/(6000-3850)*(2500 if y>0 else 3000)
m['coast_halfwidth']={'flat_until':3850,'max_y':6000,'center_width':6000,'north_tip':3500,'south_tip':3000}
out=[]
for a in m['groups']:
    reg=a['region']
    if reg in ('Ground','Boundary'):continue
    if reg in ('NorthWasteland','SouthWasteland'):a['instances']=[v for v in a['instances'] if abs(v[0])+max(v[3],v[4])/2<halfwidth(v[1])-45]
    if reg in ('NorthwestSlums','NortheastSlums') and a['material']!='Road':
        for v in a['instances']:v[3]*=1.22;v[4]*=1.22
    if reg in ('WestIndustry','EastIndustry') and a['material'] not in ('Road','Steel'):
        for v in a['instances']:
            if v[3]>90 and v[4]>50:v[3]*=1.1;v[4]*=1.1
    if a['instances']:out.append(a)
# Lowpoly stepped shoreline with a continuous retaining wall on the true perimeter.
outline=[]
for side in (1,-1):
    ys=list(range(-6000,6001,100))
    if side<0:ys.reverse()
    outline.extend([(side*halfwidth(y),y) for y in ys])
for ya in range(-6000,6000,100):
    wb=min(halfwidth(ya),halfwidth(ya+100))
    g.box('Ground','Earth',(0,ya+50,-130),(wb*2,100,260))
for a,b in zip(outline,outline[1:]+outline[:1]):
    g.beam('Boundary','Rock',(*a,-125),(*b,-125),35,270)
    mid=((a[0]+b[0])/2,(a[1]+b[1])/2)
    if math.dist(a,b)<500:
        norm=math.hypot(*mid);x=mid[0]+mid[0]/norm*55;y=mid[1]+mid[1]/norm*55
        g.box('Boundary','Rock',(x,y,-100),(r.uniform(85,155),r.uniform(95,180),r.uniform(260,360)),r.uniform(0,180),pitch=r.uniform(-12,12))
# The underlying road remains at the tested elevation. Wider side ribbon improves aerial readability.
m['palette']['RoadAmber']=[.8,.32,.065]
for a,b in zip(m['highway'],m['highway'][1:]):
    g.beam('Highway','Road',(*a[:2],a[2]-.3),(*b[:2],b[2]-.3),70,.6)
    dx=b[0]-a[0];dy=b[1]-a[1];n=math.hypot(dx,dy)
    for side in (-1,1):
        ox=-dy/n*side*32;oy=dx/n*side*32
        g.beam('Highway','RoadAmber',(a[0]+ox,a[1]+oy,a[2]+.015),(b[0]+ox,b[1]+oy,b[2]+.015),2.2,.025)
out += [dict(region=k[0],shape=k[1],material=k[2],instances=v) for k,v in g.GROUPS.items()]
d={}
for a in out:d.setdefault((a['region'],a['shape'],a['material']),[]).extend(a['instances'])
m['groups']=[dict(region=k[0],shape=k[1],material=k[2],instances=v) for k,v in d.items()]
(W/'layout.json').write_text(json.dumps(m,separators=(',',':')),encoding='utf-8');log('MODIFIED','Tapered island coastline and increased highway readability',W/'layout.json')
print('refined',len(m['groups']),sum(len(g['instances']) for g in m['groups']))
