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

const FOOT='LEVEL DESIGN PROPOSAL';
function base8(section,title,no,sub=''){const s=base(section,title,no,sub);return s;}
function mark(s,x,y,d,fill){box(s,x,y,d,d,fill,'ellipse');}

// 01 — cover
{
 const s=p.slides.add();s.background.fill=C.bg;await img(s,'concept/tuning_shop_overview_v1.png',545,0,735,H);
 box(s,0,0,655,H,C.bg);box(s,0,0,9,H,C.amber);
 txt(s,'77ST. GAMES  /  레벨 디자이너 과제  ·  던전 레벨 디자인 제안',55,61,580,26,14,C.amber,true);
 txt(s,'제로 개조소',55,165,548,76,52,C.ink,true);
 txt(s,'한 런으로 완결되는\n5개 방 던전',55,251,548,125,38,C.ink,true);
 box(s,55,407,65,5,C.amber);txt(s,'단일 진입 허브에서 네 갈래로 나뉘어 싸우고,\n네 문양을 모아 되돌아갈 수 없는 최종 방에 도달한다.',55,438,560,85,21,C.muted);
 txt(s,'안성찬  |  3D 액션 · PC · Unreal Engine 5.7 블록아웃 + 플레이 영상 동봉',55,633,590,28,14,C.ink);
 txt(s,'환경 콘셉트 이미지 · 실제 UE 화면 아님',855,674,380,22,12,C.ink,true,'right');
}
// 02 — concept
{
 const s=base8('01 / 던전 콘셉트','제로 개조소 — 은밀한 차량 개조 시설',2,'테마와 분위기: 불법 튜닝샵의 허브 하나와 작업실 넷, 출고실 하나. 전부 자동차와 설비가 방의 정체성을 만든다.');
 await img(s,'concept/tuning_shop_overview_v1.png',54,185,760,452);
 box(s,834,185,392,452,C.panel,'roundRect');
 txt(s,'공간 언어',858,205,340,32,22,C.amber,true);
 txt(s,'01  차량·설비가 방의 정체성을 만든다\n\n02  전면 벽은 낮고 후면 벽은 높다\n      쿼터뷰에서 동선과 적이 읽힌다\n\n03  큰 프랍은 엄폐·우회를 만들고\n      작은 프랍은 가장자리에 둔다\n\n04  호박색은 목표, 청색은 단말기·이동\n      조명으로 역할을 구분한다',858,250,350,300,16,C.ink);
 txt(s,'방 구성: 허브 · 입고 검사실 · 부품 보관실 · 개조 작업실 · 성능 시험실 · 최종 출고실',858,568,350,56,13,C.muted);
}
// 03 — core intent
{
 const s=base8('02 / 핵심 플레이 의도','읽고, 고르고, 돌아갈 수 없는 곳으로 들어간다',3,'이 던전에서 플레이어가 느끼길 원하는 감정은 "판단의 긴장"이다. 빠른 돌파도 보상 욕구도 아닌, 정보를 보고 위험을 고르는 재미.');
 const cards=[['읽히는 조우','입구에서 적 3마리가 먼저 보인다. 싸울지 물러날지 정할 정보를 공간이 준다.'],['선택의 비용','방 순서는 자유지만 문양 2개 이후 남은 방이 강해진다. 순서가 곧 위험 관리다.'],['되돌릴 수 없는 결말','네 번째 문양에서 최종 출고실로 이동하고 복귀할 수 없다. 준비 상태가 결과를 정한다.']];
 cards.forEach((c,i)=>{const x=54+i*396;box(s,x,192,380,190,C.panel,'roundRect');txt(s,'0'+(i+1),x+22,208,50,32,22,C.amber,true);txt(s,c[0],x+22,248,336,34,23,C.ink,true);txt(s,c[1],x+22,292,336,80,15,C.muted);});
 box(s,54,408,1172,226,C.panel,'roundRect');txt(s,'한 런의 루프',78,422,400,32,20,C.amber,true);
 const flow=[['지도 획득','작업대에서 빈 지도'],['방 해금','방 해금 단말로 4방향 개방'],['방 선택','순서 자유'],['적 3 처치','단말기 잠금 해제'],['문양 기록','지도에 자동 기록'],['최종 출고실','4문양 후 자동 진입']];
 flow.forEach((f,i)=>{const x=78+i*188;box(s,x,468,164,138,'#294049','roundRect');txt(s,String(i+1).padStart(2,'0'),x+14,478,40,24,15,C.amber,true);txt(s,f[0],x+14,508,140,30,18,C.ink,true);txt(s,f[1],x+14,546,140,50,13,C.muted);if(i<5)txt(s,'›',x+160,520,28,30,22,C.amber,true);});
}
// 04 — map structure and routes
{
 const s=base8('03 / 맵 구조 · 동선','단일 진입 허브에서 네 갈래, 네 문양이 최종 방을 연다',4,'탑뷰 개념도. 현재 UE 맵의 배치(seed 77) 기준이며 실제 방 크기는 2000cm 정방형이다.');
 box(s,54,190,740,453,C.panel,'roundRect');
 const cx=424;
 const line=(x,y,w,h)=>box(s,x,y,w,h,C.line);
 line(cx-3,296,6,40);line(cx-3,392,6,34);line(cx-3,480,6,38);line(cx-185,446,120,6);line(cx+65,446,120,6);
 const room=(x,y,w,h,name,sub,fill='#294049')=>{box(s,x,y,w,h,fill,'roundRect');txt(s,name,x+6,y+6,w-12,24,15,C.ink,true,'center');txt(s,sub,x+6,y+32,w-12,20,11,C.muted,false,'center');};
 room(cx-80,232,160,62,'최종 출고실','','#3A3630');
 box(s,cx-62,309,124,26,C.amber,'roundRect');txt(s,'4문양 게이트',cx-62,313,124,18,11,C.bg,true,'center');
 room(cx-70,340,140,52,'성능 · 북','');
 room(cx-52,426,104,52,'','');
 txt(s,'허브',cx-52,432,104,22,16,C.ink,true,'center');txt(s,'시작 · 분기점',cx-52,456,104,18,11,C.amber,true,'center');
 room(cx-290,418,110,66,'개조 · 서','');
 room(cx+180,418,110,66,'입고 · 동','');
 room(cx-70,522,140,60,'부품 · 남','');
 // markers per room: enemies (red) and symbol console (cyan)
 const dots=(x,y)=>{for(let k=0;k<3;k++)mark(s,x+k*14,y,10,C.red);mark(s,x+50,y,10,C.cyan);};
 dots(cx-37,372);dots(cx-257,460);dots(cx+213,460);dots(cx-37,558);
 for(let k=0;k<4;k++)mark(s,cx-42+k*16,272,10,C.red);mark(s,cx+30,272,10,C.cyan);
 // start marker
 mark(s,cx-45,437,10,C.amber);
 [[C.amber,'시작'],[C.red,'적(방당 3, 최종 4)'],[C.cyan,'문양·출구 단말기']].forEach((l,i)=>{const x=78+[0,70,260][i];mark(s,x,612,10,l[0]);txt(s,l[1],x+16,606,200,22,13,C.muted);});txt(s,'클리어한 방은 휴식 구역',520,606,260,22,13,C.muted);
 box(s,818,190,408,453,C.panel,'roundRect');txt(s,'동선 규칙',842,206,350,32,22,C.amber,true);
 txt(s,'진입로  허브 1곳에서만 시작\n분기점  허브 4방향 개구부. 방 해금 단말로 해금\n전투 구간  각 방 적 3마리, 감지 650cm\n보상  전원 처치 후 단말기에서 문양 1개\n휴식  클리어한 방은 안전 구역(R 회복)\n종료  4문양 → 최종 방 자동 진입, 복귀 불가\n         적 4 처치 → 출구 단말기',842,252,360,210,15,C.ink);
 txt(s,'방 위치의 매 런 재배치는 목표 설계(10쪽)이며 현재 맵은 고정이다.',842,590,356,40,12,C.muted);
}
// 05 — choices
{
 const s=base8('04 / 플레이어의 선택지','순서, 위험, 우회 — 같은 보상 앞에서 비용을 고른다',5,'방마다 보상은 문양 1개로 같다. 그래서 선택은 "무엇을 얻나"가 아니라 "어떤 위험을 언제 치르나"에서 생긴다.');
 const rows=[['01','어느 방부터','네 방을 어떤 순서로도 클리어할 수 있다(24가지). 허브로 돌아와 다음 방을 다시 고른다.'],
  ['02','강화 전에 무엇을 처리하나','문양 2개 이후 남은 방의 적 체력·공격력이 오른다. 강해지기 전에 처리할 두 방을 고르는 판단이다.'],
  ['03','싸울까, 물러날까','입구에서 적 3마리를 먼저 확인한다. 물러나 클리어한 방에서 회복하고 재진입할 수 있다.'],
  ['04','방 안의 경로','차량 양쪽 우회(입고·개조), 선반 사이 두 갈래(부품), 낮은 설비 너머 열린 시야(성능)로 교전 방식을 정한다.']];
 rows.forEach((r,i)=>{const y=192+i*92;box(s,54,y,1172,80,C.panel,'roundRect');box(s,54,y,8,80,i%2?C.cyan:C.amber);txt(s,r[0],80,y+22,60,34,22,C.amber,true);txt(s,r[1],146,y+10,1040,32,20,C.ink,true);txt(s,r[2],146,y+42,1040,30,15,C.muted);});
 txt(s,'다음 구현: 방별 추가 보상과 고위험 구역을 두어 "위험을 감수하고 보상 획득 vs 안전한 진행" 선택을 직접 만든다.',55,572,1170,50,14,C.cyan);
}
// 06 — pacing
{
 const s=base8('05 / 페이싱 설계','전투는 같은 규칙으로, 긴장은 순서에 따라 올라간다',6,'전투 밀도, 휴식, 탐험 기회를 한 런의 곡선으로 배치했다.');
 box(s,54,190,743,453,C.panel,'roundRect');txt(s,'클리어 순서별 긴장 곡선',78,206,500,32,20,C.amber,true);
 const cols=[['허브','적 0',0,'지도·해금',C.muted],['1번째 방','적 3',90,'문양 +1',C.cyan],['2번째 방','적 3',90,'문양 +1',C.cyan],['3번째 방','적 3 ↑',150,'문양 +1',C.red],['4번째 방','적 3 ↑',150,'문양 +1',C.red],['최종 출고실','적 4',235,'복귀 불가',C.red]];
 cols.forEach((c,i)=>{const x=86+i*116,b0=520;if(c[2])box(s,x,b0-c[2],84,c[2],c[4],'roundRect');else box(s,x,b0-6,84,6,C.line);
  txt(s,c[1],x-8,b0+6,100,24,15,C.ink,true,'center');txt(s,c[0],x-8,b0+32,100,24,13,C.muted,false,'center');txt(s,c[3],x-8,b0+56,100,22,12,C.amber,false,'center');});
 box(s,86+2*116-16,262,2,258,C.amber);txt(s,'2문양 변곡점: 남은 방 적 체력·공격력 상승',86+2*116-10,252,330,22,12,C.amber,true);
 box(s,822,190,404,453,C.panel,'roundRect');
 txt(s,'리듬 요소',846,206,350,32,20,C.amber,true);
 const items=[['전투 밀도','방마다 적 3, 최종 4. 강화로 후반 방이 더 위험'],['휴식','클리어한 일반 방에서만 R로 회복(허브·최종 방 제외)'],['탐험 기회','적을 처치한 뒤 방 안 단말기를 찾아 이동. 허브 복귀 때 다음 방 재선택'],['보상 타이밍','문양은 방 클리어 직후, 최종 방에는 보상 없이 결판']];
 items.forEach((f,i)=>{const y=252+i*86;txt(s,f[0],846,y,350,26,17,C.ink,true);txt(s,f[1],846,y+28,356,50,13,C.muted);});
}
// 07 — four ordinary rooms
{
 const s=base8('06 / 일반 방 4곳','방마다 다른 시야로 같은 규칙의 전투를 다르게 읽는다',7);
 const R=[['입고 검사실 · 동','concept/intake_v1.png','중심: 검사 차량·진단기','차량 양쪽 우회로에서 적 3마리를 보고 판단'],
  ['부품 보관실 · 남','concept/parts_v1.png','중심: 선반 3열·엔진','선반 사이 두 갈래, 공격·후퇴 경로를 선택'],
  ['개조 작업실 · 서','concept/workshop_v1.png','중심: 차량·유압 리프트','리프트를 돌며 회전 전투, 용접 가림막이 엄폐'],
  ['성능 시험실 · 북','concept/dyno_v1.png','중심: 롤러·대형 팬','낮은 중앙 설비 너머로 적과 양쪽 경로를 확인']];
 for(let i=0;i<4;i++){const x=54+(i%2)*594,y=150+Math.floor(i/2)*252;box(s,x,y,578,236,C.panel,'roundRect');await img(s,R[i][1],x+10,y+10,290,216,'cover');
  txt(s,R[i][0],x+314,y+16,254,30,19,C.amber,true);txt(s,R[i][2],x+314,y+60,254,26,14,C.cyan,true);txt(s,R[i][3],x+314,y+96,254,100,15,C.ink);txt(s,'적 3 · 단말기 1 · 문양 1',x+314,y+196,254,22,12,C.muted);}
 txt(s,'이미지는 환경 콘셉트이며, 구현 맵은 같은 구성의 로우폴리 블록아웃이다.',55,655,900,18,11,C.muted);
}
// 08 — hub and final
{
 const s=base8('07 / 허브와 최종 방','시작과 끝은 대칭이다: 열어 주는 방과 잠그는 방',8);
 const R=[['중앙 허브 — 시작점이자 분기점','concept/hub_v1.png','작업대에서 빈 지도를 얻고 방 해금 단말로 네 방향을 해금한다. 이후에는 방을 다시 고르는 이동 거점이 된다.','적 없음 · 시작 · 분기점'],
  ['최종 출고실 — 복귀할 수 없는 결전','concept/final_dispatch_v1.png','네 번째 문양 기록 즉시 자동 진입하고 이전 방으로 가는 문턱이 막힌다. 적 4마리를 처치하고 출구 단말기로 종료한다.','적 4 · 보상 없음 · 종료']];
 for(let i=0;i<2;i++){const x=54+i*594;box(s,x,150,578,490,C.panel,'roundRect');await img(s,R[i][1],x+10,160,558,270,'cover');
  txt(s,R[i][0],x+22,442,540,32,20,C.amber,true);txt(s,R[i][2],x+22,482,534,90,15,C.ink);txt(s,R[i][3],x+22,596,534,26,13,C.cyan,true);}
}
// 09 — playable blockout evidence
{
 const s=base8('08 / UE5 블록아웃','블록아웃을 직접 플레이한 한 런 — 영상 94초, 클리어로 종료',9,'아래는 동봉한 플레이 영상(안성찬_레벨디자인_블록아웃.mp4)에서 뽑은 프레임이다. 기본 도형 맵에서 시작부터 최종 출구까지 걷는다.');
 const F=[['t02','허브 시작 · 안내'],['t09','방 안 전투'],['t17','문양 단말기'],['t46','허브 복귀 · 문양 2/4'],['t78','최종 방 진입 · 복귀 불가']];
 for(let i=0;i<5;i++){const x=54+i*236;box(s,x,184,224,186,'#0C1114','roundRect');await img(s,`evidence/v8_play_frames/${F[i][0]}.jpg`,x,184,224,186,'contain');txt(s,F[i][1],x,376,224,24,13,C.ink,true,'center');}
 box(s,54,416,572,224,C.panel,'roundRect');txt(s,'영상에서 확인되는 것',78,430,500,30,19,C.amber,true);
 txt(s,'시작 지점 · 분기점(허브 4방향) · 전투 구간 · 보상(문양) 위치 · 종료 지점\n작업대 지도 획득 → 방 해금 단말 해금 → 방 간 이동 → 전투 → 문양 4개 → 최종 방 → Clear',78,478,530,110,16,C.ink);
 box(s,648,416,578,224,C.panel,'roundRect');txt(s,'구현·검증 범위 (2026-10-13)',672,430,500,30,19,C.cyan,true);
 txt(s,'UE 5.7 빌드 · 독립 맵 로드(504 액터) 통과\n상태 전이·입력·이동·해금 경로 스모크 테스트 통과\n한계: 적의 우회 AI와 전투 피드백은 프로토타입 수준',672,478,540,130,16,C.ink);
}
// 10 — extension and iteration
{
 const s=base8('09 / 확장과 이터레이션','같은 규칙 위에서 반복 플레이로 넓히고, 화면을 보며 고쳤다',10);
 const cols=[['반복 플레이 (목표 설계)','방 슬롯 4! = 24 × 단말기 위치 2⁴ = 16 → 384개 배치.\n공략 순서 24가지는 구현됨.\n고정: 허브 구조·방 크기·적 3·문양 4·최종 방 잠금.',C.amber],
  ['모듈 규격 (현재 맵)','허브 1200², 일반 방 2000², 복도 폭 480, 문 폭 400.\n벽 높이 남·서 110 / 북·동 380cm로 쿼터뷰 시야 확보.\n로우폴리 프랍 15종을 방 정체성 단위로 배치.',C.cyan],
  ['이터레이션 기록','쿼터뷰 가림 → 전·후면 벽 높이 분리\n빈 화면 → 프랍 8종에서 15종, 디테일 추가\n클릭 이동 불가 → 내비 재생성 후 검증\n허브 → 방 해금 단말 해금 단계 추가',C.amber]];
 cols.forEach((c,i)=>{const x=54+i*396;box(s,x,150,380,330,C.panel,'roundRect');box(s,x,150,380,6,c[2]);txt(s,c[0],x+22,172,340,34,21,c[2],true);txt(s,c[1],x+22,226,336,230,17,C.ink);});
 txt(s,'아직 없는 것: 외부 플레이테스트 지표, 방별 적 변주, 방별 추가 보상. 다음 단계에서 클리어 시간·피해량 로그로 조정한다.',55,506,1170,50,15,C.cyan);
}

await fs.mkdir(out,{recursive:true});
const render=path.join(out,'render_v8');await fs.mkdir(render,{recursive:true});
for(let i=0;i<p.slides.items.length;i++){
 const blob=await p.export({slide:p.slides.items[i],format:'png',scale:1});
 await fs.writeFile(path.join(render,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await blob.arrayBuffer()));
}
const staging='C:/AleFrontier/.codex-finalizer/77st-deck';await fs.mkdir(staging,{recursive:true});
const candidate=path.join(staging,'candidate-v8.pptx');await (await PresentationFile.exportPptx(p)).save(candidate);
const final=path.join(out,'안성찬_레벨디자인_문서.pptx');
const result=await finalizePresentation({workspaceDir:'C:/AleFrontier',candidatePath:candidate,finalPath:final,
 pythonExecutable:path.join(runtime,'python/python.exe'),
 integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),
 layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),
 layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit'],
 requiredNativeTableOwnerSlides:[],fontPolicy:{basis:'design',families:['Malgun Gothic']},verifyArtifactToolImport:true,
 receiptPath:path.join(staging,'validation-v8.json')});
console.log(JSON.stringify({final,slides:p.slides.items.length,passed:result&&result.passed},null,1));
