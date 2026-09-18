# AleFrontier 현재 상태

기준일: 2026-09-18. 과거 진행 전문은 [보존 이력](PROJECT_HISTORY_2026-09-18.md)에 있다. 이 문서는 현재 판정·보류 조건·다음 행동의 원본이다.

[동기화 절차](docs/status-sync-contract.md) · [작업 이벤트](docs/obsidian-updates/WORK_EVENT_LOG.md) · [이번 대조 근거](reports/2026-09-18-status-sync/README.md)

<!-- current:B2 -->
## B-2 상품 검수

- 현재 판정: TK-001~005 완료 / TK-006·007 및 게시 승인 보류.
- 보류 조건: 2026-10-15 이후 재개. 그 전 자동 재개 없음.
- 다음 행동: Google Sheets 수동 확인과 안내서 채택 결정을 마친 뒤 게시 승인 검토.
- 2026-09-18 재확인: Notion 페이지 재검토 요청이 있었으나 보류 결정 유지로 판단, 착수하지 않음. Notion B-2 페이지 하단에 같은 보류 사유·재개 조건 메모 추가함(로컬과 Notion 일치).
- 2026-09-18 추가: "프로젝트 AleFrontier" 일정 항목의 세부 작업(Gumroad 영문 상품명·설명 비공개 초안)도 B-2 상품 판매 자산이므로 동일하게 10/15 이후로 보류 결정(사용자 확인). 판매 자산 준비보다 상품 가치 검증이 우선이라는 기존 원칙과도 일치.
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

