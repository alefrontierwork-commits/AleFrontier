import json,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
WORLD=Path('C:/AleFrontier/outputs/openworld_lowpoly_20260928');ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(WORLD/'territory_proposal'));from build_proposal import log
plan=json.loads((WORLD/'territory_proposal/territory_plan.json').read_text(encoding='utf-8'))
im=Image.open(ROOT/'world_geometry.png').convert('RGB');d=ImageDraw.Draw(im);font=ImageFont.truetype('C:/Windows/Fonts/malgunbd.ttf',31)
for s in plan['landmarks']:
    x=(s['x']+7200)/6;y=(7200-s['y'])/6;c='#7BE38A' if s['faction']=='west' else '#38D6F0'
    d.ellipse((x-15,y-15,x+15,y+15),fill=c,outline='#FFAC65' if s['highway_gate'] else '#FFFFFF',width=4)
    d.text((x+20,y-35),s['id'],font=font,fill='white',stroke_width=4,stroke_fill='#101a24')
im=im.crop((195,195,2205,2205));im.save(ROOT/'world_sites.png');log('MODIFIED','Rendered actual geometry with site IDs',ROOT/'world_sites.png')
for side in ('west','east'):
    im=Image.open(WORLD/'territory_proposal'/f'{side}_industry.png').crop((60,145,1535,1456))
    p=ROOT/f'{side}_routes.png';im.save(p);log('MODIFIED','Prepared route diagram crop',p)
