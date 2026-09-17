# Toolkit 오류·개선 목록

기준일: 2026-09-05 (토요일). 내부 검수용이며 구매자 ZIP에 포함하지 않는다.
상태: 2026-09-17 재검증. TK-001~005와 제품·저장소 검증을 해결 또는 재검증했으며, Evidence12의 Claude 1차 및 Codex 2차 검수는 모두 PASS다. 실제 Google Sheets 화면에서의 수동 사용성 확인(TK-006)과 외부 게시 승인만 남아 있다.
범위: Data Cleaning Toolkit v1. 실제 고객 데이터 없이 합성 입력만 사용했다.

## 결정 사항

- 이번 작업은 오류·개선 목록과 재현 근거 기록이다. 제품 소스·워크북·ZIP은 수정하지 않는다.
- TK-001~003은 `cleaning_script.gs`의 2026-09-06 수정으로 해결됐고, 2026-09-09에 진단·정식 회귀 테스트로 다시 확인했다.
- TK-004의 산출물 수 표기는 현재 제품 계약과 일치하도록 정리됐다.
- 외부 게시·판매·결제는 사람 승인 후 진행한다. 일요일 작업은 토요일로 앞당긴다.

## 오류 목록

| ID | 우선순위·상태 | 근거와 관측 | 영향 | 다음 수정 및 완료 기준 |
| --- | --- | --- | --- | --- |
| TK-001 | P1 · CLOSED | A:J 전체가 비어 있을 때만 빈 행으로 건너뛴다. ID·이름이 비어도 이메일 등 값이 있으면 보존하고 missing ID로 집계한다. | `audit_known_issues.mjs`와 `test_cleaning_script.mjs`의 정식 회귀 사례에서 보존 1행·missing ID 1건·완전 빈 행 0건 확인. |
| TK-002 | P1 · CLOSED | 중복 ID 저장소를 `Set`으로 변경했다. | `constructor`, `toString`, `__proto__` 세 ID를 각각 보존하고 중복 0건임을 정식 회귀 테스트로 확인. |
| TK-003 | P2 · CLOSED | Change Log에 `Blank rows skipped`를 분리해 읽은 행·보존 행·빈 행을 대조할 수 있다. | 1개 데이터 행과 2개 빈 행 사례에서 processed 3, kept 1, blank skipped 2를 확인. |
| TK-004 | P3 · CLOSED | 현재 제품 검증 출력은 13개 소스 아티팩트와 세 파일 buyer ZIP을 구분해 표기한다. | Evidence12 제품 검증에서 확인. |

P1: 행 누락으로 출시 전 수정 필요. P2: 검수 해석/사용성 개선. P3: 보고 정확성 개선.

## 개선·추가 검수 목록

| ID | 상태 | 근거 | 다음 작업 입력값·완료 기준 |
| --- | --- | --- | --- |
| TK-005 | P2 · CLOSED | `test_cleaning_script.mjs`에 TK-001~003을 각각 독립 기대값으로 고정한 회귀 테스트가 이미 존재함을 확인(`blank OrderIDs are kept...`, `prototype-like OrderIDs remain distinct...`, `nonblank row with missing OrderID and customer name is retained for review`). `scripts/verify.ps1`에 "Data Cleaning Toolkit product gate" 단계를 추가해 `test_cleaning_script.mjs`·`verify_product.py`·`test_formula_parity.py` 3개 명령을 harness_check 직후 빠짐없이 실행하고, 실패 시 게이트 전체를 중단하도록 함(`audit_known_issues.mjs`는 스크립트 자체 주석대로 진단용이라 게이트에서 제외). | 2026-09-17 `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` 전체 재실행으로 확인: 제품 게이트 3개 명령 전부 통과(node 32 tests, verify_product.py, test_formula_parity.py 132 cases) 후 기존 236+18+1 pytest도 정상 통과. |
| TK-006 | P2 · 보류 / 미검증 | 이번 확인은 로컬 VM 모형과 Python 수식 평가다. 실제 Excel/Google Sheets import·권한·타임존·메뉴 실행 성공 증거를 새로 만들지 않음. | 승인된 앱 검수 환경에서 합성 샘플로 import, Settings 3종, 날짜 객체/타임존, 1,000행 경계, 출력 재실행을 확인하고 앱 버전·설정·증거 기록. |
| TK-007 | P3 · 보류 / 출시 문서 결정 | `USAGE_GUIDE_DRAFT.md`는 DRAFT이며 현행 ZIP은 워크북·스크립트·QUICK_START 3개만 포함. | P1 수정 후 가이드 설명과 실제 행 보존·집계를 대조. 정식 가이드 채택 여부 결정 후 필요 시 ZIP 재생성·재개방. 외부 전달에는 사람 승인 필요. |

## 재현 및 검증 기록

저장소 루트 `C:\AleFrontier`에서 실행한다. 상세 원출력은
[`ISSUE_AUDIT_2026-09-05.log`](ISSUE_AUDIT_2026-09-05.log)에 저장했다.

| 명령 | 실제 결과 |
| --- | --- |
| `node products/01-data-cleaning-toolkit/audit_known_issues.mjs` | exit 0: TK-001~003 관측 수집. TK-001/002 기대 보존 행 수 미달. **제품 합격 검사가 아님.** |
| `node products/01-data-cleaning-toolkit/test_cleaning_script.mjs` | 30 passed, 0 failed, 0 skipped |
| `.\phi-worker\.venv\Scripts\python.exe products/01-data-cleaning-toolkit/verify_product.py` | exit 0: 5개 탭, 33행 CSV 일치, 27,000 수식. 개수 출력 오류는 TK-004 참조. |
| `.\phi-worker\.venv\Scripts\python.exe products/01-data-cleaning-toolkit/test_formula_parity.py` | 132 cases passed |
| `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` | exit 0: 10 required artifacts and policy links verified |
| `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` | 최초 exit 1: pytest 임시 폴더 `PermissionError [WinError 5]`. 승인된 샌드박스 밖 재실행은 exit 0, **170 passed, 1 skipped in 14.14s**. |

건너뛴 검사는 `phi-worker/test_pc_execution_smoke.py`의 설치된 로컬 Qwen 검증이다.
`ALEFRONTIER_RUN_PC_QWEN_SMOKE=1` 조건이 필요하다. 이를 통과한 것으로 취급하지 않는다.
AGENTS.md의 건너뛴 검증이 있으면 완료하지 않는 원칙에 따라 일정 체크박스는 미완료로 유지한다.
권한 오류는 재실행으로 해소됐으며, 남은 검증 입력은 설치·가동된 로컬 Qwen 환경이다.

## 다음 작업 전달

TK-001~005는 해결·재검증됐고 릴리스 게이트(`scripts/verify.ps1`)가 제품 검증 3개 명령을
빠짐없이 실행한다. 남은 것은 TK-006(실제 Google Sheets 수동 확인, 사람 운영 필요)과
TK-007(사용 가이드 정식 채택 여부 결정)뿐이다. TK-006은
`MANUAL_GOOGLE_SHEETS_RELEASE_CHECK.md`의 단계를 사람이 직접 수행하고 증거(계정 종류·
브라우저·타임존·스크린샷)를 기록해야 완료된다. 이 두 항목이 끝나야 외부 게시 승인을
요청할 수 있다.

이 목록의 재현 범위를 넘어 모든 오류를 조사했다는 의미는 아니다.
