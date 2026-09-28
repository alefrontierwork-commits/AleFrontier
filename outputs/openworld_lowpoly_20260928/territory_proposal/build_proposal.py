"""Build a design proposal only. Never loads or changes Unreal assets."""
import base64
import hashlib
import html
import json
import math
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
WORLD = ROOT.parent
REPO = WORLD.parents[1]
FONT = 'C:/Windows/Fonts/malgun.ttf'

def log(event, summary, artifact=None, evidence=None):
    args = ['powershell', '-ExecutionPolicy', 'Bypass', '-File', str(REPO/'scripts/log_obsidian_event.ps1'),
            '-Event', event, '-Task', 'Ash City territory proposal', '-Summary', summary]
    if artifact: args += ['-Artifact', str(artifact)]
    if evidence: args += ['-Evidence', evidence]
    subprocess.run(args, check=True, capture_output=True)

def save(path, content):
    path.write_text(content, encoding='utf-8')
    log('MODIFIED', 'Saved design proposal artifact', path)

# Names, locations and gate membership are design proposals, not user decisions.
ROWS = [
 ('W01','생체 첨탑',-4300,950,'industry',False,'기존 랜드마크 중심'),
 ('W02','배양 돔 연구소',-5050,150,'industry',False,'기존 돔 인근'),
 ('W03','철도 조차장',-4550,-750,'industry',False,'기존 선로 인근'),
 ('W04','크레인 물류기지',-4300,-1450,'industry',False,'기존 크레인 중심'),
 ('W05','유전자 거목 관문',-2100,650,'industry',True,'기존 거목 중심'),
 ('W06','급수탑 정수장',-3300,2650,'slums',False,'기존 급수탑 중심'),
 ('W07','시장 생체의료원',-4600,3050,'slums',False,'신규 제안'),
 ('W08','동부 검역 관문',-2350,2150,'slums',True,'신규 제안'),
 ('W09','남부 재생 시설',-3700,-2750,'transition',False,'신규 제안'),
 ('W10','남동 보급 관문',-2250,-3100,'transition',True,'신규 제안'),
 ('E01','거대 로봇 팔',4150,950,'industry',False,'기존 로봇 팔 중심'),
 ('E02','정유 제어소',4950,300,'industry',False,'기존 정유 시설 인근'),
 ('E03','탱크 압력 관리소',4700,-650,'industry',False,'기존 탱크 지대 인근'),
 ('E04','드론 격납기지',4350,-1650,'industry',False,'기존 격납고 사이'),
 ('E05','휴면 전투 기계 관문',2100,650,'industry',True,'기존 전투 기계 중심'),
 ('E06','통신탑 관제소',3750,2650,'slums',False,'기존 통신탑 중심'),
 ('E07','수로 정비 공장',4800,2150,'slums',False,'신규 제안'),
 ('E08','북서 전력 관문',2350,3150,'slums',True,'신규 제안'),
 ('E09','남부 축전 시설',3850,-3050,'transition',False,'신규 제안'),
 ('E10','남서 수송 관문',2000,-2450,'transition',True,'신규 제안'),
]
sites = [dict(id=i, name=n, x=x, y=y, faction='west' if i[0]=='W' else 'east',
              zone=z, highway_gate=g, basis=b) for i,n,x,y,z,g,b in ROWS]
