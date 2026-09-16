# AleFrontier 업무 진행 종합 보고서

**대상 기간: 2026년 8월 31일–9월 16일 · 확인 기준: 2026년 9월 16일 KST · 메일 발송본 보완**

## 1. 우선순위 — 해커톤을 가장 먼저 진행

**사용자 지정 최우선 업무는 해커톤이다. 보고서는 해커톤의 다음 행동·마감·막힌 항목부터 제시한다.** 아래는 대회별 실행 순서이며, 모든 대회를 준비한다는 기존 방침을 유지한다.

| 실행 순서 | 해커톤 | 현재 상태·막힌 항목 | 바로 할 일 | 기준 일정·완료 증거 |
|---|---|---|---|---|
| 1 · 가장 가까운 마감 | Wanted AI Championship | 구현·배포 기록은 있으나 등록·최종 접수 증빙 부족. 제출 문구에 이전 정적 MVP 설명 잔존 | 실제 등록 상태 확인 → Gemini 동작에 맞춰 설명 수정 → 공개 URL·캡처 검증 → 최종 제출 | 등록 9/18 23:59:59, 제출 9/20 23:59:59. 접수 화면·시각·URL·백업 확보 |
| 2 · 제작 진행 | MapleStory Worlds·SustainableFinance | 최신 사용자 정정상 실제 제작 미착수. 로컬 원형·메모만으로 제작 완료 판정 불가 | 9/16 범위 확정 → 실제 월드·최소 사용자 흐름 제작 → 기본 동작 검증 → QA 인계 | 내부 제작 목표 9/22, QA 9/23부터. 실행 버전·입출력·잔여 결함 기록. Maple 공식 출품 10/7 11:00 KST |
| 3 · 사전 준비 | Hack Apertus | 2B 트랙·문제 정의 결정. 모델 접근 방식과 최소 호출 미확인 | 모델·실행 환경 확인, 사전 준비와 대회 기간 내 신규 프로젝트 제작 범위 구분 | 온라인 단계 10/1–10/16, 제출 10/16 12:00 CEST. 환경 실행 및 제출물 증거 확보 |

**SustainableFinance 추가 등록도 바로 확인한다.** 주최 측은 참가 등록을 확인했으나 웨비나·컨퍼런스 등록을 추가로 요구했다. 9/14 회신은 Gmail 주소를 모두 대문자로 입력하라는 안내다. 이 방법으로 추가 등록을 마쳤다는 증거는 아직 확인되지 않았다.

마감과 상태의 근거는 아래 해커톤 상세 현황에 연결했다. AI Solution Makers의 지원 보류·접수 여부도 해당 절의 확인 대상으로 남긴다. OpenCV는 최신 내부 제외 결정을 유지한다.

**그다음은 해커톤 일정을 확보한 뒤 취업·포트폴리오, 학습, 콘텐츠, 상품·판매 준비를 배치한다.** 이들 사이의 고정 우선순위는 새로 정하지 않는다. DE·QA는 D05부터 선행 순서를 이어가고, 회사별 접수·콘텐츠 게시 증빙을 정리한다. 크몽은 10/15 이후, Toolkit 판매 전 사람 확인은 10/16 이후라는 기존 보류 시점을 유지한다.

## 2. 현재 상황

노션 통합 일정 137건의 속성과 본문, 날짜 없는 전체 계획 3건, 실제 Obsidian 보관함, 현재 `C:\AleFrontier`의 산출물·검증 기록·Git 이력을 대조했다. 일정 날짜와 실제 작업일이 다른 경우 구분했다. 이 보고서는 내부 검토용이며, 지원·판매·발행·제출 상태를 대신 변경하지 않는다.

**이번 기간에는 상품·포트폴리오·서비스의 실물이 늘었고, 여러 산출물에 실행 검증이 붙었다. 현재 가장 급한 일은 Wanted의 등록·최종 제출 증빙 확인이며, 가장 큰 관리상 문제는 노션 완료 체크와 본문·로컬·옵시디언 기록의 불일치다.**

