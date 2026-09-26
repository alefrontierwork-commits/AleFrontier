# Google Sheets 가계부 자동화: 예산·지출 비교와 입력 오류 수정<br>Google Sheets Budget Tracker: Compare Spending and Fix Entry Errors

거래는 적었는데 이번 달 잔액이 이상한가요? 이 Google Sheets 가계부 템플릿은 거래를 합산하고 예산과 비교해줘요. 자동화되는 것은 계산이며, 거래 입력과 원본 대조는 직접 해야 해요.

Have you recorded your transactions but found that this month’s balance looks wrong? This Google Sheets budget template totals your entries and compares spending with your budget. It automates the calculations; you still enter transactions and check them against your records.

## 개념: 숫자를 읽기 전에 확인할 세 가지<br>Concepts: Three Things to Check Before Reading the Numbers

### 1. 예산 잔액과 현금흐름의 차이<br>1. Budget Variance vs. Cash Flow

Variance는 예산에서 지출을 뺀 값이에요. 장보기 예산 300에 지출 120이면 180이 남아요. 순현금흐름은 수입에서 지출을 뺀 값이에요. 공통 예산을 바꾸면 과거 월의 비교값도 바뀌어요.

Variance is budget minus spending. A grocery budget of 300 with spending of 120 leaves 180. Net cash flow is income minus expenses. Changing the shared budget targets also changes comparisons for earlier months.

화면의 저축률은 순현금흐름÷수입이에요. 수입이 0이면 계산식은 0%를 표시해요. Savings & Goals에 저축 이체를 지출로 넣으면 이 비율도 낮아져요. 따라서 실제 자산의 저축 성과와는 구분해주세요.

The displayed savings rate is net cash flow divided by income. If income is zero, the formula displays 0%. Recording a savings transfer as an expense under Savings & Goals lowers this rate. Treat it separately from a measure of savings across your actual assets.

### 2. 대상 월과 차트 기간의 차이<br>2. Selected Month vs. Chart Period

달력 한 장과 여러 달의 흐름은 달라요. 하단 [Dashboard] → [B3]는 KPI 대상 월의 월말 날짜예요. [Monthly Summary] → [B4]는 12개월 차트의 종료 월이에요. B4를 비우면 최근 거래 월을 쓰며 두 설정은 별개예요.

One calendar page is different from a view across several months. In the bottom [Dashboard] tab → [B3], the month-end date selects the KPI month. [Monthly Summary] → [B4] sets the end month of the 12-month chart. Leaving B4 empty uses the latest transaction month; the two settings are independent.

### 3. 경고는 집계 차단이 아니에요<br>3. A Warning Does Not Block a Transaction

[Transactions] 오른쪽 I열의 Entry QA는 입력 오류 점검이에요. 날짜·유형·카테고리·금액의 일부 오류를 표시해요. 경고가 있어도 거래는 합계에 반영될 수 있어요. 날짜가 비면 경고도 비므로 누락을 따로 확인해주세요. 금액은 양수, 유형은 Income 또는 Expense로 구분해요.

Entry QA in column I on the right of [Transactions] checks inputs. It flags certain date, type, category, and amount errors. A flagged transaction may still affect totals. A blank date also leaves the warning blank, so check missing inputs separately. Enter positive amounts and use Income or Expense to distinguish the transaction type.

## 실습: 음수 지출을 고쳐 결과 비교하기<br>Exercise: Correct a Negative Expense and Compare Results

가상 거래 두 건과 기본 달러 표시로 연습해요. 아래 값은 수식에 따른 기대값이며 실제 Sheets 화면 실행 결과는 아니에요.

Practice with two fictional transactions and the default dollar formatting. The figures below are expected values derived from the formulas, not results from a live Sheets run.

### STEP 1. 연습용 사본 준비<br>STEP 1. Prepare a Practice Copy

백업 후 별도 사본에서 ① 하단 [Transactions] 클릭 → ② A7:F1005와 H7:H1005의 내용만 지워요. 행과 G·I열 수식은 남겨요.

Back up the original and use a separate copy. ① Click [Transactions] at the bottom → ② clear only the contents of A7:F1005 and H7:H1005. Keep the rows and formulas in G and I.

### STEP 2. 예산과 거래 입력<br>STEP 2. Enter the Budget and Transactions

하단 [Categories]의 Groceries 행 B9에 300을 넣어요. [Transactions]의 A:F에 아래 두 행을 넣고, 날짜는 DATE 수식으로 입력해요. -120은 의도한 오류예요.

