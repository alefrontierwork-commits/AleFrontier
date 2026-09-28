import fs from 'node:fs/promises';
import {FileBlob,PresentationFile} from 'file:///C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
import {finalizePresentation} from 'file:///C:/Users/ahnse/.codex/plugins/cache/openai-primary-runtime/presentations/26.927.11222/skills/presentations/container_tools/artifact_tool_utils.mjs';
const work='C:/AleFrontier/outputs/ash_city_portfolio_20260928',dir=work+'/build';
process.env.RUNTIME_NODE_MODULES='C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const world='C:/AleFrontier/outputs/openworld_lowpoly_20260928',ev=world+'/territory_proposal';
const review=JSON.parse(await fs.readFile(ev+'/engine_review.json','utf8'));
const walk=JSON.parse(await fs.readFile(ev+'/runtime_walk.json','utf8'));
const collision=JSON.parse(await fs.readFile(world+'/evidence/collision_reload.json','utf8'));
const plan=JSON.parse(await fs.readFile(ev+'/territory_plan.json','utf8'));
if(review.status!=='PASS'||walk.status!=='PASS'||collision.status!=='PASS')throw Error('Engine evidence must pass before portfolio claims');
const p=await PresentationFile.importPptx(await FileBlob.load(dir+'/source.pptx'));
const BG='#0A0F14',FG='#F3F6F7',SUB='#A7B2BA',TEAL='#32D3B1',ORANGE='#FF8A3D';
function tx(s,text,x,y,w,h,size=22,color=FG,bold=false){const a=s.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}});a.text=text;a.text.style={typeface:'Malgun Gothic',fontSize:size,color,bold,autoFit:'none'};return a;}
async function pic(s,file,x,y,w,h){s.images.add({blob:new Uint8Array(await fs.readFile(file)),contentType:'image/png',alt:file.split('/').pop(),fit:'contain',position:{left:x,top:y,width:w,height:h}});}
function base(title,kicker){const s=p.slides.add();s.background.fill=BG;tx(s,kicker,56,28,1000,25,13,TEAL,true);tx(s,title,56,76,1170,80,32,FG,true);tx(s,'AHN SEONGCHAN · CONTENT DESIGNER',56,690,750,20,10,SUB,true);s.speakerNotes.textFrame.setText('본인: 세계관·세력 관계·점령 규칙과 방향 결정. AI: 배치안·생성 스크립트·UE 반영·자동 검사·문서 제작 보조. 근거: '+ev+'/engine_review.json; '+ev+'/runtime_walk.json; '+ev+'/DESIGN.md. 공간 블록아웃과 규칙 설계를 구분하며 게임 기능 완성을 주장하지 않음.');return s;}
function para(s,title,body,x,y,w){tx(s,title,x,y,w,34,24,TEAL,true);tx(s,body,x,y+42,w,100,21,SUB);}
function routesDiagram(s,faction){
 const xmin=faction==='west'?-5600:700,xmax=faction==='west'?-700:5600;
 const point=([x,y])=>[840+(x-xmin)/(xmax-xmin)*350,178+(1500-y)/3800*310];
 const line=(a,b,c,w=2)=>{let [x,y]=point(a),[xx,yy]=point(b);s.shapes.add({geometry:'line',position:{left:Math.min(x,xx),top:Math.min(y,yy),width:Math.max(.1,Math.abs(xx-x)),height:Math.max(.1,Math.abs(yy-y)),verticalFlip:(xx-x)*(yy-y)<0},line:{fill:c,width:w},fill:'none'});};
 for(const r of plan.proposed_routes.filter(r=>r.faction===faction))for(let i=1;i<r.points.length;i++)line(r.points[i-1],r.points[i],r.kind==='front'?'#D96A49':'#AE83CE',3);
 for(const [a,b] of plan.proposed_reinforcement_links){let aa=plan.landmarks.find(q=>q.id===a),bb=plan.landmarks.find(q=>q.id===b);if(aa.faction===faction&&aa.zone==='industry'&&bb.zone==='industry')line([aa.x,aa.y],[bb.x,bb.y],'#D4C88C',1);}
 for(const site of plan.landmarks.filter(q=>q.faction===faction&&q.zone==='industry')){let [x,y]=point([site.x,site.y]);s.shapes.add({geometry:'ellipse',position:{left:x-6,top:y-6,width:12,height:12},fill:site.highway_gate?ORANGE:TEAL,line:{fill:FG,width:1}});tx(s,site.id,Math.min(x+8,1170),y-9,65,26,16,FG,true);}
}
// Replace the old single-page Ash City summary, preserving all other cases.
p.slides.getItem(2).delete();
const additions=[];
let s=base('20개 거점을 두 진영의 비대칭 공간에 배치했습니다','ASH CITY · TERRITORY BLOCKOUT');additions.push(s);
await pic(s,dir+'/world_sites.png',56,163,486,486);
para(s,'중앙에서 시작하고 진영을 선택합니다','튜토리얼 후 서쪽 생체·유전공학 또는\n동쪽 로봇·사이버네틱스 세력을 선택하는 설계입니다.',590,165,625);
para(s,'산업 지대에서 점령전을 구체화했습니다','각 진영 산업 5곳·빈민가 3곳·전이 구역 2곳.\n남북 황무지에는 대규모 거점을 두지 않았습니다.',590,330,625);
para(s,'이동과 방어의 기준을 함께 배치했습니다','관문 후보는 서 W05·W08·W10 / 동 E05·E08·E10.\n8자 고속도로와 연결되는 전방 거점입니다.',590,495,625);
tx(s,'현재 배치 데이터 평면도 · 20개 거점 구조물과 식별 태그 UE 저장 · 점령 기능은 설계 단계',56,658,1170,24,13,SUB);
s=base('서쪽은 철도와 배양 시설을 거쳐 관문으로 연결됩니다','ASH CITY · WEST INDUSTRY');additions.push(s);
await pic(s,ev+'/engine_views/WestGate.png',56,167,745,465);
routesDiagram(s,'west');
tx(s,'정면 3.77km / 우회 6.77km',842,515,372,34,22,TEAL,true);
tx(s,'정면: 정규군 관문을 직접 통과\n우회: 군소 세력 통행소 → 물류·조차장\n금색 선: 방어 증원 연결 설계',842,560,372,98,18,SUB);
tx(s,'실제 UE 5.7 카메라 렌더 · 거목 관문 W05 · 경로 길이는 여러 거점을 잇는 지역 진행 기준',56,658,1170,24,13,SUB);
s=base('동쪽은 정유 시설과 격납고를 거쳐 관문으로 접근합니다','ASH CITY · EAST INDUSTRY');additions.push(s);
await pic(s,ev+'/engine_views/EastGate.png',56,167,745,465);
routesDiagram(s,'east');
tx(s,'정면 3.72km / 우회 7.12km',842,515,372,34,22,TEAL,true);
tx(s,'정면: 전투 기계 관문을 직접 통과\n우회: 군소 세력 → 격납고·정유 시설\n최종 거점은 우회해도 정규군과 대치',842,560,372,98,18,SUB);
tx(s,'실제 UE 5.7 카메라 렌더 · 전투 기계 관문 E05 · 은신·사격·근접·마법의 전투 검증은 후속 범위',56,658,1170,24,13,SUB);
s=base('관문을 잃으면 고속도로 전체가 중립이 됩니다','ASH CITY · CAPTURE RULES / DESIGN');additions.push(s);
const steps=[['거점 미션 완료','랜드마크 획득\n안전 이동 구역 확보'],['외곽 조건 거점 전부 점령','고속도로 전체\n아군 소유'],['조건 거점 하나 상실','고속도로 전체\n중립 전환']];
steps.forEach(([a,b],i)=>{let x=56+i*405;tx(s,a,x,196,370,66,25,i===2?ORANGE:TEAL,true);tx(s,b,x,280,360,91,25,FG);if(i<2)tx(s,'→',x+365,266,40,50,28,SUB);});
para(s,'접속 상태가 재탈환 진행을 결정합니다','싱글: 실제 플레이 중에만 진행\n온라인: 해당 게임에 1명 이상 접속 중일 때만 진행',56,424,710);
para(s,'튜토리얼 보호','완료 전까지 안전 보장\n완료 후 진영 선택',845,424,360);
tx(s,'시스템 설계이며 엔진 기능 미구현 · 탈것 4단계·고속 트램·협동 PvE·100시간 진행은 장기 목표',56,645,1170,40,16,SUB);
s=base('구현한 공간과 검증한 범위를 분리해 기록했습니다','ASH CITY · IMPLEMENTATION & EVIDENCE');additions.push(s);
await pic(s,ev+'/engine_views/TerritoryWest.png',56,164,650,406);
tx(s,`${collision.route_capsule_sweeps.toLocaleString()} + ${review.territory_sweeps.toLocaleString()} 경로 검사`,750,172,460,46,29,TEAL,true);
tx(s,'기존 도로 + 신규 산업 경로\n차단 0 · 바닥 누락 0',750,224,450,75,22,SUB);
tx(s,`${walk.samples.length} / ${walk.samples.length} 실제 PIE 보행`,750,329,460,46,29,TEAL,true);
tx(s,'기존 11지점 + 양쪽 관문 2지점\n각 8초 표본 · 전체 경로 완주 아님',750,382,450,80,22,SUB);
tx(s,'설계: 안성찬 / 생성·구현 보조: AI',56,589,1170,34,24,FG,true);
tx(s,'직접 결정: 세력·점령·재탈환·이동 규칙  |  AI 보조: 배치안·스크립트·엔진 반영·자동 검사\n맵 블록아웃 구현. 전투 AI·실시간 점령·차량·트램·온라인 동기화는 미구현.',56,631,1170,48,17,SUB);
for(const old of [...p.slides.items])if(!additions.includes(old))old.delete();
const cover=base('ASH CITY','OPEN WORLD LEVEL DESIGN');
tx(cover,'영역 점령형 오픈월드',56,167,590,65,38,TEAL,true);
tx(cover,'안성찬\n콘텐츠·레벨 디자인 포트폴리오',56,268,485,95,25,FG,true);
tx(cover,'거점을 획득하며 진영의 영역을 넓히는\n플레이 경험을 공간과 규칙으로 설계했습니다.',56,403,500,100,23,SUB);
tx(cover,'UE 5.7 공간 블록아웃\n설계: 안성찬 / 생성·구현 보조: AI',56,576,520,70,18,SUB);
await pic(cover,ev+'/engine_views/TerritoryEast.png',610,163,615,440);
tx(cover,'Ash City 동부 실제 엔진 화면',620,621,580,26,16,SUB);
const start=base('중앙 시작점과 두 진영','ASH CITY · PLAYER JOURNEY');
await pic(start,ev+'/engine_views/Tutorial.png',56,173,720,450);
para(start,'중앙 튜토리얼','중앙에서 캐릭터 생성 후 시작합니다.\n퀘스트 완료 전까지 안전을 보장하고\n완료 후 진영을 선택하는 설계입니다.',816,180,410);
para(start,'서쪽과 동쪽','서쪽은 생체·유전공학 세력,\n동쪽은 로봇·사이버네틱스 세력입니다.\n거점 점령으로 활동 영역을 넓힙니다.',816,366,410);
tx(start,'구현: 중앙 시작점과 주변 공간. 튜토리얼 퀘스트·보호·진영 선택 기능은 설계 단계.',56,650,1160,30,16,SUB);
const travel=base('고속도로와 장거리 이동','ASH CITY · MOBILITY DESIGN');
para(travel,'8자 고속도로','양쪽 진영이 확보해야 하는 운송로입니다.\n위험을 감수하고 이동하는 전략 경로이며\n고속 트램이 다니도록 설계했습니다.',56,181,610);
para(travel,'남북 황무지','대규모 진영 거점을 두지 않습니다.\n군소 세력의 영역으로 휴식과 관찰,\n다음 진입 경로를 고르는 역할입니다.',56,386,610);
tx(travel,'명성에 따른 탈것 4단계',743,180,470,44,25,TEAL,true);
tx(travel,'01  호버 보드\n\n02  공중 부양 보드\n\n03  공중 부양 바이크\n\n04  자율 주행 차',743,243,470,315,25,FG);
tx(travel,'도로 공간은 구현. 차량·트램 운행과 명성에 따른 지급 기능은 미구현.',56,650,1160,30,16,SUB);
const scope=base('현재 구현과 다음 제작 범위','ASH CITY · DEVELOPMENT SCOPE');
para(scope,'공간 블록아웃 구현','단일 맵에 20개 거점과 접근로를 배치했습니다.\n중앙 시작점, 식별 태그, 충돌을 반영했고\n실제 캐릭터 보행을 표본 확인했습니다.',56,174,650);
para(scope,'우선 보강할 양쪽 산업 지대','거점 사이의 시설·지형 연결과 밀도를 다듬고\n정면과 우회에서 다른 전투 판단이 생기는지\n은신·사격·근접·마법 플레이로 확인해야 합니다.',56,370,650);
tx(scope,'시스템 설계 단계',785,174,430,40,25,TEAL,true);
tx(scope,'점령 미션과 적 재탈환\n접속 인원에 따른 진행 제어\n협동 PvE와 온라인 동기화\n차량과 트램 운행',785,232,430,175,23,SUB);
tx(scope,'장기 콘텐츠 목표',785,446,430,40,25,TEAL,true);
tx(scope,'약 100시간 진행 후 반복 플레이와\n상대 진영 보스 공략으로 확장합니다.\n현재 제작·검증된 플레이 시간은 아닙니다.',785,501,430,120,21,SUB);
const author=base('설계 결정과 제작 기여','AHN SEONGCHAN · CONTENT & LEVEL DESIGN');
para(author,'안성찬의 설계 결정','거점 점령으로 진영을 확장하는 핵심 경험\n두 세력의 정체성과 비대칭 거점 배치 방향\n중앙 튜토리얼, 재탈환 조건, 고속도로 소유 규칙',56,181,1160);
para(author,'AI 생성·구현 보조','구체 좌표와 배치안, 생성 스크립트 작성\n언리얼 공간 반영, 충돌·보행 검사, 실제 화면 수집\n포트폴리오 구성과 문서 제작',56,391,1160);
tx(author,'이 포트폴리오는 Ash City 한 프로젝트의 공간 제작과 시스템 설계를 다룹니다.',56,628,1160,40,20,FG);
const ordered=[cover,additions[0],start,additions[1],additions[2],additions[3],travel,additions[4],scope,author];
ordered.forEach((slide,i)=>slide.moveTo(i));
// Keep original career slides and source-specific disclaimers; correct page numbering after insertion.
for(let i=0;i<p.slides.items.length;i++){
 const slide=p.slides.getItem(i);
 for(const shape of slide.shapes.items){if(/^\d{2}$/.test(String(shape.text))&&shape.frame?.top<60)shape.text=String(i+1).padStart(2,'0');}
 tx(slide,String(i+1).padStart(2,'0'),1142,28,80,25,13,SUB,true);
}
for(const shape of p.slides.getItem(0).shapes.items){if(String(shape.text)==='공간 위에\n전투의 흐름을\n데이터로 설계합니다')shape.text='점령의 흐름을\n공간과 데이터로\n설계합니다';}
await fs.writeFile(dir+'/openworld_inspect.ndjson',(await p.inspect({kind:'slide,textbox',maxChars:90000})).ndjson);
await (await PresentationFile.exportPptx(p)).save(dir+'/openworld_candidate.pptx');
for(let i=0;i<p.slides.items.length;i++){
 const img=await p.slides.getItem(i).export({format:'png',scale:1});
 await fs.writeFile(dir+`/openworld-${String(i+1).padStart(2,'0')}.png`,new Uint8Array(await img.arrayBuffer()));
}
const skill='C:/Users/ahnse/.codex/plugins/cache/openai-primary-runtime/presentations/26.927.11222/skills/presentations';
const result=await finalizePresentation({workspaceDir:work,candidatePath:dir+'/openworld_candidate.pptx',finalPath:work+'/final/안성찬_AshCity_오픈월드_포트폴리오.pptx',
pythonExecutable:'C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',
integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',
layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit'],
fontPolicy:{basis:'design',families:['Malgun Gothic']},verifyArtifactToolImport:true,receiptPath:dir+'/validation_openworld.json'});
console.log(JSON.stringify(result));