# Distinct attack-side starts; the center is a tutorial area, not a guaranteed permanent base.
routes = [
 dict(id='W_FRONT', faction='west', kind='front', enemy='상대 진영 정규군 / 강함',
      points=[[-900,0],[-1650,0],[-2100,650],[-3000,850],[-4300,950]],
      nodes=['W-S1 경계 초소','W05 거목 관문','W-M1 배양 진입로','W01 생체 첨탑']),
 dict(id='W_FLANK', faction='west', kind='flank', enemy='접근로: 군소 세력 / 약함, 최종 거점: 상대 진영',
      points=[[-900,-900],[-2000,-1950],[-3300,-1850],[-4300,-1450],[-4550,-750],[-5050,150],[-4300,950]],
      nodes=['W-S2 고철 통행소','W04 물류기지','W03 조차장','W02 배양 돔','W01 생체 첨탑']),
 dict(id='E_FRONT', faction='east', kind='front', enemy='상대 진영 정규군 / 강함',
      points=[[900,0],[1650,0],[2100,650],[3200,1150],[4150,950]],
      nodes=['E-S1 경계 초소','E05 전투 기계 관문','E-M1 조립 진입로','E01 로봇 팔']),
 dict(id='E_FLANK', faction='east', kind='flank', enemy='접근로: 군소 세력 / 약함, 최종 거점: 상대 진영',
      points=[[900,-900],[1850,-2050],[2900,-2050],[4350,-1650],[4700,-650],[4950,300],[4150,950]],
      nodes=['E-S2 폐배터리 거래소','E04 격납기지','E03 압력 관리소','E02 정유 제어소','E01 로봇 팔']),
]
links = [['W02','W01'],['W03','W05'],['W04','W03'],['W06','W08'],['W09','W10'],
         ['E02','E01'],['E04','E05'],['E03','E02'],['E06','E08'],['E09','E10']]
rules = dict(start='central_tutorial', faction_choice='after_tutorial',
             major_count_per_faction=10, major_in_north_south_wasteland=False,
             solo_recapture='active_play_only', online_recapture='connected_players >= 1',
             highway_acquire='all_enemy_outer_major_sites_captured',
             highway_loss='any_required_site_lost -> whole_highway_neutral',
             tutorial_safe='until_tutorial_complete',
             vehicles=['호버 보드','공중 부양 보드','공중 부양 바이크','자율 주행 차'],
             tram='high_speed_figure_eight', abilities=['은신','사격','근접','마법'])
data = dict(status='DESIGN_PROPOSAL_NOT_IMPLEMENTED', units='meters; X east Y north',
            confirmed_rules=rules, landmarks=sites, proposed_routes=routes,
            proposed_reinforcement_links=links,
            proposed_wasteland_boundary_abs_y=3800,
            proposed_tutorial=dict(center=[70,-900],radius_m=250),
            source_layout_sha256=hashlib.sha256((WORLD/'layout.json').read_bytes()).hexdigest())

def length(points):
    return sum(math.dist(a,b) for a,b in zip(points,points[1:]))

