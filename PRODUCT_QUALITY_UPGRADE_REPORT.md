# 판매 상품 품질 고도화 결과

기준일: 2026-08-21

## 완료 범위

### 01. Data Cleaning Toolkit

- 날짜 정규화가 `DD.MM.YYYY`, `MM/DD/YYYY`, `DD/MM/YYYY`, ISO, 영문 월 표기를 안전하게 처리하도록 검증했다.
- 달력에 존재하지 않는 날짜와 월/일 순서가 모호한 날짜는 잘못된 날짜로 조용히 변환하지 않는다. 모호한 슬래시 날짜는 기본값을 사용하되 Change Log에서 수동 확인 대상으로 집계한다.
- 빈 `OrderID` 행은 중복으로 삭제하지 않고 유지하며, Change Log에 검토 대상 수를 기록한다.
- 이름의 공백·대소문자와 이메일·전화번호 앞뒤 공백을 정리한다.
- `Read Me`, `Cleaned`, `Change Log`에 Google Sheets 전용 자동화, Excel의 QA 범위, 외부 서버 미전송 정책을 명시했다.
- 열 너비를 조정해 이메일·전화번호·상품명·QA Flag가 겹치지 않게 했다.

### 02. Budget & Expense Tracker

- 거래 입력 범위를 205행에서 1,005행으로 확장했다.
- Dashboard, Monthly Summary, 카테고리별 지출 수식, 날짜 보조 열, 드롭다운 검증 범위가 모두 같은 1,005행 한계를 참조하도록 맞췄다.
- 리스팅에 1,000개 거래 행 지원과 Google Sheets 변환 후 선택형 Apps Script를 사용해야 한다는 조건을 명시했다.

## 검증 결과

| 항목 | 결과 |
|---|---|
| Data Cleaning Apps Script 테스트 | 25 passed |
| `phi-worker` 회귀 테스트 | 158 passed, 1 skipped |
| Data Cleaning Workbook 구조 검사 | 4개 탭, QA 수식 존재, 오류 수식 문자열 없음 |
| Budget Tracker 빌드 검사 | Dashboard 핵심 값 계산, 오류 수식 0건 |
| Budget Tracker 수식 범위 검사 | 핵심 SUMIFS·MAX·날짜 수식이 모두 7~1,005행 참조 |
| 화면 렌더 검사 | Data Cleaning Read Me/Input, Budget Dashboard 확인 완료 |

## 홍보용 이미지 후보

- `products/01-data-cleaning-toolkit/preview_read_me.png`
- `products/01-data-cleaning-toolkit/preview_input.png`
- `products/02-budget-tracker/preview_Dashboard.png`
- `products/02-budget-tracker/preview_Transactions.png`
- `products/02-budget-tracker/preview_Instructions.png`

Data Cleaning Gig에는 `preview_input.png`을 첫 이미지로 사용한다. 실제 문제 행과 QA Flag가 한 화면에 보여 제품 가치를 가장 빨리 전달한다. Budget Tracker Gig에는 `preview_Dashboard.png`을 첫 이미지로 사용한다.

## 출시 전 사람 계정으로 확인할 항목

자동화된 로컬 검증으로 대체할 수 없는 Google Sheets 배포 확인이다.

1. 각 `.xlsx`를 Google Drive에 올린 뒤 **Save as Google Sheets**로 변환한다.
2. 변환본에서 수식, 차트, 조건부 서식, 드롭다운이 보이는지 확인한다.
3. 선택형 Apps Script를 붙여넣고 권한 승인 후 메뉴가 생성되는지 확인한다.
4. Data Cleaning은 샘플 실행 후 Cleaned와 Change Log가 생성되는지 확인한다.
5. Budget Tracker는 1,006번째 거래를 추가해 Dashboard에 반영되는지 확인한다.
6. 검증된 변환본의 사본 링크를 구매자 전달 파일에 넣는다.

## 다음 제작 원칙

이후 이커머스 주문·재고 대시보드는 첫 버전에서 CSV 입력, SKU별 판매량·매출·현재 재고, 재주문 목록, 취소·반품 요약만 제공한다. API 연동과 여러 마켓플레이스 자동 동기화는 구매 문의가 확인된 뒤 Premium 범위로 추가한다.
