import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
const root='C:/AleFrontier/outputs/77st_ld_20261012';
const work=path.join(root,'presentation/intel_revision');
const runtime='C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies';
const skill='C:/Users/ahnse/.codex/plugins/cache/openai-primary-runtime/presentations/26.1011.11113/skills/presentations';
process.env.RUNTIME_NODE_MODULES=path.join(runtime,'node/node_modules');
const {Presentation,PresentationFile}=await import(pathToFileURL(path.join(runtime,'node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs')).href);
const {finalizePresentation}=await import(pathToFileURL(path.join(skill,'container_tools/artifact_tool_utils.mjs')).href);
const p=Presentation.create({slideSize:{width:1280,height:720}});
const C={bg:'#12191D',ink:'#F1F3F2',muted:'#B5C2C7',room:'#273A43',amber:'#F4BD59',cyan:'#73C6DA',green:'#98CF9C',red:'#E28177',wall:'#7C9099'};
function shape(s,x,y,w,h,fill,geometry='rect',stroke='none',sw=0){return s.shapes.add({geometry,position:{left:x,top:y,width:w,height:h},fill,line:{fill:stroke,width:sw,style:'solid'}});}
function t(s,text,x,y,w,h,size=24,color=C.ink,bold=false,align='left'){const a=shape(s,x,y,w,h,'none','textbox');a.text=text;a.text.style={fontSize:size,typeface:'Malgun Gothic',color,bold,alignment:align,verticalAlignment:'middle',wrap:'square'};return a;}
function base(title,num,sub=''){const s=p.slides.add();s.background.fill=C.bg;t(s,title,56,44,1168,62,43,C.ink,true);if(sub)t(s,sub,58,115,1160,45,23,C.muted);t(s,'제로 개조소   /   안성찬',58,680,520,20,14,C.muted);t(s,String(num).padStart(2,'0'),1168,676,56,24,16,C.amber,false,'right');return s;}
async function img(s,file,x,y,w,h,fit='cover',crop=undefined){const f=path.join(root,file),b=await fs.readFile(f);s.images.add({blob:b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength),contentType:'image/png',alt:path.basename(f),fit,crop,position:{left:x,top:y,width:w,height:h}});}
function note(s,text,source='사용자 확정 설계, 2026-10-13'){s.speakerNotes.text=text+'\n\n자료: '+source;}
function arrow(s,x,y,w,h,color,dir='right'){shape(s,x,y,w,h,color,dir+'Arrow');}
function dot(s,x,y,label,color,r=15){shape(s,x-r,y-r,r*2,r*2,color,'ellipse');t(s,label,x-r,y-r,r*2,r*2,18,C.bg,true,'center');}
function map(s,x,y,k=1,mode='route'){
 const u=148*k, gap=78*k;
 const X=[x,x+u,x+2*u+gap,x+3*u+gap]; const yy=y+u;
 const room=(xx,yy,lab,fill=C.room)=>{shape(s,xx,yy,u,u,fill,'rect',C.wall,2);t(s,lab,xx+8,yy+14*k,u-16,43*k,24*k,C.ink,true,'center');};
 room(X[0],yy,'시작');room(X[1],yy,'정보 1');
 shape(s,x+2*u,yy+u*.34,gap,u*.32,C.room,'rect',C.wall,2);
 t(s,'통로',x+2*u-4,yy+u*.12,gap+8,u*.22,18*k,C.muted,false,'center');
 room(X[2],yy,'분기');room(X[3],yy,'정보 2');
 room(X[2],y,'보스룸','#513235');room(X[3],y+2*u,'재정비','#2D493B');
 const gate={x:X[2]+u*.5,y:y+u};shape(s,X[2]+u*.22,gate.y-6, u*.56,12,C.red);
 dot(s,X[0]+u*.5,yy+u*.62,'S',C.cyan,14*k);
 dot(s,X[1]+u*.72,yy+u*.66,'1',C.amber,16*k);
 dot(s,X[3]+u*.73,yy+u*.66,'2',C.amber,16*k);
 dot(s,X[3]+u*.5,y+2*u+u*.65,'+',C.green,15*k);
 if(mode==='route'){
  arrow(s,X[0]+u*.78,yy+u*.72,u*.43,12*k,C.cyan);
  arrow(s,X[1]+u*.95,yy+u*.49,gap+u*.12,10*k,C.cyan);
  arrow(s,X[2]+u*.70,yy+u*.75,u*.5,12*k,C.cyan);
  arrow(s,X[2]+u*.46,y+u*.67,12*k,u*.55,C.amber,'up');
  arrow(s,X[3]+u*.88,yy+u*.85,12*k,u*.43,C.green,'down');
 }
 if(mode==='combat'){
   dot(s,X[2]+u*.73,yy+u*.48,'E',C.red,12*k);
   dot(s,X[3]+u*.28,yy+u*.73,'E',C.red,12*k);
   dot(s,X[2]+u*.5,y+u*.65,'B',C.red,17*k);
   shape(s,X[2]+u*.30,yy+u*.65,35*k,16*k,C.wall);
   shape(s,X[3]+u*.25,yy+u*.40,12*k,40*k,C.wall);
 }
 return {X,u,yy,gate};
}
// 1
{
const s=p.slides.add();s.background.fill=C.bg;
await img(s,'concept/workshop_v1.png',570,0,710,720);
shape(s,0,0,590,720,C.bg);
t(s,'던전 레벨 디자인 제안',58,72,470,36,24,C.amber);
t(s,'제로 개조소',55,200,535,85,61,C.ink,true);
t(s,'정보 탈취와\n보스 공략의 선택',58,306,495,125,39,C.ink,true);
t(s,'현대의 불법 차량 개조 시설\n탑뷰 액션 던전',60,492,480,80,25,C.muted);
t(s,'77ST. GAMES   안성찬',60,649,480,30,21,C.ink);
t(s,'환경 콘셉트 이미지',920,676,325,22,15,C.ink,false,'right');
note(s,'제로 개조소는 다음 진행에 필요한 엔진 정보를 탈취하는 필수 임무입니다. 정보 확보 자체의 성취감과, 정보를 확보한 뒤 어떤 상태로 보스에 도전할지를 선택하는 재미를 설명합니다. 발표는 전체 도면, 정보 획득, 보스 해금, 재정비 선택의 순서로 진행합니다.','기존 환경 콘셉트 이미지 concept/workshop_v1.png. AI 생성 콘셉트이며 실제 UE 화면이 아님.');
}
// 2
{
const s=base('던전 콘셉트와 핵심 플레이 의도',2,'햇빛이 들지 않는 현대의 불법 개조소에 침투해 엔진 정보를 탈취한다');
await img(s,'concept/parts_v1.png',58,188,655,430);
t(s,'폐쇄된 작업 공간',754,194,440,42,28,C.amber,true);
t(s,'작업등과 장비 표시등만 켜진 실내.\n차량 부품과 정비 설비를 배치한다.',754,247,450,85,23);
t(s,'정보 확보의 성취감',754,361,440,42,28,C.amber,true);
t(s,'정보 2장을 완성하고 보스룸을 연다.\n후속 진행에 필요한 자료를 확보하는\n메인 진행의 필수 임무다.',754,414,455,120,23);
t(s,'어두운 분위기에서도 적과 목표는 구분되도록 설계',58,628,1120,31,21,C.cyan);
note(s,'배경은 현재 시대입니다. 조명은 분위기와 목표 식별을 함께 담당하며, 어두워서 적을 전혀 볼 수 없게 만드는 것이 목적은 아닙니다. 정보가 후속 플레이를 돕는다는 목적은 확정되어 있지만 구체적인 후속 효과는 아직 정하지 않았습니다. 현재 블록아웃은 공간과 진행 규칙을 확인하는 단계이며 콘셉트 조명은 후속 적용 대상입니다.','사용자 설계. concept/parts_v1.png는 기존 AI 생성 환경 콘셉트.');
}
// 3
{
const s=base('전체 맵 구조와 주요 동선',3,'ㄱ자 기본 동선에 정보 2와 재정비 공간을 붙여 보스 진입 전 선택을 만든다');
map(s,60,180,1.00,'route');
t(s,'고정 시작점',804,188,400,38,27,C.cyan,true);
t(s,'시작 위치와 방 배치를 고정해\n목표와 선택의 위치를 명확히 한다.',804,233,410,75,23);
t(s,'정보 2장으로 입구 개방',804,337,420,38,27,C.amber,true);
t(s,'분기 오른쪽에서 정보를 완성한 뒤\n위쪽 보스룸으로 돌아온다.',804,382,415,75,23);
t(s,'맵 끝의 선택 공간',804,490,420,38,27,C.green,true);
t(s,'정보 2 아래로 더 이동하면\n회복과 공격력 증가를 얻는다.',804,535,410,75,23);
t(s,'S 시작     1·2 정보 위치     + 재정비     빨간 문: 보스 게이트',60,640,1120,30,21,C.muted);
note(s,'도면은 사용자가 제시한 최종 배치안을 기준으로 한 탑뷰입니다. 시작에서 오른쪽으로 진행해 분기에서 위쪽 보스룸으로 꺾이는 것이 기본 ㄱ자 동선입니다. 그러나 보스를 열려면 오른쪽 정보 2 구역을 방문해야 합니다. 그 아래에 선택형 재정비를 배치해 보스 입구까지의 추가 왕복 이동을 발생시킵니다. 정보 2에서 보스룸으로 가는 길과 재정비로 내려가는 길을 직접 짚어 설명합니다. 방은 16m 정방형, 통로는 길이 8m, 폭 4m입니다.');
}
// 4
{
const s=base('정보 획득 위치와 수집 방식',4,'정보 오브젝트 가까이에서 E를 누르면 엔진 이미지가 UI에 표시된다');
const m=map(s,62,192,.86,'none');
t(s,'정보 1',760,186,425,40,29,C.amber,true);
t(s,'시작 바로 오른쪽 방의 작업대\n전투 완료 조건 없이 바로 획득',760,232,453,82,24);
t(s,'정보 2',760,348,425,40,29,C.amber,true);
t(s,'좁은 통로와 분기 너머 오른쪽 방\n나머지 정보를 얻어 2장을 완성',760,394,453,82,24);
t(s,'엔진 전면 + 엔진 후면',760,511,450,39,26,C.cyan,true);
t(s,'입체감 있는 이미지 2장으로 표시\n수집 상태는 0/2, 1/2, 2/2로 확인',760,554,453,74,23);
t(s,'정보 위치는 고정이며, 적 전멸 없이 획득할 수 있다.',60,619,670,45,21,C.muted);
note(s,'이전의 문양 4개 규칙을 정보 이미지 2장 규칙으로 교체했습니다. 정보 1은 획득 방식 학습, 정보 2는 자료 완성과 보스 해금이라는 역할을 갖습니다. 적과 싸우는 구역에서도 정보 획득을 적 전멸에 묶지 않으므로 목표를 우선할지 교전할지 판단할 수 있습니다. 현재 UE는 엔진 메시를 앞뒤에서 캡처한 두 이미지를 사용합니다. 구현 상호작용 거리는 250cm이며 중복 획득은 막습니다.','사용자 설계 및 TuningIntelRun.cpp / TuningIntelHUD.cpp');
}
// 5
{
const s=base('보스룸 해제 조건과 진입 규칙',5,'정보 2장 획득은 문을 여는 조건이며, 실제 입장은 플레이어가 선택한다');
await img(s,'Foundry/Saved/Screenshots/Intel_Door.png',58,190,718,404,'contain');
t(s,'실제 UE 화면: 보스 문 개방 연출',58,609,710,27,19,C.muted);
const steps=[['01  정보 2장 확보','두 정보가 모두 있어야 문이 열린다.'],['02  약 2초의 개방 연출','문 개방 후 원래 시점으로 복귀한다.'],['03  직접 보스룸 진입','재정비 후 입장도 가능하다.'],['04  진입 후 복귀 불가','보스 처치 시 Clear와 보상을 표시한다.']];
steps.forEach((v,i)=>{const y=188+i*113;t(s,v[0],813,y,410,35,26,i===2?C.green:C.amber,true);t(s,v[1],813,y+42,410,60,22);});
note(s,'정보를 다 모았다고 자동으로 보스룸으로 이동시키지 않습니다. 문 개방을 짧게 보여준 후 원래 위치로 돌아와야 재정비 선택이 남습니다. 연출 시간은 보상 계산에서 제외합니다. 보스룸 경계를 넘으면 문이 닫히며, 보스 처치로 페이드아웃과 Clear를 표시합니다. 오른쪽 순서가 해금과 진입의 차이입니다.','Intel_Door.png: UE 자동 상태 검사 중 촬영한 런타임 화면. 직접 플레이 영상 프레임이 아님.');
}
// 6
{
const s=base('재정비 여부에 따른 두 가지 공략',6,'정보 2를 얻은 지점에서 보스 진입까지의 이동 비용을 비교한다');
// Editable branch diagram: information at right, boss above branch, support below information.
shape(s,64,286,265,115,C.room,'rect',C.wall,2);t(s,'분기 공간',70,322,250,35,27,C.ink,true,'center');
shape(s,380,286,265,115,C.room,'rect',C.wall,2);t(s,'정보 2 확보',387,322,250,35,27,C.amber,true,'center');
shape(s,64,186,265,75,'#513235','rect',C.red,2);t(s,'보스룸',72,206,245,33,26,C.ink,true,'center');
shape(s,380,503,265,104,'#2D493B','rect',C.green,2);t(s,'재정비',388,530,247,37,27,C.ink,true,'center');
arrow(s,290,357,132,16,C.amber,'left');arrow(s,125,240,16,83,C.amber,'up');
arrow(s,546,390,16,128,C.green,'down');arrow(s,437,390,16,127,C.green,'up');
t(s,'바로 도전',102,431,227,40,24,C.amber,true);t(s,'추가 왕복',396,616,235,35,22,C.green,false,'center');
t(s,'빠른 처치와 높은 보상',739,203,480,44,30,C.amber,true);
t(s,'회복을 생략하고 보스룸으로 이동\n남은 체력으로 전투 위험 감수\n짧은 진입·처치 시간에 보너스',739,261,478,133,24);
t(s,'준비 후 안정적인 클리어',739,433,490,44,30,C.green,true);
t(s,'맵 끝에서 체력 회복과 공격력 증가\n추가 이동 시간을 쓰고 전투 부담 완화\n준비가 끝나면 분기로 되돌아가 진입',739,491,478,134,24);
note(s,'재정비 공간은 정보 2 아래 끝부분에 있으며, 이용 후 분기 공간으로 되돌아와야 합니다. 빠른 경로는 추가 이동을 생략하지만 남은 체력으로 전투해야 합니다. 재정비 경로는 회복과 공격력 증가를 얻습니다. 다만 공격력 증가가 보스 처치 시간을 줄이므로 항상 더 낮은 보상을 받는다고 단정하지 않습니다. 두 경로가 모두 의미를 갖도록 이동 시간, 강화량, 진입 및 전투 시간의 보상 가중치를 조정합니다.');
}
// 7
{
const s=base('전투 구간과 오브젝트 배치',7,'통로는 이동, 재정비 공간은 회복, 나머지 일반 구역은 전투를 담당한다');
map(s,62,188,.90,'combat');
t(s,'현재 블록아웃의 적 배치',770,184,440,40,28,C.red,true);
t(s,'분기 공간: 일반 적 1체\n정보 2 구역: 일반 적 1체\n보스룸: 보스 1체',770,238,448,112,24);
t(s,'이동과 전투를 나누는 설비',770,385,440,40,27,C.cyan,true);
t(s,'낮은 설비는 분기와 정보 2에 배치.\n양쪽 이동 여유를 남겨 우회로 확보.\n정보 작업대는 방 가장자리에서 식별.',770,435,449,129,23);
t(s,'E 일반 적    B 보스    회색: 낮은 설비',60,613,675,31,21,C.muted);
t(s,'후속 배치: 시작·정보 1의 교전 추가. 스폰 지점과 정보 접근로는 확보.',60,648,1155,26,20,C.amber);
note(s,'지도에 표시한 적은 현재 구현 수량입니다. 사용자 설계의 일반 구역 전투 원칙과 현재 맵을 혼동하지 않도록 구분합니다. 현재 시작 및 정보 1은 획득 학습을 위한 안전 구간이며 교전 배치는 후속 반영 대상입니다. 재정비 공간은 적이 없는 공간으로 설계하며, 인접 구역 적이 추적해 들어오지 않도록 제한하는 처리는 후속 확인이 필요합니다. 플레이어가 적을 먼저 식별한 뒤 싸우거나 정보 확보를 우선할 수 있도록 배치합니다.','build_intel_layout.py의 스폰 및 설비 좌표, 사용자 전투 구간 요구사항');
}
// 8
{
const s=base('구간별 페이싱과 목표',8,'통로의 짧은 이동과 선택형 휴식으로 전투 사이의 리듬을 만든다');
const heads=['시작·정보 1','좁은 통로','분기·정보 2','재정비 선택','보스룸'];
const actions=['첫 정보 확보','빠르게 통과','교전과 정보 완성','회복·공격력 증가','최종 전투'];
const desc=['임무와 수집 방식 학습','새 전투 공간으로 전환','보스 해금과 진로 판단','추가 이동 후 준비','복귀 불가, 처치로 완료'];
const colors=[C.amber,C.cyan,C.red,C.green,C.red];
for(let i=0;i<5;i++){const x=58+i*239;t(s,String(i+1).padStart(2,'0'),x,218,206,68,57,colors[i],true);t(s,heads[i],x,314,217,38,26,C.ink,true);t(s,actions[i],x,376,217,70,24,colors[i]);t(s,desc[i],x,457,205,85,22,C.muted);if(i<4)arrow(s,x+193,245,32,13,C.wall);}
t(s,'재정비는 건너뛸 수 있다. 정보 2장 확보와 보스 처치는 공통 목표다.',58,590,1160,58,26,C.ink,true);
note(s,'통로에는 적과 보상을 배치하지 않아 역할을 이동에 집중합니다. 방의 큰 공간을 지나 짧고 좁은 통로에 들어갔다가 다시 큰 공간으로 나오며 다음 전투 장소를 강조합니다. 재정비는 보스 전투 직전 선택할 수 있는 휴식이며, 모든 플레이어에게 강제로 휴식을 요구하지 않습니다. 이 도식은 상대 전투 강도를 수치화한 결과가 아니라 구간별 목표와 진행 순서를 보여줍니다.');
}
// 9
{
const s=base('UE5 블록아웃과 정보 UI',9,'현재 맵: L_ZeroIntel   /   고정 시작, 탑뷰, 정보 2장, 선택형 재정비');
await img(s,'evidence/Intel_Layout.png',58,180,570,335,'contain',{left:.25,top:.2,right:.25,bottom:.2});
await img(s,'Foundry/Saved/Screenshots/Intel_TwoCards.png',654,180,570,335,'contain');
t(s,'전체 공간 배치',58,530,570,39,28,C.cyan,true);
t(s,'일반 방 16×16m\n통로 길이 8m, 폭 4m',58,579,570,76,24);
t(s,'엔진 정보 이미지와 수집 상태',654,530,570,39,28,C.amber,true);
t(s,'전면·후면 이미지 2장 표시\n체력·공격력과 보스 개방 상태 확인',654,579,570,76,24);
note(s,'왼쪽은 실제 UE 맵 전체 화면, 오른쪽은 엔진 정보 2장과 재정비 후 UI 화면입니다. 정보 이미지는 런타임에서 엔진 모델을 서로 다른 각도로 캡처해 입체감을 제공합니다. 오른쪽 화면의 체력 80은 재정비 반복 회복 방지 검사에서 의도적으로 설정한 상태이며, 재정비 시 체력이 완전히 회복되지 않는다는 뜻이 아닙니다. 블록아웃의 밝은 조명은 공간 가독성 확인용으로, 최종 콘셉트의 어두운 조명과 구분합니다.','evidence/Intel_Layout.png 및 Foundry/Saved/Screenshots/Intel_TwoCards.png. 자동 실행·검사에서 확보한 UE 화면.');
}
// 10
{
const s=base('완료 조건과 다음 설계 단계',10,'정보 탈취의 성취감을 확인하고, 시간 보상으로 보스 공략 선택을 마무리한다');
await img(s,'Foundry/Saved/Screenshots/Intel_Clear.png',58,189,603,339,'contain',{left:.32,top:.37,right:.32,bottom:.23});
t(s,'보스 처치 후 페이드아웃과 Clear',58,546,603,37,26,C.amber,true);
t(s,'경험치·재화와 진입·처치 시간 표시\n화면 수치는 자동 검사 예시',58,594,603, 60,22,C.muted);
t(s,'현재 구현',711,190,485,40,29,C.cyan,true);
t(s,'정보 2장 수집과 문 개방 연출\n선택형 재정비와 보스 진입 잠금\n처치 후 Clear와 시간별 보상',711,245,480,124,24);
t(s,'추가 반영과 밸런스 조정',711,411,490,40,29,C.amber,true);
t(s,'어두운 조명과 일반 구역 전투 배치\n후속 플레이에서 정보가 주는 효과\n재정비 이동 비용과 강화량 조정',711,466,480,127,24);
t(s,'후속 정보 효과와 보상 수치는 확정 전',711,617,480,33,21,C.muted);
note(s,'보스 처치로 이번 런을 완료합니다. 현재 보상은 진입 시간과 처치 시간이 짧을수록 증가하는 프로토타입이며 세션 결과로 표시됩니다. 계정에 영구 적립하는 재화 시스템은 구현하지 않았습니다. 재정비가 모든 상황에서 정답이 되지 않도록 두 경로의 총 소요 시간, 피해량, 성공률, 보상을 비교할 계획입니다. 후속 플레이에서 정보가 제공할 구체적인 도움은 별도 확정이 필요합니다. 새 배치 기준 플레이 영상은 별도 촬영 대상으로, 과거 4문양 맵 영상과 구분합니다.','Intel_Clear.png는 자동 상태 검사에서 직접 피해를 적용한 종료 화면. 인간 플레이 시간이나 밸런스 결과가 아님.');
}
await fs.mkdir(path.join(work,'build/render_v3'),{recursive:true});
for(let i=0;i<p.slides.items.length;i++){const b=await p.export({slide:p.slides.items[i],format:'png',scale:1});await fs.writeFile(path.join(work,'build/render_v3',`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await b.arrayBuffer()));}
const candidate=path.join(work,'build/candidate_v3.pptx');await(await PresentationFile.exportPptx(p)).save(candidate);
const final=path.join(work,'final_v3/안성찬_레벨디자인_문서.pptx');
await finalizePresentation({workspaceDir:work,candidatePath:candidate,finalPath:final,pythonExecutable:path.join(runtime,'python/python.exe'),integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit'],requiredNativeTableOwnerSlides:[],fontPolicy:{basis:'design',families:['Malgun Gothic']},verifyArtifactToolImport:true,receiptPath:path.join(work,'build/validation_v3.json')});
console.log('FINAL '+final+' SLIDES '+p.slides.items.length);



