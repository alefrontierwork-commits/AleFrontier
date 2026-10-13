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
 txt(s,'정보 두 장으로 여는\n한 방향 던전',55,251,548,125,38,C.ink,true);
 box(s,55,407,65,5,C.amber);txt(s,'엔진 정보 두 장을 찾아 보스 문을 열고,\n재정비 구역에 들를지 바로 진입할지 고른다.',55,438,560,85,21,C.muted);
 txt(s,'안성찬  |  3D 액션 · PC · Unreal Engine 5.7 블록아웃 + 플레이 영상 동봉',55,633,590,28,14,C.ink);
 txt(s,'환경 콘셉트 이미지 · 실제 UE 화면 아님',855,674,380,22,12,C.ink,true,'right');
}
// 02 — concept
{
 const s=base8('01 / 던전 콘셉트','제로 개조소 — 은밀한 차량 개조 시설',2,'테마와 분위기: 불법 튜닝샵의 작업 구역을 L자로 따라가는 한 번의 동선. 차량과 설비가 공간마다 정체성을 만든다.');
 await img(s,'concept/tuning_shop_overview_v1.png',54,185,760,452);
 box(s,834,185,392,452,C.panel,'roundRect');
 txt(s,'공간 언어',858,205,340,32,22,C.amber,true);
 txt(s,'01  차량·설비가 공간의 정체성을 만든다\n\n02  탑뷰 카메라로 방 전체가 한눈에 읽힌다\n      적 위치와 이동 경로를 보고 판단한다\n\n03  큰 프랍은 엄폐·우회를 만들고\n      작은 프랍은 가장자리에 둔다\n\n04  노란 테두리는 정보, 청록은 재정비\n      적색은 잠긴 보스 문으로 역할을 구분',858,250,350,300,16,C.ink);
 txt(s,'구성: 시작 · 정보 1 · 짧은 통로 · 분기점 · 정보 2 · 재정비 구역 · 보스룸',858,568,350,56,13,C.muted);
}
// 03 — core intent
{
 const s=base8('02 / 핵심 플레이 의도','읽고, 고르고, 돌아갈 수 없는 곳으로 들어간다',3,'이 던전에서 플레이어가 느끼길 원하는 감정은 "판단의 긴장"이다. 정보를 보고 위험과 시간을 맞바꾸는 재미.');
 const cards=[['읽히는 조우','정보 1 방에서 적 3마리가 먼저 보인다. 정보는 처치 없이 얻을 수 있어 싸울지 지나칠지는 플레이어가 정한다.'],['선택의 비용','정보 2를 얻으면 보스 문이 열린다. 재정비는 한 번뿐인 회복·공격력 2배지만, 쓴 시간만큼 보상 배율이 줄어든다.'],['되돌릴 수 없는 결말','보스룸에 들어서면 돌아가는 문이 닫힌다. 재정비를 했는지가 결과를 정한다.']];
 cards.forEach((c,i)=>{const x=54+i*396;box(s,x,192,380,190,C.panel,'roundRect');txt(s,'0'+(i+1),x+22,208,50,32,22,C.amber,true);txt(s,c[0],x+22,248,336,34,23,C.ink,true);txt(s,c[1],x+22,292,336,80,15,C.muted);});
 box(s,54,408,1172,226,C.panel,'roundRect');txt(s,'한 런의 루프',78,422,400,32,20,C.amber,true);
 const flow=[['정보 1','시작 방에서 E로 획득'],['통로·분기점','적 4마리가 있는 교차 공간'],['정보 2','동쪽 방, 적 5마리'],['보스 문 개방','2초 연출, 순간이동 없음'],['재정비 선택','회복 + 공격력 2배, 1회'],['보스 → Clear','진입 후 복귀 불가']];
 flow.forEach((f,i)=>{const x=78+i*188;box(s,x,468,164,138,'#294049','roundRect');txt(s,String(i+1).padStart(2,'0'),x+14,478,40,24,15,C.amber,true);txt(s,f[0],x+14,508,140,30,18,C.ink,true);txt(s,f[1],x+14,546,140,50,13,C.muted);if(i<5)txt(s,'›',x+160,520,28,30,22,C.amber,true);});
}
// 04 — map structure and routes
{
 const s=base8('03 / 맵 구조 · 동선','L자 한 줄 동선, 분기점에서 북쪽 보스·동쪽 정보·남쪽 재정비',4,'UE 탑뷰 캡처(L_ZeroIntel). 방은 1600×1600cm, 통로는 800×400cm이다.');
 box(s,54,190,740,453,C.panel,'roundRect');await img(s,'evidence/v9_play_frames/map_crop.png',114,203,620,427,'contain');
 const mk=(n,x,y,c=C.amber)=>{box(s,x-12,y-12,24,24,c,'ellipse');txt(s,String(n),x-12,y-12,24,24,13,C.bg,true,'center');};
 mk(1,170,454);mk(2,330,372);mk(3,424,430);mk(4,520,440);mk(5,668,372);mk(6,651,590,C.cyan);mk(7,520,269,C.red);
 box(s,818,190,408,453,C.panel,'roundRect');txt(s,'동선 규칙',842,206,350,32,22,C.amber,true);
 txt(s,'① 시작  고정 진입 1곳, 적 없음\n② 정보 1  E로 획득, 적 3(처치 불필요)\n③ 통로  800×400cm로 시야를 좁힘\n④ 분기점  적 4, 북·동 두 갈래\n⑤ 정보 2  적 5, 획득 시 보스 문 개방\n⑥ 재정비  적 3, 회복·공격력 2배(1회)\n⑦ 보스룸  HP 24, 진입 시 복귀 문 닫힘',842,250,370,300,15,C.ink);
 txt(s,'일반 적 15 + 보스 1. 체력 회복은 ⑥에서만 가능하다. 수치는 임시 밸런스 값이다.',842,570,360,60,12,C.muted);
}
// 05 — choices
{
 const s=base8('04 / 플레이어의 선택지','처치, 우회, 재정비 — 시간과 안전을 맞바꾼다',5,'정보와 보스는 하나뿐이다. 그래서 선택은 "무엇을 얻나"가 아니라 "얼마의 위험과 시간을 쓰나"에서 생긴다.');
 const rows=[['01','싸울까, 지나칠까','정보 획득에 처치 조건이 없다. 적을 정리하고 천천히 얻거나, 피해를 감수하고 달려 얻는다.'],
  ['02','재정비에 들를까','보스 문이 열린 뒤 바로 진입하거나, 남쪽 재정비 구역에서 체력·에너지 회복과 공격력 2배를 받는다. 1회뿐이고 유일한 회복이다.'],
  ['03','얼마나 서두를까','보상 배율 = 1 + 0.5/(1+진입초/60) + 0.5/(1+전투초/30). 빠를수록 커지는 1~2배 범위이며, 기본 경험치 500·재화 1000에 곱한다.'],
  ['04','방 안의 경로','분기점과 정보 2의 큰 프랍을 돌아 적을 끌어내거나 우회한다. 노란 테두리가 목표 위치를 알려 준다.']];
 rows.forEach((r,i)=>{const y=192+i*92;box(s,54,y,1172,80,C.panel,'roundRect');box(s,54,y,8,80,i%2?C.cyan:C.amber);txt(s,r[0],80,y+22,60,34,22,C.amber,true);txt(s,r[1],146,y+10,1040,32,20,C.ink,true);txt(s,r[2],146,y+42,1040,30,14,C.muted);});
 txt(s,'다음 구현: 난이도 선택과 정보 위치 변주를 넣어, 같은 구조에서 위험을 고르는 폭을 넓힌다(현재 미구현).',55,572,1170,50,14,C.cyan);
}
// 06 — pacing
{
 const s=base8('05 / 페이싱 설계','조용한 시작에서 밀도를 올리고, 재정비로 숨을 쉰 뒤 결판',6,'전투 밀도, 휴식, 탐험 기회를 한 런의 곡선으로 배치했다.');
 box(s,54,190,743,453,C.panel,'roundRect');txt(s,'진행 순서별 긴장 곡선',78,206,500,32,20,C.amber,true);
 const cols=[['시작','적 0',0,'탐색',C.muted],['정보 1','적 3',90,'정보 +1',C.cyan],['통로','적 0',0,'시야 좁힘',C.muted],['분기점','적 4',120,'갈림길',C.red],['정보 2','적 5',150,'문 개방',C.red],['재정비','적 3',90,'회복·강화',C.cyan],['보스룸','보스 1',235,'복귀 불가',C.red]];
 cols.forEach((c,i)=>{const x=74+i*100,b0=520;if(c[2])box(s,x,b0-c[2],76,c[2],c[4],'roundRect');else box(s,x,b0-6,76,6,C.line);
  txt(s,c[1],x-8,b0+6,92,24,15,C.ink,true,'center');txt(s,c[0],x-8,b0+32,92,24,13,C.muted,false,'center');txt(s,c[3],x-8,b0+56,92,22,12,C.amber,false,'center');});
 box(s,822,190,404,453,C.panel,'roundRect');
 txt(s,'리듬 요소',846,206,350,32,20,C.amber,true);
 const items=[['전투 밀도','일반 적 15. 정보 1(3)에서 정보 2(5)로 올라간다'],['휴식','재정비 구역 1회. 다른 곳에서는 체력 회복이 없다'],['탐험 기회','정보 위치를 찾아 이동. 문이 열리면 재정비로 우회할 수 있다'],['보상 타이밍','보스 처치 직후 Clear. 시간이 짧을수록 보상 배율이 크다']];
 items.forEach((f,i)=>{const y=252+i*86;txt(s,f[0],846,y,350,26,17,C.ink,true);txt(s,f[1],846,y+28,356,50,13,C.muted);});
}
// 07 — rooms by real capture
{
 const s=base8('06 / 공간별 구성','같은 탑뷰에서 방마다 다른 역할을 읽는다',7,'안성찬_레벨디자인_블록아웃.mp4에서 뽑은 UE 실제 플레이 화면이다. 기본 도형 맵이다.');
 const R=[['시작 방','t01','출발점과 첫 정보 위치가 한 화면에 보인다. 적 없음.'],['정보 1','t06','노란 테두리가 정보 위치. 적 3마리가 근처에 있다.'],['분기점','t18','북쪽 적색 문이 보스 가는 길, 동쪽이 정보 2.'],['정보 2','t24','적 5. 획득하면 보스 문이 열린다.'],['재정비 구역','t36','청록 스테이션에서 회복과 공격력 2배(1회).'],['보스룸','t47','HP 24. 진입 문이 닫히고 클리어로 끝난다.']];
 for(let i=0;i<6;i++){const r=R[i];const x=54+(i%3)*396,y=176+Math.floor(i/3)*240;box(s,x,y,380,228,C.panel,'roundRect');await img(s,`evidence/v9_play_frames/${r[1]}.jpg`,x+10,y+10,360,148,'cover');txt(s,r[0],x+14,y+162,350,26,18,C.amber,true);txt(s,r[2],x+14,y+190,354,32,13,C.muted);}
}
// 08 — information, rest, reward
{
 const s=base8('07 / 정보 · 재정비 · 보상','정보 카드가 문을 열고, 재정비가 시간을 사며, 배율이 결과를 정한다',8);
 box(s,54,150,578,490,C.panel,'roundRect');txt(s,'플레이 HUD에서 확인되는 상태',78,166,500,32,20,C.amber,true);
 await img(s,'evidence/v9_play_frames/hud_panel.png',78,212,486,180,'contain');
 await img(s,'evidence/v9_play_frames/hud_cards.png',78,404,486,84,'contain');
 txt(s,'좌: 체력·공격력·정보 n/2·보스룸 상태·진입/전투 시간. 우: 얻은 엔진 정보 카드 2장(전면·후면).',78,500,530,60,14,C.muted);
 txt(s,'정보 2/2가 되면 "보스룸 개방"으로 바뀐다.',78,566,530,40,14,C.cyan,true);
 box(s,648,150,578,490,C.panel,'roundRect');txt(s,'설계 의도',672,166,500,32,20,C.cyan,true);
 txt(s,'정보 카드  목표를 그림으로 보여 주어 "무엇을 찾는가"가 UI에서 분명하다.\n\n보스 문 연출  2초 카메라 컷 후 제자리로 복귀. 연출 시간은 보상 계산에서 뺀다.\n\n재정비  회복과 공격력 2배를 한 번에 준다. 대신 시간을 써 배율이 줄어든다.\n\n결과  경험치·재화는 세션 결과값이며 계정 저장은 하지 않는다.',672,212,540,300,16,C.ink);
}
// 09 — playable blockout evidence
{
 const s=base8('08 / UE5 블록아웃','블록아웃을 직접 플레이한 한 런 — 영상 53초, 클리어로 종료',9,'아래는 동봉한 플레이 영상(안성찬_레벨디자인_블록아웃.mp4)에서 뽑은 프레임이다. 기본 도형 맵에서 시작부터 보스 처치까지 진행한다.');
 const F=[['t01','시작 · 안내'],['t06','정보 1 획득'],['t24','정보 2 · 분기점'],['t36','재정비 · 공격력 ×2'],['clear','Clear']];
 for(let i=0;i<5;i++){const x=54+i*236;box(s,x,184,224,186,'#0C1114','roundRect');await img(s,`evidence/v9_play_frames/${F[i][0]}.jpg`,x,184,224,186,'contain');txt(s,F[i][1],x,376,224,24,13,C.ink,true,'center');}
 box(s,54,416,572,224,C.panel,'roundRect');txt(s,'영상에서 확인되는 것',78,430,500,30,19,C.amber,true);
 txt(s,'시작 → 정보 1 → 통로 → 분기점 → 정보 2 → 보스 문 개방\n→ 재정비 구역 선택(공격력 1→2) → 보스룸 → 보스 처치 → Clear',78,468,530,150,15,C.ink);
 box(s,648,416,578,224,C.panel,'roundRect');txt(s,'구현·검증 범위 (2026-10-14)',672,430,500,30,19,C.cyan,true);
 txt(s,'UE 5.7 빌드, 정보·보스·종료 상태 스모크 통과\n7개 지점 이동·정보 획득·재정비·보스 진입 경로 통과\n한계: 전투 밸런스·보스 패턴은 프로토타입이며 외부 플레이테스트 전',672,468,540,150,14,C.ink);
}
// 10 — extension and iteration
{
 const s=base8('09 / 확장과 이터레이션','같은 구조 위에서 넓히고, 화면을 보며 고쳤다',10);
 const cols=[['확장 (목표 설계)','정보 위치와 재정비 위치를 런마다 바꿔 같은 L자 위에서 동선을 달리한다.\n난이도 선택을 넣어 적 수·보상 배율을 조정한다.\n고정: 방 크기·통로·보스 잠금 규칙.',C.amber],
  ['모듈 규격 (현재 맵)','방 1600×1600cm, 통로 800×400cm.\n탑뷰 카메라 암 3400cm, FOV 60.\n로우폴리 프랍 14종 42개를 공간 정체성 단위로 배치.',C.cyan],
  ['이터레이션 기록','맵 중앙 가림 → 카메라 2600에서 3400으로\n세로 HUD → 가로 정보 카드 2장\n일반 적 2 → 4 → 12 → 15로 단계 증가\n허브·4문양 → 정보 2장 분기형 L자 맵',C.amber]];
 cols.forEach((c,i)=>{const x=54+i*396;box(s,x,150,380,330,C.panel,'roundRect');box(s,x,150,380,6,c[2]);txt(s,c[0],x+22,172,340,34,21,c[2],true);txt(s,c[1],x+22,226,336,230,17,C.ink);});
 txt(s,'아직 없는 것: 외부 플레이테스트 지표, 난이도 선택, 보스 패턴 변주. 다음 단계에서 클리어 시간·피해량 로그로 조정한다.',55,506,1170,50,15,C.cyan);
}


await fs.mkdir(out,{recursive:true});
const render=path.join(out,'render_v9');await fs.mkdir(render,{recursive:true});
for(let i=0;i<p.slides.items.length;i++){
 const blob=await p.export({slide:p.slides.items[i],format:'png',scale:1});
 await fs.writeFile(path.join(render,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await blob.arrayBuffer()));
}
const staging='C:/AleFrontier/.codex-finalizer/77st-deck';await fs.mkdir(staging,{recursive:true});
const candidate=path.join(staging,'candidate-v9.pptx');await (await PresentationFile.exportPptx(p)).save(candidate);
const final=path.join(out,'안성찬_레벨디자인_문서.pptx');
const result=await finalizePresentation({workspaceDir:'C:/AleFrontier',candidatePath:candidate,finalPath:final,
 pythonExecutable:path.join(runtime,'python/python.exe'),
 integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),
 layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),
 layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit'],
 requiredNativeTableOwnerSlides:[],fontPolicy:{basis:'design',families:['Malgun Gothic']},verifyArtifactToolImport:true,
 receiptPath:path.join(staging,'validation-v9.json')});
console.log(JSON.stringify({final,slides:p.slides.items.length,passed:result&&result.passed},null,1));
