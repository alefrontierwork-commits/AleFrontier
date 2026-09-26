# 소규모 셀러의 주문·재고 대시보드: KPI 5개와 오류 확인<br>An Order and Inventory Dashboard for Small Sellers: Five KPIs and Error Checks

주문과 재고를 매번 손으로 집계하고 있나요? 이 템플릿은 데이터 분석을 소규모 판매 운영에 적용해요. 주문 파일 하나와 재고 목록 하나를 정해진 형식으로 준비하면 운영 현황을 요약할 수 있어요.

Are you still adding up orders and checking stock by hand? This template brings data analysis into a small seller’s daily operations. Prepare one order file and one inventory list in the required format to summarize your operating data.

## 개념: 지표와 집계 범위<br>Concepts: Metrics and Reporting Scope

### 1. KPI 5개의 뜻<br>1. What the Five KPIs Mean

KPI는 운영 상태를 보여주는 핵심 지표예요. 자동차 계기판처럼 각 숫자의 뜻을 구분해야 해요. SKU는 상품·옵션을 구분하는 코드예요. 재주문점은 재고 보충을 검토하는 기준 수량이에요.

KPIs are key indicators of operating conditions. Like gauges on a car’s dashboard, each number has a different meaning. A SKU identifies a product or variant. The reorder point is the stock level that triggers a replenishment review.

NET SALES는 대상 행의 수량×단가 합계로, 환불·수수료 차감 후 정산액은 아니에요. FULFILLED ORDERS는 대상 채널+주문 ID를 한 번씩 세며 Paid도 포함해요. UNITS SOLD는 대상 행의 수량 합계예요. UNITS AT RISK는 재주문점 이하 SKU의 보유량 합계이고, LOW-STOCK SKUS는 그 개수예요. 보유량 8·재주문점 10이면 위험 수량에는 부족분 2가 아닌 8이 더해져요.

NET SALES sums quantity × unit price for eligible lines; it is not a settlement total after refunds and fees. FULFILLED ORDERS counts each eligible Channel + OrderID once and includes Paid orders. UNITS SOLD sums eligible line quantities. UNITS AT RISK sums stock on hand for SKUs at or below their reorder points; LOW-STOCK SKUS counts those SKUs. With 8 units on hand and a reorder point of 10, the units-at-risk total increases by 8, not the shortfall of 2.

### 2. QA와 기간 확인<br>2. Check QA and the Reporting Period

QA는 입력 오류 점검이에요. Paid·Shipped·Delivered 중 QA가 없는 행만 매출·주문·수량에 포함돼요. 필수값 누락, 동일 행, 잘못된 상태·날짜·수량·단가를 표시해요. 경고가 없어도 원본의 완전성을 보증하지는 않아요.

QA checks for input errors. Sales, orders, and units include only Paid, Shipped, or Delivered lines without QA flags. Checks flag missing required values, identical lines, and invalid statuses, dates, quantities, or prices. A clear QA result does not guarantee that the source export is complete.

카드는 입력 전체 기간을 집계해요. 월별 표·차트는 기본적으로 최근 주문 월까지 12개월이에요. 하단 [Monthly Summary] → [B4]의 날짜로 종료 월을 바꿔요. 이 설정은 KPI 카드를 바꾸지 않아요.

KPI cards cover the entire input period. By default, the monthly table and chart show 12 months ending in the latest order month. Use the date in the bottom [Monthly Summary] tab → [B4] to change the end month. This setting does not change the KPI cards.

### 3. 입력과 기능 한계<br>3. Input Requirements and Limits

Orders 입력은 A7:H506의 500행까지예요. 날짜·금액은 날짜값·숫자로 넣고 통화는 통일해요. I:L 수식은 보존하고 Inventory는 SKU당 한 행으로 정리해요. 실시간 연동·파일 병합·데이터 대행 보관·복구·정합성 수정·예측·발주·회계 서비스는 없어요. 취소·반품 행은 제외하며 환불액으로 차감하지 않아요.

