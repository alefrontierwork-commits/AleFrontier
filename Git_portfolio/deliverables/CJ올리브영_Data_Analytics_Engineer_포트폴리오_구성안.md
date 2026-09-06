# CJ올리브영 Data Analytics Engineer 포트폴리오 구성안

## 1. 포지셔닝

### 권장 헤드라인

> 복잡한 원천 데이터를 일관된 구조와 검증 기준으로 정리하고, 재현 가능한 분석 자산으로 구현하는 Data Analytics Engineer 지원자

### 사실에 근거한 지원 서사

- 게임 기획 실무에서 약 5년간 Excel 데이터, 퀘스트 노드, Unity 구현 결과를 대조하고 여러 직군의 요구사항과 완료 조건을 조율하였음.
- 공개·합성 데이터를 이용해 SQL 기반 세션 집계, 데이터 마트, 데이터 품질 규칙을 구현하였음.
- 데이터 엔지니어링 5년 경력, 대규모 클라우드 운영, 실시간 파이프라인 운영 경험은 현재 자료로 확인되지 않으므로 주장하지 않음.

### 지원 판단

이 공고의 필수 조건은 데이터 엔지니어링 또는 분석 데이터 구축·운영 경력 5년 이상임. 현재 확인된 자료만으로는 이 조건을 직접 충족한다고 보기 어려움. 따라서 이 포트폴리오는 경력 요건을 대체하기보다 다음 역량을 선명하게 증명하는 용도로 사용함.

1. 복잡한 관계와 요구사항을 구조화하는 능력
2. SQL 기반 모델링과 지표 정의 능력
3. 검증 기준과 재처리 절차를 설계하는 운영 사고
4. 수행 범위와 한계를 정확히 구분하는 문서화 역량

## 2. 최종 포트폴리오 권장 목차

전체 9페이지를 권장함. 대표 프로젝트 하나에 6페이지를 사용하고, 기존 프로젝트와 경력 전환 근거를 보조 자료로 배치함.

### 1p. 표지

- 제목: `Data Analytics Engineer Portfolio`
- 부제: `커머스 원천 데이터를 신뢰 가능한 지표와 분석 모델로 전환`
- 이름, GitHub, 작성일만 표시함.

### 2p. 공고 요구 역량과 증거 지도

| 공고 요구 | 포트폴리오 증거 | 증거 수준 |
| --- | --- | --- |
| 복잡한 SQL 변환 | 커머스 주문·결제·환불 통합 모델 | 신규 구현 |
| 차원 모델링 | 주문 fact와 고객·상품 dimension | 신규 구현 |
| ETL/ELT 설계 | raw → staging → intermediate → mart | 신규 구현 |
| 데이터 품질·정합성 | 키·관계·금액 대사·신선도 테스트 | 신규 구현 |
| 지표 표준화 | 총매출·순매출·주문·객단가 정의서 | 신규 구현 |
| 요구사항 조율·검증 | 게임 기획 실무의 데이터–노드–공간 검증 | 경력 근거 |
| 클라우드·실시간 운영 | 확인 가능한 근거 없음 | 보완 필요 |

### 3p. 대표 프로젝트의 비즈니스 문제

제목 예시: `주문·결제·환불·재고가 분리되면 같은 매출도 다르게 계산됩니다`

- 주문 상태와 결제 상태가 다를 때 어떤 주문을 매출에 포함할지 정의함.
- 부분 환불과 지연 도착 환불을 어느 날짜의 지표에 반영할지 정의함.
- 상품·카테고리 변경 시 과거 주문을 어떤 기준으로 조회할지 정의함.
- 재고 이벤트의 중복·역전·누락을 어떻게 탐지할지 정의함.

### 4p. 데이터 통합 구조

다음 계층을 한 장에 표현함.

```text
orders / order_items / payments / refunds / products / customers / inventory_events
                                   ↓
                              staging models
                                   ↓
                    order·payment·refund intermediate models
                                   ↓
        fct_orders / fct_order_items / dim_product / dim_customer
                                   ↓
             mart_daily_commerce_kpi / mart_inventory_health
```

각 계층의 책임을 한 문장으로 설명하고, 도구명보다 중복 제거·타입 정규화·비즈니스 규칙의 위치를 강조함.

### 5p. 커머스 차원 모델

