# 소규모 운영 데이터: 먼저 검토할 항목과 템플릿의 범위

주문, 지출, 재고 데이터는 같은 업무 안에서도 서로 다른 형식으로 들어오기 쉽습니다. 합계나 차트를 보기 전에 어떤 열을 사용할지, 누락과 중복을 어떤 기준으로 검토할지부터 정해야 합니다. 정해진 입력 구조와 검토 표시는 문제를 확인할 출발점을 만들지만, 원본 데이터가 완전하거나 정확하다는 증거는 아닙니다.

이 글은 AleFrontier Data Cleaning Toolkit의 현재 입력 구조와 검토 방식을 설명합니다. 이 템플릿은 주문·고객 데이터의 첫 검토를 돕는 자기주도형 도구이며, 사용자가 원본 데이터와 검토 결과를 직접 판단하는 전제를 둡니다.

## 소규모 주문 데이터에서 먼저 확인할 네 가지

### 중복된 OrderID

동일한 `OrderID`가 두 번 이상 나타나면 같은 주문이 중복 입력된 것인지, 서로 다른 기록에 같은 번호가 붙은 것인지 표만으로는 판단할 수 없습니다. 따라서 원본 `Input` 탭에서 줄을 바로 지우기보다 원본 맥락을 확인해야 합니다.

Google Sheets에서 선택적으로 제공되는 Apps Script를 실행하면 `Cleaned` 탭은 비어 있지 않은 중복 `OrderID`의 첫 번째 행만 남깁니다. 이는 정리본을 만들기 위한 정해진 처리 규칙일 뿐, 첫 번째 행이 언제나 정확하다는 판정은 아닙니다. 어떤 기록을 유지할지는 사용자가 원본 정보로 확인해야 합니다.

### CustomerName 또는 Email 누락

이 템플릿의 행 단위 QA는 `CustomerName` 또는 `Email`이 비어 있는 경우를 검토 항목으로 표시합니다. 이 표시는 연락처 정보가 충분한지, 또는 원본 시스템에서 다시 확인할 일이 있는지를 알려 주는 신호입니다. 빈값을 추정해 채우지는 않습니다.

먼저 누락된 행이 몇 개인지와 어떤 필드가 비어 있는지를 확인한 뒤, 원본 주문 시스템이나 보유한 업무 기록에서 확인할 수 있는지 판단하는 흐름이 안전합니다.

### 상태와 맞지 않는 음수 수량

`Quantity`가 음수인데 `Status`가 `Returned` 또는 `Cancelled`가 아닌 경우, 템플릿은 검토 표시를 냅니다. 음수 수량 자체가 항상 오류라는 뜻은 아니지만, 상태와 함께 볼 필요가 있다는 뜻입니다.

이 템플릿은 매출을 계산하거나 취소 주문의 회계 처리를 판단하지 않습니다. 검토 표시는 입력 행을 다시 확인할 근거이며, 회계상 처리나 운영상의 후속 조치는 사용자가 별도 기준으로 결정해야 합니다.

### 모호하거나 잘못된 날짜

`09/10/2026`처럼 슬래시나 대시가 들어간 숫자 날짜는 월/일과 일/월 중 어느 쪽인지 맥락이 없으면 알기 어려울 수 있습니다. 이 템플릿에서는 `Settings`에서 테이블 전체에 적용할 `MM/DD` 또는 `DD/MM` 규칙을 선택할 수 있습니다.

기본값인 `REVIEW`는 두 방식 모두 가능한 날짜를 임의로 해석하지 않습니다. 가능한 경우 `YYYY-MM-DD`로 입력하고, 해석이 필요한 값은 원본 정보를 확인한 뒤 표 전체에 적용할 규칙을 정하는 편이 안전합니다.

## 검토 표시는 판정이 아니라 확인의 시작점

검토 표시가 있다는 사실만으로 행을 삭제하거나 수정할 근거가 생기는 것은 아닙니다. 반대로 `QA Flag`가 비어 있다는 사실도 이 템플릿이 정의한 규칙에 걸리지 않았다는 뜻일 뿐, 원본 데이터 전체가 정확하거나 완전하다는 보증은 아닙니다.

따라서 이 템플릿은 의심스러운 값을 보이지 않게 만드는 도구가 아니라, 사용자가 원본을 다시 볼 행을 드러내는 도구로 사용하는 것이 적합합니다.

## 도구를 고르기 전에 정해야 하는 범위

AleFrontier Data Cleaning Toolkit은 사용자의 파일 안에서 반복 가능한 첫 검토 과정을 제공하는 자기주도형 템플릿입니다. 사용자의 데이터를 업로드받아 대신 처리하는 서비스가 아닙니다. 파일과 판단 권한은 사용자의 Excel 파일 또는 Google Sheets 계정 안에 남습니다.

### 입력 구조

워크북은 한 줄의 헤더와 다음 열 구조를 전제로 합니다.

`OrderID`, `OrderDate`, `CustomerName`, `Email`, `Phone`, `Product`, `Quantity`, `UnitPrice`, `Currency`, `Status`

원본 데이터가 이 구조와 다르면 사용자가 직접 열을 맞춰야 합니다. 사용자별 열 매핑은 제공하지 않습니다. 수식 QA는 Excel과 Google Sheets에서 2행부터 1001행까지 적용되며, 그보다 큰 표는 Google Sheets Apps Script로 정리본을 만들 수 있지만 추가 행에는 워크북 수식 QA가 적용되지 않습니다.

### 사용자가 직접 확인할 항목

