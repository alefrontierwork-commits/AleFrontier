# TASK-2026-TOOLKIT-ISSUE-REGISTER: Toolkit 오류·개선 목록 기록

## Goal

Toolkit 오류와 개선 후보를 실행 근거, 우선순위, 상태, 다음 작업 입력값으로 기록한다.

## Scope

- In scope: 기존 소스·문서 점검, 합성 입력 재현, 기존 검증 재실행, 내부 목록 작성.
- Out of scope: 제품 수정, ZIP 재배포, 외부 게시·판매·결제.

## Inputs and evidence

- `products/01-data-cleaning-toolkit/cleaning_script.gs`, `verify_product.py`, `USAGE_GUIDE_DRAFT.md`.
- `products/01-data-cleaning-toolkit/audit_known_issues.mjs`: 실제 배포 소스를 로드하는 로컬 진단.
- `docs/runbook.md`, `docs/security.md`.

## Acceptance criteria

- [x] 오류와 개선을 구분하고 근거·상태·우선순위·수정 완료 기준 기록.
- [x] 결과 파일 재개방 및 진단·기존 제품 검증 실행.
- [x] `scripts/harness_check.ps1` 다음 `scripts/verify.ps1` 실행 결과 기록.
- [x] 다음 행동 및 완료·보류·막힘 상태 기록.
- [ ] 일정 완료: 로컬 Qwen 스모크의 skipped 상태 해소 필요.

## Risk and authority

- Risk level: LOW
- External action required: NO
- Sensitive-data handling: 합성 입력만 사용. 실제 고객 데이터·자격 증명 접근 없음.

## Forbidden

- 검증 통과를 제품 무결성이나 게시 승인으로 간주하지 않는다.
- 기존 제품 동작과 다른 작업의 파일을 변경하지 않는다.

## Completion record

- Status: HOLD — 목록 작성 완료, 건너뛴 검증 1건으로 일정 최종 완료 보류.
- Files changed: 이 명세, 제품 폴더의 `audit_known_issues.mjs`, `ISSUES_AND_IMPROVEMENTS.md`, `ISSUE_AUDIT_2026-09-05.log`; Obsidian 이벤트 로그.
- Verification command and result: 진단 exit 0(오류 관측), Apps Script 30/30, 제품 구조 exit 0, 날짜 parity 132/132, harness exit 0. verify 최초 WinError 5 실패 후 승인 재실행 exit 0, 170 passed, 1 skipped (14.14s). 실제 출력은 제품 폴더의 ISSUE_AUDIT_2026-09-05.log 참조.
- Evidence produced: 오류 4건 및 개선·추가 검수 3건 목록, 합성 행 누락 2건 재현, 명령 원출력 및 Obsidian 이벤트.
- Next action: TK-001·002 행 누락 회귀 테스트와 수정. 설치된 로컬 Qwen 환경에서 선택형 스모크를 활성화해 검증하고 일정 완료 상태 재평가.
- Remaining risks: 목록 작성과 제품 오류 수정 완료는 별도 상태로 관리한다.
- Confidence: HIGH (로컬 재현과 기록 범위). 실제 앱 실행·출시는 미검증.
