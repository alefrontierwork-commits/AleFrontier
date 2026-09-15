# TASK-2026-UNIFIED-ORCHESTRATION

## Goal

제품 제작, 블로그, DE·QA, 운영 작업에 공통으로 사용할 실행 상태·의존성·복구 계층을 마련한다. 기존 Codex 예약을 실행 입구로 유지하고 실제 구현·검증·보고·전달을 분리한다.

## Scope

- SQLite 기반 공통 작업 그래프와 CLI, 담당 역할, 직렬 실행, 증거 파일 해시, 재시도 한도, 기존 Kill Switch 연동.
- 제품·블로그·DE·QA·운영의 공통 실행 계약과 기존 구성 요소 연결 설명서.
- 제외: 고객 연락, 자동 게시/배포, 신규 유료 서비스, 기존 Qwen 워커의 완료 판정 변경, 전체 관제실 GUI 개편.
- 연결 도구는 Codex가 호출한다. 이 Python 계층은 모델이나 Notion/Gmail을 직접 호출하는 서버가 아니다.

## Acceptance criteria

- [x] 의존 작업이 검증되지 않았으면 후속 단계가 실행되지 않는다.
- [x] 같은 장부의 다른 실행자가 같은 작업/작업공간을 동시에 점유하지 못한다.
- [x] 만료된 실행은 자동 재수행하지 않고 검토 상태로 전환된다.
- [x] 실패 3회와 외부 전달 결과 불명확 상태는 자동 재시도하지 않는다.
- [x] 파일 근거와 외부 전달 receipt 없이 완료를 기록하지 못한다.
- [x] 기존 Kill Switch가 새 작업 점유를 차단한다.
- [ ] 기능별 테스트, Harness, 전체 검증 결과를 기록한다.

## Risk and authority

MEDIUM. 사용자 요청은 전체 통합 설계·로컬 가역적 구현을 포함한다. 기존 DE·QA Notion 보고 및 본인 메일 발송 승인은 유지된다. 제품 판매/게시, 블로그 발행, 고객 발송은 별도 승인 범위이다. 테스트는 격리된 DB·큐와 합성 메타데이터만 사용한다.

## Completion record

- 상태: HOLD. 기존 오전 9시 예약에 신규 장부를 연결하지 않음.
- 변경: `phi-worker/orchestration.py`, `phi-worker/test_orchestration.py`, `docs/unified-orchestration.md`, `.gitignore`, 이 작업 명세. 기존 사용자 변경은 보존.
- 신규 전용 테스트: 승인된 환경에서 `pytest phi-worker/test_orchestration.py -q --basetemp .test-tmp/orchestration-focused-final`, 13 passed / 0.59초.
- Harness: `scripts/harness_check.ps1`, 종료 코드 0, 10개 필수 문서·정책 링크 통과.
- 전체 검증: 승인된 `scripts/verify.ps1`, 종료 코드 1, 215 passed / 1 failed / 1 skipped, 27.84초.
- 실패: 기존 `test_control_center_navigation_keeps_studio_editor`, TclError: ttk/button.tcl을 읽지 못함. 해당 파일은 Test-Path 결과 True. 기존 Git 예약 작업에서도 Tcl/Tk 프로세스 상태 문제로 세 차례 실패 및 복구 시도 중단이 기록되어 있어 추가 GUI 변경을 하지 않음. `TASK-2026-SCHEDULED-PULL-COMMIT-PUSH.md` 참조.
- CLI 스모크: `orchestration.py --root .orchestration status`, 종료 코드 0, 빈 목록. 실제 작업 등록·이메일·Notion 전달은 테스트에서 실행하지 않음.
- 남은 작업: 기존 Tcl/Tk 테스트 격리에 대한 사람의 검토 후 전체 검증 재실행, 그 뒤 기존 예약에 실행 계약 적용. 제품·블로그 입력은 우선 Codex 커넥터 어댑터, GUI/직접 모델 호출은 후속 단계.
