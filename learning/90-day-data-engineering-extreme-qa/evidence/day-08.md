# D08 날짜·윤년 검증 실행 기록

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
