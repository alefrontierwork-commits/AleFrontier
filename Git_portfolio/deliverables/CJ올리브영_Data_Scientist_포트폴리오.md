# CJ올리브영 Data Scientist 포트폴리오

## 안성찬

**사용자 행동을 구조화하고, 검증 가능한 데이터 모델과 의사결정 기준으로 바꾸는 지원자**

[GitHub Portfolio](https://github.com/RaphaelAhn/data-portfolio) · as_j560@naver.com

---

## 1. 포트폴리오 개요

이 포트폴리오는 실제 CJ올리브영 데이터나 운영 성과를 다루지 않음. 공개 데이터와 합성 데이터로 다음 세 가지 역량을 증명하고자 하였음.

1. 커머스 원천 데이터를 일관된 지표와 분석 모델로 변환하였음.
2. 이벤트와 거래 기록을 고객·세션 단위 특징으로 바꾸고 의사결정 문제를 정의하였음.
3. 성능 수치보다 먼저 시간 누수, 데이터 범위, 품질 테스트와 재현 가능성을 검토하였음.

### 대표 프로젝트

| 우선순위 | 프로젝트 | 보여주는 역량 | 현재 상태 |
| --- | --- | --- | --- |
| 1 | Commerce Analytics Engineering Lab | 커머스 데이터 모델링·지표 정의·품질 검증 | 실행·검증 완료 |
| 2 | Public Clickstream Behavior Analysis | 이벤트 로그의 세션 특징화·해석 범위 통제 | 핵심 집계 재현, 첫 카테고리 SQL 수정 필요 |
| 3 | Customer Repurchase Prediction | 고객 특징 설계·Top-K 의사결정·시간 검증 | 코드 재현, 시간 누수 제거 후 성능 재산출 필요 |

---

## 2. Project 1 — Commerce Analytics Engineering Lab

### 한 문장 요약

합성 주문·결제·환불·상품·고객·재고 데이터를 일관된 분석 모델과 커머스 KPI로 통합하고, 47개 데이터 테스트와 재실행 일관성 검증을 구현하였음.

### 문제

커머스에서는 주문 완료 여부, 결제 최신 상태, 부분 환불과 늦게 도착한 변경 데이터 때문에 같은 매출이 서로 다르게 계산될 수 있음. 따라서 모델을 만들기 전에 다음 기준을 고정하였음.

- 주문 한 건을 어떤 상태 이력으로 확정할지 정의하였음.
- 완료 결제와 완료 환불을 어떤 키로 연결할지 정의하였음.
- 부분 환불이 주문일 기준 과거 순매출에 어떻게 반영되는지 정의하였음.
- 재고 이벤트의 중복과 잘못된 상품 참조를 어떻게 탐지할지 정의하였음.

### 데이터와 모델 구조

```text
7 synthetic CSV seeds
        ↓
staging: type/status normalization and latest-record selection
        ↓
intermediate: order totals, payment-refund reconciliation, inventory movement
        ↓
marts: order facts, dimensions, daily KPI, inventory health
```

- `fct_orders`는 주문 1건을 한 행으로 정의하였음.
- `fct_order_items`는 주문상품 1건을 한 행으로 정의하였음.
- `mart_daily_commerce_kpi`는 주문일 1일을 한 행으로 정의하였음.
- `mart_inventory_health`는 상품 1개를 한 행으로 정의하였음.

### 핵심 지표

| 지표 | 정의 | 주의 조건 |
| --- | --- | --- |
| Gross merchandise value | 완료 주문의 `수량 × 표시 가격` 합계로 정의하였음 | 취소 주문을 제외하였음 |
| Completed payment amount | 최신 상태가 `completed`인 결제 금액으로 정의하였음 | 요청·취소 결제를 제외하였음 |
| Net revenue | 완료 결제 금액에서 완료 환불 금액을 차감하였음 | 부분 환불과 늦게 도착한 환불을 포함하였음 |
| Average order value | 순매출을 완료 주문 수로 나누었음 | 분모가 0이면 `null`로 처리하였음 |

### 검증

- 기본 키의 결측과 중복을 검사하였음.
- 주문상품·결제·환불·재고의 참조 무결성을 검사하였음.
- 주문·결제·환불 상태와 재고 사유의 허용값을 검사하였음.
- 주문상품 합계와 주문 fact 금액을 대사하였음.
- 결제 완료 금액과 주문상품 순금액을 대사하였음.
- 늦게 도착한 환불 `R102`가 주문 `O105`의 과거 순매출을 35,000에서 30,000으로 재산출하는지 검사하였음.
- `dbt build` 두 번에서 각각 `PASS=71, WARN=0, ERROR=0, SKIP=0`을 확인하였음.
- 두 실행의 5개 핵심 mart 행 수와 SHA-256 해시가 모두 일치함을 확인하였음.

### 의사결정에 주는 의미

데이터 사용자가 매번 주문·환불 조건을 다시 해석하지 않도록 공통 fact와 KPI mart를 제공하는 구조를 만들었음. 단순 SQL 작성이 아니라 지표의 포함·제외 조건, 늦은 데이터의 재처리 방식과 실패를 탐지하는 테스트까지 하나의 분석 계약으로 묶었음.

### 한계

- 실제 트래픽이나 운영 데이터가 아닌 소규모 합성 데이터로 구현하였음.
- CDC, Kafka, Flink, API 서빙과 클라우드 배포를 구현하지 않았음.
- 실제 데이터 신선도 SLA나 비용 절감 효과를 측정하지 않았음.
- 상품 유효 기간 컬럼은 포함하였지만 완전한 SCD Type 2 로직은 구현하지 않았음.

### 증거

- [Source code and README](https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/commerce-analytics-engineering-lab)
- 실행 명령: `python scripts/verify_idempotency.py`

---

## 3. Project 2 — Public Clickstream Behavior Analysis

### 한 문장 요약

공개 의류 쇼핑몰 클릭 이벤트 165,474건을 24,026개 세션으로 집계해 사용자의 상품 탐색 깊이를 기술 통계로 분석하였음.

### 문제와 분석 단위

원본 데이터는 클릭 한 번당 한 행이므로 사용자 방문을 설명하려면 이벤트를 세션 단위로 변환해야 함. 세션 ID별 클릭 수와 최대 클릭 순서를 집계해 한 번의 방문에서 발생한 탐색 깊이를 정의하였음.

### 확인한 사실

- 전체 클릭 이벤트 165,474건을 분석하였음.
- 전체 세션 24,026개를 확인하였음.
- 세션당 평균 클릭 수 6.89회를 확인하였음.
- 7회 이상 클릭한 세션 8,012개를 확인하였음.
- 원본에 구매 결과, 매출, 장기 사용자 ID와 추천 노출 정보가 없음을 확인하였음.

### 해석

클릭 수가 많다는 사실은 더 깊게 탐색했다는 의미이지만 만족도나 구매 가능성이 높다는 의미로 단정할 수 없음. 상품을 찾기 어려워 클릭이 늘었을 가능성도 있으므로 구매·장바구니·이탈 결과가 추가되어야 행동의 좋고 나쁨을 판단할 수 있음.

### 코드 리뷰에서 발견한 문제

SQL이 첫 카테고리를 `MIN(main_category)`로 계산하고 있었음. 이 로직은 시간상 첫 클릭이 아니라 가장 작은 카테고리 코드를 선택함. 실제 데이터 대조 결과 24,026개 세션 중 5,422개에서 최소 코드와 실제 첫 클릭 카테고리가 달랐음.

```sql
-- incorrect: chooses the smallest category code
min(main_category)

-- correction principle: chooses the category at the earliest click
arg_min(main_category, click_order)
```

따라서 첫 카테고리별 평균 탐색 깊이는 수정 전 결과를 제출 성과로 사용하지 않음. 세션 수와 전체 탐색 깊이처럼 오류의 영향을 받지 않는 집계만 현재 확인된 결과로 제시하였음.

### 다음 실험 설계

추천·개인화 문제로 확장하려면 추천 후보, 노출 위치, 모델 버전, 클릭·장바구니·구매 결과와 장기 사용자 ID가 필요함. 이후에는 Recall@K·NDCG@K로 오프라인 순위를 확인하고, 무작위 실험으로 구매 전환과 가드레일 지표를 검증해야 함.

### 증거

- [Project README](https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/clickstream-behavior-analysis)
- [UCI Clickstream Data for Online Shopping](https://archive.ics.uci.edu/dataset/553/clickstream%2Bdata%2Bfor%2Bonline%2Bshopping)

---

## 4. Project 3 — Customer Repurchase Prediction and CRM Prioritization

### 한 문장 요약

공개 커머스 거래 기록을 고객 단위 특징으로 변환하고, 90일 안에 다시 구매할 가능성이 높은 고객을 제한된 CRM 검토 용량 안에서 우선순위화하는 프로토타입을 구현하였음.

### 문제 정의

- 예측 단위를 고객 ID 한 명으로 정의하였음.
- 예측 목표를 관찰 시점 이후 90일 안의 재구매 여부로 정의하였음.
- 최근 구매일, 주문 빈도, 구매 금액, 평균 주문금액, 상품 다양성과 과거 구매 이력을 특징으로 사용하였음.
- 실제 연락 가능 인원을 반영해 점수 상위 10%를 검토 대상으로 정의하였음.
- 단순 기준선으로 최근 구매일이 가까운 고객부터 정렬하는 규칙을 사용하였음.

### 데이터

- UCI Online Retail 원본 거래 상품 행 541,909건을 사용하였음.
- 취소 주문, 고객 ID 누락, 0 이하 수량과 단가를 제거해 397,884건을 구성하였음.
- 고유 고객 4,338명을 확인하였음.
- 앱 클릭, 캠페인 노출, 수신 동의, 오프라인 매장 활동, 마진과 재고 정보가 없음을 명시하였음.

### 평가 지표를 선택한 이유

- ROC-AUC로 전체 고객의 순위 구분력을 확인하도록 설계하였음.
- Precision@Top 10%로 검토 명단 중 실제 미래 재구매 고객의 비율을 확인하도록 설계하였음.
- Recall@Top 10%로 전체 미래 재구매 고객 중 제한된 명단에서 포착한 비율을 확인하도록 설계하였음.
- 모델 점수가 캠페인의 인과 효과를 의미하지 않음을 명시하였음.

### 품질 검토에서 발견한 High 이슈

학습 cutoff는 2011-06-08, 2011-07-08, 2011-08-08이고 각 cutoff 이후 90일 구매를 레이블로 사용함. 이에 따라 7월과 8월 스냅샷의 레이블 기간이 2011-09-08에 시작하는 최종 평가 미래 구간과 겹침. 이는 예측 시점 이후의 구매 정보를 학습에 사용한 시간 누수이므로 현재 저장된 성능표는 공정한 시간 외 평가 결과로 사용할 수 없음.

### 수정 기준

```text
for each evaluation cutoff:
    require every training label end date < evaluation feature cutoff
    train with only fully observed historical labels
    evaluate on the next non-overlapping period
    repeat with walk-forward folds
```

- 최종 평가 시점 전에 90일 레이블이 완전히 확정된 학습 cutoff만 사용해야 함.
- 각 fold에서 `training_label_end < evaluation_cutoff`를 자동 검사해야 함.
- recency 기준선과 모델을 동일한 고객 모집단과 동일한 Top-K 용량에서 비교해야 함.
- 수정 후 ROC-AUC, Precision@10%, Recall@10%와 고객 수를 다시 산출해야 함.

### 실제 적용 가설

점수는 자동 메시지 발송 규칙이 아니라 검토 순서를 정하는 입력으로 사용해야 함. 실제 CRM 적용에서는 수신 동의, 재고, 마진, 최근 연락 빈도를 추가 제약으로 적용하고, 무작위 홀드아웃을 통해 증분 재구매율·공헌이익·수신거부율을 확인해야 함.

### 증거와 현재 상태

- [Project README](https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/customer-repurchase-analytics)
- [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online-retail)
- 코드는 동일 입력에서 기존 산출물을 재현하였으나, 시간 누수를 제거한 최종 성능은 아직 산출되지 않았음.

---

## 5. 보조 사례 — Capacity-aware Risk Scoring

공개 시뮬레이션 거래에서 이상 가능성이 높은 거래를 제한된 검토 대기열로 정렬하는 오프라인 모델링 사례를 수행하였음. 시간 순서 분리, 7일 레이블 지연 구간, PR-AUC와 Precision@100·Recall@100을 사용하였음. 다만 현재 포트폴리오 허브에는 원천 데이터와 실행 코드가 없어 독립 재현이 불가능하므로 대표 증거가 아닌 보조 사례로만 제시하였음.

- [Project README](https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/fraud-risk-scoring)

---

## 6. 세 프로젝트가 보여주는 작업 방식

```text
business question
    ↓
unit of analysis and decision capacity
    ↓
available-at-prediction-time features
    ↓
baseline and evaluation design
    ↓
data-quality and leakage checks
    ↓
reproducible output with explicit limitations
```

- 문제를 바로 모델로 바꾸지 않고 의사결정 단위와 처리 용량부터 정의하였음.
- 지표의 분모·분자·제외 조건과 데이터 grain을 명시하였음.
- 미래 정보, 잘못된 집계와 재실행 불일치를 품질 위험으로 다루었음.
- 오프라인 성능과 실제 매출·캠페인 효과를 구분하였음.
- 오류를 숨기지 않고 영향 범위와 재검증 기준을 문서화하였음.

---

## 7. CJ올리브영에서 검증하고 싶은 가설

실제 회사 데이터에 접근했다는 의미가 아니라, 입사 후 데이터와 이해관계자 확인을 거쳐 검증할 분석 질문임.

1. 고객의 카테고리별 구매 주기와 최근 탐색 행동을 함께 사용하면 recency-only 기준선보다 제한된 CRM 대상의 재구매 고객 포착률을 높일 수 있는지 검증하고 싶음.
2. 검색·카테고리·상품 상세의 탐색 경로를 세션 특징으로 만들면 구매 전환뿐 아니라 탐색 실패와 이탈을 구분할 수 있는지 검증하고 싶음.
3. 온라인 주문, 오프라인 매장, 재고와 프로모션 조건을 함께 반영하면 품절 상품이나 과도한 할인 추천을 줄일 수 있는지 검증하고 싶음.
4. 모델 성능뿐 아니라 재고 가능성, 마진, 고객 피로도와 공정성을 가드레일로 포함한 실험 체계를 설계하고 싶음.

---

## 8. 한계와 제출 전 품질 게이트

- 상용 추천·CRM 모델을 배포하고 운영한 경력은 본 포트폴리오에 포함하지 않음.
- 실제 CJ올리브영 고객, 상품, 매출 또는 내부 시스템을 사용하지 않았음.
- 재구매 프로젝트의 시간 누수를 제거하고 성능을 재산출하기 전에는 현재 성능 수치를 대표 성과로 사용하지 않음.
- 클릭스트림의 첫 카테고리 SQL을 수정하고 관련 집계를 재산출하기 전에는 카테고리별 비교를 대표 성과로 사용하지 않음.
- 포트폴리오의 실행 가능한 코드, 입력 조건, 출력 파일과 README가 서로 일치하는지 최종 제출 전에 다시 확인해야 함.

## 9. 면접에서 설명할 핵심 문장

“저는 모델 점수만 제시하기보다 어떤 시점의 어떤 데이터를 사용할 수 있었는지, 그 점수가 실제 의사결정과 어떻게 연결되는지, 그리고 결과를 믿기 위해 어떤 검증이 필요한지를 함께 설명하는 Data Scientist를 지향합니다.”
