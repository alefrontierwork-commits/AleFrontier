import fs from 'node:fs/promises';
import {Presentation,PresentationFile} from 'file:///C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
import {finalizePresentation} from 'file:///C:/Users/ahnse/.codex/plugins/cache/openai-primary-runtime/presentations/26.927.11222/skills/presentations/container_tools/artifact_tool_utils.mjs';
const root='C:/AleFrontier/outputs/bigfire_revision_20260928',b=root+'/build',media=b+'/media',ev='C:/AleFrontier/outputs/openworld_lowpoly_20260928/reference_rebuild';
process.env.RUNTIME_NODE_MODULES='C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
const p=Presentation.create({slideSize:{width:1280,height:720}}),bg='#0B1218',fg='#F1F5F7',muted='#B8C5CD',teal='#2BD5BA',orange='#FF9B50',blue='#50C7F0';
const job='https://bigfiregames.career.greetinghr.com/ko/o/209591';
function text(s,v,x,y,w,h,size=22,c=fg,bold=false){let z=s.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}});z.text=v;z.text.style={typeface:'Malgun Gothic',fontSize:size,color:c,bold,autoFit:'none'};return z;}
function box(s,x,y,w,h,color='#16232D',stroke='none'){return s.shapes.add({geometry:'rect',position:{left:x,top:y,width:w,height:h},fill:color,line:{fill:stroke,width:stroke==='none'?0:2}})}
function tag(s,v,x,y,w=180,c=teal){box(s,x,y,w,36,bg,c);text(s,v,x+7,y+3,w-14,30,18,c,true);}
async function img(s,name,x,y,w,h){let file=name.includes(':')?name:media+'/'+name;s.images.add({blob:new Uint8Array(await fs.readFile(file)),contentType:'image/png',alt:name.split('/').pop(),fit:'contain',position:{left:x,top:y,width:w,height:h}})}
function slide(title,kicker,foot=''){let s=p.slides.add();s.background.fill=bg;text(s,kicker,48,28,1100,25,14,teal,true);text(s,title,48,76,1184,78,34,fg,true);text(s,String(p.slides.items.length).padStart(2,'0'),1170,29,62,25,14,muted);text(s,foot,48,654,1184,37,14,muted);text(s,'안성찬 · CONTENT DESIGN PORTFOLIO',48,695,1050,16,10,muted);s.speakerNotes.textFrame.setText('출처: 사용자 제공 지원용 PPT와 본 대화의 설계 결정. 개인 프로젝트 설계와 구현 범위는 슬라이드에 구분. 지원 공고: '+job);return s;}
function point(s,title,body,x,y,w=520,c=teal){text(s,title,x,y,w,36,25,c,true);text(s,body,x,y+45,w,95,21,muted)}
function arrow(s,x,y,w=35,c=teal){s.shapes.add({geometry:'rightArrow',position:{left:x,top:y,width:w,height:20},fill:c,line:{fill:'none',width:0}})}
function trace(s,pts,c=teal,width=3){s.shapes.add({geometry:'custom',position:{left:0,top:0,width:1280,height:720},fill:'none',line:{fill:c,width},customPaths:[{width:1280,height:720,commands:[{moveTo:{x:pts[0][0],y:pts[0][1]}},...pts.slice(1).map(q=>({lineTo:{x:q[0],y:q[1]}}))]}]});}
function dot(s,x,y,c,r=6){s.shapes.add({geometry:'ellipse',position:{left:x-r,top:y-r,width:2*r,height:2*r},fill:c,line:{fill:bg,width:1}})}
function table(s,vals,x,y,w,h,widths,size=18){const z=s.tables.add({rows:vals.length,columns:vals[0].length,left:x,top:y,width:w,height:h,columnWidths:widths,values:vals});for(let r=0;r<vals.length;r++)for(let c=0;c<vals[0].length;c++){let cell=z.getCell(r,c);cell.fill=r===0?'#203E47':r%2?'#14212A':'#102029';cell.text.style={typeface:'Malgun Gothic',fontSize:size,color:r===0?teal:fg,bold:r===0};}z.borders.assign({fill:'#344A56',width:1,style:'solid'});return z;}
// 01: the image demonstrates a mission rather than an unexplained building asset.
let s=slide('전투 공간과 이벤트 흐름을\n함께 설계하는 콘텐츠 디자이너','빅파이어게임즈 · 콘텐츠 디자이너 지원','실무 엔진 Unity / 개인 프로젝트 UE5 · 개인 설계, AI 생성·구현 보조 · 이미지는 Blender 렌더');
text(s,'안성찬',48,203,480,65,38,teal,true);text(s,'퀘스트의 조건·데이터·공간을 연결한\n실무 경험을 슈터의 거점 전투 설계로\n확장했습니다.',48,292,492,123,25);
text(s,'이 포트폴리오의 세 가지 근거',48,472,490,34,22,teal,true);text(s,'Ash City  —  진영과 접근로 설계\nRuined Relay  —  스폰·장치·상태 전이\n거상M  —  퀘스트 검증·음성 적용',48,521,510,105,21,muted);
await img(s,'image12.png',585,190,647,432);trace(s,[[753,553],[820,553],[935,517]],blue);trace(s,[[950,396],[909,451]],teal);trace(s,[[792,456],[824,482]],orange);dot(s,935,517,blue);dot(s,909,451,teal);dot(s,824,482,orange);tag(s,'① 대로 진입',597,535,156,blue);tag(s,'② 릴레이 방어',860,360,180,teal);tag(s,'③ 서쪽 이탈',624,438,168,orange);text(s,'Ruined Relay · 거점 방어 미션의 공간 블록아웃',586,618,644,30,17,muted);
// 02
s=slide('설계 의도와 실행 근거를 구분해 보여드립니다','지원 역량과 사례','개인 프로젝트의 이벤트 규칙은 설계안이며, 실무 경력이나 전투 구현 완료로 제시하지 않습니다.');
table(s,[['사례','보여주는 판단','확인할 수 있는 결과'],['Ash City / 개인','진영 확장과 이동 선택을\n월드 구조로 연결','구역·거점 배치 / UE 블록아웃\n경로와 캐릭터 보행 검사'],['Ruined Relay / 개인','방어 위치와 증원 시점을\n장치 진행도에 연결','전투 배치도 / 상태 전이\n이벤트 테이블·JSON 설계안'],['거상M / 실무','데이터 입력 이후 실제 빌드의\n콘텐츠 진행까지 확인','퀘스트 수락→완료 검증\n대사·음성 게임 적용']],48,181,1184,377,[240,460,484],23);
text(s,'공간의 역할 → 조건과 동작 → 데이터 → 실행 확인',48,596,1184,42,27,teal,true);
// 03
s=slide('Ash City: 점령으로 안전한 이동 영역을 넓히는 월드','CASE 01 · ASH CITY / 개인 설계','점령·재탈환·온라인·탈것·트램은 시스템 설계 단계입니다. 이 페이지는 구현 결과가 아닌 플레이 규칙입니다.');
const loop=[['시작과 진영 선택','중앙 튜토리얼 완료 전 안전\n완료 후 서쪽·동쪽 선택'],['접근과 점령','강한 정규 세력의 정면\n약한 군소 세력의 우회'],['확보와 방어','미션 완료로 랜드마크 획득\n주변 안전 이동 영역 확보']];
loop.forEach((q,i)=>{let x=48+i*405;box(s,x,182,374,179);text(s,'0'+(i+1),x+18,193,80,32,23,teal,true);text(s,q[0],x+18,236,338,38,26,fg,true);text(s,q[1],x+18,287,338,66,21,muted);if(i<2)arrow(s,x+378,261,24)});
point(s,'고속도로 소유 조건','상대 외곽 대규모 조건 거점을 모두 확보하면 소유합니다.\n그중 하나를 잃으면 고속도로 전체가 중립으로 돌아갑니다.',48,408,1168,orange);
point(s,'재탈환 진행 조건','싱글은 플레이 중에만, 협동 PvE는 해당 게임에 1명 이상\n접속 중일 때만 진행합니다. 모두 종료하면 멈춥니다.',48,532,1168);
// 04: editable colored territory overlay, not an invented geographic split.
s=slide('서쪽·중앙·동쪽의 역할을 구분한 세력 지도','CASE 01 · ASH CITY / 세력 구분 개념도','AI 생성 콘셉트 위의 색 영역은 세력 범위 설명용입니다. 실제 점령 경계나 섬을 나누는 지형 경계가 아닙니다.');
await img(s,'image8.png',48,163,810,486);
function poly(points,color){s.shapes.add({geometry:'custom',position:{left:48,top:163,width:810,height:486},fill:color+'/23',line:{fill:color,width:2},customPaths:[{width:810,height:486,commands:[{moveTo:{x:points[0][0],y:points[0][1]}},...points.slice(1).map(q=>({lineTo:{x:q[0],y:q[1]}})),{close:{}}]}]});}
poly([[210,148],[327,108],[340,325],[253,343],[137,276]],teal);poly([[455,119],[595,132],[630,262],[542,337],[452,321]],blue);
tag(s,'서쪽 · 생체·유전공학',139,359,229,teal);tag(s,'동쪽 · 로봇·사이버네틱스',552,359,275,blue);tag(s,'중앙 · 튜토리얼',363,286,186,orange);tag(s,'북부 황무지',356,190,157,muted);tag(s,'남부 황무지',430,557,157,muted);
point(s,'서쪽 진영','생체·유전공학 세력\n대규모 랜드마크 10곳',885,179,345,teal);point(s,'동쪽 진영','로봇·사이버네틱스 세력\n대규모 랜드마크 10곳',885,327,345,blue);point(s,'공유 공간','중앙에서 진영 선택\n남북은 군소 세력 영역\n8자 도로는 공동 쟁탈 대상',885,476,345,orange);
// 05
s=slide('비대칭 거점 배치와 고속도로 진입 선택','CASE 01 · ASH CITY / 배치 설계','거점 좌표 기반 개략도이며 도로선은 관계 설명용입니다. 주황 관문 3곳씩 지정한 것은 현재 배치안입니다.');
box(s,48,171,560,465,'#13212A');box(s,67,249,219,280,'#14352F');box(s,366,249,223,280,'#153541');
text(s,'서쪽',74,209,150,32,23,teal,true);text(s,'동쪽',499,209,100,32,23,blue,true);text(s,'북부 황무지',259,183,190,30,19,muted);text(s,'남부 황무지',259,583,190,30,19,muted);
const sites=JSON.parse(await fs.readFile('C:/AleFrontier/outputs/openworld_lowpoly_20260928/territory_proposal/territory_plan.json','utf8')).landmarks;
const road=[];for(let i=0;i<=100;i++){let a=i*Math.PI*2/100;road.push([328+100*Math.sin(2*a),402-191*Math.cos(a)]);}trace(s,road,orange,2);
text(s,'중앙',298,387,83,34,21,fg,true);
for(const q of sites){let x=328+q.x/23,y=403-q.y/25,c=q.faction==='west'?teal:blue;dot(s,x,y,c,15);if(q.highway_gate)s.shapes.add({geometry:'ellipse',position:{left:x-19,top:y-19,width:38,height:38},fill:'none',line:{fill:orange,width:3}});text(s,q.id.slice(1),x-17,y-13,50,32,14,bg,true);}
text(s,'번호: 거점 ID  /  주황 테두리: 관문 후보',68,542,524,31,18,muted);
point(s,'랜드마크 10곳씩','양쪽에 비대칭으로 분포시킵니다.\n남북 황무지에는 대규모 진영 거점을 두지 않습니다.',657,171,566);point(s,'정면과 우회의 차이','정면은 강한 정규 세력과 빠르게 충돌하고,\n우회는 군소 세력을 거쳐 진입하도록 설계합니다.',657,325,566,orange);point(s,'점령이 이동에 주는 보상','거점 주변의 안전한 이동 영역을 확보합니다.\n외곽 조건 거점은 고속도로 소유와 연결합니다.',657,479,566);
// 06 current evidence
const walk=JSON.parse(await fs.readFile(ev+'/runtime_walk.json')),terrain=JSON.parse(await fs.readFile(ev+'/territory_collision.json')),routes=JSON.parse(await fs.readFile(ev+'/../evidence/collision_reload.json'));if([walk,terrain,routes].some(q=>q.status!=='PASS'))throw Error('Evidence failed');
s=slide('월드 배치를 UE에 옮겨 경로와 보행을 확인했습니다','CASE 01 · ASH CITY / 실제 UE 5.7','실제 UE 캡처. 각 보행은 8초 표본이며 전체 월드 완주·전투·성능 검증을 의미하지 않습니다.');
await img(s,ev+'/engine_views/ReferenceOverview.png',48,157,686,429);await img(s,ev+'/engine_views/Walking.png',822,417,382,210);
point(s,'공간 구현','단일 맵 · 8자 고속도로\n양쪽 산업 접근로 · 20개 거점 좌표',779,160,451);
text(s,`${(routes.route_capsule_sweeps+terrain.territory_sweeps).toLocaleString()}건 / 막힘 0`,779,306,451,48,30,teal,true);text(s,`경로 검사 · 실제 보행 ${walk.samples.length}/${walk.samples.length} 표본 통과`,779,357,451,37,21,muted);text(s,'저폴리곤 공간 블록아웃\n점령 로직과 완성 아트는 후속 제작 범위',48,587,690,63,21,muted);
s.speakerNotes.textFrame.setText('실행 근거: '+ev+'/runtime_walk.json; '+ev+'/territory_collision.json; ../evidence/collision_reload.json. 날짜 2026-09-28 현재 파일 재확인.');
// 07 intentional second case, not a purported part of Ash City.
s=slide('Ruined Relay: 장치를 작동하고 지키는 별도 전투 사례','CASE 02 · RUINED RELAY / 개인 설계','Ash City에 편입된 지역이 아닌 독립 미션 블록입니다. 공간은 제작했으며 스폰·장치·전투 동작은 설계 단계입니다.');
await img(s,'image13.png',48,173,723,406);text(s,'폐허 대로 → 릴레이 광장 → 서쪽 출구',48,591,723,46,25,teal,true);
point(s,'설계 초점','월드 규모의 점령 규칙과 별개로,\n한 전투의 조건·증원·이탈을\n구체적인 이벤트로 정의합니다.',817,180,410);point(s,'플레이어의 목표','경비를 처치한 뒤 장치를 작동하고,\n릴레이 주변을 지키며 진행도를 채웁니다.',817,356,410,orange);point(s,'이어지는 설계 근거','공간 배치 → 상태 전이\n→ 이벤트 데이터 → 검증 범위',817,522,410);
// 08
s=slide('증원 방향을 바꾸어 방어 위치를 다시 고르게 합니다','CASE 02 · RUINED RELAY / 전투 배치안','탑뷰는 Blender 렌더에 설계를 표시한 자료입니다. 교전 거리·엄폐 효과·스폰 안전성은 플레이 테스트 전입니다.');
await img(s,'C:/AleFrontier/outputs/ruined_city_20260928/Previews/topview.png',48,151,490,493);
trace(s,[[293,604],[293,395]],blue,4);trace(s,[[293,490],[127,490]],blue,4);trace(s,[[293,283],[293,339]],orange,4);trace(s,[[441,309],[355,351]],orange,4);
tag(s,'릴레이 방어',223,373,146,teal);tag(s,'북쪽 30%',209,250,134,orange);tag(s,'동쪽 70%',384,288,135,orange);tag(s,'서쪽 출구',83,497,136,blue);tag(s,'대로 진입',235,600,136,blue);
point(s,'진입과 엄폐','남쪽 대로로 들어와 중앙 장치를 향합니다.\n광장 좌우의 낮은 잔해를 방어 위치로 사용합니다.',596,170,625);point(s,'30% 북쪽 → 70% 동쪽','장치 진행도에 따라 압박 방향을 전환합니다.\n스폰 3초 전 소리·조명으로 방향을 예고합니다.',596,329,625,orange);point(s,'스폰 위치 선택','릴레이에서 25m 밖의 시야 차폐 지점을 사용합니다.\n동쪽 후보에 플레이어가 있으면 대체 후보를 검사합니다.',596,488,625);
// 09 native flow, readable state transitions.
s=slide('릴레이 상태 전이와 예외 처리','CASE 02 · RUINED RELAY / 이벤트 설계','개인 설계안. 30초 방어·30/70% 증원 수치는 초기 제안값이며 실제 전투 로직 구현·검증 전입니다.');
const states=[['Idle','구역 진입'],['Combat1','경비 전멸'],['DeviceReady','장치 상호작용'],['Activating','진행도 100%'],['Cleared','게이트 개방']];
states.forEach((q,i)=>{let x=48+i*240;box(s,x,184,215,96,'#182D35',i===3?orange:teal);text(s,q[0],x+12,204,195,38,24,fg,true);text(s,q[1],x,297,217,40,19,muted);if(i<4)arrow(s,x+218,222,19)});
point(s,'진행 중 30% / 70%','각 임계값에서 한 번만 증원 예약 → 3초 예고 → 스폰\n예약·발생 상태를 기록해 연타·재진입으로 중복 발생하지 않게 합니다.',48,365,1170,orange);
point(s,'구역 인원 0명 → Paused','진행도를 보존하고 장치 진행을 멈춥니다.\n1명 이상 복귀하면 Activating으로 돌아갑니다.',48,501,692);
box(s,804,498,425,132);text(s,'스폰 예외의 처리 원칙',819,509,397,36,23,teal,true);text(s,'동쪽 후보 위험 → 대체 후보 검사\n둘 다 부적합 → 생성 보류 후 재검사',819,554,393,69,20,muted);
// 10 native table + compact JSON, cue before spawn.
s=slide('조건·동작·다음 상태를 데이터로 명시합니다','CASE 02 · RUINED RELAY / 이벤트 명세','설명용 개인 설계 예시입니다. 실제 사내 데이터·코드가 아니며 엔진 연동은 미구현입니다.');
table(s,[['이벤트','조건','동작','다음 상태'],['구역 진입','Idle','경비 그룹 생성','Combat1'],['경비 전멸','Combat1','릴레이 상호작용 허용','DeviceReady'],['장치 상호작용','DeviceReady','30초 진행 시작','Activating'],['진행도 70%','Activating / 미예약','3초 예고 후 웨이브 B','Activating'],['구역 인원 0','Activating','진행도 보존·일시정지','Paused'],['구역 인원 ≥ 1','Paused','진행 재개','Activating'],['진행도 100%','Activating','출구 게이트 개방','Cleared']],48,171,1184,306,[228,320,390,246],19);
text(s,'웨이브 B · JSON 예시',48,499,560,33,23,teal,true);box(s,48,538,696,102);text(s,'{ "id": "EV_140", "progress": 0.7, "once": true,\n  "cue": "EAST_ALERT", "delaySec": 3,\n  "spawn": "SP_B", "fallback": "SP_B_ALT" }',60,545,673,88,20,fg);
text(s,'데이터를 읽는 순서',785,499,432,34,23,orange,true);text(s,'언제 발동하는가 → 중복을 막는가\n무엇을 예고하는가 → 어디서 생성하는가\n다음 상태로 언제 넘어가는가',785,545,432,91,21,muted);
// 11
s=slide('통과한 공간 검사와 남은 플레이 검증','CASE 02 · RUINED RELAY / 제작 결과','검증 근거: routes.json / unreal_reload.json / central_collapse.json · 생성 스크립트와 엔진 반영은 AI 보조');
table(s,[['검증 항목','관측 결과','의미와 범위'],['계획 동선','39 / 39 레이 통과','진입 → 릴레이 → 출구의 메시 통과'],['외곽 잔해','215 / 215 레이 차단','43개 차단 그룹의 통행 제한 확인'],['UE 저장 후 재로드','8 / 8 메시 그룹 확인','재질·콜리전 설정 확인']],48,177,1184,273,[282,292,610],23);
point(s,'아직 확인하지 않은 것','캐릭터 실제 이동·내비게이션·전투 로직·엄폐 효과는 미검증입니다.\n레이 통과를 전투 가능성이나 플레이 재미의 증거로 해석하지 않습니다.',48,483,1166,orange);
text(s,'다음 검증: 스폰 시야 → 장치 연타 → 구역 이탈·복귀 → 출구 개방',48,609,1184,37,22,teal,true);
// 12 original 13 and14 combined, original12 removed.
s=slide('거상M: 퀘스트를 수락부터 완료까지 확인했습니다','CASE 03 · 실무 경험 / 퀘스트 구현·검증','기존 포트폴리오의 실무 경험을 설명용으로 재구성했습니다. 사내 데이터·도구 화면·내부 명칭은 포함하지 않습니다.');
text(s,'수락 → 대화 → 목표 → 보상 → 완료',48,175,1184,64,33,teal,true);
table(s,[['단계','데이터·노드 대조','빌드에서 확인한 공간과 동작'],['시작','선행 조건 / 시작 NPC\n시작·조건 노드 연결','NPC 위치와 접근 가능 여부'],['진행','대화·텍스트 키\n대화 액션과 종료 연결','진행 중 상호작용과 목표 동선'],['완료','보상 정보 / 종료 연결','완료 처리 후 다음 진행']],48,265,1184,281,[173,488,523],23);
text(s,'입력 완료에서 끝내지 않고 실제 빌드에서 전체 진행을 대조했습니다.',48,588,1184,52,27,fg,true);
// 13
s=slide('협업 결과물을 게임에 적용하고 재생을 확인했습니다','CASE 03 · 실무 경험 / 대사·음성 적용','직접 수행 범위는 게임 내 적용과 빌드 확인입니다. 대사·녹음·음성 가공은 협업 직군의 결과물입니다.');
const collab=[['대사·녹음','퀘스트 담당','협업 입력'],['음성 가공','사운드팀','협업 입력'],['게임 적용','게임 내 사운드 연결','직접 수행'],['빌드 확인','재생 여부 확인','직접 수행']];
collab.forEach((q,i)=>{let x=48+i*300;box(s,x,235,270,227,i>1?'#15372F':'#16232D',i>1?teal:'none');text(s,q[2],x+17,251,240,33,20,i>1?teal:muted,true);text(s,q[0],x+17,318,240,44,29,fg,true);text(s,q[1],x+17,382,240,59,20,muted);if(i<3)arrow(s,x+272,335,24)});
text(s,'아트·사운드·기획 결과물이 실제 콘텐츠 흐름에 연결되는 지점까지 확인합니다.',48,531,1184,84,29,fg,true);
// 14
s=slide('빅파이어게임즈에서 이어갈 콘텐츠 설계','지원 역량 정리','지원 직무: 콘텐츠 디자이너 · 공고의 스폰·기믹, 상호작용 오브젝트, 이벤트·데이터 업무를 기준으로 사례를 구성했습니다.');
point(s,'스폰·웨이브','방향·진행도·예고·대체 스폰 조건을\n공간 위에서 함께 정의합니다.',48,188,550);
point(s,'오브젝트·이벤트','장치 상태와 일시정지·복귀 조건을\n테이블과 상태 전이로 전달합니다.',690,188,538,orange);
point(s,'구현·검증','실무의 퀘스트 빌드 검증 경험과\n개인 UE 공간 검사를 구분해 제시합니다.',48,378,550);
point(s,'협업 전달','기획 의도와 직접 수행 범위를 밝히고,\n직군별 결과물을 게임 안에서 확인합니다.',690,378,538,orange);
text(s,'안성찬  |  콘텐츠·레벨 디자인',48,583,1184,49,32,teal,true);
await fs.writeFile(b+'/inspect.ndjson',(await p.inspect({kind:'slide,textbox,table',maxChars:160000})).ndjson);
await (await PresentationFile.exportPptx(p)).save(b+'/candidate.pptx');
for(let i=0;i<p.slides.items.length;i++){let im=await p.slides.getItem(i).export({format:'png',scale:1});await fs.writeFile(b+`/slide-${String(i+1).padStart(2,'0')}.png`,new Uint8Array(await im.arrayBuffer()));}
const sk='C:/Users/ahnse/.codex/plugins/cache/openai-primary-runtime/presentations/26.927.11222/skills/presentations';
const result=await finalizePresentation({workspaceDir:root,candidatePath:b+'/candidate.pptx',finalPath:root+'/final/안성찬_빅파이어게임즈_콘텐츠디자이너_지원용.pptx',pythonExecutable:'C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',integrityValidatorPath:sk+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:sk+'/container_tools/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-heading-fit',...[2,10,11,12].flatMap(n=>['--require-native-table-slide',String(n)])],requiredNativeTableOwnerSlides:[2,10,11,12],fontPolicy:{basis:'design',families:['Malgun Gothic']},verifyArtifactToolImport:true,receiptPath:b+'/validation_delivery.json'});
console.log(JSON.stringify({finalPath:result.finalPath,slides:p.slides.items.length,validation:result.presentationLayout}));


