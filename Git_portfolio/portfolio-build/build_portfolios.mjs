import fs from "node:fs/promises";
import { Presentation, PresentationFile } from "@oai/artifact-tool";

const OUT = "C:/Git_portfolio/deliverables";
const W = 1280, H = 720;
const ink = "#121826", muted = "#5D6573", panel = "#F2F4F7", rule = "#D7DCE3", accent = "#3D8DFF";

async function saveBlob(path, blob) {
  await fs.writeFile(path, new Uint8Array(await blob.arrayBuffer()));
}

function box(slide, x, y, w, h, fill = "none", stroke = "none", radius = undefined) {
  return slide.shapes.add({ geometry: radius ? "roundRect" : "rect", position: { left:x, top:y, width:w, height:h }, fill, line: { style:"solid", fill:stroke, width: stroke === "none" ? 0 : 1 }, ...(radius ? { borderRadius: "rounded-xl" } : {}) });
}
function text(slide, value, x, y, w, h, size=20, color=ink, bold=false, align="left") {
  const s = slide.shapes.add({ geometry:"textbox", position:{left:x,top:y,width:w,height:h}, fill:"none", line:{style:"solid",fill:"none",width:0} });
  s.text = value;
  s.text.style = { fontFace:"Arial", fontSize:size, color, bold, alignment:align, verticalAlignment:"top", margin:0 };
  return s;
}
function chrome(slide, section, num) {
  text(slide, section.toUpperCase(), 64, 38, 400, 20, 13, muted, true);
  box(slide, 64, 67, 1152, 1, rule);
  text(slide, String(num).padStart(2,"0"), 1160, 670, 56, 18, 12, muted, false, "right");
}
function title(slide, heading, sub, num) {
  chrome(slide, "CJ OLIVE YOUNG APPLICATION PORTFOLIO", num);
  text(slide, heading, 64, 110, 1050, 105, 48, ink, true);
  if (sub) text(slide, sub, 64, 230, 1000, 55, 22, muted);
}
function bullets(slide, items, x, y, w, size=21, gap=58) {
  items.forEach((item,i) => { text(slide, "•", x, y+i*gap, 20, 32, size, accent, true); text(slide, item, x+30, y+i*gap, w-30, 46, size, ink); });
}
function callout(slide, label, value, x, y, w) {
  box(slide, x,y,w,140,panel,"none",true);
  text(slide,label,x+24,y+22,w-48,25,15,muted,true);
  text(slide,value,x+24,y+58,w-48,55,29,ink,true);
}
function footer(slide) { text(slide, "개인 프로젝트 · 공개/시뮬레이션 데이터 기반 · 실제 운영 성과를 주장하지 않음", 64, 666, 850, 18, 11, muted); }

