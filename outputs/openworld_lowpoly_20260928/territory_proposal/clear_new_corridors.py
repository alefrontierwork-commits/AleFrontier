"""Clear low new geometry from verified corridor centerlines, preserving floors."""
import json,math,importlib.util
from pathlib import Path
from build_proposal import log
ROOT=Path(__file__).resolve().parent;WORLD=ROOT.parent
spec=importlib.util.spec_from_file_location('geometry',WORLD/'layout_v2.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
p=WORLD/'layout.json';m=json.loads(p.read_text());removed=[]
for group in m['groups']:
    if not group['region'].startswith('Territory') or group['region']=='TerritoryRoads':continue
    keep=[]
    for v in group['instances']:
        x,y,z,sx,sy,sz,yaw,pitch,roll=v
        vertical=abs(sz*math.cos(math.radians(pitch)))+abs(sx*math.sin(math.radians(pitch)))+abs(sy*math.sin(math.radians(roll)))
        low=(z-vertical/2<2.6 and z+vertical/2>.5)
        radius=math.hypot(sx,sy)/2
        overlaps=any(g.seg_dist(x,y,t['a'],t['b'])<radius+3 for t in m['territory_paths'])
        if low and overlaps:removed.append(dict(group=group['region'],position=v[:3],size=v[3:6]))
        else:keep.append(v)
    group['instances']=keep
m['groups']=[v for v in m['groups'] if v['instances']]
p.write_text(json.dumps(m,separators=(',',':')),encoding='utf-8');log('MODIFIED','Cleared low root beams covers and consoles from new route centerlines',p)
out=ROOT/'corridor_corrections.json';out.write_text(json.dumps(removed,indent=2));log('MODIFIED','Saved instance-level route correction record',out)
print('removed',len(removed));print(json.dumps(removed[:8]))