COLORS = dict(west='#68bb86',east='#52b8d1',front='#d96a49',flank='#ae83ce')
def draw_map(name, bounds, title, district=None):
    im = Image.new('RGB',(1600,1600),'#101a24'); d=ImageDraw.Draw(im)
    def text(x,y,s,size=23,color='#e2eaf1'):
        d.text((x,y),s,font=ImageFont.truetype(FONT,size),fill=color)
    text(55,26,title,36); text(55,82,'배치 제안 · UE 미반영 | 원 = 대규모 거점 · 주황 테두리 = 고속도로 조건 후보',22)
    xmin,ymin,xmax,ymax=bounds
    def p(x,y): return (80+(x-xmin)/(xmax-xmin)*1440,145+(ymax-y)/(ymax-ymin)*1310)
    def line(points,c,w=3): d.line([p(*q[:2]) for q in points],fill=c,width=w)
    for x in range(math.ceil(xmin/1000)*1000,int(xmax)+1,1000):
        line([(x,ymin),(x,ymax)],'#263441',1)
    for y in range(math.ceil(ymin/1000)*1000,int(ymax)+1,1000):
        line([(xmin,y),(xmax,y)],'#263441',1)
    layout=json.loads((WORLD/'layout.json').read_text(encoding='utf-8'))
    # Draw current road alignments beneath proposed nodes and paths.
    for points in [layout['highway']]+[c['points'] for c in layout['connectors']]:
        filtered=[]
        for q in points:
            if xmin<=q[0]<=xmax and ymin<=q[1]<=ymax: filtered.append(q)
            elif len(filtered)>1: line(filtered,'#735e3e',4);filtered=[]
            else: filtered=[]
        if len(filtered)>1: line(filtered,'#735e3e',4)
    if district is None:
        for yy in (-3800,3800): line([(xmin,yy),(xmax,yy)],'#70808b',3)
        for xx in (-1500,1500): line([(xx,-3800),(xx,3800)],'#425361',2)
        text(530,160,'북쪽 황무지 · 대규모 거점 없음',25)
        text(530,1350,'남쪽 황무지 · 대규모 거점 없음',25)
        cx,cy=p(70,-900); d.rectangle((cx-13,cy-13,cx+13,cy+13),fill='#f4df94')
        text(cx+20,cy-12,'T 튜토리얼 후보',19)
    else:
        for r in routes:
            if r['faction']==district: line(r['points'],COLORS[r['kind']],7)
        for a,b in links:
            sa=next(s for s in sites if s['id']==a);sb=next(s for s in sites if s['id']==b)
            if sa['faction']==district and sa['zone']=='industry' and sb['zone']=='industry':
                line([(sa['x'],sa['y']),(sb['x'],sb['y'])],'#d4c88c',3)
        text(80,1490,'붉은 선: 정면 / 보라 선: 우회 / 얇은 금색 선: 방어 증원 연결 제안',23)
    for s in sites:
        if district and (s['faction']!=district or s['zone']!='industry'): continue
        x,y=p(s['x'],s['y']);rad=24 if district else 20
        d.ellipse((x-rad,y-rad,x+rad,y+rad),fill=COLORS[s['faction']],outline='#f5b467' if s['highway_gate'] else '#d8e5ed',width=5 if s['highway_gate'] else 2)
        text(x-16,y-12,s['id'][1:],18,'#10202a')
        text(x+rad+8,y-25,s['id'],21)
        if district:text(x+rad+8,y+4,s['name'],21)
    text(80,1550,'좌표 단위 m · 북쪽 ↑ · 1km 격자 · 경로는 설계 중심선이며 실제 통행 검증 전',20,'#a7bac9')
    path=ROOT/name;im.save(path);log('MODIFIED','Saved proposal map',path)