function dsDeck() {
  const p = Presentation.create({slideSize:{width:W,height:H}});
  let s=p.slides.add();
  text(s,"AN SEONGCHAN",64,56,500,30,16,muted,true);
  text(s,"Data Scientist\nPortfolio",64,155,780,150,60,ink,true);
  text(s,"CJ올리브영 · 광고/추천·고객 행동 데이터 문제에 적용 가능한\n문제정의–검증–해석 역량",64,340,820,64,25,muted);
  box(s,64,510,160,8,accent); text(s,"2026.09",64,548,160,30,16,muted,true);
  footer(s);

  s=p.slides.add(); title(s,"모델 성능보다 ‘검토 우선순위’가\n의사결정 단위가 되도록 설계했습니다.","이상거래 리스크 스코어링 · 오프라인 모델링 프로토타입",2);
  bullets(s,["모든 거래를 자동 판정하지 않고, 일일 100건 검토 대기열을 전제로 문제를 정의했습니다.","전체 분류 성능과 함께 상위 100건의 검토 효율을 별도 평가했습니다.","운영 성과가 아닌 공개 시뮬레이션 데이터 기반의 오프라인 검증 결과입니다."],64,330,1070,21,66); footer(s);

  s=p.slides.add(); title(s,"시간 순서와 레이블 지연을 반영해\n미래 정보 누수를 줄였습니다.","재현 가능한 검증 설계",3);
  const steps=["학습 구간","7일 레이블 지연","최종 테스트\n66,741건"];
  steps.forEach((v,i)=>{ const x=64+i*380; box(s,x,360,310,128,panel,"none",true); text(s,String(i+1).padStart(2,"0"),x+24,382,50,20,14,accent,true); text(s,v,x+24,418,260,52,25,ink,true); if(i<2) text(s,"→",x+322,405,45,36,28,muted,true,"center"); });
  text(s,"기준선: Logistic Regression  ·  비교 모델: HistGradientBoosting",64,555,920,30,20,muted); footer(s);

  s=p.slides.add(); title(s,"상위 100건에서 63.7%의 정밀도와\n72.6%의 재현율을 확인했습니다.","검토 용량을 기준으로 한 모델 평가",4);
  callout(s,"PR-AUC · HGB", "0.732",64,350,300); callout(s,"Precision@100", "63.7%",394,350,300); callout(s,"Recall@100", "72.6%",724,350,300);
  text(s,"비교 기준: Logistic Regression PR-AUC 0.555",64,540,700,28,19,muted); footer(s);

  s=p.slides.add(); title(s,"오류가 남는 구간을 찾아\n다음 실험의 우선순위까지 제시했습니다.","세그먼트 분석과 해석 범위",5);
  box(s,64,335,520,190,panel,"none",true); text(s,"50–99 금액 구간",88,362,350,26,18,muted,true); text(s,"160건 중 94건 포착 · 재현율 58.8%",88,410,460,44,25,ink,true);
  bullets(s,["상위 100건 밖에 남은 66건은 추가 특징 설계·임계값 점검의 우선 구간으로 해석했습니다.","추천/광고 모델에서도 ‘모델 점수 → 운영 가능한 후보군 → 오류 구간’으로 이어지는 검증 관점을 적용할 수 있습니다."],640,340,550,19,83); footer(s);

  s=p.slides.add(); title(s,"올리브영의 추천·광고 데이터 과제에\n적용할 수 있는 역량을 보여드립니다.","직무 연결과 포트폴리오 범위",6);
  const cols=[["문제 정의","비즈니스 제약을 평가 기준으로 전환"],["검증 설계","시간 분할·누수 방지·비교 모델"],["결과 해석","세그먼트별 오류를 다음 실험으로 연결"]];
  cols.forEach((c,i)=>{const x=64+i*380; box(s,x,355,340,180,panel,"none",true); text(s,c[0],x+24,385,290,28,23,ink,true); text(s,c[1],x+24,438,290,58,18,muted);});
  text(s,"GitHub: github.com/RaphaelAhn",64,585,500,26,17,muted,true); footer(s);
  return p;
}

