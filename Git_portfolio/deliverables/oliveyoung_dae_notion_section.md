## 올리브영 Data Analytics Engineer {toggle="true"}
	<callout icon="🫒" color="green_bg">
		**커머스 Analytics Engineering 포트폴리오 예제 3종**
		주문·결제·환불·상품·재고를 하나의 분석 구조로 연결하고, 같은 지표가 반복 실행과 지연 데이터에서도 일관되게 계산되는지를 보여 주는 합성 데이터 기반 개인 프로젝트임.
		실제 CJ올리브영 데이터·시스템·트래픽을 사용하지 않았으며, 클라우드·대규모 처리·실시간 파이프라인 운영 경험이나 실제 사업 성과를 의미하지 않음.
	</callout>
	### 먼저 이해하기 — Data Analytics Engineer는 무엇을 하는가? {toggle="true"}
		쉽게 말하면 **여러 시스템에 흩어진 데이터를 분석가와 현업이 안심하고 사용할 수 있는 표준 데이터로 만드는 역할**임.
		예를 들어 주문 시스템은 “주문 완료”, 결제 시스템은 “결제 완료”, 환불 시스템은 “부분 환불 완료”를 각각 기록함. 이 세 데이터를 연결하지 않으면 어떤 팀은 결제액을 매출로 보고, 다른 팀은 환불을 뺀 금액을 매출로 볼 수 있음. Data Analytics Engineer는 다음 질문에 답할 수 있는 구조를 만듦.
		1. 한 행은 정확히 무엇을 뜻하는가? → **grain(데이터의 최소 단위)** 정의
		2. 어떤 상태를 완료로 볼 것인가? → **업무 규칙과 지표 정의**
		3. 데이터가 늦게 오거나 중복되면 어떻게 할 것인가? → **중복 제거·재처리 규칙**
		4. 잘못된 값이 들어오면 어떻게 바로 알 수 있는가? → **데이터 품질 테스트**
		5. 같은 입력으로 다시 실행해도 같은 결과가 나오는가? → **멱등성(idempotency)** 검증
		#### 공고 요구사항과 예제 연결
		<table fit-page-width="true" header-row="true">
			<tr>
				<td>공고에서 원하는 역량</td>
				<td>이 포트폴리오에서 보여 주는 근거</td>
			</tr>
			<tr>
				<td>분산된 원천 데이터 통합과 안정적인 제공</td>
				<td>주문·주문상품·결제·환불·상품·고객·재고를 staging → intermediate → mart로 통합</td>
			</tr>
			<tr>
				<td>데이터 모델링 및 재사용 가능한 데이터 자산</td>
				<td>주문 fact, 주문상품 fact, 고객·상품 dimension, 일별 KPI mart, 재고 현황 mart 설계</td>
			</tr>
			<tr>
				<td>지표 표준화와 단일 산출 로직</td>
				<td>완료 주문, 총상품금액, 할인, 완료 결제, 완료 환불, 순매출, 객단가의 정의를 SQL 한 곳에서 관리</td>
			</tr>
			<tr>
				<td>파이프라인 운영·모니터링·재처리</td>
				<td>늦게 도착한 환불 반영, dbt 테스트 47개, 두 번 실행 결과 해시 비교</td>
			</tr>
			<tr>
				<td>주문·상품·재고 등 커머스 모델링</td>
				<td>세 예제 모두 커머스 트랜잭션과 마스터 데이터를 중심으로 구성</td>
			</tr>
		</table>
		공고 근거: [CJ OLIVE YOUNG Data Analytics Engineer 공개 채용 정보](https://kr.linkedin.com/jobs/view/data-analytics-engineer-at-cj-olive-young-4458702604)
	### 예제 1 — 주문·결제·환불 통합과 표준 순매출 마트 {toggle="true"}
		#### 1. 해결하려는 문제
		커머스의 “매출”은 주문 테이블 하나만 합계해서는 정확히 계산하기 어려움.
		- 주문은 완료됐지만 결제가 실패했을 수 있음.
		- 한 주문에 결제가 여러 번 시도될 수 있음.
		- 전체 환불과 부분 환불이 발생할 수 있음.
		- 주문 상태, 결제 상태, 환불 상태가 서로 다른 시간에 바뀔 수 있음.
		따라서 이 예제는 **주문 1건을 기준으로 상품 금액, 완료 결제액, 완료 환불액, 순매출을 한 행에 모으는 것**을 목표로 함.
		#### 2. 가장 먼저 정하는 것: grain
		`fct_orders`의 한 행은 **주문 1건**임. `order_id`가 기본 키이고 같은 주문이 두 행 이상 나오면 안 됨.
		<table fit-page-width="true" header-row="true">
			<tr>
				<td>모델</td>
				<td>한 행의 의미</td>
				<td>주요 용도</td>
			</tr>
			<tr>
				<td>`stg_orders`</td>
				<td>주문별 최신 상태 1건</td>
				<td>완료·대기·취소 상태 표준화</td>
			</tr>
			<tr>
				<td>`int_order_amounts`</td>
				<td>주문별 주문상품 금액 합계 1건</td>
				<td>총상품금액·할인·주문순액 계산</td>
			</tr>
			<tr>
				<td>`int_payment_refund_reconciliation`</td>
				<td>주문별 결제·환불 대사 1건</td>
				<td>완료 결제와 완료 환불만 합산</td>
			</tr>
			<tr>
				<td>`fct_orders`</td>
				<td>분석 가능한 최종 주문 1건</td>
				<td>매출·주문·고객 분석의 공통 기반</td>
			</tr>
		</table>
		#### 3. 데이터 흐름
		```plain text
raw_orders ──────────────┐
raw_order_items → 주문 금액 합계 ├→ fct_orders → mart_daily_commerce_kpi
raw_payments ────────────┤
raw_refunds → 결제·환불 대사 ───┘
		```
		#### 4. 핵심 SQL을 아주 쉽게 읽기
		아래 코드는 완료된 결제만 주문별로 합산함.
		```sql
select
  order_id,
  sum(paid_amount) as completed_payment_amount
from stg_payments
where payment_status = 'completed'
group by order_id
		```
		- `where payment_status = 'completed'`: 요청만 됐거나 취소된 결제는 제외함.
		- `group by order_id`: 결제가 여러 건이어도 주문 하나의 완료 결제액으로 합침.
		- `sum(paid_amount)`: 완료된 결제 금액을 더함.
		환불도 같은 방식으로 완료 상태만 더한 다음 순매출을 계산함.
		```sql
coalesce(completed_payment_amount, 0)
  - coalesce(completed_refund_amount, 0) as net_revenue
		```
		- `coalesce(값, 0)`: 값이 없을 때 `NULL` 대신 0을 사용함.
		- 순매출 = 완료 결제액 − 완료 환불액임.
		최종 `fct_orders`에서는 취소 주문의 순매출을 0으로 만듦.
		```sql
case
  when order_status = 'completed' then net_revenue
  else 0
end as net_revenue
		```
		#### 5. 일별 KPI가 만들어지는 과정
		`mart_daily_commerce_kpi`는 주문일별로 다음 지표를 한 번만 계산함.
		<table fit-page-width="true" header-row="true">
			<tr>
				<td>지표</td>
				<td>계산 방법</td>
				<td>주의할 점</td>
			</tr>
			<tr>
				<td>완료 주문 수</td>
				<td>완료 상태이면서 결제 완료액이 있는 주문 수</td>
				<td>전액 환불 주문을 주문 수에 포함할지는 별도 업무 합의 필요</td>
			</tr>
			<tr>
				<td>총상품금액</td>
				<td>수량 × 표시 가격</td>
				<td>취소 주문 제외</td>
			</tr>
			<tr>
				<td>순매출</td>
				<td>완료 결제 − 완료 환불</td>
				<td>환불이 늦게 도착하면 과거 주문일 수치가 바뀔 수 있음</td>
			</tr>
			<tr>
				<td>객단가</td>
				<td>순매출 ÷ 완료 주문 수</td>
				<td>주문 수가 0이면 0이 아니라 `NULL` 처리</td>
			</tr>
		</table>
		#### 6. 코드 리뷰
		<details color="red_bg">
		<summary>Finding 1 · Medium · 주문상품이 없는 주문이 조용히 사라질 수 있음</summary>
			**위치:** `models/intermediate/int_order_amounts.sql:10–11`
			`stg_orders`와 `stg_order_items`를 `INNER JOIN`함. 주문 원천에는 있지만 주문상품 원천이 늦게 도착했거나 누락된 주문은 `int_order_amounts`에서 행 자체가 없어짐. 이후 `fct_orders`도 이 모델을 기준으로 만들기 때문에 완료 주문 수와 매출에서 해당 주문이 조용히 빠질 수 있음.
			**언제 발생하는가:** 주문 CDC가 먼저 도착하고 주문상품 이벤트가 늦게 도착하는 경우, 주문상품 수집 장애가 있는 경우, 참조 무결성 검사가 “상품 → 주문” 방향만 있고 “모든 주문에 상품이 있는가”를 확인하지 않는 경우.
			**최소 수정:** 주문을 기준으로 `LEFT JOIN`하고, 주문상품이 0건인 주문을 오류 테이블 또는 dbt singular test로 노출함. 금액을 임의로 0으로 확정하기보다는 `missing_order_items` 상태를 명시하는 편이 안전함.
			**신뢰도:** 검증됨. SQL의 INNER JOIN 경로와 현재 테스트 방향으로 확인함.
		</details>
		<details color="red_bg">
		<summary>Finding 2 · Medium · 같은 갱신 시각의 상태 이력은 최신 행이 비결정적으로 선택됨</summary>
			**위치:** `models/staging/stg_orders.sql:13–16`, `stg_payments.sql:14–17`, `stg_inventory_events.sql:14–17`
			`ROW_NUMBER()`가 주문·결제는 `updated_at`, 재고는 `ingested_at` 하나만으로 최신 행을 선택함. 같은 ID에 같은 시각을 가진 서로 다른 상태가 두 건 들어오면 어느 행이 1등인지 보장되지 않음. 실행 엔진이나 물리적 읽기 순서가 바뀌면 결과가 달라질 수 있음.
			**최소 수정:** 원천 이벤트 순번, 커밋 LSN, Kafka offset, ingestion sequence처럼 유일하고 증가하는 키를 마지막 정렬 조건으로 추가함. 그런 키가 없다면 동일 시각 충돌을 실패시키는 데이터 품질 테스트가 필요함.
			**신뢰도:** 검증됨. 현재 합성 데이터에는 충돌이 없지만, SQL의 동점 처리 규칙에는 최종 결정 키가 없음.
		</details>
		#### 7. 면접에서 설명하는 방법
		> “저는 매출을 주문 상태 하나로 계산하지 않고, 주문상품 금액과 완료 결제, 완료 환불을 주문 grain에서 대사했습니다. 지표 정의를 `fct_orders`와 일별 KPI mart에 한 번만 두어 분석가마다 다른 SQL을 작성하는 문제를 줄였습니다. 다만 주문상품 누락과 동일 갱신 시각 충돌은 운영 데이터에서 별도 격리·검증해야 합니다.”
	### 예제 2 — 늦게 도착한 환불, 품질 테스트, 재처리와 멱등성 {toggle="true"}
		#### 1. 해결하려는 문제
		데이터 파이프라인이 오전 8시에 실행됐는데, 전날 발생한 환불 데이터가 오전 10시에 들어올 수 있음. 오늘 데이터만 다시 계산하면 과거 주문일의 매출이 계속 틀린 상태로 남음. 이를 **late-arriving data(늦게 도착한 데이터)** 문제라고 함.
		#### 2. 합성 예제의 상황
		- 주문 `O105`의 완료 결제액: 35,000원
		- 환불 `R102`의 완료 금액: 5,000원
		- 환불 업무 발생일: 8월 10일
		- 데이터 적재일: 8월 12일
		- 재처리 후 `O105` 순매출: 30,000원
		핵심은 환불 적재일인 8월 12일 매출에서 5,000원을 빼는 것이 아니라, **원래 주문일의 주문 행을 다시 계산하여 순매출을 30,000원으로 정정하는 것**임.
		#### 3. 최신 환불 상태 선택
		```sql
qualify row_number() over (
  partition by refund_id
  order by updated_at desc, ingested_at desc
) = 1
		```
		- `partition by refund_id`: 같은 환불 ID의 상태 변경을 한 묶음으로 봄.
		- `updated_at desc`: 업무상 가장 나중 상태를 우선함.
		- `ingested_at desc`: 업무 갱신 시간이 같으면 더 늦게 적재된 행을 우선함.
		- `row_number() = 1`: 최종적으로 환불 하나당 최신 행 하나만 남김.
		#### 4. dbt 테스트는 무엇인가?
		dbt 테스트는 **잘못된 행을 반환하는 SQL**임. 쿼리 결과가 0행이면 통과하고, 한 행이라도 나오면 실패함.
		예를 들어 음수 순매출 검사는 다음처럼 매우 단순함.
		```sql
select *
from fct_orders
where net_revenue < 0
		```
		결과가 0행이면 음수 순매출 주문이 없다는 뜻임. 이 프로젝트는 다음을 자동 검증함.
		- 기본 키가 비어 있거나 중복되지 않는가?
		- 주문상품·결제·환불·재고가 존재하는 부모 키를 참조하는가?
		- 상태값이 허용된 목록 안에 있는가?
		- 할인액이 상품금액보다 크지 않은가?
		- 취소 주문의 순매출이 0인가?
		- 주문상품 합계와 주문 fact 금액이 같은가?
		- 완료 결제액과 주문 금액이 같은가?
		- 늦게 도착한 환불이 `O105`에 반영됐는가?
		- 일별 KPI와 주문 fact의 합계가 같은가?
		#### 5. 멱등성은 무엇인가?
		멱등성은 **같은 입력으로 파이프라인을 여러 번 실행해도 결과가 달라지지 않는 성질**임.
		```plain text
첫 번째 dbt build → 핵심 테이블 행 수와 SHA-256 저장
두 번째 dbt build → 같은 방식으로 행 수와 SHA-256 저장
두 결과 비교 → 같으면 통과, 다르면 실패
		```
		실제 실행 결과:
		- dbt build 2회 모두 성공
		- 매 실행마다 seeds 7개, models 17개, data tests 47개 수행
		- 총 71개 항목: `PASS=71, WARN=0, ERROR=0, SKIP=0`
		- 핵심 마트 5개의 행 수와 SHA-256 해시가 두 실행에서 동일
		이 검증은 “현재 작은 합성 입력에서 반복 실행 결과가 같다”는 근거임. 실제 분산 환경의 동시성, 부분 실패, 재시도, SLA를 증명하지는 않음.
		#### 6. 운영 재처리 설계
		```plain text
새 환불 도착
  → refund_id 최신 상태 선택
  → 영향받은 payment_id 확인
  → payment_id가 속한 order_id 확인
  → 해당 주문의 order_date 파티션 재계산
  → 주문 fact와 일별 KPI 대사 테스트
  → 처리 행 수·최신 원천 시각·테스트 결과 기록
		```
		전체 데이터를 매번 다시 계산하는 방식은 예제에서는 단순하지만, 실제 규모에서는 비효율적임. 운영형에서는 `updated_at` 또는 `ingested_at` 워터마크와 최근 구간 lookback을 함께 사용해야 함.
		#### 7. 코드 리뷰
		<details color="yellow_bg">
		<summary>Finding 3 · Low · 일별 KPI 대사 테스트가 날짜 누락을 잡지 못함</summary>
			**위치:** `tests/assert_daily_kpi_reconciliation.sql:13–15`
			mart와 fact 일별 합계를 `INNER JOIN`한 뒤 금액 차이만 비교함. 어느 한쪽에서 날짜가 통째로 사라지면 조인 결과에도 나타나지 않으므로 테스트가 통과할 수 있음.
			**최소 수정:** `FULL OUTER JOIN`을 사용하고, 날짜가 한쪽에만 있거나 `coalesce(m.net_revenue, 0) <> coalesce(f.net_revenue, 0)`인 행을 실패로 반환함.
			**신뢰도:** 검증됨. 현재 mart는 fact에서 직접 생성되어 실제 누락은 없지만, 테스트 자체의 부정 경로가 불완전함.
		</details>
		<details color="yellow_bg">
		<summary>Finding 4 · Low · 멱등성 스크립트가 Windows 실행 파일 이름에 고정됨</summary>
			**위치:** `scripts/verify_idempotency.py:23–26`
			현재 스크립트는 Python 실행 파일 옆의 `dbt.exe`를 직접 찾음. Windows 가상환경에서는 동작하지만 Linux·macOS의 실행 파일은 보통 `dbt`이므로 그대로 실행하면 파일을 찾지 못함.
			**최소 수정:** `shutil.which("dbt")`를 우선 사용하고, 찾지 못했을 때 명확한 오류를 반환함. 또는 `python -m dbt`처럼 플랫폼 중립 실행 경로를 검토함.
			**신뢰도:** 검증됨. 이번 Windows 환경에서는 성공했으며 비Windows 경로는 실행하지 않았음.
		</details>
		#### 8. 면접에서 설명하는 방법
		> “늦게 들어온 환불을 현재 날짜에 차감하지 않고 원래 주문의 순매출을 재산출하도록 모델링했습니다. dbt 테스트로 금액·상태·참조 무결성을 검증했고, 같은 입력으로 두 번 빌드한 뒤 핵심 마트 해시가 같은지 확인했습니다. 운영형에서는 워터마크, lookback 범위, 실패 파티션 재처리와 관측 지표가 추가로 필요합니다.”
	### 예제 3 — 재고 이벤트에서 일별 재고와 품절 상태 만들기 {toggle="true"}
		#### 1. 해결하려는 문제
		재고 테이블에 현재 수량만 덮어쓰면 “어제 왜 재고가 줄었는지”를 알기 어려움. 입고, 판매, 반품, 조정 이벤트를 남기면 특정 날짜의 재고를 다시 계산하고 원인을 추적할 수 있음.
		이 예제는 다음 네 이벤트를 사용함.
		<table fit-page-width="true" header-row="true">
			<tr>
				<td>reason</td>
				<td>뜻</td>
				<td>수량 변화 예</td>
			</tr>
			<tr>
				<td>`receipt`</td>
				<td>상품 입고</td>
				<td>+100</td>
			</tr>
			<tr>
				<td>`sale`</td>
				<td>판매 출고</td>
				<td>−2</td>
			</tr>
			<tr>
				<td>`return`</td>
				<td>판매 반품 입고</td>
				<td>+1</td>
			</tr>
			<tr>
				<td>`adjustment`</td>
				<td>실사·파손 등 재고 조정</td>
				<td>양수 또는 음수</td>
			</tr>
		</table>
		#### 2. 중복 이벤트 제거
		같은 `event_id`가 재전송될 수 있으므로 가장 늦게 적재된 한 행만 남김.
		```sql
qualify row_number() over (
  partition by event_id
  order by ingested_at desc
) = 1
		```
		합성 데이터에는 `IE108`이 같은 내용으로 두 번 들어오며, staging에서 한 건으로 정리됨. 이렇게 해야 재고가 −2가 아니라 실수로 −4 감소하는 문제를 막을 수 있음.
		#### 3. 일별 변동량 만들기
		```sql
select
  product_id,
  cast(occurred_at as date) as inventory_date,
  sum(quantity_delta) as daily_quantity_delta
from stg_inventory_events
group by product_id, inventory_date
		```
		상품·날짜별 이벤트를 더해 그날 재고가 총 몇 개 변했는지 계산함.
		#### 4. 누적 재고 계산
		```sql
sum(daily_quantity_delta) over (
  partition by product_id
  order by inventory_date
  rows between unbounded preceding and current row
) as ending_inventory_quantity
		```
		- `partition by product_id`: 상품별로 따로 계산함.
		- `order by inventory_date`: 날짜 순서대로 계산함.
		- `unbounded preceding`: 해당 상품의 첫 날짜부터 현재 날짜까지 모두 더함.
		따라서 첫날 +100, 다음 날 −2라면 다음 날 기말 재고는 98이 됨.
		#### 5. 품절 상태 마트
		`mart_inventory_health`는 상품별 최신 날짜 한 건을 선택하고 다음 조건으로 품절 여부를 제공함.
		```sql
ending_inventory_quantity <= 0 as is_stockout
		```
		분석가나 BI 도구는 복잡한 이벤트 합계를 다시 작성하지 않고 `is_stockout`만 사용해 품절 상품을 조회할 수 있음.
		#### 6. 코드 리뷰
		<details color="red_bg">
		<summary>Finding 5 · Medium · 관찰 시작 전 재고가 없으면 누적 재고가 틀릴 수 있음</summary>
			**위치:** `models/marts/fct_inventory_daily.sql:5–9`
			누적합은 모델에 들어온 첫 이벤트부터 0을 기준으로 시작함. 운영 데이터를 8월 1일부터만 적재했는데 그 전에 이미 창고에 500개가 있었다면, 8월 1일 판매 −2만 보고 재고를 −2로 계산할 수 있음.
			**최소 수정:** 파이프라인 시작 시점의 상품별 재고 스냅샷을 기준값으로 넣고 이후 변동량을 더함. 스냅샷 시각과 이벤트 경계를 명확히 하며, 첫 이벤트 이전 기준재고가 없는 상품은 격리함.
			**신뢰도:** 강하게 추론됨. 현재 합성 데이터는 모든 상품의 첫 이벤트가 입고이므로 테스트는 통과하지만, 이 전제는 코드나 계약으로 강제되지 않음.
		</details>
		<details color="yellow_bg">
		<summary>Finding 6 · Low · 상품·날짜 grain의 유일성 테스트가 없음</summary>
			**위치:** `models/schema.yml:111–116`
			`product_id`와 `inventory_date` 각각의 not-null만 검사함. 모델의 진짜 기본 키는 두 컬럼의 조합인데, 해당 조합이 한 행인지 테스트하지 않음.
			**최소 수정:** `dbt_utils.unique_combination_of_columns` 또는 두 컬럼을 결합한 singular test로 `(product_id, inventory_date)` 중복을 실패시킴.
			**신뢰도:** 강하게 추론됨. 현재 upstream `GROUP BY` 때문에 중복은 없지만 향후 조인·증분화 과정의 회귀를 막는 계약이 부족함.
		</details>
		#### 7. 실제 운영으로 확장하면 추가할 것
		- 창고·매장·온라인 가용재고를 구분하는 `location_id`
		- 판매 가능, 예약, 검수, 파손 재고를 구분하는 상태
		- 주문 취소·반품과 재고 복구 이벤트의 연결 키
		- 날짜가 없는 구간도 조회할 수 있는 date spine
		- 기준 재고 스냅샷과 이벤트 누적값의 정기 대사
		- 최신 원천 시각, 처리 지연, 음수 재고 수, 미등록 상품 이벤트 수 모니터링
		#### 8. 면접에서 설명하는 방법
		> “재고를 현재값 하나로 저장하는 대신 이벤트 변동량을 상품·날짜 grain으로 집계하고 누적합으로 기말 재고를 만들었습니다. 중복 event_id를 제거하고 상품 참조 및 음수 재고를 테스트했습니다. 운영형에서는 기준 재고 스냅샷, location grain, 이벤트 지연과 정기 대사가 반드시 추가돼야 합니다.”
	### 공통 기술서 — 처음 보는 사람도 이해할 수 있는 전체 구조 {toggle="true"}
		#### 사용 기술
		- **dbt:** SQL 모델의 실행 순서와 의존성을 관리하고 데이터 테스트를 함께 실행함.
		- **DuckDB:** 서버 설치 없이 로컬 파일에서 SQL 모델을 실행하는 분석 데이터베이스임.
		- **SQL CTE:** 복잡한 계산을 이름 있는 작은 단계로 나눔.
		- **Window function:** 최신 상태 선택과 누적 재고 계산에 사용함.
		- **Python:** dbt를 두 번 실행하고 결과 테이블의 행 수와 해시를 비교함.
		- **CSV seeds:** 작은 합성 원천 데이터로 정상·취소·중복·부분 환불·지연 적재 사례를 재현함.
		#### 폴더별 역할
		```plain text
seeds/                 가상의 원천 데이터
models/staging/        타입·상태 표준화, 최신 행 선택, 중복 제거
models/intermediate/   주문 금액, 결제·환불, 재고 변동 계산
models/marts/          분석가와 BI가 직접 사용할 fact·dimension·KPI
tests/                 틀린 값이나 누락을 찾는 SQL
scripts/               반복 실행 결과가 같은지 검증하는 Python
		```
		#### 모델 계층을 나누는 이유
		- staging에서 원천별 차이를 한 번 정리하면 downstream 모델이 매번 타입 변환을 반복하지 않음.
		- intermediate에 업무 계산을 분리하면 결제·환불 대사 로직을 여러 mart에서 재사용할 수 있음.
		- mart는 사용자에게 필요한 grain과 이름을 제공하므로 BI와 분석 SQL이 단순해짐.
		- 테스트 실패 위치가 계층별로 구분되어 원인을 찾기 쉬움.
		#### 지표 계약
		<table fit-page-width="true" header-row="true">
			<tr>
				<td>계약 항목</td>
				<td>이 프로젝트의 정의</td>
				<td>운영 전 추가 합의</td>
			</tr>
			<tr>
				<td>업무일</td>
				<td>주문 시각을 date로 변환한 날짜</td>
				<td>한국 시간대, 마감 시각, 글로벌몰 기준</td>
			</tr>
			<tr>
				<td>완료 주문</td>
				<td>주문 completed + 완료 결제액 &gt; 0</td>
				<td>전액 환불·부분 취소 주문 수 처리</td>
			</tr>
			<tr>
				<td>순매출</td>
				<td>완료 결제 − 완료 환불</td>
				<td>부가세·배송비·포인트·쿠폰·수수료 포함 범위</td>
			</tr>
			<tr>
				<td>재고</td>
				<td>상품별 이벤트 누적 수량</td>
				<td>매장/센터, 예약/가용, 기준 스냅샷 정의</td>
			</tr>
			<tr>
				<td>신선도</td>
				<td>합성 배치 실행 시점</td>
				<td>SLA, 원천별 워터마크, 지연 허용시간</td>
			</tr>
		</table>
		#### 운영 관측 지표
		실제 환경에서는 데이터 결과뿐 아니라 파이프라인 상태도 측정해야 함.
		- 원천별 최신 `updated_at` 또는 `ingested_at`
		- 예정 시각 대비 파이프라인 완료 지연
		- 입력·출력·거부 행 수
		- 중복 ID 수와 미등록 참조 키 수
		- 재처리한 날짜 범위와 원인
		- 테스트 통과·실패 수
		- 일별 KPI의 전일 대비 급변과 원천 대사 차이
		#### 배치에서 실시간으로 확장하는 흐름
		```plain text
현재 예제: CSV → dbt batch → DuckDB marts

운영 확장 예시:
MySQL/Oracle 주문 DB → CDC(Debezium/OGG) → Kafka
  → 스트림 정규화/Flink 또는 landing table
  → BigQuery 원천 계층
  → dbt incremental models
  → 표준 fact·dimension·metric marts
  → BI / API / File / Message serving
		```
		이 구조는 확장 방향을 설명하기 위한 설계 예시임. 현재 저장소에는 CDC, Kafka, Flink, BigQuery, API 서빙 구현이 없으므로 해당 운영 경험을 주장하면 안 됨.
	### 코드 리뷰 종합 {toggle="true"}
		#### Findings
		<table fit-page-width="true" header-row="true">
			<tr>
				<td>심각도</td>
				<td>내용</td>
				<td>운영 영향</td>
			</tr>
			<tr>
				<td>Medium</td>
				<td>주문상품이 없는 주문이 INNER JOIN에서 사라짐</td>
				<td>주문 수·매출 누락</td>
			</tr>
			<tr>
				<td>Medium</td>
				<td>동일 갱신 시각의 최신 행 선택이 비결정적</td>
				<td>상태·매출·재고 결과 변동</td>
			</tr>
			<tr>
				<td>Medium</td>
				<td>기준 재고 스냅샷 없이 이벤트 누적합을 시작함</td>
				<td>부분 이력 적재 시 재고 오계산</td>
			</tr>
			<tr>
				<td>Low</td>
				<td>일별 KPI 대사 테스트가 날짜 누락을 탐지하지 못함</td>
				<td>테스트 사각지대</td>
			</tr>
			<tr>
				<td>Low</td>
				<td>멱등성 스크립트가 `dbt.exe`에 고정됨</td>
				<td>비Windows 실행 실패</td>
			</tr>
			<tr>
				<td>Low</td>
				<td>재고 fact의 상품·날짜 복합 유일성 테스트가 없음</td>
				<td>향후 모델 변경 시 중복 회귀 가능</td>
			</tr>
		</table>
		- **Critical:** 0건
		- **High:** 0건
		- **Medium:** 3건
		- **Low:** 3건
		- **확인한 강점:** 명시적인 grain, 최신 상태 선택, 결제·환불 분리, 취소 주문 0원 처리, `NULLIF` 0 분모 방지, 기본 키·관계·허용값·금액 범위·대사 테스트, 지연 환불 회귀 테스트, 반복 실행 해시 검증.
		- **실행 검증:** dbt build 2회, 각 71개 항목 모두 성공. 핵심 마트 5개의 행 수와 SHA-256 동일.
		- **ROOT_CAUSE_ALIGNMENT: NOT_APPLICABLE** — 결함 수정이 아니라 포트폴리오 코드 리뷰임.
		- **검토하지 못한 범위:** 실제 대규모 데이터의 성능, BigQuery 물리 모델, CDC 순서 역전, Kafka/Flink exactly-once, 권한·개인정보, 실제 BI/API consumer 계약.
		- **가장 강한 반례:** 테스트가 모두 통과해도 주문상품이 없는 주문과 mart에서 통째로 빠진 날짜는 현재 테스트가 탐지하지 못할 수 있음을 SQL 조인 경로로 확인함.
	### 지원서·면접용 한 문단 요약 {toggle="true"}
		> “합성 커머스 데이터를 기반으로 주문·결제·환불·상품·고객·재고를 dbt 계층형 모델로 통합했습니다. 주문 grain에서 결제와 환불을 대사해 표준 순매출과 일별 KPI를 만들고, 늦게 도착한 환불이 과거 주문일 지표에 반영되는 회귀 테스트를 구성했습니다. 기본 키·참조·허용값·금액 범위·대사 등 47개 데이터 테스트를 포함한 71개 dbt 항목을 두 번 연속 실행했으며, 핵심 마트 5개의 행 수와 해시가 동일함을 확인했습니다. 현재 구현은 DuckDB 기반 합성 배치 프로토타입이며, 실제 운영형 확장에는 증분 처리, 원천 워터마크, 기준 재고 스냅샷, CDC 순서 보장, BigQuery 성능 검증과 관측 체계가 추가로 필요합니다.”
	### Whiteboard Test 예상 질문과 답변 방향 {toggle="true"}
		#### Q1. 주문·결제·환불 데이터가 각각 다른 시간에 들어오면 매출을 어떻게 계산하겠습니까?
		주문 `order_id`를 공통 기준으로 결제와 환불을 대사함. 업무 발생 시각과 적재 시각을 모두 보존하고, 늦게 도착한 변경 데이터가 영향을 주는 주문일 파티션을 재처리함. 완료 상태 정의와 환불 귀속 기준을 metric contract로 문서화함.
		#### Q2. 같은 주문이 여러 번 들어오면 어떻게 최신 행을 선택합니까?
		`ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY updated_at DESC, ingestion_sequence DESC)`로 최신 한 행을 선택함. `updated_at`만으로는 동점이 생길 수 있으므로 CDC LSN·offset·이벤트 순번 같은 결정 키가 필요함.
		#### Q3. 지표가 정확하다는 것을 어떻게 증명합니까?
		기본 키, 참조 무결성, 허용 상태, 금액 범위 같은 일반 테스트와 주문상품↔주문, 결제↔주문, fact↔일별 mart 대사 같은 업무 테스트를 함께 사용함. 테스트 건수보다 중요한 것은 어떤 잘못된 행이 실패해야 하는지 정의하는 것임.
		#### Q4. 지연 환불 때문에 전체 기간을 매번 다시 계산해야 합니까?
		아님. `ingested_at` 워터마크로 신규·변경 환불을 찾고, 연결된 주문의 주문일 파티션만 다시 계산할 수 있음. 다만 최대 지연 기간을 알 수 없다면 최근 N일 lookback과 장기 지연 예외 큐를 함께 둬야 함.
		#### Q5. 재고 음수가 나오면 무조건 파이프라인을 중단합니까?
		업무 의미에 따라 다름. 판매 가능 재고에서 음수는 오류일 수 있지만, 예약·백오더를 허용하는 시스템에서는 정상일 수 있음. location과 재고 상태 grain을 먼저 정의한 뒤, 중단·경고·격리 기준을 구분해야 함.
		#### Q6. BigQuery로 옮기면 무엇을 바꾸겠습니까?
		실제 조회 패턴과 데이터량을 측정한 뒤 주문일 파티셔닝, 고객·상품 키 클러스터링, incremental merge 범위, 파티션 필터 강제 여부를 결정함. DuckDB의 작은 합성 데이터 결과를 BigQuery 성능 근거로 사용하지 않음.
		#### Q7. API·DB·File·Message 형태로 데이터를 제공할 때 무엇이 중요합니까?
		같은 지표 정의라도 consumer별 지연·스키마·실패 처리 요구가 다름. 데이터 계약에 필드 의미, grain, null 허용, 갱신 주기, 버전, 소유자, 장애 시 동작을 기록하고 계약 테스트와 관측 지표를 둠.