| 업무 축 | 확인된 진척 | 현재 판정 | 다음으로 필요한 결과 |
|---|---|---|---|
| Wanted SchemaLens | CSV 진단·계약 다운로드, 예외 처리, Gemini 설명 기능 코드와 9/15 배포 확인 기록 | 구현·배포 기록 있음. 최종 접수는 증거 부족 | 등록 증빙, 실제 기능에 맞춘 제출 문구, 캡처, 접수 화면 |
| Maple·SustainableFinance | 기획·신청 기록, 로컬 원형/메모 파일 | 실제 제작 완료로 볼 수 없음 | 최신 결정인 9/22 제작 완료·9/23 QA 일정에 맞춘 실행 가능한 결과 |
| Hack Apertus | 9/16 2B 트랙 및 문제 정의 결정 기록 | 기획 완료, 모델 실행 미확인 | 환경 확인과 최소 실행 증거. 본 프로젝트 착수 시점은 공식 규정 준수 |
| 상품·판매 준비 | 20개 오퍼 카탈로그, Toolkit 내부 검수·구매자 ZIP, 크몽 비공개 초안 | Toolkit은 내부 릴리스 후보. 판매 개시 미확인 | 10/15 이후 크몽 등록 직전 확인, 10/16 이후 판매 전 사람 확인 |
| 취업·포트폴리오 | 데이터 사례 7개 허브, 회사별 문서, 게임 포트폴리오, commerce 벤치마크 기록 | 자산 축적. 지원 접수 건수·결과는 별도 확인 필요 | 접수 증빙 연결, 미수정 결함 처리, 실행 한계 명시 |
| 학습·콘텐츠 | DE·QA D01–04 및 D07 기록, SQL 중복 주제 정리, 52주 계획 | 실행 진척과 계획 확장이 공존 | D05부터 선행 순서 복구, 원고/게시/성과 상태 분리 |

기간 내 **매출·유료 고객·신규 발행 글 수·지원 접수 총수는 확정할 수 없다.** 관련 체크나 과거 누적 수치를 실적으로 환산하지 않았다. 사업 방향은 기존 결정인 11월 제품 판매 테스트, 12월 B2B 제안 확장을 유지한다. [사업 현황](C:/AleFrontier/PROJECT_STATUS.md)

## 3. 일정 집계와 해석

| 구분 | 전체 | 완료 표시 | 미완료 표시 |
|---|---:|---:|---:|
| 프로젝트·종일 일정 | 57 | 49 | 8 |
| 해커톤 일별 업무 | 20 | 13 | 7 |
| 지원 | 17 | 15 | 2 |
| 블로그 발행 | 17 | 8 | 9 |
| 90일 DE·QA | 9 | 5 | 4 |
| 넥토리얼 기존 시간 지정 학습 | 7 | 7 | 0 |
| 넥토리얼 AI활용 준비 | 5 | 2 | 3 |
| 데이터포트폴리오 3종 | 3 | 0 | 3 |
| 지원 준비 | 1 | 1 | 0 |
| 리뷰·정책 | 1 | 1 | 0 |
| **합계** | **137** | **101** | **36** |

노션의 **완료 표시 비율은 73.7%**다. 이것은 시간 투입률이나 실제 성과 완료율이 아니다. 반복 프로젝트, 동일 산출물의 다른 일정, 회고, 의도적으로 보류한 일이 함께 들어 있다. 9/15까지 128건 중 100건 완료 표시, 28건 미완료 표시이며, 9/16 당일은 9건 중 1건 완료 표시다. 당일 미완료 8건을 지연으로 판정하지 않았다.

9/15에는 Wanted D15–D20의 압축 배치로 하루 17건이 모였고 완료 표시는 2건이다. 반면 8/31–9/10의 79건은 모두 완료 표시이지만, 일부 본문은 여전히 시작 전이거나 결과란이 비어 있다. 따라서 표시 비율만으로 최근 생산성이 급락했다고 해석할 수 없다.

[전체 137건 일정과 원문 링크](C:/AleFrontier/reports/2026-09-16-work-review/NOTION_LEDGER.md) · [재계산용 스냅샷](C:/AleFrontier/reports/2026-09-16-work-review/notion-snapshot.json)

## 4. 기간별 진행 경과

