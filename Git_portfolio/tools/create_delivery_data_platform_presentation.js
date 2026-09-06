const pptxgen = require('C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/pptxgenjs');
const path = require('path');

const pptx = new pptxgen();
pptx.layout = 'LAYOUT_WIDE';
pptx.author = 'Ahn Seongchan';
pptx.company = 'Portfolio';
pptx.subject = 'Delivery data platform portfolio';
pptx.title = '딜리버리 데이터 플랫폼';
pptx.lang = 'ko-KR';
pptx.theme = { headFontFace: '맑은 고딕', bodyFontFace: '맑은 고딕', lang: 'ko-KR' };
pptx.defineLayout({ name: 'CUSTOM_WIDE', width: 13.333, height: 7.5 });
pptx.layout = 'CUSTOM_WIDE';

const C = { ink: '102A35', teal: '0B7A75', aqua: '28C7B7', orange: 'F4A261', paper: 'F7FAFA', slate: '465963', line: 'D7E4E3', white: 'FFFFFF', green: '8ED1C7', dark: '07232C' };
const W = 13.333, H = 7.5;
const shadow = () => ({ type: 'outer', color: '22313A', opacity: 0.13, blur: 2, angle: 45, offset: 1 });
function rect(s, x, y, w, h, fill, radius = false, line = fill) {
  s.addShape(radius ? pptx.ShapeType.roundRect : pptx.ShapeType.rect, { x, y, w, h, rectRadius: radius ? 0.08 : undefined, fill: { color: fill }, line: { color: line, transparency: line === fill ? 100 : 0 }, shadow: radius ? shadow() : undefined });
}
function text(s, t, x, y, w, h, opt = {}) {
  s.addText(t, { x, y, w, h, fontFace: opt.fontFace || '맑은 고딕', fontSize: opt.fontSize || 16, color: opt.color || C.ink, bold: opt.bold || false, margin: opt.margin ?? 0, breakLine: false, valign: opt.valign || 'mid', align: opt.align || 'left', fit: 'shrink', paraSpaceAfterPt: 0, ...opt });
}
function title(s, kicker, heading, sub) {
  text(s, kicker.toUpperCase(), 0.65, 0.48, 4, 0.22, { fontSize: 9, bold: true, color: C.teal, charSpacing: 1.2 });
  text(s, heading, 0.65, 0.78, 12, 0.5, { fontSize: 28, bold: true, color: C.ink });
  if (sub) text(s, sub, 0.65, 1.33, 12, 0.34, { fontSize: 12, color: C.slate });
}
function footer(s, n) {
  text(s, 'Delivery Data Platform · Synthetic-data local prototype', 0.65, 7.08, 7, 0.16, { fontSize: 8, color: C.slate });
  text(s, String(n).padStart(2, '0'), 12.15, 7.04, 0.5, 0.2, { fontSize: 9, color: C.teal, bold: true, align: 'right' });
}
function tag(s, label, x, y, w, color = C.teal) { rect(s, x, y, w, 0.29, color, true); text(s, label, x, y + 0.01, w, 0.19, { fontSize: 9, bold: true, color: C.white, align: 'center' }); }
function card(s, x, y, w, h, head, body, accent = C.teal) {
  rect(s, x, y, w, h, C.white, true, C.line);
  s.addShape(pptx.ShapeType.rect, { x, y, w: 0.06, h, fill: { color: accent }, line: { color: accent } });
  text(s, head, x + 0.23, y + 0.19, w - 0.42, 0.3, { fontSize: 15, bold: true });
  text(s, body, x + 0.23, y + 0.58, w - 0.42, h - 0.72, { fontSize: 11.5, color: C.slate, valign: 'top', breakLine: false });
}
function resultCard(s, x, y, w, h, head, body, accent = C.teal) {
  rect(s, x, y, w, h, C.white, true, C.line);
  s.addShape(pptx.ShapeType.rect, { x, y, w: 0.06, h, fill: { color: accent }, line: { color: accent } });
  text(s, head, x + 0.24, y + 0.15, w - 0.46, 0.25, { fontSize: 14, bold: true });
  text(s, body, x + 0.24, y + 0.53, w - 0.46, h - 0.62, { fontSize: 9.5, color: C.slate, valign: 'top' });
}