Orders accepts up to 500 lines in A7:H506. Use spreadsheet date values and numeric amounts in a single currency. Preserve formulas in I:L and keep one Inventory row per SKU. The template provides no live integrations, file merging, managed data storage, recovery, reconciliation, forecasting, purchasing, or accounting services. Cancelled and Returned lines are excluded rather than subtracted as refund adjustments.

## 실습: 수량 오류 수정하기<br>Exercise: Fix a Quantity Error

합성 주문 하나로 오류와 해결을 확인해요. 아래 수치는 수식에 따른 기대값이며 Excel·Google Sheets에서 직접 실행한 결과는 아니에요.

Use one synthetic order to check an error and its correction. The figures below are expected values derived from the formulas, not results from an Excel or Google Sheets execution.

### STEP 1. 사본 준비<br>STEP 1. Prepare a Copy

연습용 사본에서 ① 하단 [Orders] 클릭 → ② [A7:H506] 선택 → ③ 셀 내용만 지워요. 행·I:L 수식·재고 입력은 유지해요.

In a practice copy, ① click [Orders] at the bottom → ② select [A7:H506] → ③ clear cell contents only. Keep the rows, formulas in I:L, and inventory inputs intact.

### STEP 2. 오류 입력<br>STEP 2. Enter an Invalid Quantity

7행에 아래 값을 넣어요. 수량 0은 의도한 오류이며 통화는 USD예요.

Enter the values below in row 7. A quantity of 0 is intentional; the currency is USD.

```text
A7  OrderID    TEST-001
B7  OrderDate  =DATE(2026,9,16)
C7  Channel    Demo
D7  SKU        SKU-ALPHA
E7  Product    Desk Organizer
F7  Status     Paid
G7  Quantity   0
H7  UnitPrice  28
```

### STEP 3. 원인 확인<br>STEP 3. Identify the Cause

① [Orders] 오른쪽 [K7] → ② 하단 [Dashboard]를 확인해요. 기대값은 invalid quantity 경고 1행, 매출·주문·수량 모두 0이에요. 다르면 남은 샘플부터 확인해요.

① Check [K7] on the right of [Orders] → ② open [Dashboard] at the bottom. Expect one invalid quantity warning and zero sales, orders, and units. If the values differ, first check for leftover sample rows.

### STEP 4. 수정 후 비교<br>STEP 4. Correct and Compare

① [Orders] → [G7]을 2로 변경 → ② [K7] 경고 해제 확인 → ③ [Dashboard] 확인 순서예요. 기대값은 매출 56·주문 1·수량 2예요. 다르면 QA 이유와 I:L 수식을 확인해요.

① In [Orders], change [G7] to 2 → ② confirm the [K7] warning clears → ③ check [Dashboard]. Expect sales of 56, one order, and two units. If results differ, check the QA message and formulas in I:L.

### STEP 5. 월별 검증<br>STEP 5. Validate the Monthly Result

하단 [Monthly Summary]의 B4를 비워요. 2026년 9월의 기대값도 56·1·2예요. 파일명·사용 환경·기대값·실제값·차이·조치를 기록해 다음 입력에도 재사용해요.

Clear B4 in the bottom [Monthly Summary] tab. September 2026 should also show 56, 1, and 2. Record the filename, application, expected values, actual values, differences, and corrective actions; reuse the record for your next import.

## Q&A<br>Questions and Answers

### Q1. 같은 주문 ID가 여러 행이어도 되나요?<br>Can the Same Order ID Appear on Several Lines?

네, 서로 다른 상품 행은 가능해요.<br>채널+주문 ID는 한 번만 세요.<br>매출·수량은 각 유효 행을 더해요.<br>A:H가 같으면 모든 사본에 경고가 떠요.<br>[Orders] 오른쪽 [Order QA]를 원본과 대조해요.<br>주문 수는 최초 유효 월, 매출·수량은 각 행의 월에 반영돼요.

Yes, different product lines can share an order ID.<br>Each Channel + OrderID is counted once.<br>Sales and units sum each eligible line.<br>Identical A:H values flag every copy.<br>Compare [Order QA] on the right of [Orders] with your source.<br>The order count belongs to the earliest eligible month; sales and units follow each line’s month.

### Q2. 500행을 넘으면요?<br>What Happens Above 500 Lines?

