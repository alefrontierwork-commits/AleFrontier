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
additions.forEach((slide,i)=>slide.moveTo(2+i));
// Keep original career slides and source-specific disclaimers; correct page numbering after insertion.
for(let i=0;i<p.slides.items.length;i++){
 const slide=p.slides.getItem(i);
 for(const shape of slide.shapes.items){if(/^\d{2}$/.test(String(shape.text))&&shape.frame?.top<60)shape.text=String(i+1).padStart(2,'0');}
 if(i>=2&&i<=6)tx(slide,String(i+1).padStart(2,'0'),1142,28,80,25,13,SUB,true);
}
for(const shape of p.slides.getItem(0).shapes.items){if(String(shape.text)==='공간 위에\n전투의 흐름을\n데이터로 설계합니다')shape.text='점령의 흐름을\n공간과 데이터로\n설계합니다';}
await fs.writeFile(dir+'/final_inspect.ndjson',(await p.inspect({kind:'slide,textbox',maxChars:90000})).ndjson);
await (await PresentationFile.exportPptx(p)).save(dir+'/candidate.pptx');
for(let i=0;i<p.slides.items.length;i++){
 const img=await p.slides.getItem(i).export({format:'png',scale:1});
 await fs.writeFile(dir+`/slide-${String(i+1).padStart(2,'0')}.png`,new Uint8Array(await img.arrayBuffer()));
}
const skill='C:/Users/ahnse/.codex/plugins/cache/openai-primary-runtime/presentations/26.927.11222/skills/presentations';
const result=await finalizePresentation({workspaceDir:work,candidatePath:dir+'/candidate.pptx',finalPath:work+'/final/안성찬_포트폴리오_AshCity_검수본.pptx',
pythonExecutable:'C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',
integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',
layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit'],
verifyArtifactToolImport:true,receiptPath:dir+'/validation_reviewed.json'});
console.log(JSON.stringify(result));
