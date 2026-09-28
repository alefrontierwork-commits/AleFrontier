from pathlib import Path
import json,html,sys
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R.parent/'territory_proposal'));from build_proposal import log
rows=[('전체','ReferenceOverview'),('북부','ReferenceNorth'),('남부','ReferenceSouth'),('서부 산업','ReferenceWest'),('동부 주거','ReferenceHousing'),('동부 산업','ReferenceEast')]
parts=['''<!doctype html><html lang="ko"><meta charset="utf-8"><title>Ash City 저폴리곤 재구성</title><style>body{margin:40px;background:#101720;color:#eef3f7;font:17px/1.65 "Malgun Gothic",sans-serif}h1{font-size:32px}h2{margin-top:50px}section{max-width:1700px;margin:auto}.pair{display:grid;grid-template-columns:1fr 1fr;gap:20px}figure{margin:0}img{width:100%;border:1px solid #354252}figcaption{color:#aabbcc;margin:8px 0}p{max-width:1100px}a{color:#ffca83}@media(max-width:900px){.pair{grid-template-columns:1fr}}</style><section><h1>Ash City: 제공 조감도와 실제 UE 재구성</h1><p>왼쪽은 사용자가 제공한 콘셉트, 오른쪽은 다시 배치한 Unreal Engine 5.7 맵입니다. 중앙 폐허·저층 시가지·양쪽 산업 지대·남북 황무지·8자 고속도로와 해안선의 관계를 저폴리곤으로 구현했습니다. 동일 카메라나 세부 외형의 1:1 복제는 아니며, 시점과 지역 비율의 차이가 남아 있습니다.</p><p>기존 맵 백업을 보존했습니다. 실시간 점령·전투·차량·트램·온라인 기능은 이번 공간 재구성에 포함하지 않습니다.</p>''']
for i,(name,stem) in enumerate(rows,1):
    parts.append(f'<h2>{i}. {html.escape(name)}</h2><div class="pair"><figure><img src="../../ash_city_portfolio_20260928/build/user_images/concept-{i}.png"><figcaption>사용자 제공 콘셉트 조감도</figcaption></figure><figure><a href="engine_views/{stem}.png"><img src="engine_views/{stem}.png"></a><figcaption>실제 UE 저폴리곤 맵, 재구성 후 촬영</figcaption></figure></div>')
parts.append('<h2>눈높이와 보행 화면</h2><div class="pair"><figure><img src="engine_views/ReferenceStreet.png"><figcaption>산업 지대 눈높이 카메라</figcaption></figure><figure><img src="engine_views/Walking.png"><figcaption>실제 PIE 캐릭터 보행</figcaption></figure></div></section></html>')
p=R/'comparison.html';p.write_text('\n'.join(parts),encoding='utf-8');log('MODIFIED','Created concept and actual UE screenshot comparison gallery',p)
print(p)