- 현재 판정: **제출 완료**(2026-09-17 제출, 2026-09-18 사용자 확인). 마감 9/19 23:59 전 처리됨.
- 남은 것: 접수 영수증·제출 URL 등 증빙 파일은 아직 첨부하지 않음. 판정 자체는 사용자 확인으로 확정하되, 증빙은 확보되는 대로 근거에 연결한다.
- 다음 행동: 9/15자 "프로젝트 A — Wanted 제출 전 예외 상태·데모 동선 점검"은 제출이 끝나 선행 점검으로서의 의미가 사라졌으므로 사후 확인 항목으로만 남긴다. 결과 발표 일정이 나오면 별도 기록한다.
- 이력: 2026-09-18 이전 판정은 "접수 증빙 미확인, 제출 완료 확정 보류"였으며, 같은 날 사용자 확인으로 해소했다.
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
| N2 Hack Apertus | **정본 코드 확정(2026-09-18): N2.** 기존 A-3 중복 관리 해소 — Notion A-3 항목 5개(9/16·10/2·10/8·10/9·10/15)는 참조용으로만 남기고 갱신하지 않음. 모델 접근 방식(HF Inference Providers publicai 경로) 확정, 스모크 테스트 스크립트(`scripts/apertus_smoke_test.py`) 작성 완료. `HF_TOKEN` 발급(사람) 전까지 실행 검증 불가. **후속 일정 확정(2026-09-18 사용자 승인)**: 1차 알람 9/23 09:00(`n2-hackapertus-hftoken-reminder-0923`, 토큰 발급 — World Bank 신청과 같은 날 묶음), 9/24~25 스모크 테스트·1차 실험, 2차 알람 9/30 09:00(`n2-hackapertus-hftoken-reminder`)은 **참가 유지·포기 결정 게이트**로 역할 변경. 근거: [competitions/hack-apertus-2026/DECISION_RECORD.md](competitions/hack-apertus-2026/DECISION_RECORD.md) **2026-09-18 일정 재편성(MapleStory 포기 반영)**: 비게 된 9/29·10/5·10/6·10/7을 N2로 전환. 10/3(넥토리얼 시험)·10/4(World Bank)는 완전히 비우고, 그 자리 작업을 9/29와 10/5~10/7로 분산. 10/13(N1 마감)은 부하 최소화, **제출 권장일 10/15**. 전제: 9/23 토큰 발급·9/24~25 스모크 테스트 통과 | 공식 제작 시작 10/1, 마감 10/16 12:00 CEST(한국시간 10/16 19:00). 재편성 후에도 N3 스프린트(10/2~15)와는 계속 겹침 |
| N3 Amazon Developer | 무료 환경·D01 완료, 계정 준비 후 스킬 구조·시뮬레이터. **2026-09-18 일정 보류·압축**: 제작 D02~D14(10/3~10/15) 13일이 넥토리얼 시험·World Bank·N2 제작·N1 마감과 전부 겹쳐 **전면 보류**하고 N2 제출(10/16) 이후로 이동. N3만 외부 마감이 없는 자체 일정이라 양보. **14일 → 5일로 압축**(성공 기준 5개 항목, 계정 생성·AWS·배포 모두 범위 밖). 압축은 10/17~10/22 구간(하루 8건 수준)에 들어가기 위한 전제다. 알람 10/2 09:00(`n3-amazon-developer-signup-reminder`)은 계정 준비용이라 유지. 근거: [competitions/amazon-developer-n3-schedule-2026-09-18.md](competitions/amazon-developer-n3-schedule-2026-09-18.md) | **재개 확정: 10/17~10/22** (2026-09-18 사용자 결정, 10/18 일요일은 휴무). **새 자체 마감 10/22.** 기존 10/15 마감은 폐기. Notion 제작 D02~D14 13개 항목 날짜 이동 완료 |
| N4 Nebius × NVIDIA | 카드·예산 게이트 차단. 승인된 압축 일정 유지. 알람 10/22 09:00(`n4-nebius-card-registration-reminder`) | 10/23~27 제작, 마감 10/30 10:00 PT |
| N5 NASA Space Apps | 트랙 확정(Harmonization of MODIS and VIIRS Hot Spots, 2026-09-18). 문제 정의(대상 사용자·성공 지표·범위 밖)는 미작성 — 데이터 전체 공개(10/28) 이후 작성 예정. Notion D01(10/25)과 실제 데이터 공개일(10/28) 불일치 확인, 조정은 사람 결정 대기. 알람 10/27 09:00(`n5-nasa-spaceapps-dataset-reminder`) | 데이터 공개 및 D01 10/28, 행사 11/14~15 |
| World Bank Small AI Hackathon | 비용 게이트 통과(Hack-Nation 무료, 카드 등록 없음). **사용자 결정: 다음 주(9/21~26) 신청 예정**(2026-09-18). 신청 전 연령 18~35세 충족 여부 확인 필요. 알람 9/23 09:00(`worldbank-smallai-application-reminder`). 근거: [competitions/worldbank-small-ai-hackathon-2026/DECISION_RECORD.md](competitions/worldbank-small-ai-hackathon-2026/DECISION_RECORD.md) | 신청 마감 9/26(토), 해커톤 10/3~10/4(온라인). 실제 신청은 사람 몫. 10/3은 넥토리얼 시험과 충돌 |
| 넥토리얼 AI활용 | D02·D04·D05·D06 미완료. **AI면접 결과 대기로 보류**(2026-09-18 사용자 재확인 — 아직 확정 안 남). 결과 통보 전까지 밀린 일정을 재촉하지 않음 | 시험 10/3. 불합격 시 남은 준비 일정 중단·삭제 여부 정리, 합격 시 D02부터 일정 재조정 |
| A-4 MapleStory Worlds 콘테스트 | **참가 포기 확정(2026-09-18 사용자 결정).** 비게 된 9/29·10/5·10/6·10/7은 N2 제작으로 전환했다(위 N2 항목 참고). 초안만 나왔고 실 제작 착수 전인 상태에서 마감(10/7 11:00 KST)까지 19일, 그중 실질 가용 기간은 9/19~9/30의 12일뿐이었다. 원형·설계 자산은 보존한다. 근거: [competitions/maplestory-worlds-2026/DECISION_RECORD.md](competitions/maplestory-worlds-2026/DECISION_RECORD.md) | 신규 작업 없음. Notion 항목에 제외 기록 반영. **Google 캘린더 일정·알림은 사람이 직접 삭제해야 함** |
| A-5 AI Solution Makers | **일정 제외 확정(2026-09-18 사용자 결정).** 공식 URL·마감일·참가 자격·제출물 요구사항 전부 끝내 확인되지 않아 `BLOCKED` 해제 조건을 충족하지 못했다. 지원서 초안은 재사용 가능하므로 문서는 보존. 근거: [competitions/ai-solution-makers-2026/APPLICATION_PACKAGE.md](competitions/ai-solution-makers-2026/APPLICATION_PACKAGE.md) | 신규 작업 없음. 되돌릴 조건은 사람이 공식 공고 URL을 제공하는 경우 |
| A-1 OpenCV / A-2 Wanted | A-1은 등록 마감으로 참가 제외 확정(A 일정 항목들의 운영 원칙에 명시). 산출물은 OpenProof 계열로 재사용됨. A-2는 9/17 제출 완료이며, **잔여 일정 4건(9/17·9/18·9/19×2)은 2026-09-18 사용자 결정으로 일정에서 제외**했다 — 제출로 이미 소화된 항목이라 실제 할 일이 아니었다 | 둘 다 신규 작업 없음. Wanted 접수 증빙 확인은 위 Wanted 항목의 조건을 그대로 따른다 |
| DE·QA D09~D12 | 미착수, 전체 PAUSED 유지 | D13~D90은 개별 대조 전. 10/15 미완수 목록 점검 |
| SustainableFinance (= A-6) | Sarafu 솔루션 가설 기록, 실제 파이프라인 검증 전. 지원 상태는 SUBMITTED이며 주최 측 합격·불합격 통보 없음 | 공식 일정: 부트캠프 10/16, 해커톤 10/16~27, 제출 10/27 14:00~15:00, 피치·심사·시상 10/28. 공식 페이지에 시간대 표기가 없어 한국 시간 환산 없음 |
| OpenProof·제품 02~04 | 제작·검수 기록 보존. 외부 게시 완료로 확대하지 않음 | 작업별 검증·승인 기준 적용 |
| 블로그·콘텐츠 운영 | 채널별 기존 캘린더·주 1프로젝트 원칙 유지 | 원고 제작과 발행을 각각 기록 |
| 사업 운영 | 11월 제품형 Gig 판매 테스트, 12월 B2B 아웃바운드 | 외부 게시·가격 확정은 별도 승인 |

