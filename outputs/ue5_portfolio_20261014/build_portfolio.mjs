import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const root = 'C:/AleFrontier/outputs/ue5_portfolio_20261014';
const out = root;
const skill = 'C:/Users/ahnse/.codex/plugins/cache/openai-primary-runtime/presentations/26.1011.11113/skills/presentations';
const runtime = 'C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies';
process.env.RUNTIME_NODE_MODULES = path.join(runtime, 'node/node_modules');
const { Presentation, PresentationFile } = await import(pathToFileURL(path.join(runtime, 'node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs')).href);
const { finalizePresentation } = await import(pathToFileURL(path.join(skill, 'container_tools/artifact_tool_utils.mjs')).href);

const W = 1280, H = 720;
const C = {bg:'#10171B',panel:'#1B272D',ink:'#EFF1EA',muted:'#A9B7B8',amber:'#F0A84D',cyan:'#74BAC6',red:'#C86151',line:'#33464C'};
const p = Presentation.create({slideSize:{width:W,height:H}});

function box(s,x,y,w,h,fill=C.panel,r='rect') { return s.shapes.add({geometry:r,position:{left:x,top:y,width:w,height:h},fill,line:{style:'solid',fill:'none',width:0}}); }
function txt(s,t,x,y,w,h,size=22,color=C.ink,bold=false,align='left') {
  const q=s.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{style:'solid',fill:'none',width:0}});
  q.text=t; q.text.style={fontSize:size,typeface:'Malgun Gothic',color,bold,alignment:align,verticalAlignment:'middle',wrap:'square'}; return q;
}
function base(section,title,no,sub='') {
  const s=p.slides.add(); s.background.fill=C.bg;
  box(s,0,0,W,8,C.amber); txt(s,section.toUpperCase(),54,35,450,20,13,C.amber,true);
  txt(s,title,54,68,1158,57,34,C.ink,true); if(sub) txt(s,sub,55,130,1150,38,16,C.muted);
  box(s,54,676,1172,1,C.line); txt(s,'안성찬  |  UE5 LEVEL DESIGN PORTFOLIO',54,685,650,16,10,C.muted);
  txt(s,String(no).padStart(2,'0'),1170,683,55,20,11,C.amber,true,'right'); return s;
}
async function img(s,rel,x,y,w,h,fit='cover') {
  const file=path.join(root,rel); const b=await fs.readFile(file);
  s.images.add({blob:b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),contentType:file.endsWith('.png')?'image/png':'image/jpeg',alt:path.basename(file),fit,position:{left:x,top:y,width:w,height:h}});
}
function pill(s,t,x,y,w,color=C.amber) {box(s,x,y,w,32,C.panel,'roundRect');txt(s,t,x+13,y+5,w-26,22,12,color,true);}
function item(s,n,head,body,y) {txt(s,n,55,y,48,33,20,C.amber,true);txt(s,head,111,y,333,32,21,C.ink,true);txt(s,body,111,y+37,362,70,15,C.muted);}

const FOOT='LEVEL DESIGN PROPOSAL';
function base8(section,title,no,sub=''){const s=base(section,title,no,sub);return s;}
function mark(s,x,y,d,fill){box(s,x,y,d,d,fill,'ellipse');}