Enter 300 in B9, the Groceries row in the bottom [Categories] tab. Enter the two rows below in A:F on [Transactions], using DATE formulas for the dates. The -120 amount is intentional.

<table header-row="true">
<tr><td>행<br>Row</td><td>A: 날짜<br>Date</td><td>B: 설명<br>Description</td><td>C: 유형<br>Type</td><td>D: 카테고리<br>Category</td><td>E: 결제 방식<br>Payment Method</td><td>F: 금액<br>Amount</td></tr>
<tr><td>7</td><td>=DATE(2026,9,1)</td><td>Practice income</td><td>Income</td><td>Salary</td><td>Bank Transfer</td><td>1000</td></tr>
<tr><td>8</td><td>=DATE(2026,9,2)</td><td>Practice groceries</td><td>Expense</td><td>Groceries</td><td>Card</td><td>-120</td></tr>
</table>

### STEP 3. 확인할 월 설정<br>STEP 3. Select the Reporting Month

① 하단 [Dashboard] → [B3]에 =DATE(2026,9,30) 입력 → ② [Monthly Summary] → [B4]에도 입력해요. B3의 자동 수식을 바꾸므로 다음 달에도 확인해야 해요.

① In the bottom [Dashboard] tab → [B3], enter =DATE(2026,9,30) → ② enter it in [Monthly Summary] → [B4] too. This replaces the automatic formula in B3, so check that cell again next month.

### STEP 4. 경고와 왜곡된 값 확인<br>STEP 4. Check the Warning and Distorted Totals

[Transactions] 오른쪽 I8에 아래 경고가 예상돼요. 두 거래만 있다면 지출 -120·순현금흐름 1,120·저축률 112%가 계산돼요. 경고가 거래를 제외하지 않아 생기는 왜곡이에요.

Expect the warning below in I8 on the right of [Transactions]. With only the two entries, the formulas produce expenses of -120, net cash flow of 1,120, and a savings rate of 112%. These distorted results occur because the warning does not exclude the transaction.

```text
REVIEW: invalid transaction
```

### STEP 5. 금액 수정<br>STEP 5. Correct the Amount

① [Transactions] → [F8]을 120으로 변경 → ② [I8] 경고 해제 확인 → ③ [Dashboard] 결과를 대조해요.

① In [Transactions], change [F8] to 120 → ② confirm that [I8] clears → ③ compare the results on [Dashboard].

### STEP 6. 검증 기록 남기기<br>STEP 6. Save a Validation Record

수입 1,000·지출 120·순현금흐름 880·저축률 88%가 기대값이에요. Groceries 지출은 120, 잔액은 180이에요. 다르면 남은 샘플·대상 월·G열 수식을 확인해요. 아래 기록을 다음 입력에도 재사용해요.

Expect income of 1,000, expenses of 120, net cash flow of 880, and a savings rate of 88%. Groceries spending is 120 and its budget variance is 180. If results differ, check leftover samples, the selected month, and column G formulas. Reuse the record below for your next entries.

```text
파일명:
사용 환경:
대상 월:
기대값:
실제값:
차이와 조치:
```

```text
Filename:
Application:
Selected month:
Expected values:
Actual values:
Differences and corrective actions:
```

## Q&A<br>Questions and Answers

### Q1. 은행 거래도 자동으로 가져오나요?<br>Does It Automatically Import Bank Transactions?

은행 연동은 없어요.<br>하단 [Transactions]에 직접 입력해요.<br>선택 스크립트는 수기 입력을 도와줘요.<br>설치된 경우 상단 [Budget Tracker] → [Add Transaction]을 써요.<br>입력값은 실제 거래와 직접 대조해주세요.

There is no bank integration.<br>Enter transactions in [Transactions] at the bottom.<br>The optional script assists manual entry.<br>If installed, use [Budget Tracker] → [Add Transaction] at the top.<br>Check your entries against your actual transaction records.

### Q2. 합계에 거래가 안 보이면요?<br>What If a Transaction Is Missing from the Totals?

하단 [Transactions]의 I열을 확인해요.<br>날짜·유형·카테고리·양수 금액을 점검해요.<br>빈 날짜와 G열 수식도 확인해요.<br>[Dashboard] B3는 대상 월말이어야 해요.<br>차트만 다르면 [Monthly Summary] B4를 보세요.

Check column I in the bottom [Transactions] tab.<br>Check the date, type, category, and positive amount.<br>Also check blank dates and column G formulas.<br>[Dashboard] B3 must hold the selected month’s final date.<br>If only the chart differs, check [Monthly Summary] B4.

### Q3. 999행을 모두 쓰면요?<br>What Happens When All 999 Rows Are Used?