두 가지로 읽힐 수 있는 날짜를 어느 규칙으로 해석할지, 중복된 `OrderID` 중 어떤 기록을 유지할지처럼 원본 맥락이 필요한 판단은 템플릿이 대신하지 않습니다. 도구의 역할은 검토할 행을 표시하는 것이고, 수정·삭제·후속 처리 여부는 사용자가 결정합니다.

### 이 템플릿이 하지 않는 일

이 템플릿은 사용자 데이터를 AleFrontier에 업로드·보관·처리하지 않습니다. 또한 외부 시스템 연동, 맞춤 열 매핑, 퍼지 매칭, 주소·SKU 표준화, 외부 데이터와의 대조 검증, 세무·회계 조언을 제공하지 않습니다. Excel에서는 QA 표시를 확인할 수 있고, 정리본과 변경 요약을 만드는 선택적 자동화는 Google Sheets Apps Script에서만 사용할 수 있습니다.

## 마무리

정리된 표는 원본 데이터의 신뢰성을 자동으로 증명하지 않습니다. 정해진 입력 구조와 검토 표시를 사용하면 어디를 다시 봐야 하는지는 더 분명해질 수 있습니다. 그 뒤의 판단은 원본 데이터와 업무 맥락을 가진 사용자가 직접 내리는 과정으로 남습니다.

---

# Small Operational Data: What to Review First and Where a Template Stops

Operational data such as orders, expenses, and inventory often arrives in different layouts, even within one workflow. Before looking at totals or charts, decide which columns will be used and which rules will identify missing or duplicate values. A fixed input layout and review markers create a starting point for checking data; they are not proof that the source data is complete or correct.

This article describes the current input contract and review approach of the AleFrontier Data Cleaning Toolkit. It is a self-serve first-pass tool for order and customer data. The user remains responsible for assessing the source data and the review results.

## Four Things to Check First in Small Order Data

### Duplicate OrderIDs

When the same `OrderID` appears more than once, the table alone cannot determine whether one order was entered twice or whether different records received the same ID. Do not immediately remove a row from the original `Input` tab; first check the source context.

When the optional Google Sheets Apps Script runs, the `Cleaned` tab keeps only the first row for a nonblank duplicate `OrderID`. This is a defined rule for creating a cleaned output, not a judgment that the first row is always correct. The user must decide which record to retain from the original information.

### Missing CustomerName or Email

The toolkit's row-level QA marks a row for review when `CustomerName` or `Email` is blank. The marker signals that contact information may be incomplete or that the source system needs to be checked. It does not infer a missing value.

A safer sequence is to count the affected rows, identify which field is missing, and then decide whether the source order system or available business records can clarify it.

### A Negative Quantity That Does Not Match Its Status

The toolkit marks a row for review when `Quantity` is negative and `Status` is neither `Returned` nor `Cancelled`. A negative quantity is not automatically an error, but it needs to be read together with its status.

The toolkit does not calculate sales or determine the accounting treatment of cancelled orders. A review marker is evidence to recheck an input row; accounting treatment and operational follow-up remain decisions for the user under separate criteria.

### Ambiguous or Invalid Dates

A numeric date containing slashes or dashes, such as `09/10/2026`, can be difficult to interpret without context: month/day and day/month may both be possible. In `Settings`, the user can select one table-wide `MM/DD` or `DD/MM` rule.

The default `REVIEW` setting does not silently choose between two valid readings. Use `YYYY-MM-DD` when possible. For a date that needs interpretation, check the source first and then choose one convention for the table.

## A Review Marker Starts a Check; It Does Not Make a Decision

A review marker alone is not a reason to delete or edit a row. Conversely, an empty `QA Flag` only means that none of the rules defined by this template found an issue; it is not a guarantee that the source dataset is accurate or complete.

The template is therefore best used to reveal records that need another look, rather than to make suspicious values disappear.

## Define the Scope Before Choosing a Tool

The AleFrontier Data Cleaning Toolkit is a self-serve template for a repeatable first pass inside the user's own file. It is not a service that receives and processes user data. The file and the authority to decide remain in the user's Excel workbook or Google Sheets account.

### Input Layout

The workbook expects one header row with these columns:

`OrderID`, `OrderDate`, `CustomerName`, `Email`, `Phone`, `Product`, `Quantity`, `UnitPrice`, `Currency`, `Status`

If a source table uses a different layout, the user must align the columns themselves; custom column mapping is not provided. Formula QA applies in Excel and Google Sheets through rows 2 to 1001. Larger tables can use the Google Sheets Apps Script to create a cleaned output, but rows beyond that limit do not receive workbook formula QA.

### Items the User Must Check Personally

The template does not decide which convention to use for an ambiguous date or which record to retain when an `OrderID` is duplicated. Its role is to make rows requiring review visible. The user decides whether to edit, remove, or otherwise follow up on a record.

### What the Template Does Not Do

The template does not upload, retain, or process user data for AleFrontier. It also does not provide external-system integration, custom column mapping, fuzzy matching, address or SKU normalization, validation against external data, or tax and accounting advice. Excel supports QA review, while the optional automation that creates a cleaned output and change summary is available only through Google Sheets Apps Script.

## Closing Note

A tidy table does not automatically establish that the source data is reliable. A fixed input layout and review markers can make it clearer where to look again. The judgment that follows remains with the person who has the source data and the operating context.

---

*Review status: Draft for human approval. Product behavior and limitations were checked against `PRODUCT_SCOPE.md`, `QUICK_START.md`, and the shipped workbook/script rules. This draft does not authorize WordPress publication.*
