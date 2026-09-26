# 예산·지출 트래커 설계: 거래 입력과 집계·검수를 나눈 이유<br>Designing a Budget and Expense Tracker: Separating Entry, Summaries, and Review

가계부에 거래를 기록했다고 해서 바로 지출을 판단할 수 있는 것은 아닙니다. 이번 달 지출이 예산 안에 있는지, 이전 달보다 늘었는지 확인하려면 같은 기록을 여러 기준으로 다시 묶어야 합니다. 입력한 금액이나 날짜가 잘못됐다면 자동으로 계산된 합계도 의도와 달라집니다.

Recording a transaction does not immediately tell you how to interpret your spending. To see whether expenses are within budget or have increased since the previous month, the same records must be grouped in different ways. If an amount or date is wrong, automatically calculated totals can also be misleading.

예산·지출 트래커는 이 반복 집계를 수식으로 처리하는 개인용 스프레드시트 템플릿입니다. 설계의 중심은 거래를 자동으로 수집하는 것이 아니라, 하나의 입력 표를 월별 합계와 예산 비교에 연결하는 것입니다. 이 글에서는 입력·설정·집계·검수를 나눈 구조와 현재 구현이 보장하지 않는 범위를 설명합니다.

The Budget & Expense Tracker is a personal spreadsheet template that handles these repeated calculations with formulas. Its central design connects one transaction log to monthly summaries and budget comparisons, rather than collecting transactions automatically. This article explains how input, configuration, summaries, and review are separated, along with the limits of the current implementation.

## 거래는 한곳에 기록하고, 설정과 결과는 분리했습니다<br>One Transaction Log, Separate Settings and Results

워크북은 Transactions, Categories, Monthly Summary, Dashboard, Instructions의 다섯 시트로 구성됩니다. Transactions에는 거래를 기록하고, Categories에는 허용된 카테고리와 월 예산을 둡니다. Monthly Summary는 월별 집계를 만들고, Dashboard는 선택한 월의 주요 지표와 차트를 보여줍니다. Instructions는 사용 안내를 담습니다.

The workbook has five sheets: Transactions, Categories, Monthly Summary, Dashboard, and Instructions. Transactions holds the records, while Categories contains permitted category names and monthly budget targets. Monthly Summary calculates monthly totals, Dashboard presents the selected month’s key figures and charts, and Instructions contains usage guidance.

이 구분은 같은 거래를 월별 표와 카테고리별 표에 각각 다시 입력하지 않도록 하는 구조입니다. 카테고리나 예산을 바꾸는 작업도 거래 기록과 분리됩니다. 다만 현재 Categories의 예산은 월별 이력을 따로 저장하지 않는 공통 목표값입니다. 목표를 바꾸면 그 값을 참조하는 과거 월의 예산 비교도 달라질 수 있으므로, 당시 예산을 고정해 보관하는 기능과는 구분해야 합니다.

This structure avoids entering the same transaction again in separate monthly and category tables. Changes to categories or budgets are also separated from transaction entry. However, the current Categories sheet stores shared targets, not a history of monthly budgets. Changing a target can therefore change budget comparisons for earlier months that reference it; this is not a system for preserving each month’s original budget.

## 금액의 부호와 거래 유형을 따로 해석하지 않도록 했습니다<br>Transaction Type Determines How Positive Amounts Are Used

Transactions의 입력 필드는 날짜, 설명, 유형, 카테고리, 결제 방식, 금액, 메모입니다. 금액은 양수로 기록하고, 유형은 Income 또는 Expense로 구분합니다. 지출이라는 이유로 금액에 음수를 붙이는 방식은 이 입력 규칙에 맞지 않습니다.

The transaction inputs are date, description, type, category, payment method, amount, and notes. Amounts are entered as positive numbers, with Income or Expense identifying the type. Entering a negative amount simply because the transaction is an expense does not follow this input rule.

열 위치도 고정돼 있습니다. A:F열에 날짜부터 금액까지 입력하고 H열에 메모를 둡니다. G열 Month는 거래 날짜를 해당 월의 마지막 날짜로 바꿔 집계 기준으로 사용하며, I열 Entry QA는 입력 검토 표시를 계산합니다. 이 두 열은 입력 칸이 아니라 수식 열입니다.

Column positions are fixed. Columns A:F hold the date through amount, and column H holds notes. Column G, Month, converts each transaction date to the final date of its month for grouping. Column I, Entry QA, calculates input review flags. These two columns contain formulas rather than user-entered data.

월별 수입과 지출은 유형과 월이 일치하는 금액을 SUMIFS로 더합니다. 카테고리별 지출에는 카테고리 조건이 추가됩니다. 따라서 월과 유형을 일관되게 기록하는 것이 집계의 전제이며, 실제 은행 거래와의 대조나 중복 거래 판별까지 수행하는 구조는 아닙니다.

