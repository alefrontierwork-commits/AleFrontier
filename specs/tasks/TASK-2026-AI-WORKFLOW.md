# TASK-2026-AI-WORKFLOW: 다단계 AI 작업 순서

## Goal

Gemma4, Qwen3.5, Claude Sonnet, Codex Sol, Codex Astra의 역할과 검증·승인 경계를
AleFrontier 작업 순서로 문서화한다.

## Scope

- In scope: 단계별 입력·산출물·통과 조건, 비밀정보 경계, Sol 검증, Astra 최종 기술 검수.
- Out of scope: 외부 모델 호출 자동화, 고객 데이터 처리, 배포 또는 권한 변경.

## Inputs and evidence

- Relevant files: `docs/security.md`, `docs/runbook.md`, `docs/architecture.md`.
- Required evidence: 저장소 공통 검증의 성공 결과.

## Acceptance criteria

- [x] 각 모델의 역할·입력·산출물·다음 단계 조건이 명시되어 있다.
- [x] Claude로 전달할 데이터의 승인·비밀정보 경계가 명시되어 있다.
- [x] Sol의 테스트·재계산·정적 검증과 Astra의 증거 검토 기준이 명시되어 있다.
- [x] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: MEDIUM
- External action required: NO. Claude 사용은 개별 작업별 사람 승인 필요.
- Sensitive-data handling: 비밀정보, 자격 증명, 개인식별정보, 원본 고객 데이터는 어떤 모델 프롬프트에도 넣지 않는다.

## Completion record

- Files changed: `docs/ai-workflow.md`, `docs/architecture.md`, `docs/decisions.md`, `PROJECT_STATUS.md`, `scripts/harness_check.ps1`.
- Verification command and result: `scripts/harness_check.ps1` exit 0; `scripts/verify.ps1` exit 0 (`179 passed, 1 skipped`).
- Evidence produced: `docs/ai-workflow.md` defines the role, data boundary, and evidence gate for every stage.
- Remaining risks: 모델 검토 의견은 실행 가능한 검증을 대체하지 않는다.
- Confidence: HIGH