## 보류 사유 미기록 항목 (2026-09-18 전체 일정 점검)

Notion 통합 일정 전체를 대조해, 미완료 상태이면서 로컬·Notion 어느 쪽에도 보류 사유가 남아 있지 않은 항목을 모았다. 아래는 "사유가 없다"는 사실의 기록이며, 각 항목의 처리 방향은 사람이 정한다.

| 항목 | 상태 | 확인 필요한 것 |
|---|---|---|
| 프로젝트 D-2 (예산·지출 제품 포트폴리오, 9/18) | 위 표의 "OpenProof·제품 02~04"에 뭉뚱그려져 개별 판정이 없음 | B-2와 같은 판매 전 가치 검증 원칙을 적용할지, 별도 판정을 둘지 |
| 노션 비교글 4편 (7/29~8/12) | 예정일이 한 달 이상 지났는데 미완료·사유 없음 | 진행할지, 일정에서 제외할지 |
| 채널별 로드맵 Day 1~4 (9/14~9/17, 4개 채널) | 미완료·사유 없음. 위 블로그 항목은 "발행 증빙"만 다루고 이 미완료 원고들은 다루지 않음 | 원고 작성 자체가 밀린 것인지, 의도적 보류인지 |
| SQL Day 3~6 (9/16~9/19) | 일정에 있으나 이 문서에 항목 자체가 없음 | 현재 진행 중인 학습인지 확인 |
| [네이버] Jira 글 업데이트 (9/17) | 미완료·사유 없음 | 진행할지, 일정에서 제외할지 |

## A 코드 체계 점검 (2026-09-18)

사용자 요청으로 Notion "프로젝트 A" 계열 39건 전체를 대조했다. 전문은
[reports/2026-09-18-a-series-audit/README.md](reports/2026-09-18-a-series-audit/README.md).

A 체계는 구식 코드가 아니다. 6개 중 **A-4·A-5·A-6은 A 코드에만 기록이 있고** N1~N5에
대응 항목이 없다. A를 통째로 폐기하면 그 셋의 기록이 사라진다.

