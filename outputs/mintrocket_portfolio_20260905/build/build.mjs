import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const root='C:/AleFrontier/outputs/mintrocket_portfolio_20260905';
const runtime='C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies';
process.env.RUNTIME_NODE_MODULES=runtime+'/node/node_modules';
const skill='C:/Users/ahnse/.codex/plugins/cache/openai-primary-runtime/presentations/26.903.11726/skills/presentations';
const {Presentation,PresentationFile}=await import(pathToFileURL(runtime+'/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs').href);
const {finalizePresentation}=await import(pathToFileURL(skill+'/container_tools/artifact_tool_utils.mjs').href);
const deck=Presentation.create({slideSize:{width:1280,height:720}});
const ink='#172B35',muted='#52616A',privateColor='#A44C2B',workColor='#156859';
const font='Malgun Gothic';
const url='https://bobs-steak-house-seoul.aseongchan23.chatgpt.site/';
const pages=[];let current;
const esc=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;');
function text(s,x,y,w,h,size=24,bold=false,color=ink){
 const sh=current.slide.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}});
 sh.text=s;sh.text.style={typeface:font,fontSize:size,bold,color,autoFit:'none',verticalAlignment:'top'};
 current.html.push(`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;font-size:${size}px;font-weight:${bold?700:400};color:${color};white-space:pre-wrap;line-height:1.27">${esc(s)}</div>`);
 current.text.push(s);
}
async function img(name,x,y,w,h,alt){
 const p=path.join(root,'assets',name);const bytes=await fs.readFile(p);const mime=name.endsWith('.png')?'image/png':'image/jpeg';
 current.slide.images.add({blob:bytes,contentType:mime,alt,fit:'contain',position:{left:x,top:y,width:w,height:h}});
 current.html.push(`<img alt="${esc(alt)}" src="data:${mime};base64,${bytes.toString('base64')}" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;object-fit:contain">`);
}
function page(label,title,notes=''){
 const slide=deck.slides.add();slide.background.fill='#FFFFFF';current={slide,html:[],text:[],title,notes};pages.push(current);
 text(label+'  /  '+String(pages.length).padStart(2,'0'),56,28,1160,30,18,true,label.includes('개인')?privateColor:workColor);
 text(title,56,82,1160,110,44,true);
 text(`안성찬  ·  시스템·콘텐츠 기획 포트폴리오`,56,680,1000,23,15,false,muted);text(String(pages.length).padStart(2,'0'),1174,678,50,25,17,true,muted);
 slide.speakerNotes.textFrame.setText(notes);
}
const source='출처: 사용자 제공 안성찬_경력기술서_슈퍼캣_수정본.docx 및 이력서. 회사 실무 직접 수행 범위만 사용. 아트 최종 리소스와 개발 기능 구현은 협업 직군 담당.';
const gameSource='출처: 사용자 직접 설명한 기획 결정; 공개 웹 게임 '+url+'; 2026-09-05 실제 UI 확인. HTML 기반 개인 프로젝트(Phaser/TypeScript). AI 코드·이미지 제작 보조와 본인 기획 판단을 구분.';

page('민트로켓 ‘반쵸 더 셰프’ 지원','콘텐츠를 설계하고,\n실제 플레이로 검증하는 기획자',source+'\n'+gameSource);
text('안성찬  |  게임 기획 경력 5년',56,213,1160,48,30,true);
text('회사 협업  ·  Unity 기반 MMORPG',56,300,550,38,25,true,workColor);
text('개인 프로젝트  ·  HTML 기반 요리 게임',666,300,560,38,25,true,privateColor);
await img('image1.jpg',56,350,550,228,'회사 협업: 상업 거점 초기 Unity/Blender 목업');
await img('game-customer.png',666,350,558,228,'개인 HTML 게임: 실제 손님 응대 화면');
text('레벨·퀘스트·데이터 연결\n제작 요청과 빌드 검증',56,589,550,65,23);
text('Bob’s Steak House\n재료 획득·품질 관리·한정된 영업의 기획',666,589,558,65,23);

