import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const root = 'C:/AleFrontier/outputs/77st_ld_20261012';
const out = path.join(root, 'presentation');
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
  box(s,54,676,1172,1,C.line); txt(s,'77ST GAMES  |  LEVEL DESIGN PROPOSAL',54,685,650,16,10,C.muted);
  txt(s,String(no).padStart(2,'0'),1170,683,55,20,11,C.amber,true,'right'); return s;
}
async function img(s,rel,x,y,w,h,fit='cover') {
  const file=path.join(root,rel); const b=await fs.readFile(file);
  s.images.add({blob:b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),contentType:file.endsWith('.png')?'image/png':'image/jpeg',alt:path.basename(file),fit,position:{left:x,top:y,width:w,height:h}});
}
function pill(s,t,x,y,w,color=C.amber) {box(s,x,y,w,32,C.panel,'roundRect');txt(s,t,x+13,y+5,w-26,22,12,color,true);}
function item(s,n,head,body,y) {txt(s,n,55,y,48,33,20,C.amber,true);txt(s,head,111,y,333,32,21,C.ink,true);txt(s,body,111,y+37,362,70,15,C.muted);}

// 01 — cover
{
 const s=p.slides.add();s.background.fill=C.bg;await img(s,'concept/tuning_shop_overview_v1.png',545,0,735,H);
 box(s,0,0,655,H,C.bg);box(s,0,0,9,H,C.amber);
 txt(s,'77ST. GAMES  /  신규 프로젝트 레벨 디자이너 과제',55,61,565,26,14,C.amber,true);
 txt(s,'제로 개조소',55,165,548,76,52,C.ink,true);
 txt(s,'한 런으로 완결되는\n5개 방 던전',55,251,548,125,38,C.ink,true);
 box(s,55,407,65,5,C.amber);txt(s,'전투로 길을 열고, 네 문양을 지도에 모아\n되돌아갈 수 없는 출고실로 진입한다.',55,438,530,85,22,C.muted);
 txt(s,'안성찬  |  콘셉트 · 공간 설계 · UE 프로토타입',55,633,540,28,14,C.ink);
 txt(s,'환경 콘셉트 이미지 · 실제 UE 화면 아님',855,674,380,22,12,C.ink,true,'right');
}
// 02 — proposition
{
 const s=base('01 / 제안의 핵심','전투와 수집이 하나의 진입 규칙을 만든다',2,'목표: 한 런에서 일반 방 4개를 공략하고 최종 방 1개를 완료한다.');
 const flow=[['지도 획득','허브의 빈 지도'],['4개 방 선택','공략 순서 자유'],['몬스터 처치','방마다 3마리'],['문양 기록','단말기 상호작용'],['최종 출고실','4문양 후 자동 진입']];
 flow.forEach((a,i)=>{let x=54+i*236;box(s,x,222,212,162,C.panel,'roundRect');txt(s,String(i+1).padStart(2,'0'),x+20,238,55,29,17,C.amber,true);txt(s,a[0],x+20,286,176,34,23,C.ink,true);txt(s,a[1],x+20,336,177,22,15,C.muted);if(i<4)txt(s,'→',x+215,282,24,35,23,C.amber,true);});
 box(s,54,435,1172,172,'#23333A','roundRect');txt(s,'플레이어에게 남기는 판단',78,457,470,34,23,C.amber,true);
 txt(s,'입구에서 적을 먼저 확인한다  ·  싸울지 물러날지 정한다  ·  클리어한 방에서 회복한다\n문양 2개 이후 남은 전투가 강해지고, 최종 방에서는 돌아갈 수 없다.',78,510,1120,69,20,C.ink);
}
// 03 — spatial concept
{
 const s=base('02 / 공간 콘셉트','제로 개조소 — 은밀한 차량 개조 시설',3,'하나의 허브와 네 작업실, 최종 출고실을 묶은 모듈형 던전');
 await img(s,'concept/tuning_shop_overview_v1.png',54,185,785,452);
 box(s,858,185,368,452,C.panel,'roundRect');
 txt(s,'공간 언어',881,210,315,34,23,C.amber,true);
 txt(s,'01  자동차와 설비가 방의 정체성을 만든다\n\n02  전면 벽은 낮고 후면 벽은 높아\n      쿼터뷰에서 동선과 적이 읽힌다\n\n03  큰 프랍은 엄폐와 우회를 만들고\n      작은 프랍은 가장자리에 둔다\n\n04  호박색 작업등과 청색 단말기로\n      목표와 이동 경로를 구분한다',880,265,320,300,18,C.ink);
 txt(s,'이미지는 목표 분위기를 위한 콘셉트 아트',880,596,325,22,12,C.muted);
}
// 04 — rules
{
 const s=base('03 / 플레이 규칙','문양 4개가 마지막 문을 연다',4,'반복되는 클리어 규칙 속에서 난이도가 두 번 상승한다.');
 const cards=[
 ['01','방 클리어','적 감지 650cm, 플레이어 공격 700cm. 적 3마리 처치 → 단말기 상호작용 → 문양 자동 기록'],
 ['02','2문양 변곡점','남은 일반 방 적의 체력과 공격력이 상승. 공략 순서는 계속 자유롭다.'],
 ['03','안전한 재방문','클리어한 방에는 적이 없다. 자유롭게 돌아와 체력과 자원을 회복한다.'],
 ['04','최종 방','4문양을 모으면 자동 진입. 복귀 불가. 적 4마리 처치 후 출구 단말기로 종료.']];
 cards.forEach((a,i)=>{let x=54+(i%2)*592,y=198+Math.floor(i/2)*221;box(s,x,y,569,196,C.panel,'roundRect');txt(s,a[0],x+24,y+24,53,27,18,C.amber,true);txt(s,a[1],x+82,y+21,440,35,25,C.ink,true);txt(s,a[2],x+25,y+83,515,88,18,C.muted);});
}
// 05 — current saved map topology and movement rules
{
 const s=base('03A / 맵 이동 규칙','허브에서 네 작업실을 자유롭게 왕복한다',5,'현재 저장된 UE 맵의 방 배치(seed 77)를 기준으로 표현했다.');
 box(s,54,190,743,453,C.panel,'roundRect');
 const room=(x,y,w,h,label,sub,color=C.cyan)=>{box(s,x,y,w,h,'#294049','roundRect');txt(s,label,x+10,y+11,w-20,31,20,C.ink,true,'center');txt(s,sub,x+10,y+47,w-20,22,13,color,true,'center');};
 box(s,409,280,20,305,C.line);box(s,200,449,436,20,C.line);
 room(327,209,180,71,'최종 출고실','4문양 후 자동 진입',C.amber);
 room(327,306,180,74,'다이노 시험실','북쪽 / 적 3');
 room(327,422,180,75,'중앙 허브','빈 지도 획득',C.amber);
 room(327,544,180,75,'부품 창고','남쪽 / 적 3');
 room(95,422,180,75,'정비실','서쪽 / 적 3');
 room(559,422,180,75,'흡기 검사실','동쪽 / 적 3');
 box(s,822,190,404,453,C.panel,'roundRect');
 txt(s,'이동 조건',849,216,350,36,24,C.amber,true);
 txt(s,'01  허브 작업대에서 빈 지도 획득\n\n02  네 일반 방은 순서 제한 없이 선택\n\n03  클리어 방은 적이 없는 안전 구역\n     재방문·체력·자원 회복 가능\n\n04  문양 4개째를 기록하면\n     최종 출고실로 자동 이동\n\n05  최종 진입 후 이전 방 복귀 불가',849,280,350,299,18,C.ink);
 txt(s,'방 위치의 매 런 재배치는 목표 설계이며 현재 저장 맵에서는 고정이다.',849,594,343,39,12,C.muted);
}
// 06 — enemy layout and hint locations
{
 const s=base('03B / 몬스터·힌트 배치','적을 모두 처치한 뒤 방별 단말기에서 힌트를 얻는다',6,'힌트는 문양 1개다. 획득 순서는 자유롭고, 단말기 상호작용 시 지도 UI에 자동 기록된다.');
 box(s,54,196,468,435,C.panel,'roundRect');
 txt(s,'일반 방 공통 배치 기준',77,214,405,35,22,C.amber,true);
 box(s,143,276,297,269,'#294049','roundRect');
 txt(s,'후면 / 북쪽',217,281,160,24,13,C.muted,true,'center');
 for(const [x,y,n] of [[184,325,'적 1'],[354,325,'적 2'],[312,466,'적 3']]){
   box(s,x,y,61,43,C.red,'roundRect');txt(s,n,x+5,y+9,51,23,13,C.ink,true,'center');
 }
 box(s,252,382,85,65,'#50616A','roundRect');txt(s,'중심\n설비',266,390,58,51,14,C.ink,true,'center');
 box(s,178,544,66,36,C.amber,'roundRect');txt(s,'남서형',182,550,58,22,12,C.bg,true,'center');
 box(s,354,544,66,36,C.amber,'roundRect');txt(s,'남동형',358,550,58,22,12,C.bg,true,'center');
 txt(s,'방마다 두 위치 중 단말기 1개',171,594,277,22,13,C.muted);
 box(s,540,196,686,435,C.panel,'roundRect');
 txt(s,'현재 맵의 방별 설비와 문양 위치',563,217,640,34,22,C.amber,true);
 const data=[
  ['북 / 다이노','롤러·팬','남동','파형'],
  ['동 / 흡기','검사 차량·진단기','남동','흡기'],
  ['남 / 부품','선반 3열·엔진','남동','사각'],
  ['서 / 정비','차량·리프트','남서','교차']
 ];
 txt(s,'방 위치 / 이름',565,272,175,26,14,C.cyan,true);txt(s,'중심 설비',755,272,190,26,14,C.cyan,true);txt(s,'단말기',973,272,91,26,14,C.cyan,true);txt(s,'문양',1091,272,95,26,14,C.cyan,true);
 data.forEach((a,i)=>{const y=313+i*63;box(s,561,y,637,52,i%2?'#25343A':'#2B3C42','roundRect');txt(s,a[0],572,y+12,165,27,16,C.ink,true);txt(s,a[1],755,y+12,199,27,16,C.ink);txt(s,a[2],974,y+12,85,27,16,C.amber,true);txt(s,a[3],1093,y+12,90,27,16,C.ink);});
 txt(s,'모든 일반 방: 적 3마리 / 적 생존 중 단말기 잠김 / 전원 처치 후 E 상호작용',564,582,625,35,13,C.muted);
}
// 07 — final unlock and encounter layout
{
 const s=base('03C / 마지막 방 해제','네 문양을 지도에 기록하면 최종 출고실이 열린다',7,'마지막 방에는 추가 힌트가 없다. 전투와 출구 조작으로 런을 마친다.');
 box(s,54,194,610,443,C.panel,'roundRect');
 txt(s,'최종 출고실 배치',80,214,550,35,22,C.amber,true);
 box(s,128,274,462,298,'#294049','roundRect');
 box(s,293,290,135,43,C.cyan,'roundRect');txt(s,'출구 단말기',304,300,113,23,14,C.bg,true,'center');
 for(const [x,y,n] of [[179,362,'적 3'],[464,362,'적 4'],[161,479,'적 1'],[481,479,'적 2']]){
   box(s,x,y,62,43,C.red,'roundRect');txt(s,n,x+5,y+9,52,22,13,C.ink,true,'center');
 }
 box(s,306,390,111,63,'#50616A','roundRect');txt(s,'완성 차량',314,408,95,27,14,C.ink,true,'center');
 txt(s,'남쪽 진입 / 복귀 차단',252,541,205,22,14,C.amber,true,'center');
 box(s,686,194,540,443,C.panel,'roundRect');
 const steps=[
  ['01','해제','일반 방 4곳에서 문양 1개씩 획득'],
  ['02','진입','네 번째 문양 기록 즉시 자동 이동'],
  ['03','잠금','진입 뒤 문턱 차단, 이전 방 복귀 불가'],
  ['04','종료','적 4마리 전원 처치 → 출구 단말기 E 상호작용']
 ];
 steps.forEach((a,i)=>{const y=225+i*92;txt(s,a[0],711,y,50,34,19,C.amber,true);txt(s,a[1],770,y,120,32,21,C.ink,true);txt(s,a[2],770,y+34,421,39,16,C.muted);});
 txt(s,'현재 구현: 4문양 자동 진입·복귀 차단·적 전멸 후 출구 활성화',710,590,488,30,13,C.cyan);
}
// 08 — pacing
{
 const s=base('03D / 페이싱','방은 같은 규칙, 다른 시야 — 순서가 긴장을 만든다',8,'일반 방의 적 수는 같다. 변주는 방별 시야·우회 형태와 문양 2개 이후의 강화에서 나온다.');
 box(s,54,190,743,453,C.panel,'roundRect');
 txt(s,'클리어 순서별 긴장 곡선',78,206,500,32,20,C.amber,true);
 const cols=[['허브','적 0',0,'정비·지도',C.muted],['1번째 방','적 3',90,'문양 +1',C.cyan],['2번째 방','적 3',90,'문양 +1',C.cyan],['3번째 방','적 3 ↑',150,'문양 +1',C.red],['4번째 방','적 3 ↑',150,'문양 +1',C.red],['최종 출고실','적 4',235,'복귀 불가',C.red]];
 cols.forEach((c,i)=>{const x=86+i*116,base0=520;if(c[2])box(s,x,base0-c[2],84,c[2],c[4],'roundRect');else box(s,x,base0-6,84,6,C.line);
  txt(s,c[1],x-8,base0+6,100,24,15,C.ink,true,'center');txt(s,c[0],x-8,base0+32,100,24,13,C.muted,false,'center');txt(s,c[3],x-8,base0+56,100,22,12,C.amber,false,'center');});
 box(s,86+2*116-16,262,2,258,C.amber);txt(s,'2문양 변곡점: 남은 방 적 체력·공격력 상승',86+2*116-10,252,330,22,12,C.amber,true);
 box(s,822,190,404,453,C.panel,'roundRect');
 txt(s,'방별 시야·동선 형태',849,206,350,32,20,C.amber,true);
 const forms=[['흡기 검사실','차량 양쪽 우회로, 첫 조우'],['부품 창고','선반 사이 두 갈래 경로'],['정비실','리프트 주변 회전 전투'],['다이노 시험실','낮은 중앙 설비 너머 열린 시야']];
 forms.forEach((f,i)=>{const y=256+i*66;txt(s,f[0],849,y,350,26,17,C.ink,true);txt(s,f[1],849,y+28,350,24,14,C.muted);});
 txt(s,'휴식: 클리어한 방에서 R로 회복\n보상: 방당 문양 1개, 최종 방은 보상 없음',849,528,350,50,14,C.cyan);
 txt(s,'적 수·종류의 방별 변주는 다음 구현이다.',849,592,350,40,12,C.muted);
}
// 09 — replayability (target design)
{
 const s=base('03E / 반복 플레이','세 개의 변수가 한 던전을 매번 다른 판단으로 바꾼다',9,'현재 저장 맵은 고정(seed 77)이다. 아래는 빌더 구조 위에 둔 목표 설계이며, 공략 순서만 구현되어 있다.');
 const cards=[['01','방 슬롯 배치','네 일반 방을 허브 십자 슬롯(북·동·남·서)에 배치','4! = 24가지','목표 설계. 빌더가 seed로 셔플하며 현재는 빌드 시 고정',C.amber],
  ['02','단말기 위치','방마다 남서·남동 두 위치 중 1곳에 단말기 배치','2⁴ = 16가지','목표 설계. 현재는 방별 고정',C.amber],
  ['03','공략 순서','문양 획득 순서에 제한이 없고 2문양 이후 강화가 시작','4! = 24가지','구현·스모크 통과(unordered_motifs=4)',C.cyan]];
 cards.forEach((c,i)=>{const x=54+i*400;box(s,x,196,372,300,C.panel,'roundRect');txt(s,c[0],x+26,216,60,34,22,C.amber,true);txt(s,c[1],x+26,262,320,38,26,C.ink,true);txt(s,c[2],x+26,312,320,66,16,C.muted);txt(s,c[3],x+26,388,320,40,26,c[5],true);txt(s,c[4],x+26,440,320,44,12,C.muted);});
 box(s,54,520,1172,113,'#283B40','roundRect');
 txt(s,'24 × 16 = 384개 배치 × 24개 공략 순서',78,534,1120,36,24,C.ink,true);
 txt(s,'고정하는 것: 허브 중심 구조 · 방 크기 2000cm · 방마다 적 3마리 · 문양 4개 · 최종 방 잠금. 규칙이 같아 배치가 바뀌어도 읽는 법은 유지된다.',78,578,1120,44,15,C.muted);
}
// 08–13 — room concepts
const rooms=[
 {section:'04 / 진입 허브',title:'중앙 허브 — 빈 지도를 얻고 방향을 선택한다',image:'concept/hub_v1.png',role:'런의 시작과 재정비 거점',props:'중앙 작업대 · 빈 종이 · 공구함 · 타이어 · 입고 상자',play:'적 없음. 지도 획득 후 네 일반 방 중 하나를 선택한다.',light:'따뜻한 작업등은 지도, 차가운 문틀 조명은 출입구를 가리킨다.'},
 {section:'05 / 일반 방 1',title:'흡기 검사실 — 차량을 중심으로 첫 조우',image:'concept/intake_v1.png',role:'튜닝샵의 목적을 보여주는 입고 검사 공간',props:'개조 차량 · 진단 장비 · 컴프레서 · 서비스 캐비닛',play:'차량 양쪽 우회로에서 적 3마리를 보고 판단. 전원 처치 뒤 단말기에서 흡기 문양 획득.',light:'호박색 검사등과 청색 진단 화면을 대비한다.'},
 {section:'06 / 일반 방 2',title:'부품 창고 — 선반 사이 두 갈래 경로',image:'concept/parts_v1.png',role:'밀반입 부품의 분류와 보관',props:'부품 선반 3열 · 엔진 팔레트 · 배기 랙 · 타이어',play:'선반 사이 공격·후퇴 경로를 선택. 적 3마리 처치 뒤 사각 문양 획득.',light:'선반의 국부 작업등과 파란 재고 단말기로 목표를 구분한다.'},
 {section:'07 / 일반 방 3',title:'정비실 — 리프트 주변의 회전 전투',image:'concept/workshop_v1.png',role:'불법 개조 작업의 중심 공간',props:'붉은 차량 · 유압 리프트 · 엔진 호이스트 · 용접 가림막',play:'차량 양쪽으로 우회하며 적 3마리를 상대. 전원 처치 뒤 교차 문양 획득.',light:'주황색 용접광과 차가운 작업등으로 작업 밀도를 높인다.'},
 {section:'08 / 일반 방 4',title:'다이노 시험실 — 열린 시야의 시험 설비',image:'concept/dyno_v1.png',role:'개조 성능을 측정하는 시험 공간',props:'매립 롤러 · 대형 팬 · 센서 캐비닛 · 계측 모니터',play:'낮은 중앙 설비 너머 적 3마리와 양쪽 경로를 확인. 전원 처치 뒤 파형 문양 획득.',light:'청색 계측 화면과 냉광, 보조 주황 점검등을 사용한다.'},
 {section:'09 / 최종 방',title:'최종 출고실 — 복귀할 수 없는 결전',image:'concept/final_dispatch_v1.png',role:'네 문양을 모은 뒤 자동 진입하는 출고 공간',props:'완성 차량 · 적재 플랫폼 · 화물 셔터 · 출구 단말기',play:'적 4마리를 모두 처치하고 출구 단말기로 종료. 문양 획득이나 휴식은 없다.',light:'강한 적재등과 차가운 게이트 표시등으로 최종 목표를 강조한다.'}
];
for(let i=0;i<rooms.length;i++){const a=rooms[i],s=base(a.section,a.title,i+10);await img(s,a.image,495,171,731,484);box(s,54,171,421,484,C.panel,'roundRect');pill(s,'콘셉트 이미지',74,185,131);item(s,'01','공간 역할',a.role,237);item(s,'02','주요 프랍',a.props,342);item(s,'03','플레이',a.play,453);txt(s,'조명  |  '+a.light,78,612,370,37,13,C.cyan);}
// 14 — existing UE evidence
{
 const s=base('10 / UE 프로토타입','현재 실행 맵에서 확인한 상호작용 상태',16,'아래는 실제 UE 5.7 게임 화면. 확인용 시작 상태로 촬영한 개별 캡처이며 연속 수동 플레이 영상은 아니다.');
 await img(s,'evidence/frames_20261013_142300/frame_0000.jpg',54,190,572,335);
 await img(s,'evidence/frames_20261013_142157/frame_0000.jpg',654,190,572,335);
 txt(s,'정비실 · 문양 1/4 · 클리어한 방 회복 안내',54,538,572,25,16,C.ink,true);
 txt(s,'최종 출고실 · 문양 4/4 · 복귀 제한',654,538,572,25,16,C.ink,true);
 txt(s,'HUD · 적 · 문양 지도 · 최종 진입이 구현되어 있다. 이 캡처는 2026-10-13 재빌드한 UE 5.7 빌드에서 촬영했다.',54,598,1170,43,16,C.muted);
}
// 17 — modular kit
{
 const s=base('10A / 모듈러 키트','하나의 셸 규격으로 다섯 방을 만든다',17,'방은 크기와 문 위치만 바꾸는 하나의 셸 함수로 생성된다. 아래 수치는 현재 UE 맵의 값이다.');
 box(s,54,190,640,453,C.panel,'roundRect');txt(s,'공간 모듈 규격 (cm)',78,206,400,32,20,C.amber,true);
 const spec=[['허브','1200 × 1200','문 4방향 · 폭 400'],['일반 방 ×4','2000 × 2000','문 1~2개 · 폭 400'],['복도','폭 480','길이 800~1000'],['최종 출고실','2600 × 2400','문 1개 (남쪽 진입)'],['벽 높이','남·서 110','북·동 380'],['벽 두께','80','쿼터뷰 시야 확보']];
 spec.forEach((r,i)=>{const y=256+i*62;box(s,76,y,596,50,i%2?'#25343A':'#2B3C42','roundRect');txt(s,r[0],90,y+11,170,28,16,C.ink,true);txt(s,r[1],270,y+11,180,28,16,C.amber,true);txt(s,r[2],460,y+11,205,28,14,C.muted);});
 box(s,718,190,508,453,C.panel,'roundRect');txt(s,'프랍 키트 — 원본 로우폴리 15종',742,206,460,32,20,C.amber,true);
 txt(s,'차량(2색) · 유압 리프트 · 다이노 롤러 · 작업대\n부품 선반 · 단말기 · 화물 상자 · 타이어 더미\n공구함 · 컴프레서 · 엔진 팔레트 · 배기 랙\n오일 드럼 · 엔진 호이스트',742,256,460,150,17,C.ink);
 txt(s,'적 1종(SM_RogueMechanic)을 별도로 제작했다.',742,414,460,26,14,C.muted);
 txt(s,'배치 원칙',742,462,460,28,18,C.cyan,true);
 txt(s,'큰 프랍(차량·리프트·선반)이 방의 정체성과 우회로를 만들고, 작은 프랍은 벽과 모서리에 모아 시야를 막지 않는다.',742,496,460,100,15,C.muted);
}
// 18 — iteration log
{
 const s=base('10B / 이터레이션 기록','플레이 화면을 보고 고친 네 가지',18,'직접 실행한 화면과 로그에서 문제를 찾아 고친 기록이다. 외부 플레이테스트 지표는 아직 없다.');
 const rows=[['쿼터뷰에서 방 내부가 가림','남·서 벽 110cm, 북·동 벽 380cm로 재설계하고 근측 문 상인방을 제거'],
  ['실행 화면이 비어 보임','프랍 8종에서 15종으로 확장. 방별 디테일 프랍 25개를 추가하고 허브 모서리에도 배치'],
  ['마우스 클릭으로 캐릭터가 움직이지 않음','로그에서 내비 데이터 부재(TUNING_MOVE_NO_NAV) 확인 → 내비 재생성 → 이동 스모크 256.2cm 통과'],
  ['상태 스모크가 키 입력을 검증하지 못함','함수 직접 호출 방식이었음 → 컨트롤러 입력 경로 추가 → F·E 입력 스모크 통과']];
 rows.forEach((r,i)=>{const y=192+i*104;box(s,54,y,1172,90,C.panel,'roundRect');box(s,54,y,8,90,i%2?C.cyan:C.amber);txt(s,'0'+(i+1),80,y+26,60,36,22,C.amber,true);txt(s,r[0],146,y+10,1060,32,20,C.ink,true);txt(s,r[1],146,y+48,1050,32,15,C.muted);});
 txt(s,'다음 단계: 방별 클리어 시간·피해량·이탈 지점을 로그로 수집해 적 배치와 휴식 위치를 조정한다.',55,614,1170,30,14,C.cyan);
}
// 15 — evidence and boundaries
{
 const s=base('11 / 검증 범위','한 런의 핵심 상태 전이를 자동화로 검증했다',19,'설계 의도, 자동화 검증, 실제 조작 확인을 구분해 기록한다.');
 const rows=[
 ['구현 · 자동화 통과','지도 획득 / F 공격 / E 상호작용 / R 회복 / 문양 4개 / 2문양 강화 / 최종 진입·종료'],
 ['실제 화면 확인','쿼터뷰 맵, HUD, 차량·기계 프랍, 문양 지도. 직접 플레이 확인: 마우스 클릭 이동'],
 ['다음 구현','매 런 방 위치 재배치 / 난이도 5단계(아주 쉬움~아주 어려움) / 차등 경험치·재화 / 환경 미술'],
 ['현재 한계','적의 우회 AI와 전투 피드백은 프로토타입 수준. 연속 수동 완주 영상은 아직 없음']];
 rows.forEach((a,i)=>{let y=192+i*108;box(s,54,y,1172,91,C.panel,'roundRect');box(s,54,y,8,91,i<2?C.cyan:C.amber);txt(s,a[0],78,y+19,230,48,20,i<2?C.cyan:C.amber,true);txt(s,a[1],319,y+20,875,55,17,C.ink);});
 txt(s,'검증(2026-10-13 재실행 통과): UE 5.7 에디터·게임 빌드 · 독립 맵 로드(166 액터) · 상태 전이 · 컨트롤러 입력 · 이동 스모크 테스트',55,629,1170,30,14,C.muted);
}
// 16 — closing
{
 const s=base('12 / 레벨 디자인 판단','이 던전의 선택은 방 순서와 전투 위험에서 나온다',20,'시각적 변주보다 먼저, 읽을 수 있는 공간과 명확한 규칙을 완성한다.');
 const xs=[54,454,854],a=[['읽히는 조우','입구에서 적을 먼저 본다.\n공격 또는 후퇴를 고른다.'],['누적되는 긴장','문양 2개 이후 남은 전투가 강해진다.\n안전 방을 활용해 재정비한다.'],['명확한 결말','4문양으로 출고실에 진입한다.\n복귀 없이 전투를 끝낸다.']];
 a.forEach((v,i)=>{box(s,xs[i],232,372,266,C.panel,'roundRect');txt(s,'0'+(i+1),xs[i]+26,256,60,40,26,C.amber,true);txt(s,v[0],xs[i]+26,326,315,41,27,C.ink,true);txt(s,v[1],xs[i]+26,390,314,82,17,C.muted);});
 box(s,54,547,1172,86,'#283B40','roundRect');txt(s,'제안의 증명 장면  |  지도 획득 → 자유 순서의 네 방 → 문양 기록 → 강화된 전투 → 최종 출고실',78,568,1126,44,20,C.ink,true);
}

await fs.mkdir(out,{recursive:true});
const render=path.join(out,'render_v7');await fs.mkdir(render,{recursive:true});
for(let i=0;i<p.slides.items.length;i++){
 const blob=await p.export({slide:p.slides.items[i],format:'png',scale:1});
 await fs.writeFile(path.join(render,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await blob.arrayBuffer()));
}
const staging='C:/AleFrontier/.codex-finalizer/77st-deck';await fs.mkdir(staging,{recursive:true});
const candidate=path.join(staging,'candidate.pptx');await (await PresentationFile.exportPptx(p)).save(candidate);
const final=path.join(out,'안성찬_제로개조소_레벨디자인제안_77ST_v7.pptx');
const result=await finalizePresentation({workspaceDir:'C:/AleFrontier',candidatePath:candidate,finalPath:final,
 pythonExecutable:path.join(runtime,'python/python.exe'),
 integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),
 layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),
 layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit'],
 requiredNativeTableOwnerSlides:[],fontPolicy:{basis:'design',families:['Malgun Gothic']},verifyArtifactToolImport:true,
 receiptPath:path.join(staging,'validation-v7.json')});
console.log(JSON.stringify({final,slides:p.slides.items.length,result},null,2));
