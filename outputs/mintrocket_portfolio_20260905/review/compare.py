from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as E
import re,json,hashlib
root=Path('C:/AleFrontier/outputs/mintrocket_portfolio_20260905')
ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
def get(p):
 with ZipFile(p) as z:
  out=[]
  for i in range(1,13):
   xml=E.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
   texts=[n.text or '' for n in xml.findall('.//a:t',ns)]
   rel=E.fromstring(z.read(f'ppt/slides/_rels/slide{i}.xml.rels'))
   links=[r.attrib.get('Target') for r in rel if r.attrib.get('Type','').endswith('/hyperlink')]
   out.append({'slide':i,'text':texts,'links':links,'images':sum(1 for x in xml.iter() if x.tag.endswith('}pic'))})
  return out
old=get(root/'final/안성찬_민트로켓_포트폴리오.pptx');new=get(root/'review/canva-downloaded.pptx')
norm=lambda s:re.sub(r'\s+','',s)
result=[]
for a,b in zip(old,new):
 joined=norm(''.join(b['text']))
 missing=[t for t in a['text'] if norm(t) not in joined]
 result.append({'slide':a['slide'],'original_text_runs':len(a['text']),'download_text_runs':len(b['text']),'missing_text':missing,'original_images':a['images'],'download_images':b['images'],'hyperlinks':b['links']})
(root/'review/comparison.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
(root/'review/downloaded-text.json').write_text(json.dumps(new,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
