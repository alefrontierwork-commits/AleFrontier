from pathlib import Path
import zipfile,xml.etree.ElementTree as ET,json
from pypdf import PdfReader
root=Path(__file__).resolve().parent
ppt=root/'final_v3/안성찬_레벨디자인_문서.pptx'
pdf=root/'final_v3/안성찬_레벨디자인_문서.pdf'
ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
with zipfile.ZipFile(ppt) as z:
    slides=[ET.fromstring(z.read(f'ppt/slides/slide{i}.xml')) for i in range(1,11)]
    texts=[' '.join(n.text or '' for n in s.findall('.//a:t',ns)) for s in slides]
    assert len([n for n in z.namelist() if n.startswith('ppt/slides/slide') and n.endswith('.xml')])==10
    alltext='\n'.join(texts)
    for word in ['정보 2장','보스룸','재정비','통로','고정 시작점','약 2초','복귀 불가','엔진 전면','16×16m']:
        assert word in alltext,word
    for old in ['네 문양','4문양','쿼터뷰','허브 4방향']:
        assert old not in alltext,old
    for i in [3,4,6,7]:
        shapes=slides[i-1].findall('.//{http://schemas.openxmlformats.org/presentationml/2006/main}sp')
        assert len(shapes)>15,('native diagram',i)
reader=PdfReader(pdf)
assert len(reader.pages)==10
for i,page in enumerate(reader.pages):
    assert len(page.extract_text())>80,('empty PDF page',i)
result={'status':'PASS','slides':10,'pdf_pages':10,'native_diagram_slides':[3,4,6,7],'coverage':'map, information positions, unlock cinematic, optional preparation, pacing, concept','stale_rules':False}
(root/'build/content_qa.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(result,ensure_ascii=True))
