import fs from 'node:fs/promises';
import path from 'node:path';
import { Presentation, PresentationFile } from '@oai/artifact-tool';

const root = 'C:/AleFrontier/outputs/career_portfolios_20260831';
const W = 1600, H = 900;
const C = { bg:'#F7F9FC', ink:'#173F66', body:'#344657', muted:'#596B7C', teal:'#087F83', pale:'#E7F0F5', line:'#CDD9E3', white:'#FFFFFF' };
const font = 'Malgun Gothic';
const asset = { block:'image2.jpeg', env:'image3.jpeg', combat:'image4.jpeg', terrain:'image.png' };
const dimensions = {block:[1347,719],env:[937,487],combat:[1544,1001],terrain:[1672,941]};
const source = 'C:/AleFrontier/outputs/portfolio_3types/';
const sources = {
  summary:source+'안성찬_포트폴리오_01_채용요약형.pptx',
  practical:source+'안성찬_포트폴리오_02_실무검증형.pptx',
  visual:source+'안성찬_포트폴리오_03_비주얼사례형.pptx',
};
const decks = [
 {id:'01',name:'채용요약형',file:'안성찬_포트폴리오_01_채용요약형.pptx',slides:[
  {kind:'cover',tag:'LEVEL & CONTENT PLANNING',title:'공간과 콘텐츠를 연결하고,\n플레이로 검증하는 기획자',subtitle:'안성찬',body:'MMORPG 레벨·콘텐츠 기획\n필드·던전·퀘스트에서 구현 검수까지',image:'terrain',ref:'summary 1–3p'},
  {kind:'profile',tag:'CAREER OVERVIEW',title:'콘텐츠가 실제 플레이로 이어지도록',intro:'공간·데이터·구현의 연결을 관리했습니다.',items:[['공간','지형·오브젝트·NPC의 배치와\n이동 동선 기획'],['데이터','퀘스트·스폰·포털·대사키의\n연결 확인'],['검증','Unity 빌드에서\n진입·진행·완료 점검']],footer:'KATKIT  |  2021.03–2026.03  |  레벨·콘텐츠 기획',detail:'Unity Editor · Excel · FBX 블록아웃 · 퀘스트 노드 툴',ref:'summary 2–3p'},
  {kind:'imageSide',tag:'01 / SPACE',title:'공간을 플레이의 조건으로 다룹니다',intro:'이동과 상호작용이 이어지는 구조를 봅니다.',image:'block',items:[['작업 대상','지형·오브젝트·NPC의 구성과 이동 동선'],['판단 기준','이동 경로와 상호작용 대상의 접근성'],['확인 방식','블록아웃 구조 검토 후\n구현된 이동 흐름 확인']],ref:'practical 4p; visual 3–4p'},
  {kind:'flow',tag:'02 / CONTENT',title:'퀘스트를 하나의 진행 경험으로 연결합니다',intro:'시작 조건부터 후속 동선까지 함께 확인했습니다.',items:[['조건','시작 조건과\n전제 상태'],['진행','NPC·대사키·행동·전투의\n연결'],['완료','보상·종료 처리와\n후속 노드']],footer:'퀘스트의 상태 변화와 실제 공간의 이동이 맞물리는지 점검했습니다.',detail:'업무 구조 요약',ref:'practical 5p; summary 7p'},
  {kind:'imageSide',tag:'03 / COMBAT SPACE',title:'전투 영역과 스폰의 관계를 점검합니다',intro:'경로·장애물·전투 영역과 스폰 위치를 함께 검수했습니다.',image:'combat',items:[['경로','이동 가능한 방향과 접근 경로'],['영역','장애물과 전투 공간의 관계'],['연결','스폰·퀘스트·포털과 후속 동선']],ref:'practical 7p; visual 7–8p'},
  {kind:'imageTop',tag:'04 / BUILD REVIEW',title:'구현된 환경에서 다시 확인합니다',intro:'문서의 완료 이후에도 플레이 흐름을 확인했습니다.',image:'env',items:[['진입','포털·스폰을 통한 시작 위치'],['진행','NPC 대화와 퀘스트 상태 변화'],['완료','보상·종료 처리와 다음 동선']],ref:'summary 7p; practical 8p'},
  {kind:'rows',tag:'05 / COLLABORATION',title:'협업 문서를 완료 기준으로 정리합니다',intro:'변경 목적과 반영 범위, 확인할 결과를 구분했습니다.',items:[['개발','노드·NPC·대사키·보상·포털·스폰의 구현 기준'],['아트','지형·건물·오브젝트·이펙트의 변경 목적과 범위'],['사운드','공간·상호작용 상황에 필요한 요소 연동']],footer:'반영 이후에는 빌드에서 진입·진행·완료를 다시 점검했습니다.',ref:'summary 6–8p; practical 9p'},
  {kind:'closing',tag:'CONTENT PLANNER',title:'설계 의도를 구현 기준으로,\n플레이에서 다시 확인합니다.',items:[['공간','공간과 콘텐츠 구조를 연결하는 기획'],['데이터','데이터와 실제 동선의 일치 확인'],['검수','직군별 반영 기준과 구현 결과 점검']],ref:'summary 10p; practical 10p'},
 ]},
 {id:'02',name:'실무검증형',file:'안성찬_포트폴리오_02_실무검증형.pptx',slides:[
  {kind:'cover',tag:'GAMEPLAY CONTENT / CASE STUDY',title:'기획을 구현 기준으로,\n구현을 플레이 검증으로',subtitle:'안성찬',body:'레벨·콘텐츠 기획\n공간·퀘스트·스폰·포털을 연결한 실무 사례',image:'combat',ref:'practical 1p'},
  {kind:'scope',tag:'RESPONSIBILITY',title:'레벨·콘텐츠 기획과 구현 검수를 맡았습니다',intro:'KATKIT  |  2021.03–2026.03',items:[['담당 대상','필드·던전·퀘스트·전투 공간'],['작업 도구','Unity Editor · Excel\nFBX 블록아웃 · 퀘스트 노드 툴'],['협업','개발·아트·사운드와 반영 기준 조율']],footer:'담당 기여: 레벨·콘텐츠 기획 및 검수. 수록 화면의 아트 리소스는 팀 제작물입니다.',detail:'MMORPG 레벨·콘텐츠 기획',ref:'summary 3p; practical 2p'},
  {kind:'flow',tag:'PLAY FLOW',title:'진입·진행·완료를 연결해서 확인합니다',intro:'데이터와 공간의 연결이 실제 빌드에서 이어지는지 점검했습니다.',items:[['진입','포털과 스폰을 통한\n시작 위치'],['진행','NPC 대화와 퀘스트\n조건·상태 변화'],['완료','보상·종료 처리와\n후속 동선']],footer:'개별 기능의 동작뿐 아니라 전체 진행 흐름을 함께 확인했습니다.',detail:'검수 범위 요약',ref:'practical 3p; summary 7p'},
  {kind:'imageSide',tag:'SPACE DESIGN',title:'이동과 상호작용의 구조를 먼저 검토합니다',intro:'공간의 기본 구성에서 기능 접근성까지 확인했습니다.',image:'block',items:[['작업','지형·오브젝트·NPC·동선의 기본 구성'],['판단','이동 경로와 상호작용 대상의 접근성'],['확인','블록아웃 구조 검토와\n구현 후 이동 흐름 점검']],ref:'practical 4p; visual 3–4p'},
  {kind:'rows',tag:'QUEST STRUCTURE',title:'조건·목표·결과를 진행 경험으로 정리합니다',intro:'노드의 연결과 실제 플레이 진행을 함께 확인했습니다.',items:[['시작 조건','퀘스트를 시작할 수 있는 전제 상태'],['진행 목표','NPC·대사키·행동·전투와 연결되는 진행 요소'],['종료 결과','보상·종료 처리·후속 노드와 이동 동선']],footer:'퀘스트 구조와 공간에서 일어나는 행동을 함께 봅니다.',detail:'업무 구조 요약',ref:'practical 5p'},
  {kind:'rows',tag:'CONTENT DATA',title:'데이터 항목과 실제 공간의 일치를 확인합니다',intro:'문서의 대상과 빌드에서 만나는 대상이 일치하는지 점검했습니다.',items:[['NPC','대화 대상과 위치'],['맵·스폰','진입 후 시작 위치와 전투 영역'],['포털','구간 이동과 후속 진행 연결']],footer:'각 항목을 독립된 값으로 두지 않고 플레이 흐름 속에서 확인했습니다.',ref:'practical 6p'},
  {kind:'imageSide',tag:'COMBAT SPACE REVIEW',title:'스폰을 경로·장애물·전투 영역과 함께 봅니다',intro:'스폰 위치와 전투 공간, 후속 진행의 연결을 검토했습니다.',image:'combat',items:[['공간','이동 경로와 장애물의 구성'],['스폰','배치 위치와 전투 영역의 연결'],['진행','퀘스트·포털·후속 동선과의 접점']],ref:'practical 7p; visual 7–8p'},
  {kind:'flow',tag:'IMPLEMENTATION HANDOFF',title:'작업 요청에 목적·범위·완료 기준을 담습니다',intro:'각 직군이 반영할 내용을 구분해 전달했습니다.',items:[['목적','무엇을\n왜 바꾸는가'],['범위','어디까지 반영하고\n무엇을 제외하는가'],['완료','빌드에서 어떤 결과를\n확인하는가']],footer:'개발: 구현 기준  /  아트: 변경 목적과 공간 범위  /  사운드: 상황별 연동',detail:'업무 전달 구조',ref:'summary 6,8p; practical 9p'},
  {kind:'imageTop',tag:'IMPLEMENTED ENVIRONMENT',title:'완성된 환경에서도 기획 의도를 확인합니다',intro:'환경 반영 이후의 접근 흐름과 가독성을 검수했습니다.',image:'env',items:[['접근','시작 지점에서 기능으로 향하는 흐름'],['가독성','이동 경로와 공간 목적의 명확성'],['확인','빌드에서의 진행 결과']],ref:'practical 8p; visual 5–6p'},
  {kind:'flow',tag:'REVISION & RECHECK',title:'변경 요청의 실제 반영을 다시 확인합니다',intro:'문서 정리에서 빌드 재확인까지 연결했습니다.',items:[['문서 정리','목적·범위·담당·\n완료 기준 구분'],['반영 확인','개발·아트·사운드\n구현 상태 점검'],['빌드 재확인','진입·진행·완료\n흐름 점검']],footer:'완료 기준과 구현 결과가 일치하는지 확인했습니다.',detail:'업무 절차 요약',ref:'practical 9p'},
  {kind:'hero',tag:'TERRAIN & PATH',title:'높낮이와 길의 연결도 플레이의 일부입니다',intro:'지형의 구조와 이동 경로를 함께 검토했습니다.',image:'terrain',footer:'완성된 공간에서 플레이 영역과 접근 흐름을 확인했습니다.',ref:'visual 9p'},
  {kind:'closing',tag:'ROLE FIT',title:'콘텐츠의 구조를 정리하고,\n구현 결과를 플레이에서 확인합니다.',items:[['설계','공간과 콘텐츠 구조를 구현 단위로 정리'],['연결','NPC·퀘스트·스폰·포털의 관계 확인'],['검수','직군별 반영 기준과 실제 진행 흐름 점검']],ref:'practical 10p; summary 10p'},
 ]},
 {id:'03',name:'비주얼사례형',file:'안성찬_포트폴리오_03_비주얼사례형.pptx',slides:[
  {kind:'visualCover',tag:'SELECTED WORK / LEVEL & CONTENT',title:'공간을 설계하고,\n플레이에서 확인합니다.',subtitle:'안성찬',body:'레벨·콘텐츠 기획',image:'terrain',ref:'visual 1p'},
  {kind:'scope',tag:'MY CONTRIBUTION',title:'공간 구성부터 데이터 연결과 검수까지',intro:'레벨·콘텐츠 기획자로 작업에 참여했습니다.',items:[['설계 대상','필드·던전·퀘스트·전투 공간'],['판단 기준','이동 동선·기능 접근성·진행 연결'],['확인 방식','Unity 빌드의 진입·진행·완료 점검']],footer:'담당 기여: 기획 및 검수. 수록 화면의 아트 리소스는 팀 제작물입니다.',ref:'visual 2p; practical 2p'},
  {kind:'hero',tag:'CASE 01 / BLOCKOUT',title:'완성 화면 이전에 공간 구조를 검토합니다',intro:'NPC·오브젝트·지형의 관계와 이동·상호작용 경로를 확인했습니다.',image:'block',footer:'환경 요소 배치를 위한 공간의 기본 구성과 동선 검토',ref:'visual 3–4p'},
  {kind:'editorial',tag:'CASE 01 / DESIGN JUDGMENT',title:'배치된 요소가 실제 진행과\n연결되는지 봅니다.',items:[['공간','NPC·오브젝트·지형의 관계'],['동선','이동과 상호작용으로 이어지는 흐름'],['데이터','포털·스폰·퀘스트와의 접점']],ref:'visual 4p'},
  {kind:'hero',tag:'CASE 02 / ENVIRONMENT',title:'완성된 공간의 접근 흐름을 확인합니다',intro:'플레이 영역과 이동 경로를 구현된 환경에서 확인했습니다.',image:'env',footer:'완성 환경에서 기획 의도와 실제 진행 흐름 검수',ref:'visual 5–6p'},
  {kind:'rows',tag:'CASE 02 / BUILD REVIEW',title:'환경 반영 뒤에도 기획 의도를 확인합니다',intro:'접근·가독성·진행 결과를 기준으로 검수했습니다.',items:[['접근','시작 지점에서 기능으로 향하는 흐름'],['가독성','이동 경로와 공간 목적의 명확성'],['재확인','환경 반영 뒤 빌드에서 진행 결과 확인']],ref:'visual 6p'},
  {kind:'hero',tag:'CASE 03 / COMBAT BLOCKOUT',title:'경로·장애물·스폰을 함께 검토합니다',intro:'각 요소를 전투 영역과의 관계 속에서 확인했습니다.',image:'combat',footer:'전투 공간 블록아웃 — 경로와 전투 영역, 스폰 연결 검토',ref:'visual 7–8p'},
  {kind:'editorial',tag:'CASE 03 / FLOW',title:'전투가 일어나는 위치와\n이동 흐름을 함께 봅니다.',items:[['경로','플레이어가 이동하는 방향과 선택지'],['영역','스폰 위치와 전투 영역의 관계'],['진행','퀘스트·포털·후속 동선과의 연결']],ref:'visual 8p'},
  {kind:'hero',tag:'CASE 04 / TERRAIN',title:'지형의 높낮이와 길의 연결을 검수합니다',intro:'완성된 지형과 경로를 플레이 경험의 일부로 확인했습니다.',image:'terrain',footer:'지형·경로의 전체 구조와 플레이 영역 검토',ref:'visual 9p'},
  {kind:'closing',tag:'HOW I WORK',title:'설계한 의도를 구현 기준으로,\n실제 플레이 흐름에서 확인합니다.',items:[['공간 설계','플레이가 일어나는 구조를 구성'],['데이터 연결','콘텐츠 데이터와 공간의 관계 확인'],['빌드 검수','구현 결과에서 진입·진행·완료 점검']],ref:'visual 10p'},
 ]},
];

