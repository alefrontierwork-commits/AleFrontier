import json,importlib.util
from pathlib import Path
from build_proposal import log
ROOT=Path(__file__).resolve().parent;WORLD=ROOT.parent
spec=importlib.util.spec_from_file_location('geometry',WORLD/'layout_v2.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
p=WORLD/'layout.json';m=json.loads(p.read_text());removed=[]
for group in m['groups']:
    if not group['region'].startswith('Territory'):continue
    keep=[]
    for v in group['instances']:
        if v[3:6]==[12,4,2.4] and not g.clear(v[0],v[1],8):removed.append(dict(group=group['region'],position=v[:3]))
        else:keep.append(v)
    group['instances']=keep
p.write_text(json.dumps(m,separators=(',',':')),encoding='utf-8');log('MODIFIED','Removed new covers overlapping existing arterial road safety margin',p)
print(json.dumps(removed))