// 1 Cover
{
  const s = pptx.addSlide(); s.background = { color: C.dark };
  tag(s, 'DATA ENGINEERING PORTFOLIO', 0.72, 0.7, 2.42, C.teal);
  text(s, '딜리버리 데이터 플랫폼', 0.72, 1.45, 8.7, 0.72, { fontSize: 36, bold: true, color: C.white });
  text(s, '배차 품질·실험 분석을 위한\n이벤트 처리 및 운영 설계', 0.72, 2.42, 7.4, 0.95, { fontSize: 22, color: 'D8F2EF', bold: false, valign: 'top' });
  text(s, '합성 데이터 기반 로컬 프로토타입 · 실제 서비스 운영 성과를 주장하지 않음', 0.72, 3.67, 7.6, 0.3, { fontSize: 11, color: 'A9C7C7' });
  text(s, 'DELIVERY DATA', 9.12, 1.35, 3.2, 0.24, { fontSize: 10, bold: true, color: C.aqua, charSpacing: 1.2, align: 'center' });
  [['EVENT', '주문·배차·완료'], ['QUALITY', '정합성·재처리'], ['DECISION', '운영·실험 분석']].forEach((v, i) => {
    const y = 1.86 + i * 1.1;
    rect(s, 9.05, y, 3.35, 0.8, i === 2 ? '123943' : '0C3843', true, i === 2 ? '123943' : '0C3843');
    text(s, v[0], 9.32, y + 0.17, 1.08, 0.2, { fontSize: 11, bold: true, color: i === 2 ? C.orange : C.aqua });
    text(s, v[1], 10.48, y + 0.16, 1.65, 0.22, { fontSize: 11, color: C.white, align: 'right' });
  });
  text(s, 'Ahn Seongchan  |  GitHub: RaphaelAhn/data-portfolio', 0.72, 6.68, 7.7, 0.25, { fontSize: 10, color: 'BFD8D7' });
}

// 2 Problem
{
  const s = pptx.addSlide(); s.background = { color: C.paper }; title(s, '01 · Problem', '배달 데이터의 어려움은 “속도”보다 정합성입니다.', '분산된 이벤트가 늦거나 중복되어도, 의사결정 지표는 하나여야 합니다.');
  const items = [
    ['주문', '생성·취소 상태가 여러 시스템에서 변경'], ['배차', '재배차·수락·실패가 시간차를 두고 발생'], ['라이더', '위치·가용 상태가 고빈도로 유입'], ['완료', '실제 소요 시간과 ETA 비교의 기준점']
  ];
  items.forEach((v,i) => { const x=0.68+i*3.13; rect(s,x,2.15,2.72,2.6,C.white,true,C.line); text(s,String(i+1).padStart(2,'0'),x+0.22,2.38,0.45,0.32,{fontSize:16,bold:true,color:C.orange}); text(s,v[0],x+0.22,2.92,2.1,0.32,{fontSize:19,bold:true}); text(s,v[1],x+0.22,3.45,2.12,0.7,{fontSize:11.5,color:C.slate,valign:'top'}); });
  text(s, '핵심 질문', 0.72, 5.38, 1.2, 0.24, {fontSize:11,bold:true,color:C.teal});
  text(s, '“중복·지연·역순 이벤트가 발생해도 배차 성공률, ETA 오차, 취소율을 신뢰할 수 있게 만들려면?”', 0.72, 5.72, 11.7, 0.46, {fontSize:19,bold:true,color:C.ink}); footer(s,2);
}

// 3 Architecture
{
  const s = pptx.addSlide(); s.background = { color: C.white }; title(s, '02 · Architecture', '실시간 운영과 배치 분석을 한 흐름으로 연결', '원천 이벤트는 보존하고, 소비 목적에 따라 속도와 정합성의 경계를 나눕니다.');
  const nodes = [
    ['Order / Dispatch\nRider / Delivery', 0.7, 2.2, C.dark], ['Kafka\nTopics', 3.35, 2.2, C.teal], ['Spark\nStreaming', 5.95, 2.2, C.teal], ['Clean /\nConformed', 8.55, 2.2, C.dark], ['Marts', 11.15, 2.2, C.orange]
  ];
  nodes.forEach((n,i)=>{ rect(s,n[1],n[2],1.5,0.95,n[3],true); text(s,n[0],n[1],n[2]+0.16,1.5,0.55,{fontSize:13,bold:true,color:C.white,align:'center',valign:'mid'}); if(i<nodes.length-1) s.addShape(pptx.ShapeType.chevron,{x:n[1]+1.72,y:2.47,w:0.42,h:0.38,fill:{color:C.green},line:{color:C.green}}); });
  s.addShape(pptx.ShapeType.downArrow,{x:6.35,y:3.12,w:0.7,h:0.98,fill:{color:C.teal},line:{color:C.teal}});
  s.addShape(pptx.ShapeType.downArrow,{x:11.55,y:3.12,w:0.7,h:0.98,fill:{color:C.orange},line:{color:C.orange}});
  card(s,5.1,4.1,3.2,1.34,'운영 모니터링','Spark Streaming의 처리 지연·consumer lag·실패/재시도 확인',C.teal);
  card(s,9.9,4.1,3.2,1.34,'분석·실험 소비','Marts 기반 일별·지역·실험군 배차 품질과 결과 분석',C.orange);
  text(s, '설계 범위: Kafka · Spark Structured Streaming · Airflow · Trino / StarRocks', 0.72, 6.4, 10.6, 0.25, {fontSize:11,color:C.slate}); footer(s,3);
}