DOC = '''# Ash City — 영역 점령 및 산업 지대 배치안

상태: 설계 제안. 기존 UE 맵, layout.json, 포트폴리오는 수정하지 않았다.
사용자가 정한 세계관·규칙과 아래 신규 위치·임무 제안을 구분한다.

## 사용자 확정 사항

- 전투를 통한 거점 획득과 영역 확장. 싱글 중심, 별도 온라인 게임에서 협동 PvE.
- 중앙에서 시작하고 튜토리얼 완료 후 동·서 진영 선택. 튜토리얼 완료 전까지 안전 보장.
- 서쪽 생체·유전공학, 동쪽 로봇·사이버네틱스. 각 진영 대규모 랜드마크 10개, 총 20개 비대칭 배치. 남북 황무지에는 없음.
- 은신·사격·근접·마법. 정면은 강한 상대 진영, 우회는 상대적으로 약한 군소 세력과 조우.
- 소·중·대규모 거점 탈취에 따라 병력 이동. 점령 미션 완료로 랜드마크 소유권과 주변 안전 구역 획득. 적의 재탈환 가능.
- 싱글은 실제 플레이 중에만, 온라인은 해당 게임에 최소 1명 접속 중일 때만 재탈환 진행. 전원 종료 시 중단. 오프라인 경과 시간에 대한 재탈환 누적 처리 없음.
- 상대 진영 외곽 대규모 거점을 모두 점령하면 고속도로 획득. 그 조건에 포함되는 거점 하나라도 잃으면 고속도로 전체 중립. 잃었다고 즉시 적 소유가 되는 것은 아님.
- 명성 단계에 따라 호버 보드 → 공중 부양 보드 → 공중 부양 바이크 → 자율 주행 차. 8자 고속도로에 고속 트램.
- 남북 황무지는 군소 세력 영역이며 휴식·관찰·재정비 역할.
- 약 100시간의 전체 진행 후 상대 진영 보스 격파를 통한 반복 플레이가 목표. 현재 구현 분량이나 검증된 플레이 시간이 아님.

## 이번 배치 제안

진영별 산업 지대 5곳, 북쪽 빈민가 3곳, 남쪽 전이 구역 2곳으로 나눈다.
북쪽 빈민가와 북쪽 황무지를 구분한다. 남쪽 전이 구역도 황무지보다 북쪽에 둔다.
계획상 황무지 경계는 y=±3,800m로 가정했다. 이 경계와 모든 신규 거점 좌표는 미확정이다.
기존 대표 랜드마크의 중심을 최대한 재사용하되 '기존 오브젝트가 있음'과 '점령 가능한 거점 구현'은 구분한다.

외곽은 이 안에서 중립 지대 및 고속도로와 맞닿는 진영의 전방 가장자리로 해석한다.
고속도로 획득 조건 후보: 서 W05·W08·W10 / 동 E05·E08·E10, 각 3곳.
서쪽 플레이어는 동쪽 후보 3곳을, 동쪽 플레이어는 서쪽 후보 3곳을 모두 점령해야 한다.
이 3곳이라는 수와 멤버십은 설계 제안이며, 사용자가 확정한 것은 '상대 외곽 거점 전체'라는 규칙이다.
나머지 대규모 거점도 점령·안전 구역·증원 차단의 가치가 있으나 고속도로 조건에는 직접 포함하지 않는 안이다.

## 산업 지대의 차이

서쪽: 철도·화차·컨테이너가 긴 시야와 평행 통로를 만든다. 배양 돔과 뿌리 주변은 근거리 교전 및 시야 차단 구간으로 제안한다.
동쪽: 탱크 사이 굽은 통로, 배관 하부, 격납고 측면으로 시야를 끊는다. 로봇 팔 주변의 개방된 조립장은 강한 정면 방어 구간으로 제안한다.
외형만 바꾸지 않고 장거리 노출 구간과 근거리 접근 구간의 연결을 다르게 만든다.
고지대 등반·비행 우회·차량 진입은 능력과 탈것의 한계가 정해진 뒤 검증한다.

## 공격과 방어

정면 경로는 경계 초소(소규모) → 전방 관문(대규모) → 산업 진입로(중규모) → 대표 랜드마크로 이어진다.
우회 경로는 군소 세력 통행소(소규모)를 통과해 산업 지대 남쪽으로 들어가 물류/에너지 시설을 거쳐 대표 랜드마크에 접근한다.
우회로의 군소 세력이 약하다는 조건은 접근 과정에 적용한다. 최종 대규모 거점의 정규군까지 약하다고 가정하지 않는다.
두 경로 모두 여러 거점을 연결한 지역 진행 경로이며 단일 짧은 미션의 플레이 시간이 아니다.
금색 연결은 증원 방향 후보다. 거점을 잃으면 연결된 아군 거점에서 병력을 보내고, 중간 소·중규모 거점이 이를 지연하는 구조를 제안한다.
거점 점령 순서는 강제하지 않는다. 연결선은 진행/지원 관계이며 선행 점령 잠금 조건은 미확정이다.

## 먼저 만들 대표 점령 미션 제안

서 W05 유전자 거목 관문 / 동 E05 휴면 전투 기계 관문을 대응하는 첫 제작 구간으로 삼는다.
전체 지역 경로 중 마지막 300~500m 범위에서 정면과 측면 접근을 비교한다. 범위와 임무 시간은 제안이며 지형 검토 후 조정한다.
임무안: 외곽 정찰 → 방어 병력 대응 → 증원 신호 장치 무력화 → 점령 상호작용 → 소유권 전환.
은신은 발각 전 장치 접근, 사격은 중거리 엄폐 전진, 근접은 시야를 끊는 측면 접근, 마법은 능력 정의 후 대응 경로를 구체화한다.
네 능력의 구체적 효과·밸런스는 미정이다. 네 경로가 모두 실행 가능하다고 주장하지 않는다.
점령 이후 안전 이동 통로를 표시하고, 적의 반격 때 이를 위협하는 경로를 별도로 보여 준다.
점령 도중/반격 경고 중 안전 판정과 자동 저장 규칙은 이후 상태 설계 항목으로 남긴다.

## 튜토리얼과 온라인의 남은 경계

중앙 (70,-900)m 기존 릴레이 표식 주변 반경 250m를 튜토리얼 후보로 표시한다. 안전 반경은 제안이다.
완료 전 안전 보장과 완료 후 진영 선택은 확정이지만, 완료 즉시 적을 생성한다는 뜻은 아니다.
협동 중 튜토리얼 완료자와 미완료자가 섞일 때의 보호 단위는 미정이다. 별도 인스턴스/개인 보호/세션 보호 중 후속 결정 필요.
진영 선택 뒤 같은 세션에 다른 진영 플레이어를 허용할지, 세션 소유자 진영을 따를지도 미정이다.
온라인 전원 종료 시 공격 타이머·병력 진행을 저장하고 재개 시 이어가는 방식을 제안한다. 공격 취소/초기화는 확정하지 않았다.

## 검증 범위와 다음 구현 순서

이번 검사는 거점 수·위치·비대칭·참조·경로 거리와 소유권/접속 규칙의 독립 Python 모델만 확인한다.
기존 UE 통행 검사를 이번 제안에 재사용하지 않는다. 경로의 장애물·고저차·실제 보행·전투·네트워크 검증은 아직 수행하지 않았다.
1. 외곽 조건 후보와 산업 구간 배치를 검토한다.
2. W05/E05 주변을 로컬 블록아웃으로 구현하고 두 접근로와 증원로를 실측한다.
3. 점령/재탈환/안전 구역 및 고속도로 중립 전환을 엔진에서 구현한다.
4. 저장·재개와 접속 1→0→1 전환, 튜토리얼 보호를 실제 게임에서 검증한다.
5. 실제 플레이 화면과 수정 전후 근거를 포트폴리오에 반영한다.

탈것 속도·고도·지형 통과 능력, 트램 정차역/탑승/적대 상태 운행, 명성 문턱, 보스 재등장, 장기 플레이 분량은 아직 미정이다.
'''