주문 500건이 아닌 상세 500행 기준이에요.<br>506행 아래 입력은 용량 경고를 만들어요.<br>매출·주문·수량과 월별 값이 #N/A로 막혀요.<br>주문 단위로 묶어 사본별 500행 이내로 나눠요.<br>파일 간 주문 수 합산에는 중복 검증이 필요해요.

The limit is 500 order lines, not 500 orders.<br>Input below row 506 triggers a capacity warning.<br>Sales, orders, units, and monthly figures are blocked with #N/A.<br>Keep each order together and split the input into copies of no more than 500 lines.<br>Check for duplicate orders before adding order counts across files.

### Q3. 월을 바꾸면 카드도 바뀌나요?<br>Does Changing the Month Change the Cards?

아니요, 카드는 전체 기간이에요.<br>하단 [Monthly Summary] → [B4]를 확인해요.<br>날짜를 넣으면 월별 종료 월만 바뀌어요.<br>비우면 최근 주문 월로 돌아가요.<br>이번 달 수치는 월별 표의 해당 행에서 읽어요.

No. Cards cover the entire input period.<br>Check the bottom [Monthly Summary] tab → [B4].<br>Entering a date changes only the end month of the monthly view.<br>Clearing it restores the latest order month.<br>Read this month’s figures from its row in the monthly table.

## 정리<br>Conclusion

QA와 집계 기간을 먼저 확인하고 재고 위험 수량을 발주량과 구분해요. 샘플부터 시작해보세요. 다음 편은 주문 파일 입력 점검이에요. 새 글은 이메일로 구독하고, 궁금한 점은 댓글로 남겨주세요.

Check QA and the reporting period first, and distinguish units at risk from quantities to order. Start with the sample. The next post will cover order-file input checks. Subscribe by email for new posts, and leave your questions in the comments.

---

## 워드프레스 게시 설정<br>WordPress Publishing Settings

### 메타 설명<br>Meta Description

주문·재고 KPI 5개의 의미와 집계 범위를 확인하고, 샘플 주문의 수량 오류를 수정하는 방법을 익혀보세요.

Understand five order and inventory KPIs, check reporting periods, and fix a sample order’s quantity error.

### 태그<br>Tags

이커머스, 주문관리, 재고관리, KPI, 대시보드, 엑셀, 구글시트, 데이터분석, 데이터품질, 소규모셀러

Ecommerce, Order Management, Inventory Management, KPI, Dashboard, Excel, Google Sheets, Data Analysis, Data Quality, Small Business

slug: ecommerce-order-inventory-dashboard-kpi

### 내부 링크 삽입 자리<br>Internal Link Placeholders

- QA 설명 뒤: 데이터 클렌징·중복 확인 관련 글.
- After the QA explanation: a post about data cleaning and duplicate checks.
- 입력 한계 뒤: 주문 파일 형식 점검 관련 글.
- After input limits: a post about checking order-file formats.
- 결론 뒤: 대시보드 시작 가이드.
- After the conclusion: the dashboard getting-started guide.

### 편집 메모 — 본문에서 제외<br>Editorial Notes — Exclude from the Article

실제 발행 글의 제목·URL을 확인해 링크를 연결하고, 미발행 자리표시는 제거해주세요. 이메일 구독 기능도 확인한 뒤 게시해주세요.

Link to verified titles and URLs of published posts, and remove unused placeholders. Confirm the email subscription feature before publication.

STEP 4 다음 이미지 자리: 수량 수정 후 매출 56·주문 1·판매 수량 2를 보여주는 대시보드. 실제 실행 화면을 촬영했을 때만 사용해주세요.

Image placement after STEP 4: a dashboard showing sales of 56, one order, and two units after correcting the quantity. Use only a screenshot captured from an actual run.

상품 범위·빠른 시작 가이드·생성 수식에 근거했어요. 실습 수치는 기대값이며 Excel·Google Sheets 화면 실행은 하지 않았어요.

The content is based on the product scope, quick-start guide, and workbook-generation formulas. Exercise figures are expected values; the exercise has not been run in the Excel or Google Sheets interface.