- `fct_orders`: 주문 단위 상태, 주문 금액, 결제 금액, 환불 금액, 순매출을 제공함.
- `fct_order_items`: 상품·카테고리 분석을 위한 주문상품 단위 금액과 수량을 제공함.
- `dim_product`: 상품과 카테고리 속성을 관리함.
- `dim_customer`: 고객 최초 주문일과 분석용 고객 속성을 관리함.
- `fct_inventory_daily`: 상품별 일자 재고 변동과 기말 재고를 제공함.

모델의 grain, 기본 키, 외래 키를 반드시 표시함. ERD는 복잡하게 그리지 않고 핵심 5개 모델만 제시함.

### 6p. 지표 표준화

| 지표 | 권장 정의 | 제외·주의 조건 |
| --- | --- | --- |
| 총상품금액 | 주문상품 수량 × 표시 가격의 합 | 취소 여부와 무관한 주문 시점 금액 |
| 할인금액 | 주문상품에 배분된 할인 합계 | 음수·총상품금액 초과 검증 |
| 결제매출 | 결제 완료 금액의 합 | 결제 실패·취소 제외 |
| 순매출 | 결제 완료 금액 − 환불 완료 금액 | 부분 환불과 지연 환불 반영 |
| 완료 주문 수 | 정의된 완료 상태의 고유 주문 수 | 중복 이벤트 제거 |
| 객단가 | 순매출 ÷ 완료 주문 수 | 분모 0 처리 |

지표 정의 SQL의 파일 경로와 테스트 결과를 함께 연결함.

### 7p. 데이터 품질과 정합성 검증

- 기본 키의 `unique`, `not_null`을 검증함.
- 주문상품·결제·환불의 주문 참조 무결성을 검증함.
- 주문·결제 상태값의 허용 범위를 검증함.
- 할인금액이 총상품금액을 초과하지 않는지 검증함.
- 주문별 결제 완료 금액과 환불 반영 후 순매출을 대사함.
- 원천 대비 일별 행 수 급변과 최신 데이터 도착 시점을 확인함.

단순히 테스트 개수를 보여주지 않고, 실패 데이터 한 건을 넣었을 때 어떤 테스트가 실패하고 어떻게 수정하는지 예시를 제시함.

### 8p. 증분 적재와 운영 시나리오

- 주문·결제 이벤트는 `event_id`와 갱신 시각을 이용해 중복 제거함.
- 늦게 도착한 환불을 반영하기 위해 최근 구간을 다시 계산함.
- 동일 입력으로 재실행해도 결과가 중복되지 않는 멱등성을 검증함.
- 실패 시 staging부터 전체를 다시 만드는 대신 영향 구간을 재처리함.
- 실행 시각, 처리 행 수, 테스트 결과를 run summary로 남김.

실제 운영 경험이 아니라 로컬 프로토타입의 운영 설계임을 명시함. SLA 달성이나 장애 개선 성과를 주장하지 않음.

### 9p. 기존 경험과 직무 연결

- 클릭스트림 165,474건을 24,026개 세션으로 집계한 기존 SQL 프로젝트를 보조 증거로 제시함.
- 게임 기획 실무에서 데이터–노드–공간을 대조해 연결 누락과 진행 오류를 확인한 경험을 품질 검증 사고와 연결함.
- 여러 직군의 요청을 재사용·수정·신규 범위와 완료 조건으로 구분한 경험을 데이터 요구사항 조율 역량과 연결함.
- 클라우드 대규모 처리와 Kafka/Flink/CDC 운영은 현재 증명 범위가 아님을 명시함.

## 3. 신규 대표 프로젝트 구현 범위

### 프로젝트명

`commerce-analytics-engineering-lab`

### 권장 기술 구성

- SQL 변환과 문서화: dbt
- 로컬 분석 저장소: DuckDB
- 데이터 생성: 재현 가능한 합성 데이터 스크립트
- 자동 검증: dbt generic test와 singular test
- 실행 자동화: 단일 명령으로 seed → build → test → 결과 생성

클라우드를 사용하지 않았다면 GCP·AWS 경험으로 표현하지 않음. 로컬 구현을 완성한 뒤 선택적으로 BigQuery 호환 설계와 예상 파티셔닝 키를 문서화함.

### 원천 테이블

