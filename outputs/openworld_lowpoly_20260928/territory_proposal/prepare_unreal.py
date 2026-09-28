"""Back up v2 and build the approved territory geometry manifest."""
import importlib.util,json,math,shutil,datetime
from pathlib import Path
from build_proposal import log
ROOT=Path(__file__).resolve().parent; WORLD=ROOT.parent
plan=json.loads((ROOT/'territory_plan.json').read_text(encoding='utf-8'))
backup=WORLD/'backups'/('pre_territory_'+datetime.datetime.now().strftime('%Y%m%d_%H%M%S'))
backup.mkdir(parents=True,exist_ok=False)
for src in [WORLD/'layout.json',WORLD/'AshCity/Content/AshCity/Maps/L_AshCity.umap']:
    dst=backup/src.name;shutil.copy2(src,dst);log('MODIFIED','Backed up pre-territory world',dst)
for src in (WORLD/'evidence').glob('*.json'):
    dst=backup/src.name;shutil.copy2(src,dst);log('MODIFIED','Preserved previous verification',dst)
m=json.loads((WORLD/'layout.json').read_text())
spec=importlib.util.spec_from_file_location('geometry',WORLD/'layout_v2.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
segments=[(a,b) for r in plan['proposed_routes'] for a,b in zip(r['points'],r['points'][1:])]
for a,b in plan['proposed_reinforcement_links']:
    sa=next(s for s in plan['landmarks'] if s['id']==a);sb=next(s for s in plan['landmarks'] if s['id']==b)
    if sa['zone']==sb['zone']=='industry':segments.append(([sa['x'],sa['y']],[sb['x'],sb['y']]))
removed=0
for group in m['groups']:
    if group['region'] in ('Ground','Backdrop','Boundary','Highway','AccessRoads','Dam','PowerStation','WasteFacility'):continue
    kept=[]
    for v in group['instances']:
        x,y,z,sx,sy,sz,*_=v
        radius=math.hypot(sx,sy)/2
        in_site=any(math.hypot(x-s['x'],y-s['y'])<135+radius for s in plan['landmarks'])
        in_route=any(g.seg_dist(x,y,a,b)<18+radius for a,b in segments)
        if in_site or in_route:removed+=1
        else:kept.append(v)
    group['instances']=kept
for a,b in segments:g.beam('TerritoryRoads','Road',(*a,.06),(*b,.06),24,.12)
for s in plan['landmarks']:
    reg='Territory'+s['id'];x,y=s['x'],s['y'];west=s['faction']=='west';color='BioGlow' if west else 'CyberCyan'
    g.box(reg,'PaleStone',(x,y,.08),(200,200,.16))
    # Continuous drive/walk corridor through the plaza; covers stay off its cross axes.
    for dx,dy in [(-70,-55),(70,-55),(-70,55),(70,55)]:
        g.box(reg,'Concrete',(x+dx,y+dy,1.2),(12,4,2.4))
    for dx in (-98,98):g.box(reg,color,(x+dx,y,.22),(1.5,196,.3))
    for dy in (-98,98):g.box(reg,color,(x,y+dy,.22),(196,1.5,.3))
    # Offset the identity landmark from the traversable objective center.
    lx,ly=x,y+70
    n=int(s['id'][1:])
    if n==1:
        if west:g.bio_spire(reg,lx,ly,28)
        else:g.robot_arm(reg,lx,ly)
    elif n==5:
        if west:g.gene_tree(reg,lx,ly)
        else:g.dormant_mech(reg,lx,ly,180)
    elif n==6:
        if west:g.water_tower(reg,lx,ly,42)
        else:g.antenna(reg,lx,ly,70)
    elif n==3:
        for dx in (-35,0,35):g.item(reg,'Cylinder' if not west else 'Cube','Steel',(lx+dx,ly,9),(22,20,18))
    elif n==4:
        if west:g.gantry_crane(reg,lx,ly,65,40)
        else:g.box(reg,'Steel',(lx,ly,12),(90,45,24))
    else:
        g.box(reg,'Concrete',(lx,ly,9),(55,32,18))
        g.item(reg,'Sphere' if west else 'Cylinder',color,(lx,ly,26),(17,17,16))
    # A nonblocking capture console indicates the future interaction point.
    g.box(reg,color,(x+22,y-20,1.2),(1.2,1.2,2.4))
m['groups']=[v for v in m['groups'] if v['instances']]
m['groups'] += [dict(region=r,shape=s,material=c,instances=v) for (r,s,c),v in g.GROUPS.items()]
m['spawn']=[70,-900,1.5]
m['territory_sites']=plan['landmarks'];m['territory_paths']=[dict(a=a,b=b) for a,b in segments]
m['implementation_scope']='static territorial blockout; no capture AI vehicles tram or multiplayer gameplay'
out=WORLD/'layout.json';out.write_text(json.dumps(m,separators=(',',':')),encoding='utf-8');log('MODIFIED','Applied approved territory geometry manifest',out)
report=ROOT/'implementation_manifest.json';report.write_text(json.dumps(dict(backup=str(backup),removed_instances=removed,groups=len(m['groups']),instances=sum(len(v['instances']) for v in m['groups']),sites=20),indent=2));log('MODIFIED','Saved manifest generation receipt',report)
print(report.read_text())