def build():
    save(ROOT/'territory_plan.json',json.dumps(data,ensure_ascii=False,indent=2))
    table='\n\n## 대규모 랜드마크 목록\n\n| ID | 이름 | 좌표 m | 구역 | 고속도로 조건 후보 | 기반 |\n|---|---|---|---|---|---|\n'
    for s in sites: table+=f"| {s['id']} | {s['name']} | {s['x']}, {s['y']} | {s['zone']} | {'포함' if s['highway_gate'] else '제외'} | {s['basis']} |\n"
    table+='\n## 지역 경로 거리\n\n직선 구간을 이은 계획 중심선 길이. 실제 통행 시간 아님. 도보 시간은 5m/s·정지/교전 없음 가정.\n\n'
    for r in routes: table+=f"- {r['id']}: {length(r['points'])/1000:.2f}km, 도보 환산 {length(r['points'])/300:.1f}분. {' → '.join(r['nodes'])}\n"
    save(ROOT/'DESIGN.md',DOC+table)
    draw_map('territory_map.png',(-6000,-6000,6000,6000),'ASH CITY / 20개 대규모 랜드마크')
    draw_map('west_industry.png',(-5600,-2300,-700,1500),'WEST / 철도·배양 산업 지대','west')
    draw_map('east_industry.png',(700,-2300,5600,1500),'EAST / 정유·로봇 산업 지대','east')
    def img(path): return 'data:image/png;base64,'+base64.b64encode(path.read_bytes()).decode()
    rows=''.join(f"<tr><td>{s['id']}</td><td>{html.escape(s['name'])}</td><td>{s['x']}, {s['y']}</td><td>{'관문 후보' if s['highway_gate'] else '일반 대규모'}</td><td>{s['basis']}</td></tr>" for s in sites)
    distances=''.join(f"<li><b>{r['id']}</b> · {length(r['points'])/1000:.2f} km · 도보 환산 {length(r['points'])/300:.1f}분<br>{' → '.join(r['nodes'])}<br>{r['enemy']}</li>" for r in routes)
    page=f'''<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ash City 점령 월드 배치안</title>
<style>body{{margin:0;background:#101a24;color:#e2eaf1;font:17px/1.7 'Malgun Gothic',sans-serif}}main{{max-width:1440px;margin:auto;padding:40px}}h1{{font-size:38px}}h2{{margin-top:48px}}.tag{{color:#f5b467}}.grid{{display:grid;grid-template-columns:1fr 1fr;gap:24px}}img{{width:100%;height:auto}}figure{{margin:0}}figcaption,p{{color:#b9cad6}}table{{border-collapse:collapse;width:100%}}td,th{{padding:10px;text-align:left;border-bottom:1px solid #354350}}li{{margin:14px 0}}summary{{cursor:pointer;font-size:23px}}pre{{white-space:pre-wrap;font:15px/1.8 'Malgun Gothic',sans-serif}}@media(max-width:850px){{.grid{{grid-template-columns:1fr}}main{{padding:18px}}}}a{{color:#75c9e1}}</style>
<main><div class="tag">설계 제안 · 2026-09-28 · UE 미반영</div><h1>거점을 빼앗고, 연결을 지킨다</h1><p>각 진영 10개 대규모 랜드마크. 산업 지대의 접근·점령·방어 구조를 먼저 검토합니다.</p>
<h2>현재 배치와 다음 배치안</h2><div class="grid"><figure><img alt="기존 v2 세력 지도" src="{img(WORLD/'Previews/layout_v4_factions_tech.png')}"><figcaption>기존 배치 데이터 지도. 기존 지도 색칠과 남북 경계 표현은 새 규칙을 반영하지 않습니다.</figcaption></figure><figure><img alt="20개 랜드마크 제안 지도" src="{img(ROOT/'territory_map.png')}"><figcaption>새 배치안. ID는 아래 목록과 대응합니다. 주황 테두리 6곳은 외곽 관문 후보입니다.</figcaption></figure></div>
<h2>산업 지대: 서로 다른 공격 경로와 방어 연결</h2><div class="grid"><img alt="서쪽 산업 지대 정면 우회 및 증원 경로 제안" src="{img(ROOT/'west_industry.png')}"><img alt="동쪽 산업 지대 정면 우회 및 증원 경로 제안" src="{img(ROOT/'east_industry.png')}"></div>
<p>각 도면은 해당 진영을 공격하는 관점입니다. 붉은 선은 정규군 정면, 보라 선은 군소 세력 우회, 금색 선은 방어 증원 연결입니다. 최종 거점에는 정규군이 남습니다.</p>
<ul>{distances}</ul><p>위 길이는 여러 거점을 잇는 지역 진행 경로입니다. 속도 5m/s, 정지·교전 없는 도보 환산이며 차량 시간이나 임무 시간은 아닙니다. 첫 제작 미션은 W05/E05 주변 300~500m 구간으로 제안합니다.</p>
<h2>20개 대규모 랜드마크</h2><table><thead><tr><th>ID</th><th>이름</th><th>좌표 m</th><th>고속도로 조건</th><th>배치 기반</th></tr></thead><tbody>{rows}</tbody></table>
<h2>확정 규칙과 미확정 구현</h2><p>1명 이상 접속할 때만 온라인 재탈환 진행. 고속도로 조건 거점 하나를 잃으면 고속도로 전체 중립. 튜토리얼 완료 전 안전 보장.</p><p>관문을 3곳씩으로 정한 것, 새 이름·좌표·경로·증원·튜토리얼 반경은 이번 제안입니다. 실제 점령·재탈환 기능은 아직 엔진에 없습니다.</p>
<details><summary>전체 설계 기록 펼치기</summary><pre>{html.escape(DOC+table)}</pre></details></main></html>'''
    save(ROOT/'review.html',page)
    print('Built territory_plan.json, DESIGN.md, three PNG maps and review.html')

if __name__=='__main__': build()