| 시기 | 확인된 주요 업무 | 구분해서 볼 점 |
|---|---|---|
| 8/31 | 16개 개별 오퍼+4개 번들 카탈로그, Toolkit 폴더 설계, SustainableFinance 개인 신청 기록 | 신청 접수와 주최 측 선정은 다름 |
| 9/1–9/3 | 합성 CSV·워크북·가이드, 채널 공개 정책 조사, DE·QA 초기 CSV 검사기, 데이터 포트폴리오와 LINE 지원 기록 | 채널 조사와 로그인 계정 실측은 다름 |
| 9/4–9/6 | Toolkit 테스트·전후 비교, 상품 오류 발견 및 우선 수정, 이커머스 공개 패턴 기반 QA, 민트로켓용 12장 포트폴리오, Git 소스 통합 | 기존 테스트 통과 뒤에도 결함이 발견됨. 이커머스 판매 HOLD 유지 |
| 9/7–9/11 | Wanted 등록 요건·AI 활용 기록, 티스토리 보강 원고, 데이터 포트폴리오 문서·벤치마크, 구직 공고 재편 | 일정 날짜와 실제 실행일이 다름. 문서 완성이 Docker/Airflow 구현 완료는 아님 |
| 9/12–9/14 | DE·QA 재검증·헤더/ID 검증, Toolkit 내부 릴리스 재검수, 크몽 초안, Wanted 예외 처리·버그 수정, SQL 중복 정리·52주 계획 | D03·D04 실제 완료 기록은 9/14. 상위 회고에는 옛 상태가 남음 |
| 9/15 | Wanted Gemini 어댑터 배포 기록, Maple 기획·로컬 원형 기록, 이후 실제 제작 미착수 정정 및 9/22 목표 재설정 | 같은 날 앞선 로컬 구현 기록보다 뒤의 사용자 정정을 현재 범위 판단에 반영 |
| 9/16 | Hack Apertus 2B 결정 기록. 당일 여러 학습·콘텐츠·상품 일정은 미완료 표시 | 파일 존재와 모델 호출 성공, 당일 계획과 실제 결과를 분리 |

이 표는 일별 캘린더를 그대로 복제한 것이 아니라, 본문에 적힌 실제 실행일과 로컬 기록을 함께 반영한 요약이다. 자동 커밋 횟수·파일 수정 시각을 작업량이나 제작일로 환산하지 않았다.

## 5. 업무별 상세 현황

### 5.1 해커톤

**Wanted / SchemaLens.** 현재 구현 방향은 주문 CSV의 품질 진단, 사람이 선택하는 정책, 데이터 계약 다운로드다. 9/14에 CSV 따옴표 처리와 재프로파일링 상태 초기화 결함을 수정하고 빈 입력·처리 실패·결과 없음 안내를 추가했다. 9/15에는 집계 정보만 보내는 Gemini 설명 어댑터가 추가됐고, Git에는 관련 PR 병합 이력이 있다. 프로젝트 현황에는 사용자의 실제 CSV 업로드→AI 설명 확인 기록이 있다. 다만 이번 조회 도구에서는 공개 서비스 URL 열기가 차단되어, 현재 운영 화면이나 API 응답까지 재검증하지는 못했다. 서비스 장애로 판정한 것은 아니다. [구현·확인 기록](C:/AleFrontier/PROJECT_STATUS.md)

