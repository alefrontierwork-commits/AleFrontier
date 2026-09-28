import fs from 'node:fs/promises';
import {Presentation,PresentationFile} from 'file:///C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
import {finalizePresentation} from 'file:///C:/Users/ahnse/.codex/plugins/cache/openai-primary-runtime/presentations/26.927.11222/skills/presentations/container_tools/artifact_tool_utils.mjs';
const root='C:/AleFrontier/outputs/ash_city_portfolio_20260928',b=root+'/build',ev='C:/AleFrontier/outputs/openworld_lowpoly_20260928/reference_rebuild';
const engineReview=JSON.parse(await fs.readFile(ev+'/engine_review.json','utf8'));
const walkReview=JSON.parse(await fs.readFile(ev+'/runtime_walk.json','utf8'));
if(engineReview.status!=='PASS'||walkReview.status!=='PASS'||walkReview.samples.length!==13)throw Error('Current engine verification required');
if((await fs.stat(ev+'/runtime_walk.json')).mtimeMs<(await fs.stat(ev+'/../AshCity/Content/AshCity/Maps/L_AshCity.umap')).mtimeMs)throw Error('Walking verification predates current map');
process.env.RUNTIME_NODE_MODULES='C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const p=Presentation.create({slideSize:{width:1280,height:720}}),bg='#0A1017',white='#F4F5F7',muted='#B9C3CC',gold='#FFBE70',green='#78D6B5';
function t(s,text,x,y,w,h,size=22,c=white,bold=false){const z=s.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}});z.text=text;z.text.style={typeface:'Malgun Gothic',fontSize:size,color:c,bold,autoFit:'none'};return z;}
async function photo(s,file,x,y,w,h){s.images.add({blob:new Uint8Array(await fs.readFile(file)),contentType:'image/png',alt:file.split('/').pop(),fit:'contain',position:{left:x,top:y,width:w,height:h}});}
function slide(title,sub='ASH CITY · WORLD DESIGN'){const s=p.slides.add();s.background.fill=bg;t(s,sub,48,26,1050,24,13,gold,true);t(s,title,48,70,1180,65,34,white,true);t(s,String(p.slides.items.length).padStart(2,'0'),1170,27,65,25,14,muted);t(s,'안성찬  /  CONTENT & LEVEL DESIGN',48,691,800,18,10,muted);return s;}
function marker(s,n,u,v){const x=48+780*u,y=145+520*v;const z=t(s,String(n),x-15,y-16,44,34,22,bg,true);z.fill=gold;}
function point(s,n,title,body,y){t(s,`${n}  ${title}`,854,y,378,35,23,gold,true);t(s,body,854,y+43,378,91,20,muted);}
async function region(title,i,points,foot){const s=slide(title);await photo(s,b+`/user_images/concept-${i}.png`,48,145,780,520);points.forEach((q,j)=>{marker(s,j+1,q[2],q[3]);point(s,j+1,q[0],q[1],158+j*160)});t(s,foot,48,668,1180,22,13,muted);s.speakerNotes.textFrame.setText(`자료: 사용자가 제공한 조감도 이미지 ${i}. 콘셉트 설명용이며 UE 실행 화면이나 최종 거점 좌표의 증거가 아니다. 이미지에 보이는 공간과 사용자 확정 규칙을 연결해 설계 의도를 설명했다. 서/동/남/북은 전체 조감도의 화면 위쪽을 북쪽으로 읽는 문서 기준이다.`);return s;}
let s=slide('ASH CITY','OPEN WORLD DESIGN PORTFOLIO');
t(s,'거점을 점령하며\n영역을 넓히는\n오픈월드',48,176,355,210,38,white,true);
t(s,'안성찬\n콘텐츠·레벨 디자이너',48,438,355,86,25,gold,true);
t(s,'세계 구조와 지역별 플레이 의도\n설계: 본인 / 생성·구현 보조: AI',48,571,370,79,18,muted);
await photo(s,b+'/user_images/concept-1.png',430,140,802,535);
t(s,'사용자 제공 콘셉트 조감도',870,670,365,20,13,muted);
s=slide('전체 조감도: 중앙에서 양쪽 진영으로 확장');
await photo(s,b+'/user_images/concept-1.png',48,145,780,520);
[[1,.48,.40],[2,.24,.43],[3,.73,.46],[4,.49,.12],[4,.59,.77],[5,.49,.54]].forEach(q=>marker(s,...q));
const overview=[['1  중앙 폐허','튜토리얼을 마친 뒤 진영을 선택하는 시작 지역'],['2·3  서쪽과 동쪽','생체·유전공학 / 로봇·사이버네틱스 세력'],['4  남북 황무지','대규모 진영 거점 없이 휴식과 관찰을 제공'],['5  8자 고속도로','양쪽 진영이 쟁탈하는 순환 운송로']];
overview.forEach((q,i)=>{t(s,q[0],854,155+i*112,378,32,23,gold,true);t(s,q[1],854,194+i*112,378,68,20,muted)});
t(s,'콘셉트 조감도. 진영별 거점 10곳씩 비대칭 배치는 별도 설계이며, 이 이미지에 20곳이 확정 표시된 것은 아닙니다.',48,668,1180,22,13,muted);
await region('북부: 밀집 시가지에서 황무지로',2,[
 ['북쪽 황무지','건물이 성기게 흩어진 공간입니다.\n관찰하고 다음 경로를 고르는\n군소 세력 영역으로 설계합니다.',.57,.28],
 ['주거지와 폐허의 경계','낮은 주거지와 높은 폐허가\n이어집니다. 건물 높이의 변화로\n중앙 접근을 알아보게 합니다.',.39,.70],
 ['북쪽 고속도로 고리','지역을 돌아 나오는 순환로입니다.\n장거리 이동과 진입 지점 선택을\n위한 교통 구조로 활용합니다.',.72,.46]
],'사용자 제공 콘셉트 조감도. 고속 트램과 적 배치는 설계 단계입니다.');
await region('남부: 분화구와 순환도로를 기준으로 탐색',3,[
 ['대형 분화구','눈에 띄는 지형을 방향 기준으로\n삼습니다. 남부 대규모 점령 거점으로\n지정한 장소는 아닙니다.',.73,.33],
 ['성긴 황무지','주거지 사이의 빈 공간은\n휴식과 관찰의 구간입니다.\n군소 세력 영역으로 설정합니다.',.47,.40],
 ['남쪽 순환도로','남부를 돌아 중앙으로 향합니다.\n분화구 주변의 지역 도로와\n고속도로 진입 관계를 보여줍니다.',.62,.64]
],'사용자 제공 콘셉트 조감도. 남북 황무지에는 양대 진영의 대규모 거점을 두지 않습니다.');
await region('서부 산업: 철도·창고·야적장으로 구역 구성',4,[
 ['철도와 야적장','선로와 적재 공간이 산업 지대의\n물류 기능을 드러냅니다.\n서쪽 거점 설계의 배경입니다.',.47,.44],
 ['창고 사이 지역 도로','창고와 컨테이너 사이의 길을\n우회 접근 후보로 읽습니다.\n은폐·교전 조건은 검증할 항목입니다.',.60,.58],
 ['고속도로 접속부','산업 지대에서 운송로로 나가는\n관문입니다. 정면 진입에는 강한\n정규 세력을 두는 설계입니다.',.91,.43]
],'사용자 제공 콘셉트 조감도. 서쪽 생체 세력의 구체 시설과 비대칭 거점 배치는 후속 설계에 해당합니다.');
await region('동부 주거: 골목과 간선도로의 대비',5,[
 ['밀집 주거지','작은 건물이 이어지는 구역입니다.\n큰 도로와 골목을 구분해\n접근 경로를 선택하게 합니다.',.58,.47],
 ['고속도로와 중앙 폐허','높은 폐허와 고속도로가\n방향을 잡는 기준입니다.\n중앙과 외곽 주거지를 연결합니다.',.27,.38],
 ['수로와 외곽 산업 시설','물과 절벽이 이동 경계를 만듭니다.\n건너편 시설은 배경의 규모를\n설명하며 점령 대상으로 확정하지 않았습니다.',.88,.54]
],'사용자 제공 콘셉트 조감도. 보이는 골목 전체의 보행·전투 검증을 완료한 상태는 아닙니다.');
await region('동부 산업: 창고 군집과 외곽 생산 시설',6,[
 ['창고 군집','넓은 도로와 큰 건물이\n동부 산업 지대의 구조를 만듭니다.\n로봇·사이버네틱스 세력의 활동 구역입니다.',.50,.37],
 ['도로 접속과 주변 주거지','고속도로 정면 접근과\n주거지 쪽 우회 접근을 나눠\n거점 공략의 선택지로 설계합니다.',.24,.53],
 ['수로 너머 발전 시설','냉각탑과 굴뚝이 외곽 경관의\n방향 기준입니다. 발전소 운영이나\n점령 기능은 구현 범위에 포함하지 않습니다.',.88,.23]
],'사용자 제공 콘셉트 조감도. 정유·로봇 시설 및 개별 점령 거점은 현재 배치 설계와 별도로 구분합니다.');
for(const [title,file,head,body] of [
 ['실제 UE 전체 조감도','ReferenceOverview','지역의 크기와 연결','중앙 고층 폐허를 양쪽 저층 주거지가 둘러쌉니다.\n산업 지대는 서쪽과 동쪽에 묶고 남북에는 낮은 밀도의 황무지를 남겼습니다.\n8자 고속도로와 남북으로 좁아지는 해안선을 반영했습니다.'],
 ['실제 UE 북부','ReferenceNorth','중앙 폐허에서 황무지로','높은 건물에서 낮은 주거지, 성긴 황무지로 이어집니다.\n고속도로의 북쪽 고리와 불규칙한 암석 배경으로 지역 경계를 구분했습니다.'],
 ['실제 UE 남부','ReferenceSouth','분화구와 남쪽 고리','낮은 건물 군집 사이에 분화구 형태의 지형 표식을 만들었습니다.\n남쪽 고속도로 고리와 절벽 외곽을 연결해 원본 조감도의 공간 관계를 옮겼습니다.'],
 ['실제 UE 서부 산업','ReferenceWest','창고와 철도 물류','큰 창고와 적재물을 산업 도로 주변에 배치했습니다.\n주거지가 산업 지대까지 이어지도록 빈 공간을 채우고 철도·하역 시설을 추가했습니다.'],
 ['실제 UE 동부 주거','ReferenceHousing','연속된 저층 시가지','분리된 원형 주거 덩어리를 연속된 저층 시가지로 바꿨습니다.\n지역 도로를 따라 중앙 폐허와 산업 지대 사이가 이어지게 구성했습니다.'],
 ['실제 UE 동부 산업','ReferenceEast','창고와 저장 시설','동부에는 창고 군집과 저장 탱크를 배치했습니다.\n큰 시설과 낮은 주거지의 규모 차이를 저폴리곤 형태로 표현했습니다.']
]){
 const a=slide(title,'ASH CITY · ACTUAL UE 5.7 CAPTURE');
 await photo(a,ev+'/engine_views/'+file+'.png',48,148,820,512.5);
 t(a,head,903,167,329,73,25,green,true);
 t(a,body,903,272,329,282,21,white);
 t(a,'공간 블록아웃\n제공 조감도의 배치 관계를 참고\n세부 외형의 1:1 복제는 아님',903,578,329,81,17,muted);
 t(a,'실제 UE 저장 맵 촬영. 전투·점령 시스템과 완성 아트는 별도 제작 범위입니다.',48,667,1180,24,14,muted);
 a.speakerNotes.textFrame.setText('실제 Unreal SceneCapture2D 이미지: '+ev+'/engine_views/'+file+'.png. 재구성 후 저장 맵 검사 및 보행 표본 결과: engine_review.json, runtime_walk.json.');
}
s=slide('공간을 점령 규칙으로 연결하는 방식');
const rules=[['시작과 선택','중앙 튜토리얼 완료 전까지 안전을 보장합니다.\n완료 후 서쪽 또는 동쪽 진영을 선택합니다.'],['거점 획득','점령 미션을 완료하면 랜드마크와 안전 이동 구역을 얻습니다.\n대규모 거점은 서쪽 10곳, 동쪽 10곳을 비대칭으로 배치합니다.'],['고속도로 소유','상대 외곽 조건 거점을 모두 확보하면 전체 고속도로를 소유합니다.\n조건 거점 하나를 잃으면 고속도로 전체가 중립으로 돌아갑니다.'],['적 재탈환','싱글은 실제 플레이 중, 온라인은 해당 게임에 1명 이상 접속 중에만\n진행합니다. 모두 접속을 종료하면 재탈환도 멈춥니다.']];
rules.forEach((q,i)=>{t(s,q[0],48,156+i*121,245,35,25,gold,true);t(s,q[1],310,157+i*121,920,82,23,white)});
t(s,'위 내용은 시스템 설계입니다. 실시간 점령·재탈환·온라인 동기화는 미구현입니다.',48,667,1180,24,16,muted);
s=slide('콘셉트와 UE 구현을 구분해 검증','ASH CITY · IMPLEMENTATION EVIDENCE');
await photo(s,ev+'/engine_views/Walking.png',48,157,740,463);
t(s,'실제 UE 5.7 보행 화면',48,626,740,30,19,green,true);
t(s,'현재 구현',830,158,400,40,25,gold,true);
t(s,'단일 맵의 공간 블록아웃\n20개 거점과 산업 접근로\n중앙 시작점과 충돌 설정',830,208,400,126,23,white);
t(s,'실행 검증',830,371,400,40,25,gold,true);
t(s,'경로 검사 5,783 + 1,578건\n차단·바닥 누락 0\n실제 PIE 보행 13/13 표본',830,423,400,126,23,white);
t(s,'각 보행 표본은 8초입니다.\n전체 경로 완주·전투 검증은 아닙니다.',830,570,400,76,18,muted);
t(s,'앞선 여섯 장의 콘셉트 이미지와 실제 구현의 시각적 완성도는 다릅니다. 공간 밀도와 시설 연결은 추가 제작이 필요합니다.',48,666,1180,24,13,muted);
s.speakerNotes.textFrame.setText('실제 구현 근거: '+ev+'/engine_review.json; '+ev+'/runtime_walk.json; '+ev+'/territory_collision.json. 콘셉트 조감도를 엔진 캡처로 제시하지 않는다.');
s=slide('설계 기여와 다음 제작 단계');
t(s,'안성찬의 설계 결정',48,168,540,42,26,gold,true);
t(s,'점령을 통한 진영 확장\n세력의 정체성과 거점 비대칭 배치 방향\n튜토리얼·재탈환·고속도로 소유 규칙\n명성별 탈것 4단계와 트램의 역할',48,226,550,220,23,white);
t(s,'AI 제작 보조',690,168,540,42,26,gold,true);
t(s,'조감도 생성과 배치안 구체화\n생성 스크립트와 UE 공간 반영\n충돌·보행 검사와 문서 제작',690,226,540,185,23,white);
t(s,'다음 단계: 양쪽 산업 지대의 플레이 검증',48,476,1175,43,27,green,true);
t(s,'시설 사이의 연결과 밀도를 다듬고 정면·우회 접근의 차이를 확인합니다.\n은신·사격·근접·마법과 거점 전투는 별도의 구현·테스트가 필요합니다.',48,542,1175,93,24,muted);
t(s,'약 100시간 진행과 반복 보스 공략, 협동 PvE, 탈것·트램 운행은 장기 설계 목표입니다.',48,657,1175,27,17,muted);
await fs.writeFile(b+'/rebuilt_inspect.ndjson',(await p.inspect({kind:'slide,textbox',maxChars:100000})).ndjson);
await (await PresentationFile.exportPptx(p)).save(b+'/rebuilt_candidate.pptx');
for(let i=0;i<p.slides.items.length;i++){const im=await p.slides.getItem(i).export({format:'png',scale:1});await fs.writeFile(b+`/rebuilt-${String(i+1).padStart(2,'0')}.png`,new Uint8Array(await im.arrayBuffer()));}
const sk='C:/Users/ahnse/.codex/plugins/cache/openai-primary-runtime/presentations/26.927.11222/skills/presentations';
const r=await finalizePresentation({workspaceDir:root,candidatePath:b+'/rebuilt_candidate.pptx',finalPath:root+'/final/안성찬_AshCity_조감도와UE재구성_포트폴리오.pptx',pythonExecutable:'C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',integrityValidatorPath:sk+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:sk+'/container_tools/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-heading-fit'],fontPolicy:{basis:'design',families:['Malgun Gothic']},verifyArtifactToolImport:true,receiptPath:b+'/validation_rebuilt.json'});console.log(JSON.stringify({finalPath:r.finalPath,slides:p.slides.items.length,validation:r.presentationLayout}));