// 4 Contract
{
  const s = pptx.addSlide(); s.background = { color: C.paper }; title(s,'03 · Data Contract','이벤트 계약이 데이터 품질의 첫 번째 방어선', '발생 시각과 수집 시각을 분리하고, 주문을 중심으로 모든 이벤트를 추적합니다.');
  const rows=[['event_id','불변 이벤트 식별자','중복 적재 방지'],['order_id','주문의 공통 키','배차·완료 이벤트 연결'],['event_time','실제 발생 시각','지표·순서 판단 기준'],['ingested_at','플랫폼 수집 시각','지연 도착 감시·재처리 범위'],['experiment_variant','실험군/대조군','정책 효과 분석의 기준']];
  rect(s,0.7,2.05,11.95,0.42,C.dark,false); ['필드','의미','사용 목적'].forEach((h,i)=>text(s,h,[0.92,3.55,7.0][i],2.13,[2.2,3.2,4.8][i],0.2,{fontSize:11,bold:true,color:C.white}));
  rows.forEach((r,i)=>{ const y=2.47+i*0.64; rect(s,0.7,y,11.95,0.63,i%2?'F1F6F5':'FFFFFF',false); text(s,r[0],0.92,y+0.16,2.25,0.22,{fontSize:12,bold:true,color:C.teal}); text(s,r[1],3.55,y+0.16,3.2,0.22,{fontSize:12}); text(s,r[2],7.0,y+0.16,4.8,0.22,{fontSize:12,color:C.slate}); });
  text(s,'운영 원칙: “수집 순서”가 아닌 event time을 중심으로 데이터 모델과 지표를 계산',0.72,5.95,11.5,0.34,{fontSize:15,bold:true,color:C.ink}); footer(s,4);
}

// 5 Quality
{
  const s = pptx.addSlide(); s.background = { color: C.white }; title(s,'04 · Reliability','품질 검사 → 영향 범위 추정 → 결정론적 재처리', '지표가 바뀌었을 때도 원인을 추적하고, 필요한 파티션만 다시 계산합니다.');
  const steps=[['01','Detect','중복률 · orphan event · 신선도 · 범위 오류'],['02','Scope','order_id와 주문일·지역·실험군 영향 범위 식별'],['03','Reprocess','영향 주문 및 파티션 재계산'],['04','Explain','전후 지표 차이와 변경 시각을 운영 로그에 기록']];
  steps.forEach((v,i)=>{const x=0.75+i*3.12; rect(s,x,2.25,2.55,2.52,i===3?C.dark:C.paper,true,i===3?C.dark:C.line); text(s,v[0],x+0.23,2.5,0.45,0.26,{fontSize:15,bold:true,color:i===3?C.aqua:C.orange}); text(s,v[1],x+0.23,3.04,1.75,0.3,{fontSize:16,bold:true,color:i===3?C.white:C.ink}); text(s,v[2],x+0.23,3.63,2.05,0.78,{fontSize:11,color:i===3?'D8F2EF':C.slate,valign:'top'}); if(i<3)s.addShape(pptx.ShapeType.chevron,{x:x+2.45,y:3.12,w:0.8,h:0.34,fill:{color:C.green},line:{color:C.green}});});
  tag(s,'RUNBOOK',0.75,5.55,0.82,C.orange); text(s,'대시보드 수치를 조용히 덮어쓰지 않고, 품질·신선도 상태를 함께 노출하는 것을 원칙으로 설계했습니다.',1.75,5.52,10.3,0.35,{fontSize:14,bold:true}); footer(s,5);
}

// 6 Experiment
{
  const s=pptx.addSlide(); s.background={color:C.paper}; title(s,'05 · Experiment Data','A/B 테스트 결과는 “배정”과 “실제 노출”을 분리해 해석', '배차 정책에서는 고객 속도뿐 아니라 라이더 안전·가동률을 가드레일로 함께 확인합니다.');
  const blocks=[['배정','order_id\nexperiment_id\nvariant\nassigned_at'],['노출','order_id\npolicy_version\nexposed_at'],['결과','dispatch result\ncompleted_at\nETA error'],['가드레일','region / 시간대\n취소율 · 가동률']];
  blocks.forEach((b,i)=>{const x=0.7+i*3.15; rect(s,x,2.25,2.55,1.8,i===1?C.teal:C.white,true,i===1?C.teal:C.line); text(s,b[0],x+0.22,2.54,2.05,0.28,{fontSize:16,bold:true,color:i===1?C.white:C.ink}); text(s,b[1],x+0.22,3.05,2.0,0.68,{fontSize:11.5,color:i===1?'D8F2EF':C.slate,valign:'top'}); if(i<3)s.addShape(pptx.ShapeType.chevron,{x:x+2.45,y:2.93,w:0.8,h:0.38,fill:{color:C.orange},line:{color:C.orange}});});
  rect(s,0.7,4.68,11.95,1.05,C.dark,true); text(s,'분석 전 안전장치',0.95,4.92,1.5,0.22,{fontSize:13,bold:true,color:C.aqua}); text(s,'실험 기간 확인  ·  미노출 주문 분리  ·  SRM 조사  ·  지역·시간대 구성 차이 확인  ·  가드레일 동시 평가',2.45,4.89,9.55,0.28,{fontSize:13,color:C.white}); footer(s,6);
}