최종 제출에는 두 가지 공백이 남아 있다. 첫째, D18 등록 증빙과 D20 접수 증빙이 미완료이고 결과란이 비어 있다. D07의 체크리스트는 체크되어 있으나 본문에는 실제 신청 미수행이라고 적혀 있어 등록 완료를 단정할 수 없다. 둘째, `SUBMISSION_NOTES.md`는 여전히 런타임 AI 호출이 없는 정적 MVP라고 설명한다. `DEPLOYMENT.md`도 정적 앱 설명, Gemini 추가 설명, 미배포 문구가 함께 있어 제출 전 정리가 필요하다. [D07](https://app.notion.com/3d6ae940862481439179eb66fecac91b) · [등록 증빙](https://app.notion.com/3d6ae94086248107be46e363e66f2e05) · [최종 접수 증빙](https://app.notion.com/3d6ae9408624812dbd16dc6cd390b46b) · [제출 문구](C:/AleFrontier/competitions/wanted-ai-championship-2026/SUBMISSION_NOTES.md)

공식 페이지에서 **등록 9/18 23:59:59, 과제 제출 9/20 23:59:59**를 이번에 다시 확인했다. 9/15 조기 제출은 내부 목표였으며, 현재 기록으로 그 목표 달성을 확인할 수 없다. [Wanted 공식 안내](https://static.wanted.co.kr/ai-championship/2026/landing.html)

**MapleStory Worlds.** 로컬에는 원버튼 자동 방어 브라우저 원형과 설계·일정 파일이 존재한다. 그러나 노션의 9/15 후속 사용자 정정은 실제 제작 미착수이며 기존 구현 완료 기록을 완료 근거에서 제외한다고 명시한다. 실제 MapleStory Worlds 프로젝트·월드 ID·플레이 테스트 증거는 확인되지 않았다. 따라서 현재 판정은 **기획 및 참고 원형 파일 있음 / 실제 월드 제작 완료 미확인**이다. 최신 목표는 **9/22 제작 완료, 9/23 QA 시작**이며, 로컬의 9/16 제작 고정 계획은 대체된 일정이다. [최신 정정](https://app.notion.com/3d6ae9408624810fb7b8cb214d4340d3) · [로컬 이전 일정](C:/AleFrontier/Git_portfolio/maplestory-worlds-core-loop/ACCELERATED_EXECUTION_PLAN.md)

공식 출품 마감은 **10/7 11:00 KST**이며, 실제 메이플스토리 월드 플랫폼의 공개 출시·출품이 필요하다. 일반 브라우저 데모 파일만으로 충족되지 않는다. [공식 콘테스트](https://maplestoryworlds.nexon.com/events/ko/2026globalcontest)

**SustainableFinance.** 8/31 개인 참가 양식 제출 기록에 더해, 이번 메일 발송본 보완 시 주최 측의 9/9 원문 메일에서 해커톤 등록 사실을 확인했다. 다만 최종 참여 절차로 웨비나와 컨퍼런스 등록이 추가로 필요하다는 안내가 있다. 9/14 사용자는 Gmail 주소가 웨비나 양식에서 거절되는 문제를 문의했고, 같은 날 주최 측은 동일 주소의 모든 문자를 대문자로 입력하라고 회신했다. 따라서 현재 판정은 **해커톤 등록 확인 / 추가 등록 완료 미확인 / 등록 문제 해결 안내 수신**이다. 주최 측 연락 대기라는 기존 기록은 대체한다. 이 스레드만으로 이후 추가 등록 완료나 최종 참여 확정을 단정하지 않는다. [주최 측 안내 및 후속 회신](https://mail.google.com/mail/u/0/#all/1a086aba23abdce3)

문제·대상·질문 메모와 3문장 아이디어 파일은 존재하지만, 최신 제작 일정은 Maple과 함께 9/22 제작·9/23 QA로 정정되었다. `PROJECT_STATUS.md`의 “조직 측 액션 대기라 추가 작업 없음”만 따르는 것은 최신 제작 결정 및 메일 안내와 맞지 않는다. [신청 기록](C:/AleFrontier/competitions/sustainable-finance-live-2026/APPLICATION_STATUS.md) · [전체 계획 최신 결정](https://app.notion.com/3ceae94086248185bef6f8ea46e22557)

**Hack Apertus.** 9/16 2B Own Project 선택과 CSV 의심값의 설명·수정 제안을 돕는 문제 정의가 저장되었다. 현재 문서상 모델 접근 방식 미확정, 라이브러리·토큰 준비 미완료, 최소 호출 미실행이다. 공식 페이지는 10/1–10/16 온라인 단계와 10/16 12:00 CEST 제출, 2B 프로젝트의 대회 기간 내 신규 착수 요건을 명시한다. 사전 준비와 제출 프로젝트 제작 시점을 구분해야 한다. [결정 기록](C:/AleFrontier/competitions/hack-apertus-2026/DECISION_RECORD.md) · [공식 일정·2B 요건](https://hackapertus.devpost.com/)

**기타 대회.** 노션 최신 전체 계획은 OpenCV를 신규 등록 마감 경과로 제외했지만, 8/27 옵시디언 계획은 아직 준비·제출 대상으로 남겨두었다. 이는 현재 등록 가능성을 새로 판정한 것이 아니라 내부 결정의 충돌이다. AI Solution Makers는 8/31 페이지에 실제 지원을 보류한다고 기록되어 있고 이번 조회에서 접수 증빙을 찾지 못했다. Bob’s Steak House는 기간 전 제작 자산이며, 9/5 공개 게임 동작 확인과 포트폴리오 활용 기록이 이번 기간 성과다. 이를 새 게임 전체 제작으로 중복 계산하지 않는다. [해커톤 최신 전체 계획](https://app.notion.com/3ceae94086248185bef6f8ea46e22557) · [8/31 신청 상태](https://app.notion.com/3caae94086248161ac4bf557b75f9e88) · [작업 이벤트 기록](C:/AleFrontier/docs/obsidian-updates/WORK_EVENT_LOG.md)

### 5.2 상품 제작과 판매 준비

**Data Cleaning Toolkit은 가장 구체적으로 검수된 상품 후보다.** 9/14 기록에는 5개 시트, 합성 샘플 33행, QA 수식 27,000개, Apps Script 30개 사례, 수식 동등성 132개 사례 및 구매자 ZIP 재생성이 명시되어 있다. 현재 ZIP 파일도 확인했다. 이 수치는 당시 실행 기록이며, 이번 보고서 작성 중 제품 전체를 다시 빌드한 결과는 아니다. [내부 릴리스 검수 기록](C:/AleFrontier/specs/tasks/TASK-2026-PROJECT-B-2-DATA-CLEANING-RELEASE-REVIEW.md)

9/5–9/6에는 부분 입력 행 손실, `constructor` 등의 ID 오인 중복 제거, 주문 행과 주문 수의 혼동, 입력 한도 등 결함을 발견·수정했다. 이커머스는 합성 사례 16/16 및 우선순위 회귀 8/8 기록이 있지만, 빌드 종료 코드 이상, 실제 Excel/Sheets 재계산 미검증, 오래된 구매자 ZIP 때문에 **판매 HOLD**다. Toolkit의 이후 검수 결과를 다른 세 상품까지 확대 적용하면 안 된다. 예산 시트·AI Starter의 잔여 QA 역시 별도다. [이커머스 검증 및 HOLD 근거](C:/AleFrontier/products/03-ecommerce-dashboard/qa/VALIDATION_RECORD.md)

판매 준비는 다음처럼 구분한다.

- **완료된 설계:** 20개 오퍼 카탈로그와 DC-01–04 범위 구분, 크몽 다운로드 패키지 비공개 초안.
- **확인 안 된 실행:** 13개 채널 가입·KYC·세금·정산·계정별 한도. 상태표에는 계정 실측 미입력과 UNKNOWN이 남아 있다.
- **의도적 보류:** 크몽 등록 직전 확인은 10/15 이후, Toolkit 판매 전 사람 확인은 10/16 이후. 지금 당장 해결해야 할 지연 업무로 재분류하지 않는다.
- **당일 미완료 일정:** 9/15 Gumroad 영문 초안, 9/16 미리보기 이미지 3장. 기존 이미지 2장이 있다는 사실만으로 새 3장 제작 일정을 완료로 보지 않는다.

[오퍼 카탈로그](C:/AleFrontier/docs/offer-catalog.md) · [채널 실측 상태](C:/AleFrontier/docs/channel-account-status.md) · [크몽 초안과 재개 시점](https://app.notion.com/3caae94086248103ab68d9b68214e8a0) · [판매 전 확인 보류 결정](https://app.notion.com/3caae940862481b2b65ae869d80bf360)

### 5.3 취업과 포트폴리오

옵시디언 작업 완료 로그에는 9/1 이상거래 포트폴리오, 한·영문 GitHub 허브, 공개 클릭스트림 분석, LINE 지원 접수가 기록되어 있다. 현재 허브에는 이상거래·딜리버리·재구매·클릭스트림·Sales & Marketing·Commerce·CS 운영의 **7개 사례 링크**가 있다. 7개를 모두 이번 기간에 신규 완성했다는 뜻은 아니다. [옵시디언 완료 로그](<C:/Users/ahnse/OneDrive/문서/Obsidian Vault/AleFrontier/3. AleFrontier 기술/1. 데이터 엔지니어 취업/작업 완료 로그.md>) · [현재 허브](C:/AleFrontier/Git_portfolio/data-portfolio/README.md)

구체적인 진척과 한계는 다음과 같다.

- **Commerce:** 기획서·기술서·코드리뷰·설명서가 있고 합성 데이터 벤치마크가 기록되어 있다. 10만 주문 58.98초, 50만 166.77초는 저장된 실행 로그에도 나타난다. 100만 314.69초는 노션과 문서의 재실행 기록이며, 확인한 일괄 실행 로그는 100만 생성 단계 실패로 끝난다. 따라서 100만 결과는 원시 성공 로그 연결을 보완할 항목이다. Docker/PostgreSQL/Airflow·장애 복구 검증은 아직 별도다. [측정 문서](C:/AleFrontier/Git_portfolio/data-portfolio/projects/commerce-analytics-engineering-lab/docs/benchmarks.md) · [원시 실행 로그](C:/AleFrontier/Git_portfolio/data-portfolio/projects/commerce-analytics-engineering-lab/benchmark_run.log)
- **CS·Delivery:** 문서와 검토 결과는 존재한다. CS의 SLA 판정, 정책 후보 없음·잘못된 숫자 입력 예외, Delivery의 중복 주문 생성 탐지 등에 미해결 검토 항목이 적혀 있다. 문서 4종 완성은 결함 수정 완료를 뜻하지 않는다. [CS 검토](C:/AleFrontier/Git_portfolio/data-portfolio/projects/cs-operations-intelligence/docs/CODE_REVIEW.md) · [Delivery 검토](C:/AleFrontier/Git_portfolio/data-portfolio/projects/delivery-data-platform/docs/CODE_REVIEW.md)
- **에이블리:** 공개 재구매·클릭스트림 데이터 기반 원고와 수치 대조 기록이 있다. 원시 데이터 분석의 신규 재실행이나 실제 온라인 실험 성과는 주장하지 않는다. [검증 범위](C:/AleFrontier/portfolio/ably-data-analyst/VALIDATION_RECORD.md)
- **게임 포트폴리오:** 9/5 민트로켓용 12장 패키지의 렌더링·Canva 가져오기·텍스트 비교 기록이 있다. 다운로드된 PPTX에서 하이퍼링크 관계가 없었다는 검토 결과도 기록되어 있어, 제출 파일의 링크 작동은 따로 확인할 필요가 있다. [이벤트 기록](C:/AleFrontier/docs/obsidian-updates/WORK_EVENT_LOG.md)

지원 유형 17건 중 15건이 체크되었지만 스프린트 한 건에 여러 회사가 묶여 있고, 준비·공고 교체와 접수가 섞여 있다. 따라서 “15개 회사 지원 완료”로 해석하지 않는다. LINE은 옵시디언에 접수 기록이 있고, 예진·오늘의집·LG·넥토리얼 등은 체크·본문·기존 노트의 증빙 수준이 다르다. 회사별 접수 시각·완료 화면·다음 전형을 한 표로 묶어야 정확한 총수를 낼 수 있다. 민감한 접수번호나 개인 연락처는 본 보고서에 복사하지 않았다.

### 5.4 90일 DE·QA와 넥토리얼 학습

90일 과정의 현재 확정 일정은 **9/8 D01–12/6 D90**이다. 옵시디언 스냅샷의 8/31 시작·11/29 종료 표시는 이전 계획이다. 로컬에는 D01·D02·D03·D04·D07 증거 파일이 존재한다. D07은 회고이므로 D01–07의 구현 전체를 마쳤다고 볼 수 없다. [노션 전체 계획](https://app.notion.com/3ccae940862481f9ab95caa7f3e9e353) · [현재 구현과 증거](C:/AleFrontier/learning/90-day-data-engineering-extreme-qa/README.md)

실행 기록상 D01 기준 실행, D02 문서 3종, D03 헤더, D04 ID·중복 검증까지 진행했다. D05 금액·정밀도, D06 통합 판정·종료 코드, D08 날짜·윤년, D09 빈 파일·CSV 구조는 완료 근거가 부족하다. 다음 구현은 달력의 D09로 바로 이동하기보다 **D05→D06→D08→D09 순서**가 맞다. D07 회고의 “D03–06 미시작”은 뒤의 D03·D04 기록과 함께 갱신할 대상이다.

넥토리얼 기존 Day4–10 일정 7건은 모두 완료 표시다. 이후 AI활용 D01–05는 2/5건 완료 표시이며, D03 해설에는 부분 정답·오답·미답변과 재학습 지점이 남아 있다. 학습 진행 표시와 개념 숙달을 같은 지표로 보지 말고, 미답변·핵심 오답을 다음 10문항 안에서 재확인하는 기존 운영 방식을 따른다. [D03 해설](https://app.notion.com/3d9ae940862481868bc0fcae5f8b5fd0)

### 5.5 블로그와 콘텐츠

확인된 변화는 기존 Excel·CSV 글 보강 원고, SQL A/B 중복 정리, 별도 Python 연결·집계 검증 주제, 영문 Blogspot 52주 프로젝트 계획, Blogger 테마 산출물이다. **계획·원고·검수·실제 게시를 분리할 필요가 있다.**

SQL 일정의 최신 본문은 플랫폼을 WordPress로 표시한다. `PROJECT_STATUS.md`의 티스토리 중심 설명은 이전 단계이며, 원고가 티스토리 규칙으로 생성된 이력과 현재 발행 대상을 구분해야 한다. Day1은 검수 완료·게시 준비, Day1-C에는 한·영 병렬 초안 하위 페이지 링크가 있어 상위 “작성 전”만으로 원고 부재를 단정하지 않는다. Day2-C·Day3-C 등의 개요와 실제 발행 여부는 별도 확인 대상이다. [Day1](https://app.notion.com/3d4ae94086248147b3e3df1ef45bbeda) · [Day1-C](https://app.notion.com/3dbae940862481d8a078e69b1eeac796)

영문 Blogspot 계획은 주 1프로젝트·52주, 하루 1글과 일별 GitHub 반영으로 설계되어 있다. 별도 저장소 주소 미확정과 공개 전 확인 조건이 남아 있으므로 계획 등록을 게시 실적으로 계산하지 않는다. Notion 마스터 본문에는 `nn`, `프로젝t` 등 줄바꿈·문자 손상도 보인다. [52주 로드맵](https://app.notion.com/3dbae9408624813da0c7c2e3f01f4f31) · [로컬 계획](C:/AleFrontier/docs/annual-content-roadmap.md)

옵시디언의 네이버 51·티스토리 51·Blogger 한글 73·영문 14, 합계 189개는 기존 누적 현황이다. 이번 기간 신규 발행 수로 사용할 수 없다. 9/12 조회·검색 유입 기록 일정도 미완료이므로 최근 유입 개선·매출 기여는 아직 평가하지 않는다. [기존 채널 현황](<C:/Users/ahnse/OneDrive/문서/Obsidian Vault/AleFrontier/2. AleFrontier 사업/4. 블로그 운영/1. 통합 운영 현황.md>)

### 5.6 운영·저장소

현재 작업 브랜치는 `main`, HEAD는 `4073857458d9fe2bedbb8e1e38bc2fc3071b5673`이다. 9/15 Wanted 관련 병합이 반영되어 있지만, 포트폴리오·학습·문서·상품 워크북 등 기존 staged/unstaged/untracked 변경이 함께 있다. 최신 로컬 파일이 모두 GitHub에 올라갔다고 볼 수 없다. 이번 보고서는 이 변경을 덮거나 커밋하지 않았다.

로컬 `docs/obsidian-updates/WORK_EVENT_LOG.md`에는 9/15까지의 작업이 있고, 실제 Obsidian의 같은 이름 파일은 9/6 Git·Notion 반영 이벤트만 담고 있었다. 해시도 서로 다르다. 실제 Vault에는 9/7까지의 별도 일일·자동 커밋 노트가 있어, **이벤트 로그 하나만 보고 옵시디언 전체가 9/6 이후 비어 있다고 판단하지는 않는다.**

자동화의 현재 가동 상태는 이번 조사에서 확인하지 않았다. 9/15 브랜치 안전 조건 때문에 중단했다는 이벤트만으로 자동화 비활성화나 백업 중단을 단정하지 않는다.

## 6. 기록 불일치와 정리 대상

| 항목 | 충돌 | 보고서 판정·정리할 내용 |
|---|---|---|
| Obsidian 일정 스냅샷 | `synced: 2026-09-04`, 이후 체크·날짜가 노션과 다름 | 최신 일정 판단은 현재 노션과 실행 증거를 사용 |
| Obsidian 이벤트 로그 | 실제 Vault와 저장소 사본 내용·해시가 다름 | 경로별 역할과 동기화 방식을 정할 필요 |
| B-1 채널 준비 | 반복 완료 체크 vs 계정 실측 UNKNOWN | 정책 조사 완료와 계정 준비 완료 분리 |
| Wanted D07 | 제출 체크 있음 vs 실제 신청 미수행 본문 | 등록 영수증·완료 화면 확보 전 확정 불가 |
| Wanted 설명 | Gemini 구현·배포 기록 vs 정적 MVP·미배포 문구 | 제출 설명·배포 문서·AI 활용 기록 동기화 |
| Maple D10 | 완료 체크 vs 사용자 정정 “미착수” | 실제 월드 제작 완료로 계산하지 않음 |
| Maple·SF 일정 | 로컬 9/16 완료 vs 노션 9/22 완료 | 9/22 제작·9/23 QA 최신 결정 적용 |
| SustainableFinance 신청 | 로컬 연락 대기 vs 9/9 등록 확인·9/14 해결 안내 메일 | 해커톤 등록 확인. 웨비나·컨퍼런스 추가 등록 완료 증빙 필요 |
| OpenCV | 옵시디언 준비 대상 vs 노션 제외 결정 | 최신 제외 결정을 운영 목록에 반영할 대상 |
| DE·QA | 예전 시작일·D07 회고 vs 최신 일별 증거 | 9/8 시작, D03·D04 완료 증거 반영 |
| 콘텐츠 플랫폼 | 로컬 티스토리 서술 vs 최신 WordPress 표시 | 생성 이력과 현재 발행 목적지 구분 |
| Commerce 벤치마크 | 100만 성공 서술 vs 일괄 로그의 생성 실패 | 성공 재실행 원시 로그 연결 필요 |
| 없는 과거 참조 파일 | Toolkit 이슈 목록을 노션이 참조하지만 현재 경로에서 없음 | 원본 복원 또는 현재 유효 근거로 링크 정리 |

이 표는 수정 제안이다. 본 요청에서는 원본 노션 체크, 옵시디언 문서, 기존 프로젝트 파일을 변경하지 않았다.

## 7. 조사 범위와 검증

### 조사 범위

- Notion: `통합 일정 · 블로그 관리`의 8/31 이상·9/17 미만 날짜 항목을 100건+37건으로 조회하고, 137건 모두 본문을 가져왔다. 날짜 없는 상위 계획 3건도 확인했다. 각 본문의 모든 링크·첨부·하위 페이지를 재귀적으로 확인한 것은 아니다.
- Obsidian: 실제 보관함 `C:\Users\ahnse\OneDrive\문서\Obsidian Vault`의 일정 스냅샷·업무 완료 로그·해커톤 계획·블로그 현황·게임 취업 노트·일일 및 이벤트 기록을 확인했다. 저장소 사본과 구분했다.
- 현재 상태: 저장소 현황, 관련 파일의 존재·내용, 검증 산출물, Git 이력을 확인했다. 메일 발송본 보완 시 수신 주소와 SustainableFinance 관련 메일 스레드 1건을 확인했다. 전체 메일함의 전수 조사나 판매자·지원 계정·비밀값 조회는 하지 않았다.
- 공식 마감: Wanted, MapleStory Worlds, Hack Apertus 페이지를 9/16에 다시 확인했다. 채용 공고의 현재 모집 상태와 판매 채널 최신 정책을 전수 재검증한 보고서는 아니다.
- 증거 수준: 본문에서 “기록”이라고 쓴 테스트·배포·신청 성과는 과거 출처의 주장/실행 기록을 뜻한다. “이번 실행” 결과는 아래 검증 기록만 해당한다.

### 이번 실행 결과

| 명령·확인 | 이번 결과 | 증거 |
|---|---|---|
| `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` | exit 0, 필수 산출물·정책 링크 10개 확인 | [출력](C:/AleFrontier/reports/2026-09-16-work-review/harness-check.txt) |
| 이어서 `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` | exit 0, 41개 테스트 파일, **179 passed, 1 skipped**, 45.36초 | [출력](C:/AleFrontier/reports/2026-09-16-work-review/repository-verify.txt) |
| `phi-worker/.venv/Scripts/python.exe -m unittest discover -s learning/90-day-data-engineering-extreme-qa -p test_csv_intake.py -v` | **9/9 통과**, exit 0 | [집중 검증 출력](C:/AleFrontier/reports/2026-09-16-work-review/focused-verify.txt) |
| `node --test --test-isolation=none competitions/wanted-ai-championship-2026/public/lib.test.mjs` | **10/10 통과**, 건너뜀 0, exit 0 | [집중 검증 출력](C:/AleFrontier/reports/2026-09-16-work-review/focused-verify.txt) |
| `node competitions/wanted-ai-championship-2026/api/_validate.test.js` | 모든 assertion 통과, exit 0 | [집중 검증 출력](C:/AleFrontier/reports/2026-09-16-work-review/focused-verify.txt) |
| Python으로 조회 스냅샷·집계·부록·파일 링크 검사 | 137개 고유 URL, 101/36 집계, 부록 137건 일치, 당시 로컬 링크 32곳 존재 확인 | [문서 검증 출력](C:/AleFrontier/reports/2026-09-16-work-review/report-validation.txt) |

저장소 스크립트는 정상 종료했지만, 설치된 로컬 Qwen을 사용하는 선택형 스모크 테스트 1건은 환경변수 조건으로 건너뛰었다. **따라서 저장소 전체 검증 완료나 Qwen 정상 동작을 선언하지 않는다.** 문서 집계·링크 검사와 위 집중 테스트의 통과 범위만 확인했다. 실제 AI API 호출·공개 UI·판매자 계정·신청 접수·Excel/Sheets UI까지 검증한 결과도 아니다. 수정·검증 이벤트는 저장소의 Obsidian 이벤트 로그에 남겼다.

### 근거 목록

1. [노션 원본 DB](https://app.notion.com/p/129b80dd9d00470687ac961c7e7d4ad3) — 전체 항목별 URL은 부록에 수록.
2. [Obsidian 일정 스냅샷](<C:/Users/ahnse/OneDrive/문서/Obsidian Vault/일정/2026-08~11 일정 체크리스트.md>) — 동기화 기준 9/4.
3. [Obsidian 실제 이벤트 로그](<C:/Users/ahnse/OneDrive/문서/Obsidian Vault/AleFrontier/WORK_EVENT_LOG.md>) 및 [저장소 이벤트 로그](C:/AleFrontier/docs/obsidian-updates/WORK_EVENT_LOG.md).
4. [프로젝트 현황](C:/AleFrontier/PROJECT_STATUS.md), [보고서 작업 범위](C:/AleFrontier/specs/tasks/TASK-2026-WORK-REVIEW-0831-0916.md).
5. [137건 전체 일정 목록](C:/AleFrontier/reports/2026-09-16-work-review/NOTION_LEDGER.md), [정제된 조회 스냅샷](C:/AleFrontier/reports/2026-09-16-work-review/notion-snapshot.json).

기록이 충돌하거나 원시 증빙을 찾지 못한 항목은 없던 일로 처리하지도, 완료로 확정하지도 않았다. 확인 가능한 단계와 남은 증거를 함께 제시했다.