| 테이블 | 핵심 컬럼 |
| --- | --- |
| `raw_orders` | order_id, customer_id, order_status, ordered_at, updated_at |
| `raw_order_items` | order_item_id, order_id, product_id, quantity, list_price, discount_amount |
| `raw_payments` | payment_id, order_id, payment_status, paid_amount, paid_at, updated_at |
| `raw_refunds` | refund_id, payment_id, refund_status, refund_amount, refunded_at, updated_at |
| `raw_products` | product_id, category_id, product_name, valid_from, valid_to |
| `raw_customers` | customer_id, joined_at, customer_segment |
| `raw_inventory_events` | event_id, product_id, quantity_delta, reason, occurred_at, ingested_at |

### dbt 모델

```text
models/
├─ staging/
│  ├─ stg_orders.sql
│  ├─ stg_order_items.sql
│  ├─ stg_payments.sql
│  ├─ stg_refunds.sql
│  ├─ stg_products.sql
│  └─ stg_inventory_events.sql
├─ intermediate/
│  ├─ int_order_amounts.sql
│  ├─ int_payment_refund_reconciliation.sql
│  └─ int_inventory_movements.sql
└─ marts/
   ├─ dim_product.sql
   ├─ dim_customer.sql
   ├─ fct_orders.sql
   ├─ fct_order_items.sql
   ├─ fct_inventory_daily.sql
   ├─ mart_daily_commerce_kpi.sql
   └─ mart_inventory_health.sql
```

### 필수 테스트

1. 기본 키 고유성·결측 검증
2. 외래 키 관계 검증
3. 주문·결제·환불 상태 허용값 검증
4. 수량·가격·할인·환불 금액 범위 검증
5. 주문 합계와 주문상품 합계 대사
6. 결제 합계와 환불 차감 후 순매출 대사
7. 중복 이벤트 제거 검증
8. 늦게 도착한 환불의 재계산 검증
9. 동일 파이프라인 재실행 시 결과 불변 검증
10. 최신 데이터 도착 시각과 행 수 변동 검증

### README에 반드시 포함할 내용

- 해결하려는 커머스 데이터 문제
- 모델별 grain과 키
- 지표 정의와 제외 조건
- 전체 실행 명령
- 의도적으로 삽입한 오류와 테스트 실패 예시
- 증분 적재·재처리 정책
- 공개 합성 데이터 기반이라는 범위 고지
- 실제 운영·대규모 처리·클라우드 경험으로 해석할 수 없다는 한계

## 4. 기존 자산 활용 방안

### 유지

- `public-clickstream-behavior-analysis`: SQL 집계와 해석 범위 통제의 보조 증거로 유지함.
- `toss-ba-analytics-ax-demo`: dbt 모델과 generic test 작성 경험의 참고 구현으로 활용함.
- 게임 기획 경력: 요구사항 구조화, 반복 검증, 여러 직군 조율의 경력 근거로 활용함.

### 축소 또는 제거

- 이상거래 리스크 스코어링은 이번 직무와 직접 연결이 약하므로 본문에서 제외하거나 부록 링크로만 제공함.
- AI Copilot 내용은 데이터 모델과 품질 검증보다 앞세우지 않음.
- 현재 초안의 `파이프라인·클라우드·실시간은 향후 구현` 문구는 마지막 강조 메시지에서 제거함. 대신 구현이 완료된 범위와 남은 한계를 별도 구획으로 분리함.

## 5. 제출 전 완료 기준

- 대표 프로젝트가 새 환경에서 단일 명령으로 실행됨.
- 모든 dbt 모델과 테스트가 통과함.
- 의도적인 오류 입력 시 기대한 품질 테스트가 실패함.
- 주문·결제·환불의 샘플 수치를 수작업 계산과 대조함.
- README의 지표 정의와 SQL 결과가 일치함.
- 슬라이드의 모든 수치가 저장소 출력 파일로 추적 가능함.
- 데이터 엔지니어링 실무 경력이나 운영 성과로 오해될 표현이 없음.

## 6. 가장 중요한 보완점

이 지원에서 가장 큰 약점은 기술 스택의 개수가 아니라 공고가 요구하는 `5년 이상의 데이터 구축·운영 실무 경험`임. 포트폴리오는 이 격차를 숨기기보다 SQL 모델링, 품질 검증, 요구사항 구조화 역량을 강하게 증명해야 함. 동시에 지원서에서는 게임 기획 5년을 데이터 엔지니어링 5년으로 환산하지 않고, 직무 전환 배경과 학습·구현 범위를 명확히 구분하는 편이 신뢰에 유리함.
