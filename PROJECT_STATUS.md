# AleFrontier 현재 상태

기준일: 2026-09-18. 과거 진행 전문은 [보존 이력](PROJECT_HISTORY_2026-09-18.md)에 있다. 이 문서는 현재 판정·보류 조건·다음 행동의 원본이다.

[동기화 절차](docs/status-sync-contract.md) · [작업 이벤트](docs/obsidian-updates/WORK_EVENT_LOG.md) · [이번 대조 근거](reports/2026-09-18-status-sync/README.md)

<!-- current:B2 -->
## B-2 상품 검수

- 현재 판정: TK-001~005 완료 / TK-006·007 및 게시 승인 보류.
- 보류 조건: 2026-10-15 이후 재개. 그 전 자동 재개 없음.
- 다음 행동: Google Sheets 수동 확인과 안내서 채택 결정을 마친 뒤 게시 승인 검토.
- 2026-09-18 재확인: Notion 페이지 재검토 요청이 있었으나 보류 결정 유지로 판단, 착수하지 않음. Notion B-2 페이지 하단에 같은 보류 사유·재개 조건 메모 추가함(로컬과 Notion 일치).
- 근거: [products/01-data-cleaning-toolkit/ISSUES_AND_IMPROVEMENTS.md](products/01-data-cleaning-toolkit/ISSUES_AND_IMPROVEMENTS.md)

<!-- /current:B2 -->

<!-- current:D05D06 -->
## DE·QA D05·D06

- 현재 판정: 완료 근거 미확인. 기존 Notion 완료 체크는 유지하며 검증된 완료로 해석하지 않음.
- 보류 조건: 2026-10-16 대조 일정 유지. 10/15 이전 재개 없음.
- 다음 행동: 다른 PC·체크아웃의 증거 대조 후 완료 체크 변경 또는 구현 여부를 사람이 결정.
- 근거: [reports/2026-09-18-status-sync/README.md](reports/2026-09-18-status-sync/README.md)

<!-- /current:D05D06 -->

<!-- current:D08 -->
## DE·QA D08 및 전체 운영

- 현재 판정: D08 날짜·윤년 범위 완료 / 2026-09-18 재검증 통과 / 전체 운영 PAUSED.
- 보류 조건: U01·U02는 2026-10-15 이후, 재개 점검은 2026-10-16. D08 완료는 운영 재개 승인이 아님.
- 다음 행동: 전용 테스트 13건 및 표준 검증 전체 통과 로그를 근거로 보존. U01·U02 결정 전 자동 실행을 재개하지 않음.
- 근거: [learning/90-day-data-engineering-extreme-qa/evidence/day-08.md](learning/90-day-data-engineering-extreme-qa/evidence/day-08.md)

<!-- /current:D08 -->

<!-- current:WANTED -->
## Wanted

- 현재 판정: 앱 배포 기록 있음 / 대회 접수 증빙 미확인. 제출 완료 확정 보류.
- 보류 조건: 접수 영수증·제출 URL·접수 화면 확인 전 제출 완료로 확정하지 않음. 기존 일정은 유지.
- 다음 행동: 기존 완료 체크는 과거 승계 기록으로 보존. 배포 영수증과 대회 접수 영수증을 구분해 확인.
- 근거: [specs/tasks/TASK-EVIDENCEFIT-VERCEL.md](specs/tasks/TASK-EVIDENCEFIT-VERCEL.md)

<!-- /current:WANTED -->

<!-- current:BLOG -->
## 블로그 작성·검수와 발행

- 현재 판정: 원고 작성·검수 기록과 실제 발행 상태를 분리. 이번에 대조한 원고의 실제 발행 근거는 미확인.
- 보류 조건: 게시 URL과 발행 확인 근거가 없으면 발행 완료 확정 보류. 원고 페이지의 완료 체크는 발행 증빙이 아님.
- 다음 행동: 원고별 작성 상태·검수 상태·발행 상태·게시 URL·확인일을 기록. 기존 발행 일정과 원고 본문은 보존.
- 2026-09-18 추가: 블로그 검수 시 메타 설명·키워드 목록 포함을 사용자 요청으로 AGENTS.md에 상시 규칙화([specs/tasks/TASK-blog-review-metadata-20260918.md](specs/tasks/TASK-blog-review-metadata-20260918.md)). Data Cleaning Toolkit 1편 검수 초안([docs/wordpress-posts/day1-data-cleaning-review-and-scope.md](docs/wordpress-posts/day1-data-cleaning-review-and-scope.md)) 작성 완료, 게시 미승인 상태.
- 근거: [docs/blog-publication-status.md](docs/blog-publication-status.md)

