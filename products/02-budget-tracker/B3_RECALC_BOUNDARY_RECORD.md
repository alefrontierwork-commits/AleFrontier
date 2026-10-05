# B-3 재계산·경계값 검수 기록 — 2026-09-28

Jira [KAN-4](https://raphaelahn777.atlassian.net/browse/KAN-4) "프로젝트 B-3" 중 수식·집계·경계값·대시보드·합성 샘플 검수 분.

## 실행한 검증

| 검증 | 결과 |
|---|---|
| `node test_budget_tracker_script.mjs` (Apps Script 날짜·유형 파서) | 9/9 통과 |
| `python verify_portfolio_source.py` (포트폴리오 예시 ↔ 워크북 원본 대조) | 통과 |
| `node verify_workbook.mjs` (시트 구조, 99행, KPI, 오류 스캔, 렌더) | 통과 |
| `python recalc_boundary_check.py` (신규, LibreOffice 재계산 + 독립 계산 + 경계값 14케이스) | 수정 전: 통과 48 / 결함 발견 5 → **수정 후: 53/53 통과** |

`recalc_boundary_check.py`는 이번에 새로 만든 검증이다. 저장된 캐시값만 읽던 기존 검증과 달리 LibreOffice headless로 실제 재계산한다. 수정 사본은 `.test-tmp/b3-recalc/`에 생기며 git에는 올라가지 않는다.

## 통과한 것

- **재계산 일치**: 수식 셀 2,161개 전부 LibreOffice 재계산값 = 저장된 값. `#REF!` 등 오류 없음.
- **독립 집계 일치**: Python이 Transactions 99행에서 직접 계산한 값과 Monthly Summary 12개월(2025-09~2026-08), Dashboard KPI(수입 5,475 / 지출 3,223 / 순현금흐름 2,252 / Income Left 41.1%), 카테고리 표 10행이 모두 일치.
- **합성 샘플**: 99행 모두 Entry QA 플래그 없음.
- **경계값**
  - 거래 0건: 오류 없이 0이 표시되고, Monthly Summary는 빈 칸.
  - 거래 1건, 마지막 입력 행(1005): 정상 집계. 1005행도 Month 수식이 채워짐.
  - 잘못된 입력 7종(음수, 0, 텍스트 금액, 없는 카테고리, 잘못된 유형, 텍스트 날짜, 빈 카테고리): 모두 `REVIEW: invalid transaction` 플래그가 붙음.
  - 날짜: 연말(12/31)과 연초(1/1)가 서로 다른 달로 나뉨. 윤일 2028-02-29도 정상.
  - 기간 선택: Monthly Summary `B4`에 날짜를 넣으면 12개월 창이 이동함. Dashboard `B3`를 7월로 바꾸면 독립 계산과 일치.
  - 금액: 0.01과 10,000,000.07을 정확히 합산.
  - 대소문자: 유형·카테고리를 소문자로 입력해도 플래그 없이 집계됨(동작 일관).

## 발견한 결함 → 2026-09-28 수정 완료

| # | 상황 | 수정 전 동작 | 영향 | 적용한 수정 |
|---|---|---|---|---|
| F1 | 거래를 모두 지운 새 시트 | Dashboard `B3` 월이 **1900-01**로 표시 | 구매자가 샘플을 지운 직후 처음 보는 화면이 깨져 보임 | `B3`: `=IF(COUNT(Transactions!A7:A1005)=0,"",EOMONTH(MAX(...),0))` |
| F2 | 유형·카테고리 불일치 (Expense + Salary, Income + Groceries) | Entry QA 플래그 **없음**. 총지출 3,293인데 카테고리 표 합계는 3,223 | 대시보드 총지출과 카테고리 합이 조용히 어긋남 | Entry QA의 `COUNTIF(카테고리)=0`을 `COUNTIFS(카테고리 이름, D, 카테고리 유형, C)=0`으로 교체 |
| F3 | 그 달 수입이 0이고 지출만 있음 | Income Left **0%** | 실제로는 적자인데 0%로 보여 오해 소지 | `G6`: `=IF(A6=0,"No income",E6/A6)` |
| F4 | 예산 0인 카테고리에 지출 발생 | Used **0%** | 예산 초과인데 정상처럼 보임 | `E12:E21`: `=IF(B12=0,IF(C12=0,0,"No budget"),C12/B12)` |

(자동 검사의 "결함 발견" 5건 중 2건은 F2 하나에서 나온 것이다.)

## 수정 반영 (사용자 결정, 2026-09-28)

- 순서: `build_workbook.mjs` 수정 → 워크북 재생성 → 검증 4종 재실행 → 캡처 갱신. 새 SHA-256 `1D8EA57112EDB1A61912CFBC7C5E3266C8543644998D30B014D2B68E5AC783C3`.
- 합성 샘플 결과는 그대로다(수입 5,475 / 지출 3,223 / 41.1%). 대시보드 캡처도 이전과 같다.
- 수식 기대값을 새 수식에 맞춘 검증: `verify_workbook.mjs`, `verify_portfolio_source.py`, `recalc_boundary_check.py`.
- 안내 문구 갱신: Transactions 상단 안내, Instructions 2단계, `QUICK_START.md` 2단계에 "카테고리 유형이 Income/Expense와 맞아야 함"을 추가했다.
- 포트폴리오 후보(`portfolio/budget-expense-evidence`): 계산 정의와 CHANGELOG를 갱신했다. `recalculate.py`는 수입 0일 때 `income_left_pct`를 `null`로 반환한다. `--check`와 `prepublish.ps1` 모두 통과.
- 참고: `build_workbook.mjs`와 `verify_workbook.mjs`는 출력을 모두 쓴 뒤 종료할 때 Windows 크래시 코드(`-1073740791`)를 낸다. 출력물과 PASS 결과는 정상이다.

## 이번 범위에 넣지 않은 것

- **Google Sheets 실검증 재실행**: 2026-09-23 검증은 이전 파일 기준이다. 새 파일로 다시 가져와 확인하는 일은 사람이 하거나 다음 세션에서 한다.
- **판매 자산 (10/15 이후 보류, 사용자 결정)**: 납품 ZIP, LISTING, 이미지, FAQ, 지원 범위, 네 가지 오퍼(Basic, Standard, Premium, Collection 번들). B-2·KAN-5와 같은 기준이다.

## 다음 시작점

1. 새 워크북을 Google Sheets에 다시 가져와 드롭다운, 차트, 새 Entry QA 동작(Expense + Salary → REVIEW)을 확인한다.
2. 10/15 이후 판매 자산 검수를 재개한다. 이번 결과를 FAQ·지원 범위 문구에 반영한다. 예: "유형과 카테고리가 맞지 않으면 REVIEW 표시", "수입이 0인 달은 Income Left에 No income 표시".