// 01 — cover
{
 const s=p.slides.add();s.background.fill=C.bg;await img(s,'img/c_pf_overview.png',545,0,735,H);
 box(s,0,0,655,H,C.bg);box(s,0,0,9,H,C.amber);
 txt(s,'LEVEL DESIGN PORTFOLIO  ·  UNREAL ENGINE 5',55,61,580,26,14,C.amber,true);
 txt(s,'UE5\n레벨 디자인',55,150,548,150,52,C.ink,true);
 box(s,55,330,65,5,C.amber);txt(s,'플레이어의 판단을 공간으로 설계하고,\n플레이로 검증합니다.',55,356,560,85,24,C.muted);
 txt(s,'안성찬  |  모바일 MMORPG 레벨 디자인 5년 + UE 5.7 개인 제작 2건',55,633,590,28,14,C.ink);
 txt(s,'UE 5.7 개인 제작 화면',855,674,380,22,12,C.ink,true,'right');
}
// 02 — overview
{
 const s=base8('00 / 한눈에 보기','UE 5.7에서 만든 두 개의 던전, 같은 질문으로 설계했습니다',2,'"플레이어가 이 공간에서 어떤 판단을 내리는가"를 먼저 정하고 동선·조우·보상을 배치했습니다.');
 const cs=[['CASE 1','발전시설 1구역','그레이박스 분기·재합류 → 테마와 적 3종(6·4·2)을 올린 시각 프로토타입','목표 시설을 먼저 보여 주고, 도달은 좌우 분기와 조우를 거쳐'],['CASE 2','제로 개조소 — 한 런 던전','L자 동선에서 정보 2장을 모아 보스 문을 열고, 재정비 1회를 고르는 한 런','시간과 안전을 맞바꾸는 선택, 되돌릴 수 없는 보스룸']];
 cs.forEach((c,i)=>{const x=54+i*594;box(s,x,190,578,250,C.panel,'roundRect');box(s,x,190,578,6,i?C.cyan:C.amber);txt(s,c[0],x+22,212,200,26,15,i?C.cyan:C.amber,true);txt(s,c[1],x+22,242,530,38,26,C.ink,true);txt(s,c[2],x+22,292,534,60,16,C.muted);txt(s,c[3],x+22,366,534,60,16,C.ink);});
 box(s,54,462,1172,176,C.panel,'roundRect');
 const w=[['DEFINE','플레이어가 무엇을 보고, 선택하고, 반복할지 먼저 정한다'],['BUILD','동선·조우·조건을 같은 목표로 연결해 UE에 배치한다'],['VERIFY','저장한 맵을 다시 불러 점검하고, 플레이 화면을 보며 고친다']];
 w.forEach((t,i)=>{const x=78+i*388;txt(s,t[0],x,480,340,28,20,C.amber,true);txt(s,t[1],x,516,350,60,16,C.ink);});
 txt(s,'제작 방식: UE 에디터 Python·C++ 스크립트를 AI 에이전트(Codex)로 실행해 모델 생성·배치·점검을 자동화했습니다. 구조·규칙·배치 결정과 검수는 직접 했습니다. UE5는 개인 제작·학습 경험이며, 실무 엔진은 Unity입니다.',78,580,1120,50,13,C.muted);
}
// 03 — case 1 overview
{
 const s=base8('CASE 1 / 발전시설','그레이박스에서 발전시설 1구역까지',3,'목표 시설은 먼저 보이게, 도달은 좌우 분기와 조우를 거치게 했습니다.');
 await img(s,'img/c_pf_overview.png',54,185,700,394,'cover');
 box(s,774,185,452,394,C.panel,'roundRect');
 txt(s,'목표',798,200,400,24,16,C.amber,true);txt(s,'목표 시설은 먼저 보이게, 도달은 좌우 분기와 조우를 거쳐',798,226,400,44,15,C.ink);
 txt(s,'판단',798,282,400,24,16,C.amber,true);txt(s,'그레이박스로 동선·조우를 먼저 검증하고, 같은 구조 위에 테마와 적 역할을 올림',798,308,400,60,15,C.ink);
 txt(s,'결과',798,380,400,24,16,C.amber,true);txt(s,'6구역 중 1구역 시각 프로토타입 · 깊이 들어갈수록 강해지는 적 3종(6·4·2)',798,406,400,60,15,C.ink);
 txt(s,'내 역할  6구역 구성 · 적 콘셉트 결정 · 구역별 배치 · 검수\nAI(Codex)  UE 에디터 Python으로 모델 생성·배치·조명·렌더 자동화',798,480,410,84,13,C.muted);
 txt(s,'UE 5.7 개인 제작 화면. 상용 프로젝트 화면이 아닙니다.',55,600,900,22,12,C.muted);
}
// 04 — case 1 flow
{
 const s=base8('CASE 1 / 그레이박스 흐름','선형 목표 안에 분기와 재합류를 넣었다',4,'A 진입 → B 첫 조우 → C1 상부 / C2 하부 → D 중앙 → E 목표. 검증용 더미 적 12개로 이동 여유와 압박 위치를 확인했습니다.');
 await img(s,'img/c_ue5_p2.png',54,184,420,236,'contain');await img(s,'img/c_ue5_p3.png',490,184,420,236,'contain');
 box(s,928,184,298,236,C.panel,'roundRect');txt(s,'검증 방식',948,198,260,26,17,C.amber,true);txt(s,'더미 적을 첫 조우·분기·중앙·시설 앞에 두고 이동 여유와 압박 위치를 검토. 공격 패턴·전투 AI는 범위 밖.',948,230,262,170,14,C.ink);
 const T=[['좌우 우회 경로가 벽으로 단절','연결부까지 경로 개방','분기 후 재합류 가능'],['중앙 진입 계단이 없거나 협소','중앙·좌우 계단 폭 확장','중앙 진입 통과'],['제어 시설 접근 경로 없음','중앙 구역과 시설 연결','목표까지 도달'],['더미 표현과 충돌 위치 불일치','단일 충돌 캡슐, 순찰 범위를 구역 안으로 제한','보이는 위치와 충돌 일치']];
 box(s,54,440,1172,200,C.panel,'roundRect');['문제','조치','결과'].forEach((h,i)=>txt(s,h,78+i*380,448,360,24,14,C.amber,true));
 T.forEach((r,k)=>r.forEach((c,i)=>txt(s,c,78+i*380,476+k*40,360,34,14,i==2?C.cyan:C.ink)));
}
// 05 — case 1 zones and enemies
{
 const s=base8('CASE 1 / 6구역과 적 배치','깊이 들어갈수록 강해지는 적 3종 (6 · 4 · 2)',5,'1구역 안에서 적 역할이 나뉘고, 같은 구조 위에 구역별 조명으로 식별성을 줬습니다.');
 await img(s,'img/c_pf_entry.png',54,184,400,225,'cover');await img(s,'img/c_pf_turbine.png',470,184,400,225,'cover');
 txt(s,'진입 게이트 — 따뜻한 작업등으로 진행 방향 안내',54,412,400,24,12,C.muted);txt(s,'중앙 터빈 — 청록색 설비 조명으로 구역 식별',470,412,400,24,12,C.muted);
 box(s,890,184,336,252,C.panel,'roundRect');txt(s,'6구역 구성',910,196,300,26,17,C.amber,true);
 txt(s,'1 발전 시설 외부 — 시각 프로토타입\n2 발전 시설 내부(북)\n3 지하 벙커 무기고\n4 발전 시설 내부(남)\n5 지하 벙커 전산실\n6 지하 벙커 통제실\n2~6은 구성 확정',910,226,300,200,14,C.ink);
 box(s,54,452,1172,188,C.panel,'roundRect');
 const E=[['외곽 입구·경계 통로','경비 로봇 6','시설의 바깥 경계, 첫 조우'],['중앙 터빈 구역','신입 연구원 4','시설 안쪽으로 들어왔다는 신호'],['가장 안쪽 건물 진입부','수석 연구원 2','다음 구역 직전의 마지막 관문']];
 ['1구역 내 위치','적과 수','의도'].forEach((h,i)=>txt(s,h,78+i*380,462,360,24,14,C.amber,true));
 E.forEach((r,k)=>r.forEach((c,i)=>txt(s,c,78+i*380,494+k*38,360,32,15,i==1?C.cyan:C.ink,i==1)));
 txt(s,'현재 범위: 1구역 시각 프로토타입. 적은 리깅 전 정적 모델이며 애니메이션·전투 AI·구역 전환은 다음 단계입니다.',78,606,1120,26,12,C.muted);
}
// 06 — case 2 overview
{
 const s=base8('CASE 2 / 제로 개조소','정보 두 장, 재정비 한 번, 돌아갈 수 없는 보스룸',6,'은밀한 차량 개조 시설을 L자로 따라가는 한 번의 동선. 탑뷰 3D 액션을 가정한 한 런 던전입니다.');
 await img(s,'img/zero_concept.png',54,185,700,394,'cover');
 box(s,774,185,452,394,C.panel,'roundRect');
 txt(s,'목표',798,200,400,24,16,C.amber,true);txt(s,'엔진 정보 2장을 찾아 보스 문을 열고, 재정비에 들를지 정한 뒤 되돌아갈 수 없는 보스룸에 도달',798,226,400,60,15,C.ink);
 txt(s,'판단',798,298,400,24,16,C.amber,true);txt(s,'정보 획득에는 처치 조건이 없어 싸울지 지나칠지를 플레이어가 정하고, 유일한 회복은 1회로 제한해 시간과 안전을 맞바꾸게 함',798,324,400,84,15,C.ink);
 txt(s,'결과',798,420,400,24,16,C.amber,true);txt(s,'L자 7개 지점, 일반 적 15 + 보스 1, 53초 플레이로 클리어까지 확인',798,446,400,60,15,C.ink);
 txt(s,'내 역할  구조·페이싱·규칙 설계, 플레이 화면 확인과 수정 판단\nAI  환경 콘셉트 이미지, UE 에디터 스크립트',798,512,410,60,13,C.muted);
 txt(s,'왼쪽은 AI 생성 환경 콘셉트이며 실제 게임 화면이 아닙니다.',55,600,900,22,12,C.muted);
}
// 07 — case 2 map
{
 const s=base8('CASE 2 / 맵 구조 · 동선','L자 한 줄 동선, 분기점에서 북쪽 보스·동쪽 정보·남쪽 재정비',7,'UE 탑뷰 캡처. 방은 1600×1600cm, 통로는 800×400cm입니다.');
 box(s,54,190,740,453,C.panel,'roundRect');await img(s,'img/zero_map_crop.png',114,203,620,427,'contain');
 const mk=(n,x,y,c=C.amber)=>{box(s,x-12,y-12,24,24,c,'ellipse');txt(s,String(n),x-12,y-12,24,24,13,C.bg,true,'center');};
 mk(1,170,454);mk(2,330,372);mk(3,424,430);mk(4,520,440);mk(5,668,372);mk(6,651,590,C.cyan);mk(7,520,269,C.red);
 box(s,818,190,408,453,C.panel,'roundRect');txt(s,'동선 규칙',842,206,350,32,22,C.amber,true);
 txt(s,'① 시작  고정 진입 1곳, 적 없음\n② 정보 1  E로 획득, 적 3(처치 불필요)\n③ 통로  800×400cm로 시야를 좁힘\n④ 분기점  적 4, 북·동 두 갈래\n⑤ 정보 2  적 5, 획득 시 보스 문 개방\n⑥ 재정비  적 3, 회복·공격력 2배(1회)\n⑦ 보스룸  HP 24, 진입 시 복귀 문 닫힘',842,250,370,300,15,C.ink);
 txt(s,'일반 적 15 + 보스 1. 체력 회복은 ⑥에서만 가능하다. 수치는 임시 밸런스 값이다.',842,570,360,60,12,C.muted);
}
// 08 — case 2 choices and pacing
{
 const s=base8('CASE 2 / 선택지와 페이싱','조용한 시작에서 밀도를 올리고, 재정비로 숨을 쉰 뒤 결판',8,'시간과 안전을 맞바꾸는 선택이 보상 배율로 이어집니다.');
 box(s,54,190,640,453,C.panel,'roundRect');txt(s,'진행 순서별 긴장 곡선',78,206,500,32,20,C.amber,true);
 const cols=[['시작','적 0',0,C.muted],['정보 1','적 3',90,C.cyan],['통로','적 0',0,C.muted],['분기점','적 4',120,C.red],['정보 2','적 5',150,C.red],['재정비','적 3',90,C.cyan],['보스룸','보스',235,C.red]];
 cols.forEach((c,i)=>{const x=72+i*84,b0=560;if(c[2])box(s,x,b0-c[2],62,c[2],c[3],'roundRect');else box(s,x,b0-6,62,6,C.line);txt(s,c[1],x-8,b0+6,78,24,14,C.ink,true,'center');txt(s,c[0],x-8,b0+32,78,24,12,C.muted,false,'center');});
 const rows=[['싸울까, 지나칠까','정보 획득에 처치 조건이 없다. 정리하고 천천히, 또는 피해를 감수하고 달려서.'],['재정비에 들를까','1회뿐인 체력·에너지 회복 + 공격력 2배. 대신 시간을 써 보상 배율이 줄어든다.'],['얼마나 서두를까','보상 배율 = 1 + 0.5/(1+진입초/60) + 0.5/(1+전투초/30), 1~2배 범위.'],['방 안의 경로','큰 프랍을 돌아 적을 끌어내거나 우회한다.']];
 rows.forEach((r,i)=>{const y=190+i*114;box(s,714,y,512,102,C.panel,'roundRect');box(s,714,y,8,102,i%2?C.cyan:C.amber);txt(s,r[0],740,y+8,470,30,18,C.ink,true);txt(s,r[1],740,y+42,470,56,13,C.muted);});
}
// 09 — case 2 play frames
{
 const s=base8('CASE 2 / 공간별 구성','같은 탑뷰에서 방마다 다른 역할을 읽는다',9,'UE 5.7 실제 플레이 화면에서 뽑은 프레임입니다. 기본 도형 맵입니다.');
 const R=[['시작 방','t01','출발점과 첫 정보 위치가 한 화면에 보인다. 적 없음.'],['정보 1','t06','노란 테두리가 정보 위치. 적 3마리가 근처에 있다.'],['분기점','t18','북쪽 적색 문이 보스 가는 길, 동쪽이 정보 2.'],['정보 2','t24','적 5. 획득하면 보스 문이 열린다.'],['재정비 구역','t36','청록 스테이션에서 회복과 공격력 2배(1회).'],['보스룸','t47','HP 24. 진입 문이 닫히고 클리어로 끝난다.']];
 for(let i=0;i<6;i++){const r=R[i];const x=54+(i%3)*396,y=176+Math.floor(i/3)*240;box(s,x,y,380,228,C.panel,'roundRect');await img(s,`img/zero_${r[1]}.jpg`,x+10,y+10,360,148,'cover');txt(s,r[0],x+14,y+162,350,26,18,C.amber,true);txt(s,r[2],x+14,y+190,354,32,13,C.muted);}
}
// 10 — iteration and limits
{
 const s=base8('CASE 2 / 이터레이션과 범위','화면을 보며 고친 기록, 그리고 아직 없는 것',10);
 const cols=[['고친 점','맵 중앙 가림 → 카메라 암 2600에서 3400cm로\n세로 HUD → 가로 정보 카드 2장\n일반 적 2 → 4 → 12 → 15로 단계 증가\n허브·4문양 설계 → 정보 2장 분기형 L자 맵',C.amber],['검증','UE 5.7 빌드, 정보·보스·종료 상태 스모크 통과\n7개 지점 이동·정보 획득·재정비·보스 진입 경로 통과\n53초 플레이로 클리어까지 확인',C.cyan],['아직 없는 것','외부 플레이테스트 지표\n보스 패턴·전투 밸런스(프로토타입)\n난이도 선택, 정보·재정비 위치 변주\n수치는 모두 제안 시작값',C.red]];
 cols.forEach((c,i)=>{const x=54+i*396;box(s,x,150,380,380,C.panel,'roundRect');box(s,x,150,380,6,c[2]);txt(s,c[0],x+22,172,340,34,21,c[2],true);txt(s,c[1],x+22,222,336,290,16,C.ink);});
 txt(s,'다음 단계: 클리어 시간·피해량 로그로 재정비 보상과 적 밀도를 조정하고, 정보 위치 변주로 반복 플레이를 넓힙니다.',55,556,1170,50,15,C.cyan);
}
// 11 — behavior spec
{
 const s=base8('SPEC / 몬스터 행동 명세','순찰형 몬스터 — 구역 밖으로 벗어나지 않게 정했다',11,'UE5 발전시설용 순찰형 규칙. 레벨에서 설계한 구역 역할이 플레이에서도 유지되도록 "언제 시작하고 언제 끝나는가"를 먼저 정했습니다.');
 const st=[['시작 대기','홈 위치 기록 후 1초 대기','→ 순찰 목표 탐색'],['순찰 목표 탐색','내비메시에서 순찰 반경 안의 도달 가능한 지점. 실패하면 안전 지점 탐색','→ 이동 / 실패 시 대기 후 재시도'],['이동','0.2초마다 진행 확인','목표 30 이내 도착 또는 정지 → 대기'],['대기','대기 시간만큼 멈춤','순찰 다음 → 홈 복귀 / 복귀 다음 → 목표 탐색'],['이탈 방지(상시)','홈에서 순찰 반경 +50 밖으로 나가면 즉시 정지','→ 홈 복귀']];
 box(s,54,190,780,430,C.panel,'roundRect');['상태','행동','종료 → 다음'].forEach((h,i)=>txt(s,h,78+[0,170,520][i],200,[160,340,290][i],24,14,C.amber,true));
 st.forEach((r,k)=>{const y=236+k*76;txt(s,r[0],78,y,160,60,15,C.ink,true);txt(s,r[1],248,y,330,60,13,C.muted);txt(s,r[2],598,y,220,60,13,C.ink);});
 box(s,854,190,372,430,C.panel,'roundRect');txt(s,'파라미터와 규칙',876,204,330,28,18,C.cyan,true);
 txt(s,'순찰 반경 100 (50~250)\n대기 2초 (0.5~10)\n이동 속도 90 (30~300)\n캡슐 반지름/반높이 45/90\n\n안전 지점: 홈에서 반경의 25~75% 거리, 최대 64회 시도\n경로 4구간으로 나눠 지면·경사(약 39° 이하)·충돌 확인\n안전 지점 이동은 4초 제한으로 끼임 방지',876,240,330,360,14,C.ink);
}
// 12 — closing
{
 const s=base8('SUMMARY / 레벨 디자인 원칙','공간으로 판단을 설계하고, 화면으로 검증합니다',12);
 const pr=[['판단이 바뀌는 순간으로 구역을 나눈다','발전시설: 진입 → 첫 조우 → 분기 → 중앙 → 목표. 제로 개조소: 시작 → 정보 → 분기 → 재정비 → 보스.'],['선택에는 비용을 붙인다','우회냐 정면이냐, 재정비로 시간을 쓰느냐. "제일 센 것"이 정답이 되지 않게 한다.'],['검증은 같은 구간을 다시 본다','맵을 다시 불러 점검하고, 플레이 화면에서 가림·밀도·경로 문제를 찾아 고친다.'],['범위를 정직하게 적는다','1구역 프로토타입, 정적 적 모델, 외부 플레이테스트 없음. 있는 것과 없는 것을 분리한다.']];
 pr.forEach((r,i)=>{const y=160+i*112;box(s,54,y,1172,100,C.panel,'roundRect');box(s,54,y,8,100,i%2?C.cyan:C.amber);txt(s,'0'+(i+1),80,y+30,60,36,24,C.amber,true);txt(s,r[0],150,y+10,1040,34,21,C.ink,true);txt(s,r[1],150,y+50,1040,44,15,C.muted);});
 txt(s,'안성찬  |  UE 5.7 개인 제작 · 학습 프로젝트. 상용 프로젝트 화면이 아닙니다.',55,624,1170,28,13,C.muted);
}


await fs.mkdir(out,{recursive:true});
const render=path.join(out,'render');await fs.mkdir(render,{recursive:true});
for(let i=0;i<p.slides.items.length;i++){
 const blob=await p.export({slide:p.slides.items[i],format:'png',scale:1});
 await fs.writeFile(path.join(render,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await blob.arrayBuffer()));
}
const staging='C:/AleFrontier/.codex-finalizer/ue5-portfolio';await fs.mkdir(staging,{recursive:true});
const candidate=path.join(staging,'candidate-port.pptx');await (await PresentationFile.exportPptx(p)).save(candidate);
const final=path.join(out,'안성찬_UE5_레벨디자인_포트폴리오.pptx');
const result=await finalizePresentation({workspaceDir:'C:/AleFrontier',candidatePath:candidate,finalPath:final,
 pythonExecutable:path.join(runtime,'python/python.exe'),
 integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),
 layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),
 layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit'],
 requiredNativeTableOwnerSlides:[],fontPolicy:{basis:'design',families:['Malgun Gothic']},verifyArtifactToolImport:true,
 receiptPath:path.join(staging,'validation-port.json')});
console.log(JSON.stringify({final,slides:p.slides.items.length,passed:result&&result.passed},null,1));