function daeDeck() {
  const p = Presentation.create({slideSize:{width:W,height:H}});
  let s=p.slides.add(); text(s,"AN SEONGCHAN",64,56,500,30,16,muted,true); text(s,"Data Analytics\nEngineer Portfolio",64,155,880,150,60,ink,true); text(s,"CJ올리브영 · 데이터 통합·변환·지표 정합성을 위한\nSQL 중심 분석 자산",64,340,840,64,25,muted); box(s,64,510,160,8,accent); text(s,"2026.09",64,548,160,30,16,muted,true); footer(s);

  s=p.slides.add(); title(s,"클릭스트림을 세션 단위 데이터셋으로\n변환해 탐색 행동을 일관되게 정의했습니다.","공개 클릭스트림 기반 사용자 탐색 행동 분석",2);
  bullets(s,["165,474건의 이벤트를 세션 ID 기준으로 집계해 클릭 수와 최대 클릭 순서를 산출했습니다.","세션 탐색 깊이를 공통 지표로 정의하고, 카테고리·사진 위치별 차이를 비교했습니다.","구매·매출·개인 식별 정보가 없는 데이터의 해석 범위를 명시했습니다."],64,330,1080,21,66); footer(s);

  s=p.slides.add(); title(s,"SQL로 집계 정의를 남겨\n재사용 가능한 분석 로직의 기반을 만들었습니다.","세션 탐색 지표의 변환 흐름",3);
  const steps=["원천 이벤트\nclickstream","세션 집계\nSQL","탐색 깊이\n세그먼트"];
  steps.forEach((v,i)=>{const x=64+i*380; box(s,x,350,310,140,panel,"none",true);text(s,String(i+1).padStart(2,"0"),x+24,373,50,20,14,accent,true);text(s,v,x+24,410,250,55,25,ink,true);if(i<2)text(s,"→",x+322,403,45,36,28,muted,true,"center");});
  text(s,"동일 집계는 JavaScript 분석 코드와 SQL 예시로 각각 남겼습니다.",64,555,950,28,20,muted); footer(s);

  s=p.slides.add(); title(s,"분석 결과는 ‘보기 좋은 차트’가 아니라\n정의·집계·한계가 함께 있는 데이터 자산입니다.","지표 표준화 관점",4);
  const cols=[["지표 정의","클릭 수·최대 순서·세션 구간을 명시"],["비교 기준","카테고리·첫 클릭 위치로 동일 기준 비교"],["해석 경계","전환·매출·개인 행동으로 확대 해석하지 않음"]];
  cols.forEach((c,i)=>{const x=64+i*380;box(s,x,350,340,185,panel,"none",true);text(s,c[0],x+24,380,290,28,22,ink,true);text(s,c[1],x+24,430,290,66,18,muted);});footer(s);

  s=p.slides.add(); title(s,"Analytics Engineer 역할로 확장할 때는\n품질 검증과 제공 구조를 다음 단계로 둡니다.","현재 자산에서의 확장 설계",5);
  bullets(s,["데이터 품질: 세션 ID 결측, 클릭 순서 역전, 행 수 변동을 자동 검증 대상으로 정의", "변환 모델: 원천 이벤트 → 세션 집계 → 지표 마트를 계층화하고 단일 산출 로직 관리", "서빙/운영: BI용 데이터 소스와 지표 가이드를 제공하고 신선도·재처리 기준을 명시"],64,330,1080,21,66); footer(s);

  s=p.slides.add(); title(s,"복잡한 원천 데이터를 이해 가능한 지표로\n바꾸는 출발점이 있습니다.","직무 연결과 포트폴리오 범위",6);
  const closingCols=[["SQL 기반 변환","세션 단위 집계와 세그먼트 정의"],["데이터 문서화","질문·방법·출력·한계를 README에 명시"],["다음 검증","파이프라인·클라우드·실시간은 향후 구현"]];
  closingCols.forEach((c,i)=>{const x=64+i*380;box(s,x,355,340,180,panel,"none",true);text(s,c[0],x+24,385,290,28,23,ink,true);text(s,c[1],x+24,438,290,58,18,muted);});text(s,"GitHub: github.com/RaphaelAhn",64,585,500,26,17,muted,true);footer(s);
  return p;
}

async function writeDeck(name, presentation) {
  await fs.mkdir(OUT,{recursive:true});
  const dir=`${OUT}/${name}-preview`; await fs.mkdir(dir,{recursive:true});
  for (const [i,slide] of presentation.slides.items.entries()) await saveBlob(`${dir}/slide-${i+1}.png`, await presentation.export({slide,format:"png",scale:1}));
  await saveBlob(`${dir}/montage.webp`, await presentation.export({format:"webp",montage:true,scale:1}));
  const file=await PresentationFile.exportPptx(presentation); await file.save(`${OUT}/${name}.pptx`);
}

await writeDeck("CJ올리브영_Data_Scientist_지원용_포트폴리오",dsDeck());
await writeDeck("CJ올리브영_Data_Analytics_Engineer_지원용_포트폴리오",daeDeck());
