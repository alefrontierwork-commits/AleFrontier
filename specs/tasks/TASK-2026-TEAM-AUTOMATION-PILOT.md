# TASK-2026-TEAM-AUTOMATION-PILOT: 운영·기술 자동 실행 첫 단계

## Goal

운영 장부가 지정한 제품 01 검증을 실제 실행하고 증거와 검수 대기 보고를 남긴다.

## Scope

- In scope: 작업별 점유, 고정 검증 실행기, 중복 방지, 실패·중단 보고, 단계별 도입 계획.
- Out of scope: 이번 파일럿에서 여섯 팀 동시 활성화, 고객 발송, 판매·게시, 독립 검수 가장.

## Inputs and evidence

- docs/six-team-operating-model.md, docs/unified-orchestration.md
- phi-worker/orchestration.py, products/01-data-cleaning-toolkit/verify_product.py
- 사용자: 자동화 진행 승인, 기존 DE·QA 포함 하루 4시간.

## Acceptance criteria

- [x] 지정 계약 외 작업을 점유하지 않는다 (격리 테스트).
- [x] 실제 명령·종료 코드·로그 해시를 보존한다 (실제 하위 프로세스 테스트).
- [x] 실패·건너뜀·독립 검수 미연결은 완료로 넘기지 않는다.
- [x] 완료된 단계는 재실행하지 않으며 중단 상태를 보존한다.
- [x] scripts/harness_check.ps1 후 scripts/verify.ps1 실행 결과 기록.
- [x] 전체 필수 검증과 실제 제품 실행 통과 후 독립 검수 대기.
- [ ] 실제 독립 검수 PASS 후 후속 보고·예약 연결 판단.

## Risk and authority

- Risk level: MEDIUM
- External action required: NO (파일럿은 로컬 검증·보고)
- Sensitive-data handling: 합성 제품 자료만 사용. 비밀·고객 데이터 제외.

## Forbidden

- 검증 우회, 임의 명령을 Notion에서 실행, 다른 실행자의 이름으로 검수 승인.
- 기존 DE·QA 예약 중복 생성 또는 이전 사용자의 변경 덮어쓰기.

## Completion record

- Files changed: phi-worker/orchestration.py, phi-worker/team_pilot.py, phi-worker/test_team_pilot.py, docs/team-automation-rollout.md, 본 명세.
- 전용 검증: `python -m pytest phi-worker/test_team_pilot.py phi-worker/test_orchestration.py -q -p no:cacheprovider --basetemp .test-tmp/team-pilot-approved` — 38 passed in 4.13s, exit 0. 첫 sandbox 실행은 WinError 5로 실패했고 승인 실행에서 통과했다.
- Harness: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/harness_check.ps1` — 10 artifacts와 policy links 통과, exit 0.
- 전체 검증: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/verify.ps1` — 240 passed, 1 failed, 1 skipped in 38.39s, exit 1. Studio navigation의 Tk 초기화 오류. 마지막 코드 수정도 이 실행에 포함되었다.
- 기존 동일 오류의 세 차례 수정 중단 기록: TASK-2026-SCHEDULED-PULL-COMMIT-PUSH.md. 이번에는 GUI 수정이나 무의미한 재실행을 추가하지 않았다.
- 실제 파일럿: `python phi-worker/team_pilot.py --key PILOT-20260909-PRODUCT01` — BLOCKED, 운영 Kill Switch PAUSED. 제품 검증은 시작하지 않았고 모든 단계 PENDING이다. 중단 스위치를 변경하지 않았다.
- Evidence produced: `.orchestration/evidence/PILOT-20260909-PRODUCT01/721bd93f019349699ed0ac8fabae49bf/report.md`, 같은 폴더 result.json. 별도 전용 테스트에서는 실제 하위 프로세스 실행과 QUALITY_PENDING, 실패·건너뜀·시간 초과·중복 방지를 확인했다.
- Remaining risks: 전체 회귀 오류와 필수 건너뜀, 운영 PAUSED, 실제 제품 경로 미실행, 독립 검수·Notion/Gmail 전달·예약 어댑터 미연결. 여섯 팀 자동화 완료가 아니다.
- 다음 결정: 기존 Tk 오류의 테스트 격리·런타임 조사 재개에 대한 사람 검토. 필수 검증 해결 후 운영 중단 해제 여부 판단. 날짜를 맞추기 위해 기존 캘린더 완료를 기록하지 않는다.
- Confidence: MEDIUM. 국소 실행기 테스트 통과, 전체 인수 HOLD.

## 2026-09-09 재실행 결과

- 사용자 승인에 따라 공유 Kill Switch를 `PAUSED`에서 `NORMAL`로 전환했다. 사유는 합성 자료만 사용하는 이 파일럿 한 건이며, 외부 게시·전달·고객 데이터 처리는 포함하지 않았다.
- 같은 기존 계약 `PILOT-20260909-PRODUCT01`을 다시 등록하지 않고 실행했다. plan·build·verify가 모두 `DONE`, quality·report는 `PENDING`이다.
- 제품 01 검증, Harness, 전체 저장소 검증이 모두 종료 코드 0으로 통과했다. 전체 검증은 로컬 Qwen 스모크를 포함해 245 passed, 0 skipped, 38.04초였다.
- 실행 근거: `.orchestration/evidence/PILOT-20260909-PRODUCT01/a5264984b8274732adb2c2e565f1fe38/`의 plan/build/verify JSON, 명령 로그, SHA-256, `result.json`, `report.md`.
- 판정은 `QUALITY_PENDING`이다. 현재 Codex 실행자가 별도 검수자인 척 quality를 완료하지 않았다. `CLAUDE_REVIEW_URL`이 구성되지 않았고 실제 독립 검수 실행 근거도 없으므로, Notion 저장·메일 전달·예약 활성화는 시작하지 않았다.
- 다음 단계: 실제 별도 검수자가 build·verify 근거를 재현해 PASS와 미해결 0건을 기록한 뒤 quality를 완료한다.