page('경력과 역할','회사에서 맡은 일, 개인으로 결정한 일',source+'\n'+gameSource);
text('회사 협업  |  KATKIT',56,220,550,40,30,true,workColor);
text('2021.03–2026.03  ·  모바일 MMORPG\nUnity 기반 팀 프로젝트',56,276,550,75,25);
text('레벨 목업·배치, Excel 데이터\n퀘스트 노드 연결과 빌드 검증\n개발·아트·사운드 제작 요청 및 반영 검수\n개발·통합·테스트·폴리싱 단계 참여',56,377,550,175,24);
text('참여 범위: 클로즈 베타 직전까지\n최종 리소스·개발 기능은 협업 직군 담당',56,574,550,70,21,false,muted);
text('개인 프로젝트  |  Bob’s Steak House',666,220,558,40,30,true,privateColor);
text('HTML 기반 웹 브라우저 게임\nPhaser·TypeScript  ·  해커톤 제출 프로젝트',666,276,558,75,25);
text('직접 결정: 식당 콘셉트, 행동 제한, 정면 구도,\n재료 품질과 만족도의 연결\nAI 활용: 코드·이미지 제작 보조',666,385,558,150,24);
text('공개 웹 프로토타입\nUnity 회사 실무와 제작 환경·기여 범위를 구분',666,574,558,70,21,false,muted);

page('개인 프로젝트 · HTML 기반 · Bob’s Steak House','좋은 재료를 찾아,\n한정된 손님을 대접하는 게임',gameSource);
await img('game-title.png',56,236,748,420,'실제 게임 시작 화면');
text('만들고 싶었던 경험',844,232,380,40,28,true);
text('셰프가 직접 재료를 구하고\n관리하며, 준비한 재료로\n손님을 대접하는 식당',844,286,380,132,27);
text('탐험 → 재료 확보 → 조리\n→ 손님 응대 → 다음 날',844,453,380,90,24,true,privateColor);
text('브라우저에서 플레이',844,566,380,35,23,true,workColor);
text('bobs-steak-house-seoul.\naseongchan23.chatgpt.site',844,608,380,49,17,false,muted);
current.html.push(`<a href="${url}" style="position:absolute;left:844px;top:561px;width:380px;height:90px" aria-label="게임 플레이"></a>`);

page('개인 프로젝트 · HTML 기반 · Bob’s Steak House','셰프의 역할을 재료 획득부터 시작시켰습니다',gameSource);
text('기획 판단',56,224,410,40,27,true,privateColor);
text('좋은 식당의 셰프는\n좋은 재료를 직접 찾아다닌다.\n그 과정을 플레이에 담았습니다.',56,279,425,150,27);
text('적용 방식',56,469,410,35,25,true);
text('탐험 장소와 획득 행동을 선택하고,\n얻은 재료를 식당 운영에 연결합니다.',56,520,425,110,24);
await img('game-fishing.png',500,224,724,409,'공개 게임의 실제 강가 낚시 화면');
text('실제 플레이 화면 · 강가에서 재료를 획득하는 과정',500,638,724,26,17,false,muted);

page('개인 프로젝트 · HTML 기반 · Bob’s Steak House','한정된 준비로 운영하는 식당',gameSource+' 행동 횟수 제한은 사용자의 설계 의도. 총 재료 공급량의 모든 경로가 제한됨을 주장하지 않음.');
text('운영 규칙',56,224,500,38,27,true,privateColor);
text('하루 행동 횟수에 제한을 두어\n재료를 준비할 기회에 제약을 줍니다.',56,282,500,100,26);
text('목표 경험',56,425,500,38,27,true);
text('준비한 재료를 한정해서 판매하는\n고급 식당·오마카세의 느낌',56,481,500,98,26);
text('화면 연출',666,224,558,38,27,true,privateColor);
await img('game-service.png',666,275,558,314,'실제 식당 영업 화면: 정면 손님 구도');
text('손님을 정면에서 마주하는 구도로\n식당의 콘셉트를 화면에서도 표현했습니다.',666,603,558,60,22);

page('개인 프로젝트 · HTML 기반 · Bob’s Steak House','재료 관리가 손님 만족에 영향을 주게 했습니다',gameSource+' 품질 3단계 및 만족도 상승은 사용자 설명. 계산식·효과 크기·통계적 검증은 주장하지 않음.');
await img('game-inventory.png',56,230,744,418,'실제 게임 재료 인벤토리 화면');
text('품질을 3단계로 구분',840,229,384,75,30,true,privateColor);
text('좋은 상태의 재료를 사용하면\n손님 만족도가 올라가도록\n설정했습니다.',840,329,384,140,27);
text('판단의 이유',840,501,384,40,25,true);
text('재료의 확보뿐 아니라\n관리하는 과정도\n운영의 판단으로 만들었습니다.',840,548,384,106,23);