Monthly income and expenses use SUMIFS to add amounts with matching types and months. Category spending adds a category condition. Consistent month and type values are therefore prerequisites for the summaries. This structure does not reconcile records with bank transactions or identify duplicate transactions.

## 자동 집계와 입력 검토는 서로 다른 역할입니다<br>Automatic Totals and Input Review Serve Different Purposes

Entry QA는 날짜가 숫자 값인지, 유형이 Income 또는 Expense인지, 카테고리가 지정 목록에 있는지, 금액이 숫자이며 0보다 큰지 확인합니다. 조건에 맞지 않으면 `REVIEW: invalid transaction`을 표시합니다. 여기서 QA는 입력값 가운데 검토가 필요한 항목을 표시하는 기능을 뜻합니다.

Entry QA checks whether the date is numeric, the type is Income or Expense, the category is in the permitted list, and the amount is numeric and greater than zero. It displays `REVIEW: invalid transaction` when these conditions are not met. Here, QA means identifying input values that need review.

중요한 한계는 집계 수식이 Entry QA의 결과를 제외 조건으로 사용하지 않는다는 점입니다. 예를 들어 날짜와 유형이 맞는 음수 지출은 경고가 표시돼도 지출 합계에 포함될 수 있습니다. 따라서 경고는 잘못된 거래를 차단하는 장치가 아니라, 합계를 해석하기 전에 사용자가 수정해야 할 항목을 알려주는 신호입니다.

A key limitation is that the summary formulas do not use Entry QA as an exclusion condition. For example, a negative expense with a matching date and type can still enter the expense total even when it has a warning. The flag therefore does not block invalid transactions; it identifies values the user must correct before interpreting the totals.

날짜가 비어 있으면 현재 QA 수식도 빈 결과를 반환합니다. 날짜 검사는 숫자 여부를 확인하는 수준이므로, 의미상 올바른 거래일인지까지 보장하지 않습니다. 또한 유형과 카테고리는 각각의 허용값을 확인하지만, Expense에 Salary를 선택하는 것처럼 두 값의 조합까지 검사하지는 않습니다. 경고가 없다는 사실을 입력 완성도나 거래 사실성의 증거로 볼 수 없는 이유입니다.

When the date is blank, the current QA formula also returns a blank result. Its date check tests whether the value is numeric, not whether it represents the correct transaction date. Type and category are checked against their permitted values independently; their relationship is not validated, such as when Salary is selected for an Expense. These limits mean that an absence of warnings does not establish completeness or factual accuracy.

## 주요 지표의 대상 월과 추이 차트의 기간을 분리했습니다<br>The Selected KPI Month and the Trend Period Are Separate

Dashboard의 B3는 주요 지표와 카테고리 비교에 사용할 월을 정합니다. 기본 수식은 가장 최근 거래가 속한 월의 마지막 날짜를 선택합니다. 거래의 Month 값도 월말 날짜이므로, 다른 월을 지정할 때는 그 월의 마지막 날짜를 입력해야 같은 기준으로 집계됩니다.

B3 on Dashboard selects the month used for the key figures and category comparisons. Its default formula selects the final date of the latest transaction month. Because the transaction Month values also use month-end dates, a manual selection must use the final date of the intended month to match the grouping key.

반면 Monthly Summary의 B4는 12개월 추이 구간의 종료 월을 정합니다. 비어 있으면 가장 최근 거래 월을 사용하고, 날짜를 입력하면 그 날짜가 속한 월까지의 12개월을 표시합니다. B4를 지우면 자동 선택으로 돌아갑니다. B3에 날짜를 직접 입력하는 것은 기본 수식을 대체하는 것이므로, 같은 방식으로 자동 선택이 복원된다고 보면 안 됩니다.

B4 on Monthly Summary instead sets the end month of the 12-month trend window. When blank, it uses the latest transaction month. Entering a date selects the 12 months ending in that date’s month. Clearing B4 restores automatic selection. Entering a date in B3 replaces its default formula, so its automatic selection does not recover in the same way.

두 설정을 나누면 특정 월의 예산 비교와 장기 추이를 각각 확인할 수 있습니다. 그 대신 화면의 주요 지표와 추이 차트가 서로 다른 기간을 가리킬 수 있다는 점을 설명해야 합니다. 현재 구현에서 두 기간을 자동으로 동기화한다고 주장해서는 안 됩니다.

Separating these settings allows a specific month’s budget comparison and a longer trend to be examined independently. The tradeoff is that the headline figures and trend chart can refer to different periods. The current implementation should not be described as synchronizing the two automatically.

