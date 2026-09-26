# D08 날짜·윤년 검증 실행 기록

## 현재 판정 — 2026-09-18 재검증

D08 날짜·윤년 범위 완료. 전체 DE·QA 운영은 PAUSED이며 U01·U02 결정은 10/15 이후, 점검일은 10/16이다. D08 완료가 운영 재개 승인을 뜻하지 않는다.

이번 대조에서 이전 9/18 전체 PASS 서술 자체의 원시 실행 로그는 확보하지 못했다. 따라서 그 서술을 복사해 증명하지 않고 이번에 동일 필수 명령을 직접 실행했다. 아래는 새 실행 근거다.

| 실행 명령 | 실제 결과 | 원시 로그 |
|---|---|---|
| .\phi-worker\.venv\Scripts\python.exe -m unittest learning/90-day-data-engineering-extreme-qa/test_csv_intake.py -v | 13 tests, OK, exit 0 | [전용 테스트](../../../reports/2026-09-18-status-sync/d08-tests.txt) |
| scripts/harness_check.ps1 | 10개 필수 산출물·정책 링크 PASS, exit 0 | [harness](../../../reports/2026-09-18-status-sync/harness-unrestricted.txt) |
| scripts/verify.ps1 — 샌드박스 실행 | Studio Tcl 초기화 접근 오류, exit 1 | [실패 원문](../../../reports/2026-09-18-status-sync/verify.txt) |
| scripts/verify.ps1 — 승인된 샌드박스 밖 재실행 | 제품 회귀 32, 산출물 검사, parity 132 통과; pytest 236+18+1 통과, exit 0 | [전체 통과 원문](../../../reports/2026-09-18-status-sync/verify-unrestricted.txt) |

통과 실행에도 cp949 디코딩 관련 스레드 경고 8건이 있다. 실패·skip은 없으며 Studio 단계의 deselected 1건은 다음 격리 단계에서 실제 PASS했다. 이번에는 런타임이나 테스트를 고치거나 경고를 숨기지 않았다. 샌드박스 여부에 따라 결과가 달랐다는 관찰이며 과거 오류의 원인을 확정한 것은 아니다.

D05/D06 완료 근거는 미확인이다. 아래 9/17 문단의 '빈 파일과 헤더만 있는 파일(D05)'은 번호가 잘못 붙은 과거 기록이며 실제 해당 범위는 D09다. 원문은 이력으로 보존한다.

## 2026-09-17 당시 기록 — 아래 원문 보존

기준 일정일: 2026-09-15  
실제 실행일: 2026-09-17  
입력: 학습용 합성 CSV만 사용  
고객 데이터·자격 증명·외부 서비스 호출: 없음

## 계약

`event_date`는 확장형 ISO 날짜인 `YYYY-MM-DD`여야 하며, 실제 달력 날짜여야 한다.
따라서 윤년(예: 2024)의 2월 29일은 허용하고, 평년(예: 2025)의 2월 29일, 존재하지
않는 월일, 구분자가 없는 축약 날짜는 `invalid_event_date`로 거부한다. 입력을 추측해
보정하지 않으며, 한 행이라도 위반하면 전체 파일은 `REVIEW`다.

## 실행 전 예상과 실제 결과

| 사례 | 예상 | 실제 | 판정 |
| --- | --- | --- | --- |
| 2024-02-29 | `ACCEPTED`, 1행 | `ACCEPTED`, 1행 | PASS |
| 2025-02-29 | `line_2:invalid_event_date` | 동일 | PASS |
| 2026-04-31, 2024-02-30 | 각 행 `invalid_event_date` | line 2·3 모두 동일 | PASS |
| 20260201 | `line_2:invalid_event_date` | 동일 | PASS |

## 구현과 검증

- `EVENT_DATE_PATTERN`으로 날짜 전용 확장형 ISO 표기를 고정하고, `date.fromisoformat`으로
  실제 달력 유효성과 윤년 규칙을 확인한다.
- 정상 윤년·평년 오류·존재하지 않는 날짜·축약 표기 사례를 포함한 전용 테스트 13건:
  PASS (exit 0).
- `scripts/harness_check.ps1`: PASS (exit 0, 필수 산출물·정책 링크 10개 확인).
- `scripts/verify.ps1` 1차: 235 passed 뒤 PC worker 하트비트 타이밍 테스트 1건 실패.
  실패한 단일 테스트는 재실행에서 PASS (1 passed).
- `scripts/verify.ps1` 2차: 비-Studio 테스트 236 passed 뒤 Studio GUI 테스트가
  `_tkinter.TclError`(usable `init.tcl` 없음)로 실패. D08 코드와 별개인 로컬 Python
  Tcl/Tk 런타임 문제이며, 표준 검증 전체 PASS 근거는 아직 없다.

## 완료 판단과 남은 경계

D08 범위인 날짜 표기·달력 유효성·윤년 경계는 코드와 합성 사례로 검증했다. 다만
저장소 표준 검증이 로컬 Tcl/Tk 환경 오류로 완료되지 않아, D08을 저장소 수준 완료로
표시하지 않는다. 빈 파일과 헤더만 있는 파일(D05), 시스템 실패 `FAILED` 분리(D06)는
이 변경 범위 밖이며 완료로 표시하지 않는다.