<!-- /current:BLOG -->

## Obsidian 원본

현재 상태는 이 파일, 상세 근거는 프로젝트의 작업별 문서를 직접 읽는다. C:\AleFrontier를 AleFrontier Vault로 등록하고 기존 Vault 진입 노트에 원본 링크를 연결했다. 기존 Vault 110개 Markdown은 원문·해시를 보존해 로컬 이력으로 병합했다. [대조 결과](reports/2026-09-18-status-sync/VAULT_RECONCILIATION.md) · [연결 재조회 영수증](reports/2026-09-18-status-sync/OBSIDIAN_RECEIPT.json).

## 그 밖의 활성 작업과 보류 결정

아래 일정은 이번 수정 전 기록을 보존한 것이며 외부 마감을 새로 조사한 결과가 아니다. 상세 판단은 [기존 이력](PROJECT_HISTORY_2026-09-18.md)과 각 작업 명세를 따른다.

| 작업 | 현재 상태·다음 행동 | 유지할 일정·경계 |
|---|---|---|
| N1 Monad Metropolis | 트랙(04 신뢰·정체성·AI 인프라)·문제 정의·ERC-8004 SDK 매핑 설계 완료(2026-09-18). 지갑·테스트넷·Pinata 준비는 사람 몫, 준비 확인 후 스모크 테스트(에이전트 등록+피드백 1건) 착수. 알람 9/22 09:00(`n1-monad-testnet-signup-reminder`) | 마감 10/13. 메인넷 배포·실제 MON 매수는 범위 밖 |
| N2 Hack Apertus | 모델 접근 방식(HF Inference Providers publicai 경로) 확정, 스모크 테스트 스크립트(`scripts/apertus_smoke_test.py`) 작성 완료. `HF_TOKEN` 발급(사람) 전까지 실행 검증 불가. 알람 9/30 09:00(`n2-hackapertus-hftoken-reminder`) | 사용자 토큰 발급 의사 확인 후 재개. 마감 10/16 12:00 CEST |
| N3 Amazon Developer | 무료 환경·D01 완료, 계정 준비 후 스킬 구조·시뮬레이터. 알람 10/2 09:00(`n3-amazon-developer-signup-reminder`) | 내부 스프린트 10/2~10/15 |
| N4 Nebius × NVIDIA | 카드·예산 게이트 차단. 승인된 압축 일정 유지. 알람 10/22 09:00(`n4-nebius-card-registration-reminder`) | 10/23~27 제작, 마감 10/30 10:00 PT |
| N5 NASA Space Apps | 트랙 확정(Harmonization of MODIS and VIIRS Hot Spots, 2026-09-18). 문제 정의(대상 사용자·성공 지표·범위 밖)는 미작성 — 데이터 전체 공개(10/28) 이후 작성 예정. Notion D01(10/25)과 실제 데이터 공개일(10/28) 불일치 확인, 조정은 사람 결정 대기. 알람 10/27 09:00(`n5-nasa-spaceapps-dataset-reminder`) | 데이터 공개 및 D01 10/28, 행사 11/14~15 |
| DE·QA D09~D12 | 미착수, 전체 PAUSED 유지 | D13~D90은 개별 대조 전. 10/15 미완수 목록 점검 |
| SustainableFinance | Sarafu 솔루션 가설 기록, 실제 파이프라인 검증 전 | 10/4 공식 일정 확인, 10/16 부트캠프 전 조직 측 안내 대기 |
| OpenProof·제품 02~04 | 제작·검수 기록 보존. 외부 게시 완료로 확대하지 않음 | 작업별 검증·승인 기준 적용 |
| 블로그·콘텐츠 운영 | 채널별 기존 캘린더·주 1프로젝트 원칙 유지 | 원고 제작과 발행을 각각 기록 |
| 사업 운영 | 11월 제품형 Gig 판매 테스트, 12월 B2B 아웃바운드 | 외부 게시·가격 확정은 별도 승인 |

## 다음 점검

1. 접수·발행은 영수증 또는 게시 URL을 확인할 때만 현재 판정을 바꾼다.
2. 10/15 이후 B-2, 10/16 D05·D06 대조 및 U01·U02 재개 결정을 진행한다.
3. 변경은 원본 수정 → 사건 기록 → 검증 → 현황 갱신 → Notion 반영·재조회 → Git 보존 순서로 한다.
