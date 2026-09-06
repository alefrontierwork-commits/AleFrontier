const fs = require('fs');

let source = fs.readFileSync('C:\\Git_portfolio\\create_fraud_risk_portfolio.js', 'utf8');
const replacements = new Map([
  ["'Malgun Gothic'", "'Arial'"],
  ['이상거래 리스크 스코어링', 'Fraud Risk Scoring'],
  ['이상거래 리스크\\n스코어링', 'Fraud Risk\\nScoring'],
  ['제한된 검토 용량 안에서\\n우선 확인할 거래를 정하는 모델링 실험', 'Ranking transactions for\\nlimited review capacity'],
  ['시뮬레이션 거래 데이터', 'Simulated transaction data'],
  ['시간 분할 · 7일 레이블 지연', 'Time split · 7-day label delay'],
  ['최종 테스트 66,741건\\n이상거래 614건', 'Final test: 66,741 transactions\\n614 simulated anomalies'],
  ['실제 금융 운영 성과나 고객 행동을\\n의미하지 않습니다.', 'Not production performance or\\nreal customer behavior.'],
  ['하루 100건만 검토한다면, 무엇을 먼저 볼 것인가?', 'With capacity for 100 reviews a day, which transactions come first?'],
  ['목표는 모든 거래를 자동 판정하는 것이 아니라 검토 우선순위를 정하는 것입니다.', 'The goal is not to automatically decide every transaction, but to prioritize review.'],
  ['거래 발생', 'Transactions arrive'], ['리스크 점수화', 'Risk scoring'], ['상위 100건 검토', 'Review top 100'],
  ['거래별 이용 가능한\\n특징을 정리', 'Prepare available\\ntransaction features'],
  ['모델이 이상 가능성을\\n점수로 정렬', 'Rank transactions by\\nanomaly likelihood'],
  ['검토 인력이\\n우선 확인', 'Reviewers investigate\\nthe highest-priority cases'],
  ['의사결정 단위  =  “상위 100건”   ·   따라서 PR-AUC와 Precision@100·Recall@100을 함께 확인', 'Decision unit = top 100 reviews  ·  Evaluate PR-AUC, Precision@100, and Recall@100 together'],
  ['미래 정보를 쓰지 않도록 시간 순서로 검증했습니다', 'Validated in chronological order to avoid using future information'],
  ['학습과 최종 평가 사이에 7일 레이블 지연 구간을 두어, 누수 가능성을 낮췄습니다.', 'A 7-day label-delay gap separates training from final evaluation to reduce leakage risk.'],
  ['학습 데이터', 'Training data'], ['7일 레이블 지연', '7-day label delay'], ['최종 테스트', 'Final test'],
  ['과거 거래로 모델 학습', 'Train on past transactions'], ['학습·평가 구간 분리', 'Separate train and test periods'], ['66,741건 · 이상거래 614건', '66,741 transactions · 614 simulated anomalies'],
  ['검증 포인트', 'Validation checks'], ['시간 분할  ·  7일 지연  ·  누수 통제  ·  검토 용량 기반 지표', 'Time split  ·  7-day gap  ·  Leakage control  ·  Review-capacity metrics'],
  ['같은 검토 용량에서 HGB가 더 많은 이상거래를 포착했습니다', 'HGB captures more simulated anomalies at the same review capacity'],
  ['로지스틱 회귀를 기준선으로 두고 HistGradientBoosting(HGB)을 비교했습니다.', 'Compared HistGradientBoosting (HGB) against a Logistic Regression baseline.'],
  ['상위 100건 검토 기준', 'Top-100 review queue'], ['검토한 100건 중 이상거래 비율', 'Share of anomalies in the 100 reviewed cases'], ['전체 이상거래 중 상위 100건에 포함된 비율', 'Share of all anomalies included in the top 100'],
  ['50–99 금액대는 추가 점검이 필요한 취약 구간입니다', 'The 50–99 amount range is a priority segment for review'],
  ['일일 100건 검토 시뮬레이션의 세그먼트 분석 결과입니다. 실제 고객 행동으로 일반화하지 않습니다.', 'Segment analysis for the 100-review simulation; not generalizable to real customer behavior.'],
  ['50–99 금액 구간', 'Amount range: 50–99'], ['포착 94건', 'Captured: 94'], ['미포착 66건', 'Missed: 66'],
  ['무엇을 놓쳤나', 'What was missed'], ['상위 100건\\n검토 목록 밖에 남은\\n시뮬레이션 이상거래', 'Simulated anomalies\\nthat remained outside\\nthe top-100 review queue'],
  ['어떻게 해석할까', 'How to interpret it'], ['모델 도입 판단이 아니라\\n추가 특징·임계값 점검이\\n필요한 우선 구간', 'Not a deployment decision—\\na priority segment for feature\\nand threshold review'],
  ['검증한 범위와, 실제 적용 전 남은 검증을 구분했습니다', 'Separate what was validated from what remains before real deployment'],
  ['이 결과는 공개 시뮬레이션 데이터의 오프라인 프로토타입 결과입니다.', 'These are offline prototype results on public simulated data.'],
  ['이번 프로젝트에서 검증', 'Validated in this project'], ['실제 적용 전 추가 검증', 'Still needed before real deployment'],
  ['시간 분할과 7일 레이블 지연\\n누수 통제\\n기준선 대비 모델 성능\\n일 100건 검토 기준의 세그먼트 차이', 'Time split and 7-day label delay\\nLeakage control\\nPerformance vs. baseline\\nSegment differences at 100 reviews/day'],
  ['실제 고객·거래 대표성\\n손실 감소와 고객 경험\\n공정성·규제 적합성\\n온라인 서빙·모니터링 성능', 'Representativeness of real customers/transactions\\nLoss reduction and customer experience\\nFairness and regulatory suitability\\nOnline serving and monitoring performance'],
  ['다음 단계: 취약 구간의 특징 보강 → 재검증 → 운영 지표·공정성 검토', 'Next: enrich weak-segment features → revalidate → review operations and fairness'],
  ['공개 시뮬레이션 데이터 기반 · 오프라인 프로토타입', 'Public simulated data · Offline prototype'],
  ['이상거래_리스크_스코어링_포트폴리오_6p.pptx', 'Fraud_Risk_Scoring_Portfolio_6p_EN.pptx']
]);
for (const [from, to] of replacements) source = source.split(from).join(to);
fs.writeFileSync('C:\\Git_portfolio\\create_fraud_risk_portfolio_en.js', source, 'utf8');
