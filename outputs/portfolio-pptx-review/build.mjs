import fs from 'node:fs/promises';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {Presentation,PresentationFile,FileBlob} from '@oai/artifact-tool';
const base='C:/AleFrontier/outputs/portfolio-pptx-review';
const skill='C:/Users/ahnse/.codex/plugins/cache/openai-primary-runtime/presentations/26.905.11957/skills/presentations';
await fs.mkdir(base+'/final',{recursive:true}); await fs.mkdir(base+'/private',{recursive:true});
const pres=Presentation.create({slideSize:{width:1280,height:720}});
const font='Malgun Gothic', ink='#132844', teal='#007C78', gray='#43576C';
const boxes=[];
function text(s,t,x,y,w,h,size=28,color=ink,bold=false){
 const o=s.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}});
 o.text=t;o.text.style={typeface:font,fontSize:size,color,bold,autoFit:'none'};
 boxes.push({slide:pres.slides.items.indexOf(s)+1,t,x,y,w,h,size});return o;
}
function slide(t,sub){
 const s=pres.slides.add();s.background.fill='#FFFFFF';
 text(s,t,64,48,1152,72,44,ink,true);
 text(s,sub,64,135,1152,78,28,gray);
 text(s,String(pres.slides.items.length).padStart(2,'0')+' / 09',1100,671,115,29,20,gray);
 return s;
}
function heading(s,t,x,y,w=1100){text(s,t,x,y,w,48,32,teal,true);}
function body(s,t,x,y,w=1100,h=100){text(s,t,x,y,w,h,28);}
const c=pres.slides.add();c.background.fill='#0D2B50';
text(c,'데이터 분석가\n채용 지원 포트폴리오',64,115,1135,185,58,'#FFFFFF',true);
text(c,'공개 데이터 기반 고객 행동과 재구매 분석',64,340,1120,60,32,'#DAE8F1');
text(c,'안성찬',64,492,450,65,44,'#FFFFFF',true);
text(c,'Data Analyst · SQL · Python',64,571,1090,50,32,'#DAE8F1');
text(c,'공개 데이터의 오프라인 분석과 후속 실험 제안',64,643,1100,35,24,'#DAE8F1');
let s=slide('공개 데이터 분석 사례 2개','각 사례의 문제, 관측 결과, 실행 제안과 한계를 함께 정리했습니다.');
heading(s,'01  고객 재구매 우선순위화',64,245);
body(s,'제한된 검토 자원에서 누구를 먼저 볼 것인가?\n공개 거래 데이터로 고객별 재구매 순위를 평가했습니다.',64,304);
heading(s,'02  세션 탐색 행동 분석',64,442);
body(s,'사용자는 상품을 얼마나 깊게 탐색하는가?\n세션별 클릭 분포를 분석하고 추가 검증 질문을 도출했습니다.',64,502);
s=slide('고객 재구매 분석의 데이터와 기준','UCI Online Retail · 영국 온라인 소매 거래 · 2010–2011년');
for(const [x,v,l] of [[64,'397,884','분석 거래 행'],[465,'4,338','고유 고객'],[866,'90일','재구매 관측 기간']]){
 text(s,v,x,242,340,68,48,teal,true);text(s,l,x,318,340,40,28);
}
heading(s,'정제 기준',64,402,260);
body(s,'취소 송장과 고객 ID 결측 행 제외\n수량 또는 단가가 0 이하인 행 제외',350,405,840,98);
heading(s,'분석 단위',64,543,260);
body(s,'고객별 최근성, 주문 수, 매출, 상품 다양성 등\n2011-09-08 기준 이후 90일 재구매 여부 평가',350,545,840,100);
s=slide('검토 고객 336명 중 재구매자 321명 포착','최종 평가 고객 3,357명 · 향후 90일 재구매율 57.0%');
const style={typeface:font,fontSize:25,fill:ink};
s.charts.add('bar',{position:{left:64,top:235,width:670,height:340},categories:['최근성 기준선','로지스틱 회귀'],series:[{name:'포착 고객 수',values:[265,321],fill:teal}],barOptions:{direction:'bar',grouping:'clustered'},hasLegend:false,xAxis:{textStyle:style},yAxis:{textStyle:style},dataLabels:{showValue:true,position:'outEnd',textStyle:{...style,bold:true}}});
heading(s,'상위 10% 정밀도',785,245,430);
body(s,'기준선  78.9%\n모델     95.5%',785,306,430,112);
heading(s,'ROC-AUC',785,437,430);
body(s,'기준선  0.687\n모델     0.735',785,493,430,103);
text(s,'56명 추가 포착은 오프라인 순위 성능이며, 캠페인의 증분 효과는 미검증입니다.',64,618,1120,42,24,gray);
s=slide('CRM 적용 전 필요한 검증','후속 실험 설계 제안 · 실제 메시지 발송이나 온라인 실험은 수행하지 않았습니다.');
const rows=[['01  후보 검토','점수와 구매 이력으로 검토 대상 선정'],['02  운영 조건','수신 동의, 재고, 마진, 접촉 빈도 확인'],['03  무작위 배정','후보군 안에서 처리군과 대조군 배정'],['04  효과 판단','증분 재구매율, 공헌이익, 수신거부율 측정']];
rows.forEach(([h,b],i)=>{heading(s,h,64,245+i*94,320);body(s,b,400,249+i*94,800,64);});
s=slide('세션 탐색 행동 분석의 데이터','UCI Clickstream Data for Online Shopping · 2008년 4–8월 · CC BY 4.0');
for(const [x,v,l] of [[64,'165,474','공개 클릭 이벤트'],[465,'24,026','세션'],[866,'6.89회','세션당 평균 클릭']]){
 text(s,v,x,245,350,68,48,teal,true);text(s,l,x,323,350,44,28);
}
heading(s,'집계 방식',64,422,270);body(s,'세션별 클릭 수를 탐색 깊이로 정의\n첫 클릭의 카테고리별 평균 클릭 수 비교',350,424,840,95);
heading(s,'해석 범위',64,549,270);body(s,'구매·매출·실험군·장기 사용자 ID가 없어\n전환율과 리텐션, 인과 효과는 측정할 수 없습니다.',350,550,840,105);
s=slide('7회 이상 탐색한 세션은 33.3%','세션별 클릭 수의 분포 · 전체 24,026개 세션');
s.charts.add('bar',{position:{left:64,top:237,width:680,height:350},categories:['1회','2–3회','4–6회','7회 이상'],series:[{name:'세션 수',values:[5042,5940,5032,8012],fill:teal}],barOptions:{direction:'bar',grouping:'clustered'},hasLegend:false,xAxis:{textStyle:style},yAxis:{textStyle:style},dataLabels:{showValue:true,position:'outEnd',textStyle:{...style,bold:true}}});
heading(s,'첫 카테고리별 평균',795,240,420);
body(s,'Trousers    7.91회\nSale           7.21회\nBlouses     5.99회\nSkirts         5.85회',795,307,420,225);
text(s,'짧은 탐색이 불만족을 뜻하는지, 긴 탐색이 관심 또는 마찰인지 추가 확인이 필요합니다.',64,617,1120,42,24,gray);
s=slide('탐색 행동의 후속 실험 질문','관측 결과를 가설로 연결하고, 결과 지표와 보호 지표를 함께 정의합니다.');
heading(s,'1회 탐색 21.0%',64,238,380);
body(s,'진입면의 상품 적합성에 문제가 있는가?\n구매·장바구니 전환과 오류율 확인',474,240,735,96);
heading(s,'카테고리별 차이',64,369,380);
body(s,'정렬·필터가 탐색 부담을 낮추는가?\n탐색 후 전환과 필터 사용률 확인',474,371,735,96);
heading(s,'7회 이상 33.3%',64,500,380);
body(s,'높은 관심인가, 원하는 상품을 못 찾는가?\n구매 여부, 반복 클릭, 페이지 성능 확인',474,502,735,96);
s=slide('공개 원천과 재현 자료','GitHub에서 분석 문서와 공개된 코드를 확인할 수 있습니다.');
heading(s,'github.com/RaphaelAhn/data-portfolio',64,235);
body(s,'재구매 분석: 코드, 의존성 목록, 결과 요약 공개\n클릭스트림: 사례 문서 공개, 분석 코드는 아직 미게시',64,296,1135,105);
heading(s,'공개 데이터 출처',64,432);
text(s,'UCI Online Retail · DOI 10.24432/C5BW33\nUCI Clickstream Data for Online Shopping · CC BY 4.0',64,493,1135,88,26);
text(s,'과거 공개 데이터 분석이며, 현재 특정 기업의 고객 행동이나 운영 성과를 대표하지 않습니다.',64,610,1135,48,24,gray);
const sources='https://doi.org/10.24432/C5BW33\nhttps://archive.ics.uci.edu/dataset/553/clickstream+data+for+online+shopping\nhttps://github.com/RaphaelAhn/data-portfolio';
for(const s of pres.slides.items)s.speakerNotes.textFrame.setText(sources+'\n공개 데이터 오프라인 분석. 실제 캠페인 효과 미검증.');
// Text frames must be in bounds and mutually nonoverlapping.
for(let i=0;i<boxes.length;i++){
 const a=boxes[i];if(a.x<0||a.y<0||a.x+a.w>1280||a.y+a.h>720)throw Error('Bounds '+a.t);
 for(const b of boxes.slice(i+1))if(a.slide===b.slide&&Math.min(a.x+a.w,b.x+b.w)>Math.max(a.x,b.x)&&Math.min(a.y+a.h,b.y+b.h)>Math.max(a.y,b.y))throw Error('Overlap '+a.t+' / '+b.t);
}
await fs.writeFile(base+'/private/text-geometry.json',JSON.stringify(boxes,null,2));
const candidate=base+'/private/candidate.pptx';
await(await PresentationFile.exportPptx(pres)).save(candidate);
const {finalizePresentation}=await import(pathToFileURL(skill+'/container_tools/artifact_tool_utils.mjs'));
await finalizePresentation({workspaceDir:base,candidatePath:candidate,finalPath:base+'/final/안성찬_데이터분석_포트폴리오_전면수정.pptx',pythonExecutable:'C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',explicitTotalSlideCount:9,requiredNativeChartOwnerSlides:[4,7],materializeLiteralChartWorkbooks:true,layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-heading-fit'],fontPolicy:{basis:'design',families:[font]},verifyArtifactToolImport:true,receiptPath:base+'/private/validation.json'});
const final=await PresentationFile.importPptx(await FileBlob.load(base+'/final/안성찬_데이터분석_포트폴리오_전면수정.pptx'));
for(let i=0;i<final.slides.items.length;i++){
 const img=await final.slides.items[i].export({format:'png',scale:1});
 await fs.writeFile(base+'/private/slide-'+(i+1)+'.png',new Uint8Array(await img.arrayBuffer()));
}
console.log('PASS: 9 slides; no text-frame overlaps; final export and all previews rendered.');