## 지표 이름보다 계산 정의를 먼저 확인해야 합니다<br>Metric Definitions Matter More Than Their Labels

Variance는 예산에서 실제 지출을 뺀 값입니다. 양수이면 해당 예산이 남아 있고, 음수이면 초과한 상태입니다. Net Cash Flow는 입력된 수입에서 지출을 뺀 금액이고, Savings Rate는 이 차이를 수입으로 나눈 비율입니다. 수입이 0일 때는 수식의 오류 처리에 따라 0%로 표시됩니다.

Variance is budget minus actual spending. A positive value means budget remains, while a negative value indicates an overrun. Net Cash Flow is recorded income minus recorded expenses, and Savings Rate divides that difference by income. If income is zero, the formula’s error handling displays 0%.

계산 정의만 놓고 보면 수입 1,000과 지출 120은 순현금흐름 880, 저축률 88%에 해당합니다. 같은 지출의 카테고리 예산이 300이라면 차이는 180입니다. 이는 수식 의미를 설명하기 위한 계산 예시이며, 실제 사용자 성과나 앱 화면에서 얻은 실행 결과는 아닙니다.

Under these definitions, income of 1,000 and expenses of 120 imply net cash flow of 880 and a savings rate of 88%. If the category budget for that expense is 300, its variance is 180. These are arithmetic examples explaining the formulas, not customer outcomes or results obtained from a live application run.

특히 기본 카테고리의 Savings & Goals는 Expense로 분류됩니다. 저축 계좌로 옮긴 돈을 이 항목의 지출로 기록하면 표시되는 저축률도 낮아집니다. 따라서 Savings Rate는 입력된 현금흐름의 잔여 비율로 해석해야 하며, 계좌 간 이동을 반영한 전체 자산의 저축 성과나 실제 잔액을 뜻하지는 않습니다.

In particular, the default Savings & Goals category is classified as Expense. Recording a transfer to a savings account as an expense in that category lowers the displayed savings rate. Savings Rate should therefore be interpreted as the remaining share of recorded cash flow, not as savings performance across all assets or an actual account balance after accounting for transfers.

## 빠른 입력은 선택 기능이며, 준비된 입력 범위는 999행입니다<br>Quick Entry Is Optional, with 999 Prepared Input Rows

기본 집계는 워크북 수식으로 동작하고, Google Sheets용 Apps Script는 거래 입력을 돕는 선택 기능입니다. 이 메뉴는 날짜·유형·카테고리·금액 등을 입력받으며 은행이나 카드사 데이터를 가져오지 않습니다. 날짜는 YYYY-MM-DD 형식으로 받고, 존재하지 않는 날짜가 다음 달로 넘어가 처리되지 않도록 연·월·일을 다시 비교합니다.

The workbook formulas perform the core calculations, while the Google Sheets Apps Script is an optional entry aid. Its menu asks for the date, type, category, amount, and other fields; it does not import bank or card data. Dates use YYYY-MM-DD, and the parser compares the resulting year, month, and day with the input to reject impossible dates rather than letting them roll into another month.

빠른 입력은 Transactions의 7행부터 1005행까지에서 입력 필드가 모두 비어 있는 첫 행을 찾습니다. Month 수식은 빈 입력 행 여부를 판단할 때 제외하며, 일부 값이 이미 있는 행은 덮어쓰지 않습니다. 사용할 행이 없으면 경고를 표시하고 추가 쓰기를 중단합니다.

Quick entry searches rows 7 through 1005 of Transactions for the first row whose input fields are all empty. It ignores the Month formula when identifying an empty input slot and does not overwrite partially filled rows. If no row is available, it displays a capacity warning and stops without adding the transaction.

이 999행은 한 달마다 새로 생기는 한도가 아니라 준비된 입력 범위 전체입니다. 여러 달의 거래를 같은 표에 기록할 수 있지만, 수식의 참조 범위 밖으로 직접 입력한 거래까지 집계한다고 볼 수는 없습니다. 공간을 정리하려면 먼저 파일을 백업해야 하며, 기존 거래를 지우면 현재 파일의 과거 집계도 바뀝니다.

The 999 rows are the total prepared input range, not a capacity that resets each month. Transactions from several months can share the log, but entries made directly outside the formulas’ reference ranges should not be assumed to appear in totals. Back up the workbook before clearing space; deleting earlier transactions also changes historical totals in the current file.

## 로컬 테스트로 확인한 범위와 아직 별도로 확인할 부분<br>What the Local Tests Establish—and What They Do Not

