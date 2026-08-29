# TASK-2026-OPENCV-ARCHITECTURE-AI-SOLUTION-PREP: OpenCV 아키텍처·AI Solution Makers 지원 준비

## Goal

2026-08-30 일정을 일요일 전인 2026-08-29에 처리한다. OpenProof의 구현 가능한 경계를 아키텍처로 고정하고, AI Solution Makers 지원에 필요한 자격 확인·이메일 초안·접수 증빙 경로를 남긴다.

## Scope

- In scope: OpenProof v0 아키텍처, 안전/평가/배포 경계, 지원 자료와 참가 자격 재확인 기록.
- Out of scope: Devpost 등록, AWS 리소스 생성, AI Solution Makers 이메일 발송, 개인정보 기록, 실제 고객 데이터 사용.

## Inputs and evidence

- `products/opencv-openproof/scene_generator.py`, `baseline.py`
- `docs/obsidian-updates/프로젝트 A-1 OpenCV AI Competition 2026.md`
- AI Solution Makers 공식 페이지: <https://aisolutionmakers.com/>
- Required evidence: 생성 문서를 재열고 Harness 검증을 실행한다.

## Acceptance criteria

- [x] 현재 구현물과 계획 컴포넌트를 구별한 OpenProof 아키텍처가 기록됐다.
- [x] 합성 데이터 전용, 사람 검토, AWS 승인 경계가 명시됐다.
- [x] AI Solution Makers의 자격 재확인 기록과 발송 전 이메일 초안이 기록됐다.
- [x] 신청서 사본/접수 화면은 외부 발송 뒤에만 생긴다는 보류 상태와 저장 방법이 기록됐다.
- [x] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: LOW
- External action required: YES for application email, AWS, registration, and submission (human approval required)
- Sensitive-data handling: 이름·지역·이메일·접수 화면 등 개인 정보는 저장하지 않았고, 실제 고객 데이터와 자격증명을 사용하지 않는다.

## Forbidden

- Do not send application email or create external accounts without approval.
- Do not invent usage evidence, users, performance, or deployment status.
- Do not access credentials or SECRET data.

## Completion record

- Files changed: `products/opencv-openproof/ARCHITECTURE.md`, `docs/ai-solution-makers-application-pack.md`, `docs/obsidian-updates/0. 해커톤 지원 계획.md`, this task record.
- Verification command and result: `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` passed; `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` passed (161 passed, 1 skipped, 11.10s). The sandboxed run hit a Windows ACL error while cleaning the pytest temp directory; the same standard commands in the normal user environment passed.
- Evidence produced: architecture, application preparation packet, eligibility record.
- Remaining risks: application selection is not guaranteed; a factually supported public-work link is required before sending; OpenProof evaluation and AWS evidence are still unimplemented.
- Confidence: HIGH for recorded source/implementation boundaries; MEDIUM for event terms until send-time recheck.