// 7 Implementation
{
  const s=pptx.addSlide(); s.background={color:C.white}; title(s,'06 · Demonstrable Artifact','문서가 아니라, 실행 가능한 최소 검증 흐름으로 구성', '외부 패키지 없이 합성 이벤트를 생성하고 데이터 계약 규칙을 검사합니다.');
  const code=['python src/generate_demo_events.py --output data/demo/delivery_events.jsonl','python src/validate_events.py --input data/demo/delivery_events.jsonl'];
  rect(s,0.72,2.05,7.2,2.45,C.dark,true); text(s,'LOCAL DEMO',1.02,2.35,1.4,0.18,{fontSize:10,bold:true,color:C.aqua,charSpacing:1.1}); code.forEach((c,i)=>text(s,c,1.02,2.93+i*0.66,6.5,0.38,{fontFace:'Consolas',fontSize:10.5,color:'E4F6F4',valign:'top'}));
  text(s,'실행',7.78,3.45,0.32,0.16,{fontSize:9,bold:true,color:C.teal,align:'center'});
  s.addShape(pptx.ShapeType.chevron,{x:7.78,y:3.7,w:0.31,h:0.34,fill:{color:C.teal},line:{color:C.teal}});
  s.addShape(pptx.ShapeType.rect,{x:8.04,y:2.05,w:0.07,h:3.26,fill:{color:C.teal},line:{color:C.teal}});
  text(s,'실행 결과 · 생성 → 검증 → 확장',8.25,1.68,3.95,0.24,{fontSize:12,bold:true,color:C.teal,align:'left'});
  resultCard(s,8.25,2.05,3.95,1.0,'생성','합성 주문·배차·완료 이벤트 6건 생성',C.teal);
  resultCard(s,8.25,3.18,3.95,1.0,'검증','중복·참조·시간 순서·실험군 규칙 확인',C.orange);
  resultCard(s,8.25,4.31,3.95,1.0,'확장','Airflow DAG · dbt 테스트 · Kafka/Spark 통합',C.dark);
  rect(s,0.72,5.58,7.2,0.52,'EAF5F3',true,'EAF5F3');
  text(s,'검증 결과',0.98,5.73,0.9,0.16,{fontSize:10,bold:true,color:C.teal});
  text(s,'6 events · 2 orders · Validation passed',2.02,5.70,5.38,0.2,{fontSize:13,bold:true,color:C.ink}); footer(s,7);
}

// 8 closing
{
  const s=pptx.addSlide(); s.background={color:C.dark}; tag(s,'PORTFOLIO TAKEAWAY',0.72,0.72,2.2,C.teal); text(s,'신뢰할 수 있는 데이터는\n배차 정책의 기반입니다.',0.72,1.52,8.0,1.35,{fontSize:34,bold:true,color:C.white,valign:'top'}); text(s,'이 사례가 보여 주는 역량',0.72,3.35,2.5,0.25,{fontSize:13,bold:true,color:C.aqua}); const vals=[['Event modeling','주문 중심 키 · 시간 기준 설계'],['Reliability','품질 검사 · 지연 이벤트 · 재처리'],['Analytics enablement','운영 마트 · A/B 테스트 분석 환경']]; vals.forEach((v,i)=>{const x=0.72+i*4.1; rect(s,x,3.85,3.65,1.3,'123943',true,'123943'); text(s,v[0],x+0.22,4.12,3.1,0.25,{fontSize:15,bold:true,color:C.white}); text(s,v[1],x+0.22,4.62,3.05,0.25,{fontSize:11.5,color:'D8F2EF'});}); text(s,'GitHub 프로젝트  ·  RaphaelAhn/data-portfolio',0.72,6.58,6.4,0.24,{fontSize:11,bold:true,color:'D8F2EF'}); text(s,'Delivery Data Platform',10.5,6.55,2.05,0.25,{fontSize:10,bold:true,color:C.aqua,align:'right'});
}

pptx.writeFile({ fileName: path.resolve(process.argv[2] || 'deliverables/딜리버리_데이터플랫폼_포트폴리오_v3.pptx') });