const bytes = {};
for (const [k,n] of Object.entries(asset)) {
 const b=await fs.readFile(path.join(root,'assets',n));
 bytes[k]=b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength);
}
const ledger=[];
let boxes=[];
function text(slide,name,content,x,y,w,h,size=28,color=C.body,bold=false) {
 const s=slide.shapes.add({name,geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}});
 s.text=content;
 s.text.style={fontSize:size,typeface:font,bold,color,verticalAlignment:'top',wrap:'square',autoFit:'none',insets:{left:0,right:0,top:0,bottom:0}};
 boxes.push({name,type:'text',x,y,w,h,content,size});
 return s;
}
function rule(slide,x,y,w,color=C.line) {
 slide.shapes.add({name:'separator',geometry:'rect',position:{left:x,top:y,width:w,height:2},fill:color,line:{fill:'none',width:0}});
}
function picture(slide,key,x,y,w,h) {
 const [iw,ih]=dimensions[key], factor=Math.min(w/iw,h/ih);
 const rw=iw*factor,rh=ih*factor;
 const px=x+(w-rw)/2,py=y+(h-rh)/2;
 slide.images.add({name:'evidence-'+key,blob:bytes[key],contentType:key==='terrain'?'image/png':'image/jpeg',alt:{block:'환경 블록아웃 원본',env:'구현된 환경 원본',combat:'전투 공간 블록아웃 원본',terrain:'완성 지형과 경로 원본'}[key],fit:'contain',position:{left:px,top:py,width:rw,height:rh}});
 boxes.push({name:'evidence-'+key,type:'image',x:px,y:py,w:rw,h:rh});
}
function header(s,d) {
 text(s,'eyebrow',d.tag,80,44,1380,30,20,C.teal,true);
 text(s,'title',d.title,80,94,1440,76,48,C.ink,true);
 if(d.intro) text(s,'intro',d.intro,80,182,1440,62,28,C.muted);
}
function columns(s,items,y,{x=80,w=1440,h=185}={}) {
 const gap=56,cw=(w-gap*2)/3;
 items.forEach(([label,body],i)=>{
  const cx=x+i*(cw+gap);
  text(s,`item-${i}-number`,String(i+1).padStart(2,'0'),cx,y,cw,52,38,C.teal,true);
  text(s,`item-${i}-label`,label,cx,y+64,cw,52,34,C.ink,true);
  text(s,`item-${i}-body`,body,cx,y+130,cw,h,28,C.body);
 });
}
function rowItems(s,items,{x=80,y=290,w=1440,step=132}={}) {
 items.forEach(([label,body],i)=>{
  const yy=y+i*step;
  text(s,`item-${i}-label`,label,x,yy,245,62,32,C.teal,true);
  text(s,`item-${i}-body`,body,x+290,yy,w-290,92,30,C.body);
  if(i<items.length-1)rule(s,x,yy+step-26,w);
 });
}
function foot(s,deck,index,total){
 rule(s,80,839,1440);
 text(s,'footer',`안성찬  /  ${deck.name}`,80,856,1150,28,18,C.muted);
 text(s,'page',`${String(index+1).padStart(2,'0')} / ${String(total).padStart(2,'0')}`,1400,854,120,30,20,C.muted);
}
function compose(s,d,deck,i) {
 boxes=[];s.background.fill=C.bg;
 if(d.kind==='cover'||d.kind==='visualCover') {
  text(s,'eyebrow',d.tag,80,54,1440,32,20,C.teal,true);
  if(d.kind==='visualCover'){
   text(s,'title',d.title,80,117,1440,180,70,C.ink,true);
   text(s,'name',d.subtitle+'  |  '+d.body,80,318,1400,52,30,C.body);
   picture(s,d.image,80,385,1440,425);
  } else {
   text(s,'title',d.title,80,145,1440,175,72,C.ink,true);
   text(s,'name',d.subtitle,80,423,520,75,56,C.ink,true);
   text(s,'role',d.body,80,535,560,134,28,C.body);
   picture(s,d.image,685,370,835,425);
  }
 } else if(d.kind==='closing'||d.kind==='editorial') {
  const closing=d.kind==='closing';
  text(s,'eyebrow',d.tag,80,54,1440,30,20,C.teal,true);
  text(s,'title',d.title,80,140,1440,172,62,C.ink,true);
  rowItems(s,d.items,{y:377,step:100});
  if(closing){
   text(s,'name','안성찬  |  레벨·콘텐츠 기획',80,721,1440,43,28,C.ink,true);
   text(s,'contact-note','상세 경력과 연락처는 함께 제출하는 이력서에 기재',80,775,1440,36,22,C.muted);
  }
 } else {
  header(s,d);
  if(d.kind==='profile') {
   columns(s,d.items,303);
   rule(s,80,632,1440);
   text(s,'career',d.footer,80,682,1440,52,34,C.ink,true);
   text(s,'tools',d.detail,80,753,1440,46,26,C.body);
  } else if(d.kind==='scope') {
   if(d.detail) text(s,'discipline',d.detail,80,253,1440,45,30,C.teal,true);
   rowItems(s,d.items,{y:d.detail?333:300,step:126});
   text(s,'scope-note',d.footer,80,771,1440,52,22,C.muted);
  } else if(d.kind==='imageSide') {
   picture(s,d.image,80,284,950,500);
   d.items.forEach(([label,body],j)=>{
    text(s,`item-${j}-label`,label,1080,300+j*163,440,50,32,C.teal,true);
    text(s,`item-${j}-body`,body,1080,359+j*163,440,105,26,C.body);
   });
  } else if(d.kind==='imageTop') {
   picture(s,d.image,190,257,1220,361);
   const cw=440;
   d.items.forEach(([label,body],j)=>{
    text(s,`item-${j}-label`,label,80+j*500,654,cw,49,32,C.teal,true);
    text(s,`item-${j}-body`,body,80+j*500,718,cw,89,26,C.body);
   });
  } else if(d.kind==='hero') {
   picture(s,d.image,80,264,1440,499);
   if(d.footer)text(s,'caption',d.footer,80,789,1440,34,22,C.muted);
  } else if(d.kind==='flow') {
   columns(s,d.items,310,{h:150});
   rule(s,80,651,1440);
   text(s,'takeaway',d.footer,80,697,1440,74,28,C.ink,true);
   if(d.detail) text(s,'diagram-note',d.detail,80,785,1440,30,20,C.muted);
  } else if(d.kind==='rows') {
   rowItems(s,d.items,{y:300,step:135});
   if(d.footer)text(s,'takeaway',d.footer,80,753,1440,63,26,C.ink,true);
  }
 }
 foot(s,deck,i,deck.slides.length);
 const refs=d.ref.split(';').map(r=>r.trim()).join('\n');
 s.speakerNotes.textFrame.setText(`[Sources]\n기존 경력 문서 재구성: ${refs}\n${Object.values(sources).join('\n')}\n${d.image?`이미지: 기존 비주얼사례형 / ${asset[d.image]}\n`:''}[/Sources]\n개인 기여는 레벨·콘텐츠 기획 및 검수이며 아트 리소스 전체 제작을 주장하지 않습니다. 새 성과 수치나 미확인 FPS/TPS 경험은 추가하지 않았습니다.`);
 const issues=[];
 for(const b of boxes)if(b.x<0||b.y<0||b.x+b.w>W+.1||b.y+b.h>H+.1)issues.push({type:'bounds',node:b.name});
 for(let a=0;a<boxes.length;a++)for(let b=a+1;b<boxes.length;b++){
  const p=boxes[a],q=boxes[b],ox=Math.min(p.x+p.w,q.x+q.w)-Math.max(p.x,q.x),oy=Math.min(p.y+p.h,q.y+q.h)-Math.max(p.y,q.y);
  if(ox>2&&oy>2)issues.push({type:'overlap',nodes:[p.name,q.name]});
 }
 ledger.push({deck:deck.id,page:i+1,kind:d.kind,issues,objects:boxes});
 if(issues.length)throw new Error(JSON.stringify(ledger.at(-1)));
}