이번 검수에서는 배포용 Apps Script 소스를 직접 불러오는 기존 로컬 테스트 9개를 실행해 모두 통과한 것을 확인했습니다. 테스트는 날짜 해석과 거래 유형 정규화 함수를 대상으로 합니다. YYYY-MM-DD 입력, 빈 날짜의 기본값, 지원하지 않는 날짜 형식, 존재하지 않는 일자와 월, 윤년 처리, 유형의 대소문자·공백 처리 등을 확인합니다.

In this review, all nine existing local tests passed. They load the supplied Apps Script source directly and exercise the date parser and transaction type normalizer. Coverage includes YYYY-MM-DD input, the default for a blank date, unsupported formats, invalid days and months, leap-year handling, and case and whitespace handling for transaction types.

이 결과는 두 함수가 해당 테스트 조건에서 동작했다는 근거입니다. 빠른 입력 메뉴 전체, 999행 한도의 실제 화면 동작, 워크북 수식 재계산과 차트 표시까지 검증한 결과는 아닙니다. 입력 범위와 집계 조건, QA 표시의 한계는 워크북 생성 소스와 스크립트를 검토해 확인했으며, 실제 Excel·Google Sheets에서의 동작 검증과는 구분합니다.

These results establish that the two functions behaved as expected under the tested conditions. They do not validate the full quick-entry menu, capacity handling in the live interface, workbook recalculation, or chart rendering. Input ranges, aggregation conditions, and QA limitations were checked in the workbook-generation source and script; that review is distinct from testing behavior in Excel or Google Sheets.

제품에 포함된 샘플은 실제 고객 거래가 아닌 합성 데이터입니다. 이번 검수에서 고객 업무의 시간 절감이나 지출 개선 효과를 측정하지 않았으므로, 자동화의 효과를 그런 성과로 표현하지 않습니다.

The product’s samples are synthetic, not actual customer transactions. This review did not measure time savings in customer workflows or improvements in spending, so those outcomes are not claimed as evidence of the automation’s value.

## 현재 설계가 맞는 작업과 추가 설계가 필요한 작업<br>Where the Current Design Fits—and Where It Needs More Work

이 트래커는 정해진 구조에 거래를 입력하고, 공통 예산과 비교하며, 월별 흐름을 살펴보는 개인 예산 관리에 초점을 둡니다. 자동 수집, 월별 예산 이력 보존, 계좌 간 이체 처리, 중복 거래 판별, 외부 잔액 대조에는 추가 규칙이나 별도 설계가 필요합니다. 전문적인 재무·투자·세금·법률 자문을 제공하는 도구도 아닙니다.

The tracker focuses on personal budgeting through a fixed transaction structure, shared budget targets, and monthly trends. Automatic imports, historical budget preservation, account transfers, duplicate detection, and reconciliation with external balances require additional rules or a separate design. It is not a tool for professional financial, investment, tax, or legal advice.

이 제품에서 중요한 것은 자동으로 계산되는 숫자의 양보다 그 숫자가 어떤 입력과 조건에서 만들어지는지 설명할 수 있다는 점입니다. 거래 입력, 예산 설정, 기간 선택, 검토 표시를 나누면 그 관계를 확인하기 쉬워집니다. 다음 개선에서도 입력의 유효성, 집계에 포함할 조건, 과거 기록을 보존할 방식부터 정해야 합니다.

The important point is not how many numbers the product calculates automatically, but whether those numbers can be explained in terms of their inputs and conditions. Separating transaction entry, budget settings, period selection, and review flags makes those relationships easier to inspect. Further improvements should begin by defining valid inputs, aggregation eligibility, and how historical records will be preserved.

---
**게시 설정 — 본문 제외**
**Publishing settings — exclude from the article**

메타 설명: 예산·지출 트래커의 입력 구조, 월별 집계, 오류 표시를 나눈 설계 이유와 실제 구현·검증 범위·한계를 설명합니다.

Meta description: Explore the design of a budget tracker: transaction inputs, monthly summaries, review flags, tested behavior, and implementation limits.

태그: 제품 설계, 예산 트래커, 지출 관리, Google Sheets, 스프레드시트 자동화

Tags: Product Design, Budget Tracker, Expense Tracking, Google Sheets, Spreadsheet Automation

slug: budget-expense-tracker-design

**검수 메모 — 본문 제외**
**Review notes — exclude from the article**

근거 파일: `build_workbook.mjs`, `budget_tracker_script.gs`, `QUICK_START.md`, `test_budget_tracker_script.mjs`. 제품의 날짜·유형 테스트 9개 통과와 저장소 전체 검증은 별개입니다.

Source files: `build_workbook.mjs`, `budget_tracker_script.gs`, `QUICK_START.md`, and `test_budget_tracker_script.mjs`. Passing the nine product date/type tests is distinct from repository-wide verification.