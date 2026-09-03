# TASK-2026-CHANNEL-ACCOUNT-KYC-B1: 13개 판매 채널 계정·KYC·정산 준비

## Goal

13개 판매 채널의 가입, 본인인증, 정산, 세금, 실제 등록 한도, 막힘 사유를 증거와 함께 상태표에 기록한다.

## Scope

- In scope: 공식 공개 정책 대조, 사람이 제공한 판매자 대시보드/공식 지원 답변 증거의 상태표 반영, 다음 작업 시작점 기록.
- Out of scope: 계정 생성·로그인, 결제 수단 또는 은행 계좌 등록, 신분증·주소 증명·세금 양식 제출, 외부 게시·공개.

## Acceptance criteria

- [x] 13개 채널을 포함한 상태표가 `docs/channel-account-status.md`에 있다.
- [x] 공개 정책과 계정별 실측값을 구분해 기록한다.
- [x] 결제·신분증·세금 제출을 사람 승인 전용으로 분리한다.
- [ ] 사람 제공 대시보드 증거로 13개 채널의 가입·KYC·정산·세금·실제 한도를 반영한다.
- [ ] `scripts/harness_check.ps1`와 `scripts/verify.ps1`를 통과하고 결과를 작업 기록과 이벤트 로그에 남긴다.

## Evidence and authority

- Evidence: 각 행의 계정별 값은 로그인한 판매자 대시보드의 화면 또는 사람이 보관한 공식 지원 답변이어야 한다. 신분증 번호, 계좌번호, 세금 식별자, 비밀번호, OTP는 어떤 파일이나 로그에도 기록하지 않는다.
- Human approval required: 계정 생성/로그인, 정산·은행·PayPal/Payoneer 등록, 신분증·주소 증명·세금 정보 제출, 유료 플랜 결제, 서비스 공개.
- Public-policy evidence may update only the policy URL and 공개 정책 한도; it must not be presented as account-specific completion.

## Current result (2026-09-03)

- Updated `docs/channel-account-status.md` from official policy sources: Upwork permits up to 20 active plus 20 under-review Project Catalog projects; PeoplePerHour states no fixed Offer count subject to non-duplication and moderation.
- No account dashboard evidence or authenticated browser session was available. All account-specific fields remain `UNKNOWN` or `계정 실측 필요`.
- Verification: `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` passed (10 required artifacts and policy links). The sandboxed `scripts/verify.ps1` attempt ended with `WinError 5` while pytest cleaned `.test-tmp`; the same command with local filesystem authority passed: 170 passed, 1 skipped in 11.56s.
- Next start point: on 2026-10-12, have the human open the seller dashboard for one channel at a time; capture only the non-sensitive status/limit evidence, stop before any submission, and obtain explicit approval for every KYC, tax, payout, payment, or publication action.