await fs.mkdir(path.join(root,'build','renders'),{recursive:true});
for(const deck of decks){
 const p=Presentation.create({slideSize:{width:W,height:H}});
 for(const [i,d] of deck.slides.entries())compose(p.slides.add(),d,deck,i);
 const file=await PresentationFile.exportPptx(p);
 await file.save(path.join(root,deck.file));
 console.log(`EXPORTED ${deck.file} (${deck.slides.length} slides)`);
 const dir=path.join(root,'build','renders',deck.id);await fs.mkdir(dir,{recursive:true});
 for(const [i,s] of p.slides.items.entries()){
  const stem=String(i+1).padStart(2,'0');
  const png=await p.export({slide:s,format:'png',scale:1});
  await fs.writeFile(path.join(dir,stem+'.png'),new Uint8Array(await png.arrayBuffer()));
  const layout=await s.export({format:'layout'});await fs.writeFile(path.join(dir,stem+'.json'),await layout.text());
  console.log(`RENDERED ${deck.id}/${stem}`);
 }
 await fs.writeFile(path.join(dir,'inspect.ndjson'),(await p.inspect({kind:'slide,textbox,image',maxChars:1000000})).ndjson);
}
await fs.writeFile(path.join(root,'build','qa-layout.json'),JSON.stringify(ledger,null,2));
console.log('DONE: 3 decks, 30 slides, no authored bounds/overlap failures');
