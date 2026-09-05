# TASK-2026-CHANNEL-READINESS-B1: 13개 판매 채널 준비 상태표

## Goal

13개 판매 채널의 계정·KYC·정산·세금·실제 등록 한도를 증거 기반으로 기록하고, 사람이 승인해야 하는 외부 행위를 분리한다.

## Scope

- In scope: 공개 정책 조사, 상태표, 실제 대시보드 확인 절차와 승인 경계 기록.
- Out of scope: 계정 생성, 판매자 전환, KYC·세금·정산 정보 제출, 결제, 상품 공개.

## Inputs and evidence

- `docs/channel-readiness-b1.md`
- `docs/obsidian-updates/0. Gig 판매 전략.md`
- 공개 공식 정책 링크와 사람이 확인할 판매자 대시보드 화면.

## Acceptance criteria

- [x] 해외 10개와 크몽·Gumroad·오투잡의 상태 필드를 한 표에 기록했다.
- [x] 공개 정책상 한도와 실제 대시보드 한도를 구분했다.
- [x] 결제·신분증·세금·정산 제출을 사람 승인 항목으로 분리했다.
- [x] 다음 작업의 대시보드 확인 순서와 오늘 변경 사항을 남겼다.
- [x] `scripts/harness_check.ps1` passes
- [x] `scripts/verify.ps1` passes

## Risk and authority

- Risk level: HIGH (identity, payout, tax, and external account actions)
- External action required: YES (human approval required)
- Sensitive-data handling: Do not store credentials, identity documents, bank data, tax IDs, or raw dashboard exports in the repository or model prompts.

## Forbidden

- Do not create or convert accounts, pay fees, or publish listings.
- Do not upload identity or tax documents, or link payout methods.
- Do not infer an actual account state or limit from public documentation.

## Completion record

- Files changed: `docs/channel-readiness-b1.md`, `specs/tasks/TASK-2026-CHANNEL-READINESS-B1.md`.
- Verification command and result: `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` passed; `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` exited 0 after running 39 test files.
- Evidence produced: `docs/channel-readiness-b1.md`.
- Remaining risks: actual account state and country eligibility require human-approved dashboard checks.
- Confidence: MEDIUM for policy facts; LOW for unobserved account state.
