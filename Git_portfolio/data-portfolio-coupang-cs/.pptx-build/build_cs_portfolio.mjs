import fs from 'node:fs/promises';
import path from 'node:path';
import { Presentation, PresentationFile } from '@oai/artifact-tool';

const root = 'C:/Git_portfolio/data-portfolio-coupang-cs';
const out = path.join(root, 'deliverables', 'Counie_CS_Operations_Intelligence_Portfolio.pptx');
await fs.mkdir(path.dirname(out), {recursive:true});
const p = Presentation.create({slideSize:{width:1280,height:720}});
const font = 'Malgun Gothic';
const navy='#102A43', teal='#0F766E', mint='#CCFBF1', ink='#102A43', muted='#52616B', bg='#F8FAFC', white='#FFFFFF', coral='#E76F51';
function box(s,x,y,w,h,fill,rad=0){ const sh=s.shapes.add({geometry:rad?'roundRect':'rect',position:{left:x,top:y,width:w,height:h},fill,line:{fill:'none',width:0}}); return sh; }
function text(s,t,x,y,w,h,size=20,color=ink,bold=false,align='left'){const sh=s.shapes.add({geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}});sh.text=t;sh.text.style={typeface:font,fontSize:size,color,bold,autoFit:'shrinkText',paragraphFormat:{alignment:align}};return sh;}
function title(s,t,sub){text(s,t,66,46,1120,54,34,ink,true); if(sub) text(s,sub,68,108,1080,28,15,muted);}
function footer(s,n){text(s,'Synthetic-data portfolio | 2026.09',66,680,420,18,10,muted);text(s,String(n).padStart(2,'0'),1170,680,44,18,10,muted,false,'right');}
// 1
let s=p.slides.add();s.background.fill=navy; text(s,'Counie CS\n운영 인텔리전스',72,126,740,150,46,white,true);text(s,'SQL 기반 KPI 모니터링과 정책 근거형 AI 상담 지원 자동화',76,302,720,38,20,'#B8F3E6');box(s,820,112,310,340,teal,1);text(s,'624',858,164,230,72,64,white,true,'center');text(s,'가상 CS 티켓\n오프라인 분석',858,245,230,52,18,white,false,'center');text(s,'안성찬 | Coupang CS Specialist 지원',76,596,660,26,14,'#B8F3E6');
// 2
s=p.slides.add();s.background.fill=bg;title(s,'CS 운영에서 풀고자 한 문제','문의량만으로는 SLA 위험과 고위험 티켓의 우선순위를 판단하기 어려움');const qs=[['SLA 위험','미처리 티켓과 처리시간을 어떤 기준으로 우선 점검할 것인가'],['AI 검수','어떤 문의를 상담사 승인 또는 전문 검수로 보낼 것인가'],['운영 KPI','AI 품질을 처리시간·재문의율과 어떻게 함께 측정할 것인가']];qs.forEach((q,i)=>{box(s,70+i*385,190,340,260,white,1);text(s,String(i+1).padStart(2,'0'),94+i*385,218,60,36,18,teal,true);text(s,q[0],94+i*385,274,260,34,24,ink,true);text(s,q[1],94+i*385,326,270,86,16,muted);});footer(s,2);
// 3
s=p.slides.add();s.background.fill=white;title(s,'데이터 흐름과 운영 데이터마트','티켓·정책·AI 로그를 연결해 분석과 검수 근거를 남기는 구조');const flow=['티켓\n상담 이력','품질 검사\nPII 마스킹','KPI·이상\n징후 탐지','정책 검색\nAI 초안','상담사 승인\n전문 검수'];flow.forEach((v,i)=>{box(s,64+i*235,270,185,116,i===2?mint:'#EAF1F7',1);text(s,v,80+i*235,304,153,55,18,ink,true,'center');if(i<4) text(s,'›',250+i*235,305,35,45,32,teal,true,'center');});text(s,'fact_ticket  ·  fact_ai_assist  ·  dim_agent  ·  dim_policy_version',160,480,960,28,19,teal,true,'center');footer(s,3);
// 4
s=p.slides.add();s.background.fill=bg;title(s,'SQL 기반 운영 KPI와 이상 징후','최근 7일 평균 대비 티켓량이 25% 이상 증가한 날을 조사 후보로 표시');const stats=[['624','분석 티켓'],['57.8분','평균 처리 시간'],['16.3%','재문의율'],['159건','전문 검수 큐']];stats.forEach((v,i)=>{box(s,70+i*290,185,245,182,white,1);text(s,v[0],90+i*290,222,205,55,34,i===3?coral:teal,true,'center');text(s,v[1],90+i*290,298,205,28,16,muted,false,'center');});text(s,'2026-08-19, 2026-08-20: 티켓량 급증 후보 탐지',90,470,900,32,21,ink,true);text(s,'원인 확정이 아닌 운영 리더의 채널·유형·시간대 추가 점검을 위한 신호',90,516,900,28,16,muted);footer(s,4);
// 5
s=p.slides.add();s.background.fill=white;title(s,'정책 근거형 AI 지원과 사람 검수','자동 답변보다 정책 근거와 위험도에 따른 안전한 라우팅에 초점');const steps=[['PII 마스킹','이메일·전화번호 패턴 제거'],['정책 검색','유효기간·버전 기준 문서 연결'],['위험도 산정','재문의·미처리·고위험 키워드 반영'],['검수 라우팅','일반 승인 또는 전문 상담사 검수']];steps.forEach((v,i)=>{box(s,78,175+i*105,1030,80,i===3?'#FFF1ED':'#F0FDFA',1);text(s,String(i+1),102,199+i*105,36,28,18,i===3?coral:teal,true);text(s,v[0],168,193+i*105,245,28,20,ink,true);text(s,v[1],445,195+i*105,600,28,16,muted);});footer(s,5);
// 6
s=p.slides.add();s.background.fill=bg;title(s,'AI 품질을 CS KPI와 함께 측정','답변 정확도 하나로 자동화를 평가하지 않는 측정 체계');const rows=[['정책 검색 정답률','상담사 답변 탐색 시간'],['승인·수정·반려율','AI 초안 사용률'],['답변 보류 적절성','고위험 검수 누락률'],['응답 지연시간·추정 비용','SLA 내 처리율·티켓당 비용']];box(s,100,170,1080,70,navy,1);text(s,'AI 품질 지표',132,192,420,25,17,white,true);text(s,'CS 운영 지표',675,192,420,25,17,white,true);rows.forEach((r,i)=>{box(s,100,240+i*86,1080,86,i%2?'#FFFFFF':'#EEF6F6',0);text(s,r[0],132,267+i*86,420,25,18,ink,true);text(s,r[1],675,267+i*86,420,25,18,teal,true);});footer(s,6);
// 7
s=p.slides.add();s.background.fill=navy;title(s,'쿠팡 CS Specialist 직무와의 연결','SQL 분석, LLM 업무 적용, 운영 자동화 요구를 하나의 프로젝트에서 증명');const mapping=[['SQL 분석','티켓·AI 지원 데이터마트와 KPI·이상 징후 SQL'],['LLM 자동화','구조화된 분류 어댑터와 정책 근거 연결'],['RAG·Agent','정책 유효기간 기반 검색과 평가셋 설계'],['운영 효율화','고위험 티켓 검수 큐와 일일 운영 리포트']];mapping.forEach((m,i)=>{box(s,76,174+i*94,1120,70,'#173E5C',1);text(s,m[0],105,196+i*94,205,28,19,'#B8F3E6',true);text(s,m[1],345,197+i*94,760,26,16,white);});text(s,'한계: 가상 데이터 기반 오프라인 프로토타입이며 실제 고객·운영 성과를 주장하지 않음',76,608,1100,22,12,'#B8F3E6');
const candidate=path.join(root,'.pptx-build','candidate.pptx');await fs.mkdir(path.dirname(candidate),{recursive:true});await (await PresentationFile.exportPptx(p)).save(candidate);await fs.copyFile(candidate,out);console.log(out);
