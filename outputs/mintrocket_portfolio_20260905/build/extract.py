from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as E
from PIL import Image,ImageOps,ImageDraw
import json
root=Path(r'C:/AleFrontier/outputs/mintrocket_portfolio_20260905')
src=Path(r'C:/Users/ahnse/OneDrive/바탕 화면/입사 지원/2026_08/[슈퍼캣  Project OQ] 레벨 디자인 기획자 모집 (경력)/안성찬_경력기술서_슈퍼캣_수정본.docx')
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
with ZipFile(src) as z:
 rels={x.attrib['Id']:x.attrib['Target'] for x in E.fromstring(z.read('word/_rels/document.xml.rels'))}
 doc=E.fromstring(z.read('word/document.xml'))
 record=[]
 for p in doc.findall('.//w:p',ns):
  t=''.join(n.text or '' for n in p.findall('.//w:t',ns))
  if t: record.append(t)
  for b in p.findall('.//a:blip',ns):
   rid=b.attrib.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')
   if rid:
    target=rels[rid]; dest=root/'assets'/Path(target).name
    dest.write_bytes(z.read('word/'+target)); record.append('IMAGE: '+dest.name)
 (root/'build'/'source-evidence.txt').write_text('\n'.join(record),encoding='utf-8')
imgs=[]
for p in (root/'assets').glob('image*'):
 try:
  im=Image.open(p).convert('RGB'); print(p.name,im.size)
  canvas=Image.new('RGB',(400,250),'white'); thumb=ImageOps.contain(im,(400,215)); canvas.paste(thumb,((400-thumb.width)//2,0)); ImageDraw.Draw(canvas).text((8,226),p.name,fill='black'); imgs.append(canvas)
 except Exception as e: print(str(e))
sheet=Image.new('RGB',(1200,250*((len(imgs)+2)//3)),'#ddd')
for i,im in enumerate(imgs):sheet.paste(im,((i%3)*400,(i//3)*250))
sheet.save(root/'build'/'source-contact.jpg')
