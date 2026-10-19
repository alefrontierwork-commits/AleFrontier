# 2026-10-19 업무 진행 기록

기준: 한국시간 2026-10-19. Notion "통합 일정 · 블로그 관리"에서 `완료=NO`이고 날짜가 오늘 이전인 항목을 조회했다. 사용자 요청에 따라 블로그 업무(유형 `블로그 발행`, "블로그 글 작성" 10건, "전체 블로그 관리", 티스토리 글 작성·발행 항목)는 제외했다. 남은 비블로그 미완료 항목은 약 120건이다. 10/3 이전 30건은 [10/3 기록](../2026-10-03-due-work/REPORT.md)에서 이미 대조했으며, 그 뒤로 상태가 바뀐 것만 다시 적는다.

## 요약

| 구분 | 건수 | 처리 |
|---|---|---|
| 오늘 수행하고 완료 처리 | 12 | 아래 1절 |
| 오늘 수행했지만 전체 완료는 아님 | 3 그룹 | 2절 (B-4, 크런치 QA, D-3 일부) |
| 사람 결정·계정·결제가 필요 | 4 그룹 | 3절. **FirstHack 등록 마감이 오늘 23:59** |
| 마감 경과 | N1·N2 관련 약 40건 | 4절. 제출 증거 없음 |
| 판매 자산이라 보류 | 5 | 5절 (검증 우선 원칙) |
| 포기·참조 대회라 실행 제외 | 약 20 | 6절 |

## 1. 오늘 수행하고 완료 처리한 업무

| 날짜 | 업무 | 결과 | 증거 |
|---|---|---|---|
| 10/17 | N3 제작 D02 개발 환경 검증 | Python 3.14.5, pytest 9.1.1, 표준 라이브러리만 사용. ASK CLI·AWS는 계정이 필요해 범위 밖 | [N3 README](../../projects/amazon-developer-n3/README.md) |
| 10/17 | N3 제작 D03 사용자 흐름 설계 | Launch → 오늘 할 일 → 도움말/Fallback → 종료, 형식 오류 거절 | 같은 문서 |
| 10/19 | N3 제작 D04 최소 동작 구현 | 대화 모델, 합성 요청 8개, `skill.py` 핸들러 | `projects/amazon-developer-n3/` |
| 10/19 | N3 제작 D05 핵심 처리 구현 | 최대 3개 읽기·남은 개수, 빈 날, 미등록 intent, 형식 오류, 모델·응답 검증기. **18 passed** | `logs/n3-tests.txt` |
| 10/10 | AleFrontier · 2번 상품 최소 기능 버전 | 2번(예산 트래커) 워크북 재검증: 구조·99행·KPI PASS, LibreOffice 경계값 53/0/0, 파서 9/9 | `logs/p02-*.txt` |
| 10/12 | AleFrontier · 2번 상품 가이드·샘플 데이터 | 기존 Quick Start와 합성 99행이 검증을 통과함을 확인 | 같은 로그 |
| 10/15 | AleFrontier · 1·2번 FAQ 통합 | 공통 6문항 + 1번 4문항, 2번은 기존 10문항 링크 | [지원 키트](../../docs/buyer-support/SUPPORT_KIT_P01_P02.md) 1절 |
| 10/16 | AleFrontier · AI 1차 문의 응답 템플릿 | 분류 A~F, AI 초안 프롬프트, 공통 응답 틀. 환불은 사람에게 넘김 | 지원 키트 2절 |
| 10/17 | AleFrontier · 주문→파일 전달 모의 실행 | 01·03 ZIP 빌드·CRC·새 폴더 해제·워크북 열기·내부 파일 유출 없음 PASS. **02는 구매자 ZIP이 정의돼 있지 않음** | `logs/mock-delivery.txt` |
| 10/19 | AleFrontier · 다운로드 실패·오류·범위 밖 대응문 | 다운로드 실패, 파일 안 열림, 결함 의심, 범위 밖, 민감정보 첨부 5종 | 지원 키트 3절 |
| 10/19 | B-5 AI Automation Starter Pack | `workflow_checker.py`에 API 키·비밀번호·이메일·카드번호 차단 추가, 테스트 15개 신설(**15 passed**), Quick Start 갱신 | `logs/p04-tests.txt` |
| 10/11 | 해커톤 D41 주간 회고 | 아래 회고 작성 | 이 문서 |

