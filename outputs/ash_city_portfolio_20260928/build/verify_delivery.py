import json,zipfile,xml.etree.ElementTree as ET,sys
from pathlib import Path
import pymupdf
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
WORLD=Path('C:/AleFrontier/outputs/openworld_lowpoly_20260928')
sys.path.insert(0,str(WORLD/'territory_proposal'));from build_proposal import log
checks=[]
def check(name,passed):checks.append(dict(name=name,passed=bool(passed)))
ppt=ROOT/'final/안성찬_포트폴리오_AshCity_검수본.pptx';pdf=ROOT/'final/안성찬_포트폴리오_AshCity_검수본.pdf'
ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
with zipfile.ZipFile(ppt) as z:
    slides=[n for n in z.namelist() if n.startswith('ppt/slides/slide') and n.endswith('.xml')]
    check('18 editable slides',len(slides)==18)
    texts=[' '.join(ET.fromstring(z.read(n)).itertext()) for n in slides]
    plain='\n'.join(texts)
    check('scope and authorship explicit',all(s in plain for s in ('AI','미구현','설계: 안성찬','20개 거점')))
    check('native text retained',all(ET.fromstring(z.read(n)).findall('.//a:t',ns) for n in slides))
doc=pymupdf.open(pdf);check('18 PDF pages',len(doc)==18)
pdftext='\n'.join(p.get_text() for p in doc)
check('PDF Korean selectable text',all(s in pdftext for s in ('점령','거점','안성찬')))
for i,page in enumerate(doc):
    check(f'page {i+1} landscape',page.rect.width>page.rect.height)
renders=list((ROOT/'build/powerpoint_render').glob('slide-*.png'))
check('18 native PowerPoint renders',len(renders)==18)
for p in renders:
    with Image.open(p) as im:check(p.stem+' has rendered dimensions',im.size==(1600,900))
for filename in ('engine_review.json','runtime_walk.json','territory_collision.json'):
    data=json.loads((WORLD/'territory_proposal'/filename).read_text());check(filename+' PASS',data['status']=='PASS')
walk=json.loads((WORLD/'territory_proposal/runtime_walk.json').read_text())
check('13 walking samples',len(walk['samples'])==13 and all(s['grounded'] and s['distance_m']>33 for s in walk['samples']))
report=dict(status='PASS' if all(c['passed'] for c in checks) else 'FAIL',total=len(checks),checks=checks,scope='file structure, text, rendered page availability and engine evidence consistency; visual review separate')
out=ROOT/'build/delivery_check.json';out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');log('MODIFIED','Saved deliverable verification report',out)
log('VERIFIED' if report['status']=='PASS' else 'VERIFY_FAILED','Ran verify_delivery.py',out,f"{report['status']} {sum(c['passed'] for c in checks)}/{len(checks)}")
print(json.dumps({k:v for k,v in report.items() if k!='checks'}));print([c for c in checks if not c['passed']])
raise SystemExit(0 if report['status']=='PASS' else 1)