page('개인 프로젝트 · HTML 기반 · Bob’s Steak House','설계 의도를 플레이에서 확인합니다',gameSource+' 기본 화면 전환 및 재료 획득·인벤토리·식당 화면 확인. 만족도 인과효과나 수치 밸런스 전체 검증으로 확대하지 않음.');
text('현재 확인한 동작',56,220,555,40,28,true,workColor);
text('시작 화면에서 이야기·탐험 화면으로 진입\n강가에서 낚시 행동과 재료 획득 진행\n인벤토리와 식당 운영 화면 접근',56,283,555,155,25);
text('관찰 근거',56,482,555,36,24,true);
text('공개 웹 프로토타입의 화면과 입력 동작\n기능 접근 확인과 재미 검증을 구분합니다.',56,535,555,100,23);
text('다음 플레이테스트에서 확인할 질문',666,220,558,76,28,true,privateColor);
text('행동 제한을 보고 재료 확보 순서를 고민하는가?\n\n품질 차이를 이해하고 재료 선택에 반영하는가?\n\n손님 정면 구도가 대접하는 느낌을 전달하는가?',666,326,558,275,25);

page('회사 협업 · Unity 기반 · KATKIT','콘텐츠를 문서·데이터·Unity로 연결했습니다',source);
text('직접 수행한 범위',56,220,455,40,28,true,workColor);
text('공간 의도와 제작 조건을 문서화\nFBX 블록아웃·Unity 배치\nExcel 데이터·퀘스트 노드 연결\n제작 요청과 빌드 검증',56,282,455,210,26);
text('협업 방식',56,532,455,36,25,true);
text('기능 구현은 개발, 최종 리소스는 아트.\n기획은 요구조건과 반영 결과를 연결합니다.',56,578,455,76,23);
await img('image3.jpg',560,215,664,432,'회사 협업의 실제 FBX 블록아웃 증거');
text('직접 제작한 FBX 목업 · 동선·규모·입출구 조건 전달',560,644,664,23,17,false,muted);

page('회사 협업 · Unity 기반 · KATKIT','퀘스트의 수락부터 완료까지 검증했습니다',source+' 퀘스트 이야기 창작이 아니라 노드·데이터·공간 연결 실무.');
text('연결한 항목',56,221,1160,36,26,true,workColor);
text('선행 조건  →  시작 NPC  →  대화·목표  →  보상  →  종료 노드',56,288,1160,66,31,true);
text('데이터',56,397,342,38,26,true);
text('대화 키·보상 코드·선행 조건\n테이블 간 대응 확인',56,455,342,100,24);
text('노드',458,397,342,38,26,true);
text('조건·시퀀스·대화 액션\n종료 연결 누락 점검',458,455,342,100,24);
text('공간과 빌드',860,397,364,38,26,true);
text('NPC 위치와 목표 수행\n수락부터 완료까지 진행 확인',860,455,364,100,24);
text('콘텐츠가 정상적으로 읽히고 끝나도록, 데이터·노드·공간을 함께 대조했습니다.',56,606,1160,49,25,true,workColor);

page('회사 협업 · Unity 기반 · KATKIT','공간의 문제를 직군별 제작 항목으로 바꿨습니다',source+' 상업 거점 A. 이미지: 사용자 경력기술서의 실제 구현 참고 화면.');
await img('image2.jpg',56,224,706,368,'상업 거점 A 실제 구현 참고 화면');
text('상업 거점 A · 실제 구현 참고 화면',56,607,706,28,18,false,muted);
text('진단',814,216,410,36,26,true,workColor);
text('어두운 인상, 분산된 기능 NPC,\n반복 오브젝트와 불명확한 구역 역할',814,263,410,95,23);
text('판단과 전달',814,377,410,36,26,true);
text('4개 구역으로 문제를 나누고\n삭제·이동·추가 항목을 구분\n재사용·변형·신규 제작 요청 정리',814,424,410,121,23);
text('검수',814,566,410,35,26,true);
text('요청과 구현 화면을 대조해\n누락·위치·가독성 후속 수정 관리',814,609,410,60,22);