| 구분 | 코드 |
|---|---|
| 끝났거나 참가하지 않음 | A-1 OpenCV(등록 마감으로 제외 확정), A-2 Wanted(9/17 제출 완료) |
| N 체계로 이관 완료 | A-3 Hack Apertus → N2 |
| A에만 있고 진행 중 | **A-4 MapleStory(마감 10/7 11:00 KST)**, A-6 SustainableFinance |
| 실체 미확인 | A-5 AI Solution Makers |

`프로젝트 A`(18건)는 개별 대회가 아니라 날짜별 운영 래퍼이며, 세부 작업이 MapleStory·
SustainableFinance·Hack Apertus에 분산돼 있다. 미완료 12건(9/21~10/22).

### 점검 결과 처리 (2026-09-18 사용자 결정, 전부 결정 완료)

1. **A-4 MapleStory — 참가 포기.** 초안만 있고 실 제작 착수 전이라 19일 내 완주 불가로 판단. 원형·설계 자산은 보존.
2. **A-5 AI Solution Makers — 일정 제외.** 실체가 끝내 확인되지 않음.
3. **A-2 Wanted 잔여 4건 — 일정 제외.** 9/17 제출로 이미 소화된 항목.
4. **N 코드 부여 안 함.** 메이플 참가 포기로 A-4는 불필요해졌고, A-6 SustainableFinance는 이미 이름으로 관리 중이라 코드만 늘어난다.
5. **남은 사람 몫:** A 계열은 Google 캘린더 동기화 일정이라 Notion 본문에 제외를 적어도 캘린더 일정·알림은 남는다. 아래 날짜의 캘린더 항목을 직접 지워야 한다 — 9/26(A-4·A-5), 9/29·10/5·10/6·10/7(메이플), 9/19(원티드).

이로써 A 체계에서 진행 중인 항목은 **A-6 SustainableFinance 하나만** 남는다. 나머지는 종료·포기·제외·N2 이관으로 모두 정리됐다.

## 일정 총량 경고 (2026-09-18)

N3 충돌을 정리하며 10/17~11/13의 28일을 대조한 결과, **하루 미완료 항목이 4건 미만인 날이
사흘뿐**이었다. 하루 9~16건인 날이 이어진다.

| 구간 | 하루 평균 | 주요 점유 |
|---|---|---|
| 10/17~10/22 | 8건 | SustainableFinance 해커톤, Galuxium Nexus V2 |
| 10/23~10/27 | 12건 | N4 Nebius 제작 |
| 10/28~11/10 | 9건 | N5 NASA 제작 |
| 11/11~11/13 | 4건 | 대회 제작 없음 (N5 행사 11/14~15) |

이건 일정 재배치로 풀 수 있는 문제가 아니라 **계획 총량이 감당 가능한 양을 넘는지**의
문제다. 메이플 포기처럼 무엇을 더 덜어낼지 정해야 할 수 있다. 이 절은 사실만 기록하고
판단은 사람에게 남긴다.

## 해소된 항목

- **프로젝트 A-3 (Hack Apertus) 중복 관리** — 2026-09-18 사용자 결정으로 **정본을 N2로 확정**해 해소. A 코드 체계에는 이미 끝났거나 참가하지 않은 대회가 섞여 있어, 진행 중인 대회는 N1~N5로 통합 관리한다. Notion A-3 항목 5개에 이관 안내 반영, 로컬 결정 기록 제목도 `(A-3)` → `(N2)`로 변경. 근거: [competitions/hack-apertus-2026/DECISION_RECORD.md](competitions/hack-apertus-2026/DECISION_RECORD.md)
- 남은 것: A-3 항목은 Google 캘린더 동기화 일정이라 캘린더 쪽 제목은 그대로다. 정리 여부는 사람이 정한다.

## 다음 점검

1. 접수·발행은 영수증 또는 게시 URL을 확인할 때만 현재 판정을 바꾼다.
2. **9/26까지 World Bank 해커톤 참가 여부를 결정한다**(연령 요건 + 10/3 넥토리얼 시험 충돌). 신청은 무료·의무 참가 조항이 없어 "신청 후 추후 불참"도 가능.
3. 10/15 이후 B-2, 10/16 D05·D06 대조 및 U01·U02 재개 결정을 진행한다.
4. 변경은 원본 수정 → 사건 기록 → 검증 → 현황 갱신 → Notion 반영·재조회 → Git 보존 순서로 한다.