### D41 주간 회고 (10/5~10/11)

이번 주에 해커톤 제작은 진척이 없었다. N1은 지갑·테스트넷·Pinata, N2는 HF 과금 차단 확인, G는 참가 결정이라는 선행 조건이 하나도 풀리지 않았다. 그 사이 실제 작업 시간은 채용 지원(77ST·NC·Rush8 등)과 학습 과제로 갔다. 계획은 "대회 3개 동시 제작"이었지만 실제 가용 시간은 그 절반에도 못 미쳤다. 다음 주에는 외부 계정이 필요 없는 일(N3 로컬 프로토타입)을 먼저 하고, 계정이 필요한 대회는 사람이 참가 여부를 먼저 정해야 한다.

## 2. 수행했지만 전체 완료는 아닌 업무

| 업무 | 오늘 한 것 | 남은 것 |
|---|---|---|
| B-4 Ecommerce Dashboard (10/05~10/17, 12건) | `verify_product.py` PASS, 공개 패턴 테스트 16/16, 참조 주문 계산 PASS, 구매자 ZIP 모의 전달 PASS | 일정 정의상 "채널 상태표 반영"까지가 전체 완료. 날짜별 작업 기록이 없어 12건을 소급 완료 처리하지 않음 |
| 크런치 QA: Data Cleaning Toolkit (10/15, 사람 실행) | 자동 검증 재실행: 구매자 ZIP 재빌드, `verify_product.py` PASS, Apps Script 32/32, 수식 parity 132, 알려진 이슈 감사 통과 | TK-006 실제 Google Sheets 수동 체크, TK-007 가이드 채택 결정, TK-008 이미지 재크롭, Publication gate — 모두 사람 몫 |
| D-3 이커머스 데이터 제품 포트폴리오 (10/16) | 착수 못함. 원천인 제품 03 검증만 통과 | `portfolio/` 아래 비공개 포트폴리오 예시 작성(D-2와 같은 형식) |

## 3. 사람 결정·계정·결제가 필요한 업무

| 업무 | 상황 | 사람이 할 일 |
|---|---|---|
| **FirstHack 2026 준비 (10/05)** | Notion 기준 **등록 마감 2026-10-19 23:59**, 대회 10/22~11/04, 등록비는 인도 루피 결제 | 오늘 안에 참가 여부 결정. 결제는 Claude가 할 수 없음. 등록 마감 시각이 어느 시간대 기준인지 공식 페이지에서 확인 필요 |
| 프로젝트 G Galuxium Nexus V2 (D01~D20, 9/30~10/19) | 10/3에 자격 문제는 해소됐지만 참가 결정 미정. 20일 분량이 밀림 | 참가할지 결정. 참가하지 않으면 남은 일정 정리 |
| B-1 13개 채널 계정·KYC·정산 (10/12~10/19, 7건) | 로그인·본인인증·세금 정보 필요 | 판매자 대시보드에서 직접 확인 |
| AleFrontier · 계정·프로필·정산 조건 확인 (10/09) | 같은 이유 | 같음 |

## 4. 마감이 지난 대회

| 대회 | 마감 | 상태 |
|---|---|---|
| N1 Monad Metropolis (제작 D02~D14 + 마감, 약 14건) | 10/13 | 지갑·테스트넷 선행 조건이 풀리지 않았고 제출 증거가 없다 |
| N2 Hack Apertus (HF_TOKEN, 제작 D03~D14, 해커톤 D31·D32·D38·D39·D42~D46, 마감, 약 24건) | 10/16 19:00 KST | HF 과금 차단 확인 전이라 모델을 실행하지 않았고 제출 증거가 없다 |