page('회사 협업 · Unity 기반 · KATKIT','반복 제작에 같은 완료 기준을 적용했습니다',source+' 약 40개는 던전명 수가 아닌 층·구역·세부 맵 합산. 성과 수치가 아니라 수행 범위.');
text('5개 지역 필드',56,230,355,56,37,true,workColor);
text('기후·식생·거점·이동 구조',56,302,355,65,23);
text('약 40개 던전 레벨',457,230,385,56,37,true,workColor);
text('층·구역·세부 맵 단위 합산',457,302,385,65,23);
text('33개 배틀맵',896,230,328,56,37,true,workColor);
text('필드 배틀맵 스폰 수정',896,302,328,65,23);
text('제작과 검수의 공통 순서',56,416,1160,40,27,true);
text('콘셉트·동선 → 목업 → 제작 요구 → 포털·스폰 연결 → 빌드 검증',56,476,1160,88,29,true);
text('입출구 연결, 이동·충돌, 몬스터 위치, 미니맵·내비메시를 확인하고\n수정 후 같은 진행 구간을 다시 검수했습니다.',56,584,1160,74,24);

page('민트로켓 ‘반쵸 더 셰프’ 지원','기획 판단을 구현과 검수 기준으로 연결하겠습니다',source+'\n'+gameSource+'\n지원 공고: https://www.gamejob.co.kr/Recruit/GI_Read/View?GI_No=284429');
text('개인 프로젝트에서 보여드린 판단',56,230,1160,40,27,true,privateColor);
text('셰프의 재료 획득  ·  한정된 영업 준비  ·  재료 관리와 만족도의 연결',56,289,1160,72,30,true);
text('회사 협업에서 수행한 작업',56,412,1160,40,27,true,workColor);
text('Unity 콘텐츠 제작  ·  데이터·노드 연결  ·  직군별 요청과 빌드 검수',56,471,1160,72,30,true);
text('안성찬  |  게임 기획 경력 5년',56,593,720,49,30,true);
text('Bob’s Steak House 플레이',845,593,379,35,23,true,workColor);
text('bobs-steak-house-seoul.aseongchan23.chatgpt.site',845,637,379,27,13,false,muted);
current.html.push(`<a href="${url}" style="position:absolute;left:845px;top:589px;width:379px;height:80px" aria-label="게임 플레이"></a>`);

await fs.mkdir(root+'/build/render',{recursive:true});
await fs.writeFile(root+'/build/content.json',JSON.stringify(pages.map(p=>({title:p.title,text:p.text,notes:p.notes})),null,2));
const html=`<!doctype html><html lang="ko"><meta charset="utf-8"><title>안성찬 · 민트로켓 시스템·콘텐츠 기획 포트폴리오</title><style>*{box-sizing:border-box}body{margin:0;background:#e6e9e9;font-family:'Malgun Gothic',sans-serif}.page{position:relative;width:1280px;height:720px;background:#fff;margin:24px auto;overflow:hidden;break-after:page}@page{size:1280px 720px;margin:0}@media print{body{background:white}.page{margin:0}}</style><body>${pages.map(p=>`<section class="page" data-document-role="page" data-label="${esc(p.title)}" data-speaker-notes="${esc(p.notes)}">${p.html.join('')}</section>`).join('')}</body></html>`;
await fs.writeFile(root+'/final/안성찬_민트로켓_포트폴리오.html',html);
await (await PresentationFile.exportPptx(deck)).save(root+'/build/candidate.pptx');
for(let i=0;i<pages.length;i++){
 const b=await deck.export({slide:pages[i].slide,format:'png',scale:1});await fs.writeFile(`${root}/build/render/slide-${String(i+1).padStart(2,'0')}.png`,new Uint8Array(await b.arrayBuffer()));
 console.log('Rendered',i+1);
}
await finalizePresentation({workspaceDir:root,candidatePath:root+'/build/candidate.pptx',finalPath:root+'/final/안성찬_민트로켓_포트폴리오.pptx',pythonExecutable:runtime+'/python/python.exe',integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-heading-fit'],fontPolicy:{basis:'design',families:[font]},explicitTotalSlideCount:12,verifyArtifactToolImport:true,receiptPath:root+'/build/validation.json'});
console.log('Finalized 12-slide portfolio');