입력 범위는 7~1005행이에요.<br>빠른 입력 메뉴는 빈 입력 행이 없으면 멈춰요.<br>직접 입력까지 막지는 않아요.<br>범위 밖 집계를 기대하지 말고 백업 후 정리해요.<br>거래를 지우면 과거 집계도 바뀌므로 백업을 보관해요.

The prepared input range is rows 7–1005.<br>The quick-entry menu stops when no empty input row remains.<br>It does not block direct cell entry.<br>Do not assume entries outside the range are included; back up before clearing entries.<br>Deleting transactions changes historical totals too, so keep the backup.

## 정리: 입력 오류와 대상 월부터 확인해요<br>Conclusion: Check Input Errors and the Selected Month First

경고를 해결한 뒤 대상 월과 예산 잔액을 확인해요. 작은 실습부터 시작해보세요. 다음 편은 카테고리·예산 설정이에요. 새 글은 이메일로 구독하고 질문은 댓글로 남겨주세요.

Resolve warnings, then check the selected month and budget variance. Start with the small exercise. The next post will cover categories and budget targets. Subscribe by email for new posts, and leave your questions in the comments.

---

## 워드프레스 게시 설정 — 본문 제외<br>WordPress Publishing Settings — Exclude from the Article

### 메타 설명<br>Meta Description

Google Sheets 가계부로 예산과 지출을 비교해보세요. 음수 지출 오류를 고치고 대상 월, 현금흐름, 999행 입력 범위를 확인하는 실습을 안내해요.

Compare budgets and spending in Google Sheets. Fix negative expense entries, check monthly totals, and understand the 999-row input range.

### 태그<br>Tags

가계부, 가계부자동화, 구글스프레드시트, 예산관리, 지출관리, 가계부템플릿, 월별예산, 현금흐름, 저축률, 입력오류

Budgeting, Budget Automation, Google Sheets, Budget Planning, Expense Tracking, Budget Template, Monthly Budget, Cash Flow, Savings Rate, Input Errors

slug: google-sheets-budget-tracker-entry-errors

### 내부 링크 자리<br>Internal Link Placeholders

- 개념 뒤: 가계부 템플릿 시작 가이드.
- After the concepts: a getting-started guide for the budget template.
- 실습 뒤: 카테고리와 월별 예산 설정.
- After the exercise: setting categories and monthly budgets.
- 결론 뒤: 월별 대시보드 읽는 방법.
- After the conclusion: reading the monthly dashboard.

실제 발행 글의 제목·URL을 연결하고 미발행 자리표시는 제거해주세요.

Link to the verified titles and URLs of published posts, and remove unused placeholders.

### 이미지·편집 메모<br>Image and Editorial Notes

STEP 6 뒤 이미지 자리. 대체 텍스트: 가상 거래 수정 후 수입 1,000, 지출 120, 순현금흐름 880, 저축률 88%, 장보기 잔액 180을 보여주는 대시보드.

Image placement after STEP 6. Alt text: Dashboard showing income of 1,000, expenses of 120, net cash flow of 880, a savings rate of 88%, and a Groceries budget variance of 180 after correcting the fictional transaction.

실제 실습 화면을 확인한 뒤 이미지를 넣어주세요. 이메일 구독 기능과 다음 편 발행 계획을 확인한 뒤 관련 문구를 게시해주세요.

Add the image after checking the exercise in the actual spreadsheet. Confirm the email subscription feature and the next-post plan before publishing those invitations.

개인 예산 정리용 템플릿이며 회계·재무 자문 서비스는 아니에요. 실습은 USD 한 통화를 가정하며 다른 카테고리 예산은 유지해요. 180은 Groceries의 잔액이지 전체 예산 잔액이 아니에요.

This template is for personal budget organization, not an accounting or financial advisory service. The exercise assumes one currency, USD, and leaves other category budgets unchanged. The 180 variance belongs to Groceries, not the total budget.

B3에 날짜를 직접 넣으면 자동 월 선택 수식이 대체돼요. B4만 비우면 차트 기간만 자동으로 돌아오며, B3의 수식까지 복원되지는 않아요.

Entering a date in B3 replaces its automatic month-selection formula. Clearing B4 restores only automatic chart-period selection; it does not restore the formula in B3.

근거: 상품 설명·빠른 시작 가이드·워크북 생성 수식·빠른 입력 스크립트. Google Sheets 화면 실행은 하지 않았으며 본문의 수치는 기대값으로 표시했어요.

Sources: the product listing, quick-start guide, workbook-generation formulas, and quick-entry script. No Google Sheets interface run was performed, and the article labels its figures as expected values.