미제출로 종료할지는 사람이 정한다. 이번 작업에서는 완료 처리하지 않았다.

## 5. 판매 자산이라 보류한 업무

AleFrontier 10/03 크몽 초안, 10/05 Gumroad 비공개 리스팅, 10/06 Fiverr 영문 Gig, 10/07 플랫폼별 제공물·제외 범위 통일, 10/08 썸네일·미리보기 규격.

보류 이유: 지금은 판매 전 가치 검증 단계이고 판매는 11월부터라는 기존 원칙(9/18 C계열 리스팅 36건 제외 결정과 같은 근거)을 따랐다. 오늘은 그 대신 상품이 실제로 동작하는지 검증했다(1·2절). 다시 시작하려면 사람이 결정해야 한다.

## 6. 포기·참조 대회라 실행 제외

- MapleStory (9/18 참가 포기): 해커톤 D33·D35·D36·D37, 프로젝트 A-4(10/06)
- SustainableFinance (9/27 참가 포기): 해커톤 D49(10/19), 프로젝트 A-6(10/03·10/16)
- 프로젝트 A-3 (N2로 이관, 참조용): 10/02·10/08·10/09·10/15
- 프로젝트 A (날짜별 래퍼, 10/05·10/07·10/10·10/16·10/17): 내용이 위 대회들과 이미 종료된 A-1 OpenCV라 새로 할 일이 없다

## 후속: 2번 상품 구매자 ZIP 정의 (같은 날)

모의 전달에서 발견한 공백을 바로 메웠다. `products/02-budget-tracker/DELIVERY_PACKAGE.md`(구매자 파일 3개와 내부 전용 파일 구분), `build_delivery_package.py`(빌드 후 빈 폴더에 다시 풀어 CRC·파일 목록·원본 대조·워크북 탭·Apps Script `onOpen` 확인)를 추가하고 `dist/`를 `.gitignore`에 넣었다. 추가·오래된·누락 파일 3가지 실패 사례가 모두 걸러졌다. `scripts/verify.ps1`에 이 검사를 넣었고 종료 0이다(`logs/verify-p02-package.txt`).

## 실행 검증

| 명령 | 결과 |
|---|---|
| `python -m pytest projects/amazon-developer-n3/tests` | 18 passed |
| `python -m pytest products/04-ai-automation-starter/test_workflow_checker.py --basetemp .test-tmp/p04` | 15 passed (시스템 Temp 권한 오류로 저장소 내부 basetemp 사용) |
| `python products/03-ecommerce-dashboard/verify_product.py` | PASS |
| `node products/03-ecommerce-dashboard/qa/test_public_patterns.mjs` | 16/16 |
| `python products/01-data-cleaning-toolkit/build_delivery_package.py` → `verify_product.py` | 둘 다 종료 0 (첫 실행은 gitignore된 ZIP이 없어 실패 → 빌드 후 PASS) |
| `node products/01-data-cleaning-toolkit/test_cleaning_script.mjs` | 32/32 |
| `python products/01-data-cleaning-toolkit/test_formula_parity.py` | 132 cases PASS |
| `python products/02-budget-tracker/recalc_boundary_check.py` | 53 PASS / 0 FAIL / 0 FINDING |
| `scripts/harness_check.ps1` | PASS, 종료 0 |
| `scripts/verify.ps1` | PASS, 종료 0. Python 293+18+1, JS 32, 수식 132. 첫 실행은 worktree에 `phi-worker/.venv`가 없어 시작 전 실패했고, 메인 저장소 venv에 junction(gitignore 대상)을 연결해 재실행했다 |

모든 검증은 로컬에서 합성 데이터로만 했다. 외부 게시·결제·계정 조작은 하지 않았다.
