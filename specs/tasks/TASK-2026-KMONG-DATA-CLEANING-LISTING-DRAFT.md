# TASK-2026-KMONG-DATA-CLEANING-LISTING-DRAFT: 크몽 데이터 클리닝 리스팅 비공개 초안

## Goal

검증된 Data Cleaning Toolkit v1의 제목과 단일 다운로드 패키지 범위를 한국어 내부
초안으로 정리한다. 초안은 실제 서비스 등록이나 공개를 포함하지 않는다.

## Scope

- In scope: 제목 후보, 전달물·기능·제외 항목, 데모 데이터 및 문의 경계, 등록 전 확인 목록.
- Out of scope: 계정 생성·로그인, 전문가 인증, 정산·세금 정보, 가격 확정, 서비스 등록·심사·공개, 고객 파일 수령.

## Inputs and evidence

- Relevant files: `products/01-data-cleaning-toolkit/PRODUCT_SCOPE.md`,
  `products/01-data-cleaning-toolkit/DELIVERY_PACKAGE.md`,
  `docs/offer-catalog.md`, `docs/channel-account-status.md`.
- Required evidence: 각 상품 주장과 제공물이 제품 범위·구매자 ZIP 정책·`DC-01` 범위와 일치하고,
  `scripts/harness_check.ps1` 및 `scripts/verify.ps1`가 통과한다.

## Acceptance criteria

- [x] 한 개의 권장 제목과 대체 제목을 제공하고, 확인되지 않은 플랫폼 제약은 `UNKNOWN`으로 남겼다.
- [x] 검증된 세 파일을 포함하는 단일 다운로드 패키지와 제외 항목을 명시했다.
- [x] 고객 데이터·KYC·등록·공개·가격 결정을 승인 경계 밖으로 분리했다.
- [x] `scripts/harness_check.ps1` passes.
- [x] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: MEDIUM
- External action required: YES (human approval required for account, KYC, payout, tax, submission, and publication)
- Sensitive-data handling: 합성 샘플만 사용하며 고객 파일, 자격증명, 식별·세금·계좌 정보는 기록하지 않는다.

## Forbidden

- Do not bypass tests or validation.
- Do not access credentials or SECRET data.
- Do not create an account, submit a listing, publish a service, or receive customer files.
- Do not promise custom data processing or undocumented product behavior.

## Completion record

- Files changed: `docs/kmong-data-cleaning-listing-draft.md`, this task file, and the Obsidian work-event log.
- Verification command and result: `powershell -NoProfile -ExecutionPolicy Bypass -File .\\scripts\\harness_check.ps1` passed (10 required artifacts and policy links). `powershell -NoProfile -ExecutionPolicy Bypass -File .\\scripts\\verify.ps1` completed successfully after running 41 test files; its embedded Harness check passed.
- Evidence produced: internal Korean listing draft whose package claims trace to the verified Data Cleaning Toolkit v1 scope.
- Remaining risks: actual 크몽 title, category, package, and file-delivery requirements remain `UNKNOWN` until a human-approved seller-dashboard review; price and publication remain unapproved. That review is deferred until after 2026-10-15 and immediately before the intended manual listing registration.
- Confidence: MEDIUM.
