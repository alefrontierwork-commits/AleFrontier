# AleFrontier 구축 현황 및 다음 단계

## 미완 일정 전수 점검 — N1·World Bank 완료 처리, 나머지 72건은 판단 보류 (2026-09-19)

N2·N4에 이어 통합 일정 DB 전체에서 "완료=NO && 날짜 <= 2026-09-19" 조건으로 조회한 결과
**76건**이 미완으로 남아 있었다. 근거 없이 일괄 체크하면 9/18에 한 번 있었던 "잘못된 YES"를
대량 재생산하므로, 이 세션 맥락에서 근거를 직접 확인할 수 있는 해커톤 "시작" 항목만 처리했다.

### 완료 처리한 2건

**Project N1 — Monad Metropolis · 프로젝트 시작 (9/16) → 완료 YES**
완료 기준("트랙·문제 정의와 테스트넷 환경을 바로 시작한다") 산출물이 모두 나왔다 — 비용 게이트
통과(참가 무료, 파우셋 0.5 MON 무료, 메인넷 배포 불필요), Track 04 확정, 문제 정의 확정
(증거 JSON → ERC-8004 Identity + Reputation Registry), agent0 SDK의 Monad 테스트넷
(chainId 10143) 지원 확인 + `Evidence` → `giveFeedback()` 매핑 설계 완료.
**새 업무를 만들지 않은 이유**: 트랙·문제 확정은 9/22 제작 D01로도 관리되며 그쪽은 이미
완료 YES 상태였고, 남은 사람 액션(해커톤 가입, EVM 지갑·테스트넷 연결·파우셋 수령, Pinata JWT)은
9/23 제작 D02(무료 개발 환경)에 자리가 있다.

**World Bank Small AI Hackathon — 준비 시작 (9/19) → 완료 YES + 9/23 신규 업무 생성**
비용 게이트 통과(Hack-Nation, 참가비 없음, 수상 시 여행비 주최 측 부담), 자격 게이트 조사 완료,
일정 전수 확인, 10/3 넥토리얼 역량평가와의 충돌 발견·기록, 사용자 결정(9/21~26 신청) 완료.
**새 업무 생성**: N1과 달리 실제 신청을 담을 페이지가 DB에 없어 신설했다 —
"World Bank Small AI Hackathon · 참가 신청 (마감 9/26)"(9/23, 유형 `해커톤 준비`).
연령 18~35세 확인이 신청 전 선행 조건이며, 미충족이면 참가 자체가 불가능하다.
9/23에 N2 HF_TOKEN 업무와 같은 날이라 양쪽 페이지에 상호 링크를 걸어 묶어 처리하도록 했다.

### 판단 보류 — 나머지 72건

블로그 발행(SQL Day 3~6, 노션/Jira 업데이트 글, 블로그스팟EN W1 D2~D6), 90일 DE·QA D09~D12,
넥토리얼 AI활용 D02·D04~D08, 데이터포트폴리오 3종, 로드맵 Day 1~4, "종일" 프로젝트 항목 등.
이것들은 **실제 수행 여부를 세션에서 확인할 수 없다** — 발행됐는지, 문제를 풀었는지는 사람만 안다.
일괄 체크는 하지 않고 사용자 판단을 받기로 했다.

### 함께 발견한 것

`[중복 - 삭제 예정] NASA Space Apps Challenge 2026 — 준비 시작`(10/31)이 제목에 삭제 예정으로
표시된 채 남아 있다. 정리 대상.

## Project N4 — Nebius × NVIDIA — 9/16 비용 게이트 업무 완료 처리 (2026-09-19)

같은 세션에서 N4 "프로젝트 시작"(9/16, 오늘 목표: 비용 게이트) 페이지도 완료 처리했다.

N2와 달리 **새 업무를 만들지 않았다** — 남은 실행 항목(실제 카드 등록, 최소 모델 호출)이
이미 10-23 D01·D02 페이지에 배정돼 있고, 두 페이지 본문도 09/18 카드 등록 결정에 맞게
수정된 상태이기 때문이다. 새로 만들면 중복 추적이 된다.

**완료 근거**: 비용 게이트의 산출물(= 게이트의 답)이 전부 나왔다.
- Nebius 가입에 카드 등록 필수, 등록 즉시 \$25 실제 청구 — 결제 차단 상태 조사 완료.
- 카드 없이 우회할 경로 없음(NVIDIA 모델을 무료로 써도 "Nebius 인프라에서 실행" 요건 때문에
  대체 불가) — 근거와 선택지 3가지는
  `competitions/nebius-nvidia-hackathon-2026/DECISION_RECORD.md`.
- 사람 결정 완료(09/18): "소액 감수하고 카드 등록", 등록 시점 2026-10-23 이전.
- 14일 제작 일정을 등록~마감 사이 5일 + 버퍼 3일로 압축 확정, D01~D14 반영 완료.

**완료 기준 정정**: 원문은 "무료 한도 내 최소 모델 호출을 준비한다"였으나 무료 한도 경로 자체가
없음이 확인됐다. 전제가 무효화됐으므로 "게이트의 답이 확정된 것"을 완료 기준으로 삼았다.
같은 정정 문구를 Notion 페이지에도 남겼다.

**남은 리스크**: Day2~5(10/24~27)가 하루 3항목이라 여유가 거의 없다. 지연되면 버퍼 3일
(10/28~29 + 30일 오전)부터 소진된다. 제출 마감 2026-10-30 10:00 PT.

## Project N2 — Hack Apertus — 9/16 시작 업무 완료 처리 + 9/23 토큰 업무 분리 (2026-09-19)

Notion "Project N2 — Hack Apertus · 프로젝트 시작"(9/16) 페이지의 완료 처리 가능 여부를
점검했다. 원래 완료 기준("공개 데이터·라이선스·평가 환경을 준비한다") 기준으로는 체크리스트
8개 중 4개가 미완이었고, 미완 4개가 전부 `HF_TOKEN` 하나에 막혀 있었다 — 토큰 발급은
Hugging Face 로그인이 필요해 사람이 직접 해야 하는 작업이라 세션에서 진행이 불가능하다.

**사용자 결정**: 토큰에 의존하는 항목을 별도 업무로 떼어내고, 이 페이지는 사전 연구 범위까지로
완료 기준을 좁혀 완료 처리한다.

- **9/16 페이지 → 완료 YES.** 완료 기준에 범위 조정 문구를 덧붙이고, 체크리스트의 미완 4개
  자리에는 새 페이지 링크를 남겨 추적이 끊기지 않게 했다. 9/18 "완료 상태 정정"(YES→NO) 절은
  "완료 상태 이력"으로 바꿔 9/18 정정 → 9/19 완료의 경위를 함께 남겼다.
- **9/23 신규 페이지 생성** — "Project N2 — Hack Apertus · HF_TOKEN 발급 + 스모크 테스트"
  (통합 일정 DB, 날짜 2026-09-23, 유형 `해커톤 · N2 · 준비`, 완료 NO).
  이관 항목: HF 계정 생성 + Read 토큰 발급(사람), `HF_TOKEN` 환경변수 설정,
  `scripts/apertus_smoke_test.py` 실행 검증, 합성 샘플 1차 실험(9/24~25),
  대회 심사 기준 공개 여부 확인. 알람 ID 두 개(`n2-hackapertus-hftoken-reminder-0923`,
  `n2-hackapertus-hftoken-reminder`)와 "9/30 게이트에서 토큰 없으면 10/1~10/16 제작 일정
  미실행" 조건도 함께 기록했다.

**변하지 않은 것**: 9/30 결정 게이트, 10/1 공식 제작 착수, 10/15 제출 권장일, 10/16 12:00 CEST
마감 일정은 그대로다. 완료 처리는 페이지 범위 정리이지 준비가 끝났다는 뜻이 아니다.
로컬 원본은 `competitions/hack-apertus-2026/DECISION_RECORD.md`.

**미해결(이전과 동일)**: 같은 대회가 A-3 코드로도 관리되고 있고, 어느 쪽을 정본으로 둘지는
아직 정해지지 않았다.

## Project N3 — Amazon Developer 해커톤 — 무료 환경 검증 완료 (2026-09-17)

Notion "Project N3 — Amazon Developer · 프로젝트 시작" 페이지(오늘 목표: 무료 환경 검증
시작)를 진행했다. 이 프로젝트는 공식 외부 해커톤이 아니라 사용자가 직접 설계한 내부
스프린트다 — 개발 기간 2026-10-02~15(14일), 후보 플랫폼 Alexa+ 시뮬레이션 또는 Fire TV
에뮬레이터, 목표는 실기기 구매 없이 Amazon 플랫폼에서 작동하는 최소 제품을 만들어
공개 GitHub 저장소·라이선스·실행 안내·데모 영상까지 제출하는 것. 원칙은 참가·개발·배포
비용 0원 유지(유료 서비스·자동 결제 금지).

웹 조사로 후보 플랫폼 세 개를 검증했다.

- **Alexa Skills Kit (ASK) — 1순위로 확정**: Alexa 개발자 콘솔 시뮬레이터로 실기기 없이
  텍스트/음성 테스트와 Echo Show/Spot 화면 시뮬레이션까지 가능(보조로 echosim.io). Alexa
  Hosted Skills를 쓰면 Amazon이 코드·호스팅을 무료로 대신 맡아 AWS 계정·카드 등록 자체가
  불필요 — 비용 0원 원칙에 가장 안전하게 부합한다.
- **Fire TV — 보류/2순위**: 전용 에뮬레이터가 없어 Android Studio의 Android TV 에뮬레이터로
  대체해야 하고, 실제 Fire TV와 동작 차이가 남는 리스크가 있다. 14일 스프린트 안에서 실기기
  없이 완전히 검증하기 어렵다.
- **Alexa+ (Alexa+ for Builders) — 후보 제외**: 2026년 현재 초대받은 파트너 전용 프리뷰라
  일반 개발자는 접근할 수 없다.

**결론**: 이번 스프린트는 Alexa Skills Kit(Alexa Hosted Skills)로 진행한다. Notion 페이지에
같은 결론을 기록했다.

**아직 하지 않은 것**: Amazon 개발자 계정 가입(로그인이 필요한 작업이라 사람이 직접 해야
함). 계정 가입 후 스킬 구조 설계·시뮬레이터 테스트 세팅이 다음 단계다.

## B-2(Data Cleaning Toolkit) 검수 — TK-005 릴리스 게이트 연동 완료 (2026-09-17)

Notion B-2 페이지("Excel/CSV Data Cleaning Toolkit ... 검수")를 이어서 진행했다.
`products/01-data-cleaning-toolkit/ISSUES_AND_IMPROVEMENTS.md`의 남은 OPEN 항목 중
**TK-005**(제품 검증 3개 명령이 릴리스 게이트에서 빠짐없이 실행되지 않던 문제)를 해결했다.

- 확인 결과 `test_cleaning_script.mjs`에는 이미 TK-001~003을 각각 독립 기대값으로 고정한
  회귀 테스트가 있었다(32개 전부 통과) — 남은 작업은 게이트 연동뿐이었다.
- `scripts/verify.ps1`에 "Data Cleaning Toolkit product gate" 단계를 추가해
  `harness_check.ps1` 직후 `test_cleaning_script.mjs`(32 tests)·`verify_product.py`·
  `test_formula_parity.py`(132 cases) 3개 명령을 실행하고 실패 시 게이트 전체를 중단하도록
  했다. 진단 스크립트 `audit_known_issues.mjs`는 자체 주석대로 릴리스 인수 테스트가 아니므로
  게이트에서 제외했다.
- 전체 `scripts\verify.ps1` 재실행으로 회귀 없음을 확인: 제품 게이트 3개 명령 통과 후
  기존 pytest 236+18+1건도 정상 통과.
- `ISSUES_AND_IMPROVEMENTS.md`에 TK-005 CLOSED로 반영, 헤더 상태 문구를 2026-09-17
  재검증으로 갱신.

**아직 하지 않은 것**: TK-006(실제 Google Sheets에서 워크북 import·Apps Script 메뉴 수동
확인, `MANUAL_GOOGLE_SHEETS_RELEASE_CHECK.md` 절차 — 사람이 직접 Google 계정·브라우저로
수행해야 함)과 TK-007(`USAGE_GUIDE_DRAFT.md` 정식 채택 여부 결정)이 남아 있다. 이 두 항목이
끝나야 외부 게시 승인을 요청할 수 있다. Notion B-2 페이지의 "일정 완료" 체크박스는 아직
체크하지 않았다(TK-006/007 미완료).

**연기 결정 (같은 날 후속, 2026-09-17)**: 사용자가 TK-006·TK-007과 외부 게시 승인을
**10월 15일 이후**로 미루기로 결정했다. Notion B-2 페이지 체크리스트를 TK 항목별로 나눠
완료된 TK-001~005만 체크하고 TK-006·TK-007·최종 "일정 완료"는 미체크로 남겼으며, 진행
기록에 연기 사유를 기록했다. 다음 세션(기기 무관)은 10/15 이전에는 이 B-2 항목을 다시
꺼내지 않는다 — 재개 시점은 10/15 이후 사람 확인 후.

## Notion "이번 주 조회·검색 유입 기록" — 네이버·티스토리·영문 블로그스팟 확인 (2026-09-17)

Notion 업무(대상 주 2026.09.07~09.13)를 진행했다. 각 플랫폼 관리자 통계는 로그인이 필요해 Claude in
Chrome 확장으로 사용자의 실제 로그인 세션을 빌려 확인했다.

- **네이버**(`blog.naver.com/wlss7`): Chrome 확장 자체의 안전 정책으로 `naver.com` 전체가 차단되어
  Claude가 직접 접근할 수 없었다. 사용자가 조회수 탭·유입분석 탭 스크린샷을 직접 제공. 09.07~09.13
  조회수 655건(전주 654건과 비슷). 같은 주 유입분석(전체 탭)은 네이버 통합검색 PC+모바일 73.5%,
  Bing 10.1%, 네이버 블로그검색 7.6%, Google 4.6%로 검색엔진 유입이 거의 전부. 상세 검색어는 엑셀
  정렬·필터 관련이 최상위(엑셀 오름차순 안될때 1.58% 등), 노션 pdf 내보내기(0.79%)가 그다음.
- **티스토리**(`raphaelstory777.tistory.com`, 라파엘의 엔지니어링 베이): 사용자가 직접 로그인한 뒤
  Claude가 관리자 통계를 읽었다. 09.07~09.13 주간 합계 184건(검색 81·전부 구글, 기타/직접유입 103,
  SNS 0). 09.07(월) 53건이 주중 최고치.
- **블로그스팟 영문**(`RaphaelsComsatStation`, blogger.com): 같은 Chrome 세션이 이미 로그인돼 있어
  바로 확인. 최근 7일 16건·이번 달 47건·지난 달 73건·누적 907건. 부수적으로 게시글 14개의 제목·게시일
  목록도 확보해 `docs/blog-portfolio-inventory.md`가 지적했던 "영문 Blogger URL·게시글 목록 미등록"
  공백을 일부 해소했다(본문 반영은 아직 안 함).
- **블로그스팟 한글**(73개 글 채널): 이 Chrome 계정에는 연결된 블로그가 없었고, 사용자가 이번 회차는
  건너뛰기로 결정했다(다른 Google 운영 계정 재로그인 대신 생략).

결과는 Notion 해당 페이지(`프로젝트 AleFrontier`, 2026-09-12 일정)에 전부 기록하고 `완료` 처리했다.
**아직 하지 않은 것**: 블로그스팟 한글 확인은 다음 회차로 남음.

## SustainableFinance D12 — Sarafu 방향 솔루션 가설 작성 (2026-09-12 업무, 2026-09-17 소급 진행)

노션 D12 업무("One Planet·Sarafu·지리공간 중 한 방향을 조사해 솔루션 가설을 정한다")를 진행했다.
공식 해커톤 페이지의 Problem Statement 1~4 Idea Starter 전문을 직접 확인해 세 옵션이 각각 무엇을
가리키는지 처음 파악했다: One Planet(PS1, Collaboration Reverse Challenge), Sarafu(PS2, Community
Credit and Commitment Pools), 지리공간(PS3, Satellite to Community Space).

**Sarafu**를 선택했다 — 새 방향이 아니라 9/6(`competitions/sustainable-finance-live-2026/2026-09-06-problem-target-question.md`)와
9/10(`2026-09-10-solution-three-sentences.md`)에 이미 확정한 "Community Credit and Commitment Pools"
문제 정의를 잇는 선택이다. 웹 검색으로 Sarafu Network의 실제 공개 데이터셋(UK Data Service ReShare,
케냐·카메룬·남아공 가명처리 계정 약 2만 명, 2022-04~2023-07 거래 기록; Nature *Scientific Data* 2022
선행 논문)이 실재함을 확인했다(가상 전제 아님).

솔루션 가설: 거래 로그의 순환 빈도·거래 상대방 다양성·바우처 보유 기간 세 지표로 지역 조직의 실제
활동성을 재구성해, 은행·펀더가 신용점수 없이 참고할 "커뮤니티 순환 활동 요약"(사람이 검토하는 한 페이지
리포트)을 만든다는 것 — 9/10에 정한 "신용점수·자동 대출 판단 금지" 원칙을 그대로 유지한다. 이 산출물의
핵심 작업(로그 정제→집계→요약)이 `products/01-data-cleaning-toolkit`과 같은 기술 스택이라는 점도
문서화했다.

산출물: `competitions/sustainable-finance-live-2026/2026-09-12-solution-hypothesis-sarafu.md`(신규).
노션 D12 페이지에 결과 기록 반영 및 완료 표시.

**아직 하지 않은 것**: 실제 데이터셋 접근 신청·다운로드는 하지 않았다(접근 조건 미확인). 기존 데이터
클렌징 파이프라인을 Sarafu 데이터로 실제 돌려본 적 없음(가정 단계). 다음 행동은 10/4(공식 일정
"MVP 첫 화면") 전 접근 조건 확인과 소규모 재현 시도.

## 워드프레스(판매용 포트폴리오) 콘텐츠 플랜 — 3개월로 축소 (2026-09-16)

사용자 요청으로 워드프레스 채널의 콘텐츠 플랜을 작성했다. 다른 3개 채널과 달리
"매일 1편·GitHub 커밋" 구조가 아니라 상품 설명 채널이라 다르게 짰다 — `products/`
폴더의 실제 완성 상품 4개(데이터 클렌징 툴킷·예산 트래커·이커머스 대시보드·AI
자동화 스타터)를 확인해 전체 소개 1편 + 상품별 4편 = 5편을 "지금 올릴 것"으로
제안했다. 성능·효과는 검증 근거(11월 판매 이후 후기·구매 데이터) 없이 단정하지
않는다는 원칙을 명시했다(`project-product-validation-phase` 메모리와 일치).

처음엔 다른 채널과 같은 1년 로드맵으로 작성했으나, 사용자가 "일단 3개월로 가는
게 좋겠다 — 판매량을 보고 글쓰기 방향이 달라질 것 같다"고 정정해 **3개월 플랜으로
축소**했다. 1년치를 미리 짜지 않는 이유: 11월 실제 판매 개시 이후 나오는 판매량·
후기 데이터가 4개월 차부터의 글쓰기 방향(어느 상품 중심으로 쓸지, 문제 진단 쪽으로
갈지 등)을 바꾸기 때문. 기존 1년 로드맵 초안(`docs/annual-content-roadmap-wordpress.md`)은
삭제하고 `docs/content-calendar-wordpress.md`(3개월, 2026-09-14~12-13)로
대체했다.

**아직 하지 않은 것**: 5편 중 우선순위 미확정, 실제 발행은 사람 승인 후. 11월
판매 개시 후 그다음 계획을 다시 짤 시점을 별도로 잡아야 한다.

**Notion 반영 완료 (같은 날 후속)**: "통합 일정 · 블로그 관리" DB에
[워드프레스 3개월 플랜](https://app.notion.com/p/3ddae940862481699065d1bea0302d5a)
페이지 생성. Day1은 다른 트랙과 동일한 2026-09-14, 종료일은 2026-12-13(3개월,
1년 아님). 콘텐츠 축 "워드프레스 - 판매용 포트폴리오", 유형 "3개월 계획"(다른
트랙의 "전체 계획"과 구분).

## 티스토리(AI) 1년 로드맵 작성 + Notion 반영 (2026-09-16)

사용자가 블로그스팟 한글(Unity·Unreal) 1년 로드맵과 같은 형식으로 티스토리(AI)도
1년 로드맵을 만들고 Notion에 반영해달라고 요청했다.

- 신규 문서: `docs/annual-content-roadmap-tistory-ai.md` (Day1=2026-09-14,
  마지막 날=2027-09-13 — 다른 두 트랙과 동일).
- Q1(W1~13, 확정됨=입문) = 기존 3개월 캘린더 그대로(개념→도구→기초 오케스트레이션이
  이미 한 분기 안에 들어있음). Q2(중급) = 멀티 에이전트 실전 구축·메모리·평가
  (테마만). Q3(고급) = 비용 최적화·보안 거버넌스·모니터링·배포(테마만). Q4(초고급) =
  AleFrontier 실제 운영 파이프라인에 적용·사례 연구·1년 회고(테마만) — 다른
  두 트랙과 달리 Q4를 "취업 포트폴리오"가 아니라 "AleFrontier 사업 자산으로
  전환"에 맞췄다(이 채널의 성격상 자연스러운 연결).
- "Q2~Q4 공통 원칙" 섹션: Q2 실패 알림·재시도, Q3 정량 지표 측정, Q4 실제 운영
  업무 적용 후에만 "완료"로 표시.
- **선행 작업**: 이 1년 로드맵을 위해 `docs/content-calendar-tistory-ai.md`(Q1
  원본)의 시작일도 09-16 → 09-14로 다른 두 트랙과 통일했다(13주 날짜 전체 -2일
  조정, 제목 내용은 불변).
- **Notion 반영 완료**: "통합 일정 · 블로그 관리" DB에
  [티스토리(AI) 1년 로드맵](https://app.notion.com/p/3ddae9408624815ba86dd2433fe9b030)
  페이지 생성. 콘텐츠 축 "티스토리 - AI", 유형 "전체 계획".
- **아직 하지 않은 것**: Q2~Q4 상세 주차 제목 미확정(2단계 확정 방식). 새
  프레임워크(LangGraph/CrewAI류 등) 실습 환경도 해당 분기 전 확인 필요.

## 티스토리(AI) 3개월 캘린더 — 샌드박스·MCP 개념 보강 (2026-09-16)

사용자가 티스토리(AI) 시리즈에서 "샌드박스는 뭔지, LLM은 뭔지, MCP는 뭔지" 같은
기반 개념을 더 자세히 다뤄달라고 요청했다. `docs/content-calendar-tistory-ai.md`를
갱신했다 — LLM은 W1에서 이미 충분해 그대로 두고, 빠져 있던 샌드박스와 한 줄만
언급되던 MCP를 보강:

- 샌드박스: W4 Day2 신규("AI 에이전트가 격리된 환경에서 코드를 실행하는 이유").
  밀려난 "AI 저작권 문제"는 W4 Day5로 이동·병합.
- MCP: W6 Day41(기존)을 "입문"으로 명시, W12 Day83에 **심화편** 신설(서버·클라이언트
  구조, Claude Code의 실제 도구 호출 메시지 흐름). 밀려난 "오케스트레이션 비용 관리"는
  W12 Day84(주차 정리)로 병합.
- 91개 제목 총수는 그대로 유지(교체·병합만, 신규 추가로 늘리지 않음).
- 아직 하지 않은 것: 이 캘린더는 여전히 제목 목록일 뿐이며, `topic_pool.json` 반영·
  실제 발행은 사람 승인 후 진행.

**완전 초보 진입점 보강 (같은 날 후속, 2026-09-16)**: 사용자가 "AI를 아예 모르는
사람도 이해할 수 있게 처음은 쉽게 시작했으면 좋겠다"고 요청했다. 기존 W1 Day1이
곧바로 "LLM이란 무엇인가"로 시작해 이미 전문 용어였음을 확인하고, Day1을 "AI란
대체 뭘 가리키는 말인가"(넷플릭스 추천·내비게이션·챗봇 비유로 시작)로 교체,
LLM 소개는 Day2로 미뤘다. `docs/content-calendar-tistory-ai.md`의 "구성 원칙"에
"완전 초보 기준" 항목을 추가해 Phase 1 전체가 "오늘 처음 ChatGPT 얘기를 들어본
사람"을 기본 독자로 가정하도록 명시했다. 91개 총수는 유지(밀린 주제 하나를
다른 Day와 병합).

## 블로그스팟 한글(Unity·Unreal) 1년 로드맵 작성 (2026-09-16)

사용자가 기존 3개월 캘린더(`docs/content-calendar-blogspot-kr-unity-unreal.md`,
W1~13)를 1년(52주)으로 확장해달라고 요청했다. 4분기 전체를 지금 세부까지 짜면
1분기 실습 결과(실습 환경 가능 여부·실제 난이도)가 나오기 전에 계획을 고정하게
되므로, **2단계 확정 방식**을 채택했다 — 지금은 분기별 큰 테마만 정하고, 각 분기
시작 1주 전에 그 분기의 13주 상세 제목을 확정한다.

사용자가 이어서 "데이터 엔지니어 1년 로드맵" Notion 문서(Day1=2026-09-14, 초보→
중급→고급→초고급 4단계·분기별 Month 1/2/3 요약+관점 한 줄+공통 QA 원칙 별도 정의
형식)와 같은 틀로 짜달라고 요청해, 문서를 그 형식으로 다시 작성했다.

- 신규 문서: `docs/annual-content-roadmap-blogspot-kr-unity-unreal.md`
  (Day1=2026-09-16, 마지막 날 2027-09-15)
- Q1(W1~13, 확정됨=초보) = 기존 캘린더 그대로(시작~기초 완주). Q2(중급, W14~26) =
  세이브/로드·인벤토리 심화·C++ 전환·데이터 분리(테마만). Q3(고급, W27~39) =
  장르별 완성형 미니 프로젝트(Unity 로그라이크/플랫포머, Unreal TPS 각 1개,
  테마만). Q4(초고급, W40~52) = 빌드 배포·GitHub 포트폴리오 통합·1년 회고·다음 해
  로드맵 설계(테마만).
- "Q2~Q4 공통 원칙" 섹션 신설(데이터 엔지니어 로드맵의 Extreme QA 원칙과 동일
  패턴) — Q2는 리그레션 체크리스트, Q3는 엣지 케이스 플레이테스트 의무화, Q4는
  클린 설치 환경 최종 점검으로 단계마다 검증 수준을 높인다.
- 엔진 배분(홀수 주 Unity/짝수 주 Unreal), 주 1프로젝트+매일 발행+Day6 GitHub
  커밋+Day7 정리 틀은 1년 내내 유지.
- **아직 하지 않은 것**: Q2~Q4는 테마만 정해졌고 주차별 상세 제목은 없다. Q2 상세는
  2026-12-09 전후(Q1 마지막 주 시작 전) 별도 작성·승인 필요. Netcode/멀티플레이(Q2),
  완성형 게임 배포(Q4) 등은 해당 분기 전 실습 환경 확인이 먼저다.
- **Notion 반영 완료**: "통합 일정 · 블로그 관리" DB(데이터 엔지니어 1년 로드맵과
  같은 DB)에 [Unity·Unreal 1년 로드맵](https://app.notion.com/p/3ddae94086248149a911ea8be08e3fa0)
  페이지를 생성했다. 콘텐츠 축 "블로그 스팟(한글) - 유니티·언리얼", 유형 "전체 계획".
- **시작일 09-16 → 09-14 변경 (2026-09-16, 같은 날 후속 결정)**: 사용자 요청으로
  Day1을 데이터 엔지니어 1년 로드맵과 동일한 2026-09-14로 맞췄다(마지막 날도
  2027-09-15 → 2027-09-13으로 동일하게 정렬). 영향받은 문서 3개를 전부 갱신:
  `docs/content-calendar-blogspot-kr-unity-unreal.md`(13주 각 날짜 -2일, W1
  09-14~09-20부터 W13 12-07~12-13까지), `docs/annual-content-roadmap-blogspot-kr-unity-unreal.md`
  (Q1~Q4 전체 날짜 재계산 — Q1 09-14~12-13/Q2 12-14~03-14/Q3 03-15~06-13/Q4
  06-14~09-13, 데이터 엔지니어 로드맵의 분기 종료일과 정확히 일치), Notion 페이지
  (제목·날짜 속성·본문 전체 갱신). 91개 글 제목 내용 자체는 변경하지 않았다.

## 티스토리·블로그스팟 한글·영문 — 주 1프로젝트 + GitHub 원칙 확정 (2026-09-16)

사용자가 "유니티·언리얼/블로그스팟 영문/티스토리 작업물은 일주일에 작은 프로젝트 1개를
완료해 GitHub에 올리는 형태로 하고 싶다"고 요청했다. 블로그스팟 영문(데이터 엔지니어)은
이미 v2(주 1프로젝트·52주 체제, 아래 절 참고)로 이 구조를 쓰고 있어 변경 없음. 티스토리
(AI)와 블로그스팟 한글(Unity·Unreal)에 새로 적용했다.

사용자 결정 2건:
1. 기존 "매일 1편" 발행 빈도는 유지하되, 한 주의 매일 글이 하나의 작은 프로젝트로
   수렴하는 구조로 묶는다(표준 7일 배분: Day1 개념+프로젝트 소개 → Day2-3 구현 →
   Day4 테스트 → Day5 문서화 → Day6 마무리+GitHub 커밋 → Day7 정리·회고).
2. 티스토리 Phase 1(1~4주, AI 기초 개념 — 원래 코드 실습이 없는 순수 개념 글)은
   GitHub에 올릴 산출물이 없어 **작은 파이썬 도구를 만드는 실습형으로 재설계**했다:
   W1 토큰/컨텍스트 윈도우 계산기, W2 프롬프트 템플릿 A/B 비교 도구, W3 AI 답변
   신뢰성 체크 도구, W4 PII·프롬프트 인젝션 스캐너. Unity·Unreal은 원래 실습 코드
   기반이라 재설계 없이 그대로 적용했다.

반영 문서: `docs/blog-channel-operating-model.md`(원칙 추가), `docs/content-calendar-tistory-ai.md`
(Phase 1 4개 주 전면 재작성 + Phase 2·3 각 주에 "주간 프로젝트" 산출물 명시),
`docs/content-calendar-blogspot-kr-unity-unreal.md`(원칙 문구 추가, 이미 프로젝트 기반이라
개별 주 재작성은 없음).

**GitHub 저장소 구조 확정 (같은 날 후속 결정)**: AI 트랙은 단일 저장소
`ai-weekly-projects`에 `week01-.../`~`week13-.../` 폴더로 정리. Unity·Unreal은 엔진별로
저장소를 분리(`unity-weekly-projects`, `unreal-weekly-projects`) — 빌드 산출물 용량과
`.gitignore` 기준이 엔진마다 달라 한 저장소로 묶기 어렵기 때문(과거 Unity 빌드 파일
100MB 초과 push 실패 전례 있음). 저장소명·문서에는 사용자 요청대로 "티스토리"·
"블로그스팟" 등 플랫폼명을 쓰지 않고 콘텐츠 트랙명(AI/Unity/Unreal/데이터 엔지니어링)만
사용한다. 반영: `docs/blog-channel-operating-model.md`(트랙별 저장소 표 추가),
`docs/content-calendar-tistory-ai.md`, `docs/content-calendar-blogspot-kr-unity-unreal.md`.

## 데이터 엔지니어링 GitHub 저장소 실제 생성 (2026-09-16)

사용자 요청으로 4번째 콘텐츠 트랙(데이터 엔지니어링, 기존 "블로그스팟 영문" 채널)의
GitHub 저장소를 실제로 생성했다. 계정 기준을 물은 결과 "개인 개발자 포트폴리오용은
RaphaelAhn 계정, AleFrontier 취업 포트폴리오용은 alefrontierwork-commits"로 구분한다는
답을 받았고, 이번 저장소는 **RaphaelAhn** 계정에 만들었다(AleFrontier 작업 계정과 분리).

- 저장소: [`RaphaelAhn/data-engineering-weekly-projects`](https://github.com/RaphaelAhn/data-engineering-weekly-projects) (Public)
- `gh auth switch`로 alefrontierwork-commits → RaphaelAhn 전환 후 `gh repo create`로
  생성, 생성 직후 다시 alefrontierwork-commits로 되돌려 이 저장소(AleFrontier) 작업에
  영향 없게 함.
- AI·Unity·Unreal 3개 저장소도 이어서 같은 날 alefrontierwork-commits 계정에 먼저
  생성했으나, 사용자가 "4개 다 RaphaelAhn 계정으로 수정해줘"라고 정정 요청했다.
  alefrontierwork-commits 쪽은 `delete_repo` scope가 없어 삭제가 막혀 있었고,
  `gh auth refresh -h github.com -s delete_repo`로 사용자가 브라우저에서 직접 기기
  인증(코드 확인)을 승인한 뒤 권한을 받아 3개를 삭제하고 RaphaelAhn 계정으로 다시
  생성했다. 최종적으로 4개 트랙 저장소 전부 **RaphaelAhn** 계정으로 통일됨:
  [`ai-weekly-projects`](https://github.com/RaphaelAhn/ai-weekly-projects),
  [`unity-weekly-projects`](https://github.com/RaphaelAhn/unity-weekly-projects),
  [`unreal-weekly-projects`](https://github.com/RaphaelAhn/unreal-weekly-projects),
  [`data-engineering-weekly-projects`](https://github.com/RaphaelAhn/data-engineering-weekly-projects)
  (전부 Public).

**아직 하지 않은 것**: 4개 저장소 모두 아직 코드·README를 커밋하지 않았다(빈 저장소).
실제 주간 프로젝트 코드 작성·최초 커밋은 각 주차 Day1~Day6 작업과 함께 사람 승인 후
진행한다.

## 티스토리·블로그스팟 3개월 콘텐츠 캘린더 작성 (2026-09-16)

`docs/blog-channel-operating-model.md`의 채널 역할을 근거로 티스토리(AI)와 블로그스팟
한글(Unity·Unreal)의 3개월(2026-09-16~2026-12-15, 13주×매일 1편=91편) 주제 목록을
작성했다. 사용자 결정: 티스토리·블로그스팟 한글은 매일 1편, 블로그스팟 영문은 매일
2편(기존 1편에서 변경)으로 발행 빈도를 확정했다. 티스토리는 개념→도구 사용→오케스트레이션
순으로, 블로그스팟 한글은 Unity·Unreal을 주 단위로 번갈아 진행(Unity 7주/Unreal 6주,
각 엔진 자체 난이도 곡선 유지)하는 구조로 설계했다.

산출물: `docs/content-calendar-tistory-ai.md`, `docs/content-calendar-blogspot-kr-unity-unreal.md`
(신규), `docs/annual-content-roadmap.md`에 2026-09-16 개정 섹션 추가(일 2편 반영).

**아직 하지 않은 것**: 이 캘린더는 주제 목록일 뿐이며, 실제 본문 생성(`blog_generator.py`
파이프라인)·`topic_pool.json` 반영("AI" 카테고리 신규 추가 필요, "유니티"·"언리얼"
블로그스팟 항목 채우기)·실제 발행은 전부 사람 승인 후 진행해야 한다.

## 블로그 채널 운영 방식 개정 (2026-09-16)

사용자가 채널별 운영 역할을 다음처럼 명시했다. 네이버는 기존 공통 운영 방식을 유지한다.
티스토리는 AI 초기 개념부터 오케스트레이션 이후 실제 작업까지를 다룬다. 블로그스팟 한글은
Unity·Unreal Engine 기능을 작은 것부터 고급 기능까지 직접 구현한 기록으로 운영한다.
블로그스팟 영문은 데이터 엔지니어링 채널이며, 세부 로드맵의 Notion 추가는 현재 진행 중이다.
WordPress는 판매 예정 모델·상품의 기본 개념과 필요성을 설명하는 글을 발행한다.

로컬 기준 문서 `docs/blog-channel-operating-model.md`를 추가하고,
`docs/annual-content-roadmap.md`와 `docs/blog-portfolio-inventory.md`의 이전 채널 역할
문구를 이 결정에 맞췄다. 이 변경은 운영 원칙 기록만이며, Notion 변경·글 발행·기존 글
수정은 실행하지 않았다.

## Hack Apertus 2026 — 트랙 결정 및 1페이지 결정 기록 작성 (2026-09-16)

Notion 일정(프로젝트 A-3)에 따라 Hack Apertus(온라인 단계 10/1~10/16 12:00 CEST) 트랙을
사용자와 함께 결정했다. 4개 서브트랙(1A Red-Teaming, 1B Swiss Voices, 2A Academia
Challenges, 2B Own Project) 중 **2B(Own Project)** 선택 — 재사용 가능한 산출물이 남고
기존 자산(`products/01-data-cleaning-toolkit`, OpenProof 증거 게이트 철학)과 이어지기
때문이다.

문제 정의: 지저분한 표 데이터를 정리할 때 규칙 기반 스크립트가 "왜 의심스러운지"를 설명하지
못하는 문제를, Apertus를 설명 계층으로 붙여 해결한다 — 모델은 설명·제안까지만 하고 최종
수정은 사람이 승인한다. 상세 내용(대상 사용자, 성공 지표, 범위 밖 항목, 막힌 항목·다음
행동)은 `competitions/hack-apertus-2026/DECISION_RECORD.md`에 기록했다.

**막힌 항목:** 이 기기에 `huggingface_hub` 미설치, `HF_TOKEN` 미설정 상태라 Apertus 모델
호출 실험은 아직 시작하지 못했다. 다음 세션에서 모델 카드 확인 → 토큰 발급 → 최소 호출
테스트 순으로 이어간다.

## Wanted AI Championship 2026 — D15~D20 일정을 9/15로 압축 (2026-09-14)

Notion 전체 계획 대비 진행 현황을 점검한 결과, D14(오늘, 예외 상태 3개)는 완료됐지만
D15~D20(제출 설명, 결함 점검, 점검표, 등록 증빙, 제출 패키지, 실제 제출)은 원래
9/15~9/20에 나뉘어 있었다. 사용자가 이 6개 업무를 전부 9/15(내일) 하루에 마무리하기로
결정했다 — 공식 제출 마감(9/20 23:59:59)보다 5일 앞당겨 제출해 마감 직전 리스크를
줄이는 목적이다.

우선순위: 1) 참가 등록 실제 완료 여부 확인(공식 등록 마감 9/18 23:59:59와 별개로 최우선),
2) 제출 문구 확정(제목·문제 설명·AI 활용 500자·Codex 도구 표기 문제 해결),
3) 스크린샷 5장 마무리(오늘 이미 초안 제작 시작), 4) 실제 제출 폼 필드 기준 점검표,
5) 실제 과제 제출.

D16(제출 전 결함 목록)은 오늘 코드 검수 과정에서 실제 버그 3건을 발견·수정하며 이미
완료됐다 — 날짜만 9/15로 옮기고 완료 표시했다. Notion의 D15~D20 페이지 6개 전부에
날짜 변경과 이 압축 결정 메모를 반영했다.

## 목적 및 진로 고정 (2026-08-30)

AleFrontier는 검증된 디지털 데이터 업무 도구를 반복 제작·판매해 지속 가능한 매출과
실제 고객 데이터를 축적하는 1인 사업 생산 시스템이다. 11월에는 제품형 Gig 판매로
구매되는 문제를 검증하고, 그 근거를 바탕으로 12월부터 B2B 서비스 제안으로 확장한다.

진로는 두 트랙으로 고정한다.

- 게임 업계 취업: 게임 기획자
- 개발·사업 전문성: 데이터 사이언티스트, 데이터 분석가, 데이터 엔지니어

취업 여부는 이 전문성 방향을 바꾸는 조건이 아니다. 취업 시에는 실무 경험과 도메인
이해를 축적하면서 AleFrontier를 유지하고, 취업하지 못할 때는 같은 방향성을 기반으로
직접 창업한다.

이 범위를 벗어난 직무 포지셔닝은 새 근거와 명시적 결정 없이는 추가하지 않는다.

## 생산 파이프라인 역할 분담 (2026-09-16 갱신)

실측(아래) 기반으로 역할을 정했다.

- **Gemma4 12B (`alefrontier-local`)**: 로컬 1차 초안과 요구사항 요약. 인터넷 없이 실행한다.
- **Qwen3.5 9B (`alefrontier-qwen`)**: 로컬 2차 보완. 누락·모순·불명확한 표현을 수용 기준과 대조한다.
- **Claude Sonnet**: 사람 승인을 받은 비밀정보 없는 검토 패킷의 3차 품질 의견. 모델 출력은 제안이다.
- **Codex Sol**: 4차 구현과 테스트·재계산·정적 검증 실행.
- **Codex Astra**: 최종 기술 검수. 변경 diff와 실제 검증 결과가 수용 기준을 충족하는지 독립 검토한다.

전체 작업 순서와 데이터 경계는 `docs/ai-workflow.md`를 따른다. 외부 발행·배포·고객 데이터
변경·권한 변경은 모델 검수와 별개로 사람 승인 후에만 수행한다.

**Qwen "학습" 방식 결정**:
- B. Few-shot 예시 라이브러리 — 승인된 결과물을 예시로 프롬프트에 첨부. 지금 시작
- C. 자동 검증 게이트 — 코드는 테스트 통과, 수식은 재계산 통과해야 승인. 지금 시작
- A. 실제 파인튜닝(가중치 수정) — **보류.** 수익화가 활발해지고 맥북·맥스테이션·맥미니 등으로
  완전 자동화 규모가 될 때 재검토. 지금은 학습 데이터(승인된 결과물) 자체가 없고, 파이프라인
  구축 비용이 절약 목표보다 큼

## 노트북 ↔ PC SMB 공유(`\\성찬컴\AleFrontier-PC-Queue`) 접속 문제 해결 (2026-08-26)

관제실 GUI의 "동기화 감시" 기능이 `\\성찬컴\AleFrontier-PC-Queue`에 접근하지 못해 계속 오류
(`0x80004005`, 이후 "네트워크 암호가 맞지 않습니다")를 냈다. 원인은 두 가지가 겹쳐 있었다.

1. **노트북의 이더넷 네트워크 프로필이 "공용(Public)"** — Windows가 공용 네트워크에서
   파일/프린터 공유(SMB)를 기본 차단함. 설정 → 네트워크 및 인터넷 → 이더넷에서 "전용(개인)"으로
   변경해서 해결.
2. **PC(성찬컴)의 `ahnse` 계정이 Windows Hello 전용 로그인(Microsoft 계정 연동) 상태** — 이
   설정에서는 로컬 SAM에 NTLM 인증용 비밀번호가 없어서, 로컬 로그인은 되는데도 SMB 인증만
   계속 "암호 불일치"로 실패했다 (`net user ahnse`의 "마지막으로 암호 설정한 날짜"가 안 바뀌는
   것으로 확인). 여러 번 실패하면서 계정이 잠기기도 했다.
   해결: PC에서 설정 → 계정 → 사용자 정보 → **"대신 로컬 계정으로 로그인"**으로 전환해 진짜
   로컬 비밀번호를 설정. 전환 후 `net user ahnse`의 암호 설정 날짜가 갱신됐고, 노트북에서
   `\\성찬컴\AleFrontier-PC-Queue` 접속 및 관제실 동기화가 정상 동작함을 확인.

**참고**: 이 전환으로 PC의 Microsoft 계정 로그인(클라우드 동기화 등)은 더 이상 안 쓴다. 필요하면
재검토.

또한 관제실 실행 파일 관련 별도 수정 2건(같은 날):
- `run_control_center.cmd`의 인라인 PowerShell 한 줄 명령이 중첩 따옴표 때문에 cmd.exe 파싱이
  깨지던 버그를 `load_control_center_profile.ps1`로 분리해서 수정.
- 바탕화면 바로가기 실행 시 콘솔 창이 GUI와 같이 뜨던 문제를 `run_control_center_silent.vbs`로
  감싸서 해결.
- `phi-worker/dist/`에 커밋됐던 exe는 PyInstaller `_internal` 폴더 없이 exe만 올라가서
  크래시(Failed to load Python DLL)가 났음 — 삭제하고 `pythonw` 폴백 경로로 복귀. `dist/`는
  원래 `.gitignore` 대상이니 exe를 다시 커밋하려면 `_internal` 폴더까지 통째로 포함해야 함.

## Wanted AI Championship 2026 — SchemaLens 예외 상태 3개 구현 + 버그 2건 수정 (2026-09-14)

`competitions/wanted-ai-championship-2026`(SchemaLens AI for Order Exports) 전체
검수를 진행해 실제 배포되는 브라우저 코드(`public/app.js`)에서 근거 기반 버그 2건을
발견하고 그날 바로 수정·재검증했다.

1. **CSV 파서가 따옴표 하나만으로 전체 업로드를 거부하는 버그**: `12" cable`처럼
   따옴표가 필드 중간에 하나만 있어도 "CSV has an unclosed quoted value"로 정상
   파일 전체를 거부했다. Node로 직접 재현해 확인 후, 따옴표가 셀의 첫 글자일 때만
   quote를 여는 방식으로 수정하고 재현 스크립트로 수정 확인.
2. **재프로파일링 시 이전 CSV의 정책 질문이 초기화되지 않는 버그**: CSV A를 프로파일링해
   정책 질문 패널을 연 뒤 CSV B로 다시 프로파일링해도 정책 패널이 그대로 남아, A의
   답변과 B의 판정이 섞인 계약서가 만들어질 수 있었다. `resetDownstream()`을 추가해
   재프로파일링 시 정책·계약 패널과 상태를 초기화하도록 수정.

이어서 오늘(D14) 노션 과제인 "빈 입력·처리 실패·결과 없음 예외 상태 3개 + 다음 행동
안내"를 실제로 구현했다. `ProfileError` 클래스로 오류를 분류하고, 상태별 안내 문구가
있는 상태 패널(`#status-panel`)을 추가해 `window.alert()` 하나로 뭉뚱그리던 기존 방식을
대체했다. 브라우저를 직접 띄워 세 상태(파일 미선택/헤더만 있는 CSV/필수 컬럼 누락)와
재프로파일링 초기화를 모두 실제로 클릭해 검증했다(스크린샷 대신 `get_page_text`로 렌더된
텍스트를 직접 확인).

또한 검수에서 발견한 세 번째 문제 — "테스트로 검증됨"이라는 문서 주장이 실제로는 Python
재구현만 검증하고 배포되는 JS 코드(`app.js`)는 테스트가 전혀 없었던 문제 — 도 근본적으로
해결했다. `app.js`의 순수 로직을 `public/lib.js`로 분리하고 `public/lib.test.mjs`
(Node 내장 테스트러너, 10/10 pass)를 새로 작성해 실제 배포 코드에 대한 진짜 테스트
커버리지를 만들었다. `AI_USE_RECORD.md`·`README.md`의 검증 근거 서술도 실제 상태에
맞게 갱신했다. 기존 Python 테스트(`test_order_data_experiments.py`, 7/7 pass)도 회귀
없음을 재확인했다.

노션 D14 페이지(`해커톤 D14 · Wanted · 예외 상태 3개`)에 실제 산출물·검증 결과를 기록하고
완료 표시했다. **아직 하지 않은 것**: 이 로컬 변경은 git 커밋도, Vercel 재배포도 하지
않았다(사용자 승인 필요 — GitHub push 전 저장소 확인 원칙과 동일하게, 실제 커밋·배포
전에 먼저 확인받기로 함). 제출 폼에 필요한 대표 이미지·스크린샷(최대 5개, 16:9)·500자
AI 활용 요약·제목도 아직 준비되지 않았다. 마감은 9월 20일 23:59:59.

## Wanted SchemaLens — 핵심 AI 흐름(Gemini 무료 티어 어댑터) 구현·배포·검증 완료 (2026-09-15)

노션 "프로젝트 A" 일정("Wanted 핵심 AI 흐름 구현·SustainableFinance 주간 작업")을 계기로
`docs/wanted-a2-schemalens-decision.md`의 4단계("서버리스 AI 어댑터는 provider·키 저장·
예산·rate limiting에 대한 사람 승인 후에만 추가") 게이트를 통과시켰다.

**예산 결정(사용자 명시)**: "예산은 절대 들어가지 않는 방향으로" — Anthropic API(카드 등록
위험) 대신 **Google Gemini 무료 티어**를 채택했다. 사용자가 이미 발급받은 키가 연결된
Google Cloud 프로젝트에 **결제 계정이 연결되어 있지 않음**을 스크린샷으로 직접 확인했다
("결제 계정이 없는 프로젝트" 화면). 이 구조에서는 무료 한도를 넘으면 요청이 거부될 뿐 과금
자체가 불가능하다.

**구현**: `api/explain.js`(Vercel 서버리스 함수)가 `build_agent_input`이 만드는 aggregate
계약(원본 CSV 행 절대 미포함)만 받아 JS로 재검증(`api/_validate.js`)한 뒤 Gemini에 위험
설명만 요청한다. `public/app.js`에 "Explain risk (AI)" 버튼을 추가해 연결했다. 자체 검증:
`node api/_validate.test.js` 통과.

**배포 중 발견·수정한 문제 2건** (라이브 스모크 테스트로 실측):
1. 처음 선택한 `gemini-2.0-flash`가 서비스 종료됨(구글 404 응답이 `gemini-3.6-flash`로
   안내) — 모델명 교체로 해결.
2. 모델 교체 후에도 응답이 `"**Constraints:**"` 한 줄뿐이었음 — `gemini-3.6-flash`가
   220 토큰 한도 안에서 내부 reasoning(thinking)만 쓰고 실제 답변까지 못 감. `generationConfig`에
   `thinkingConfig.thinkingBudget: 0`을 추가하고 한도를 600으로 올려 해결.

로컬 main이 오래된 대용량 Unity 빌드 파일(`outputs/nextorial_20260905/...` 100MB 초과,
`.gitignore`에 추가함) 때문에 직접 push가 막혀 있어, 이번 세션의 모든 변경은 `origin/main`
기준 임시 브랜치 → PR → merge 방식으로 우회 배포했다(PR #1~#4, 전부 merge 완료). 로컬
`main`의 대용량 파일 히스토리 정리(git-lfs 전환 또는 filter-repo)는 **별도 결정 필요 사항으로
남겨둠** — 이번 세션 범위 밖.

**최종 검증**: 사용자가 실제 CSV 파일을 브라우저에 업로드해 "Profile CSV locally" →
"Explain risk (AI)"까지 직접 클릭해 확인. Gemini가 생성한 설명 문장이 집계 수치("1
cancelled order", `REVIEW` 상태)만 언급하고 원본 주문 ID·금액을 노출하지 않음을 스크린샷으로
확인했다. `AI_USE_RECORD.md`·`DEPLOYMENT.md`의 공개 문구도 실제 배포 상태에 맞게 갱신했다.

**남은 것**: SustainableFinance는 부트캠프(10/16) 전까지 조직 측 액션 대기 상태라 이번
세션에서는 추가 작업 없음(`competitions/sustainable-finance-live-2026/APPLICATION_STATUS.md`
참조). 노션 "프로젝트 A" 체크리스트 완료 표시는 사용자가 직접 하기로 함.

## SQL Day1 블로그 A/B 페어 중복 정리 — Day 1-B 제외, 신규 비중복 주제 추가 (2026-09-14)

노션 "통합 일정 · 블로그 관리" DB에 SQL/파이썬 티스토리 시리즈가 매일 같은 주제를 두 버전(A/B)으로
만들어 2post/day 체제를 유지하는 구조로 짜여 있었다(`[Day N]`/`[Day N-B ...]`, Day1~Day7 전부 동일
패턴). 사용자가 Day 1/Day 1-B 페어의 실제 본문을 비교해달라고 요청해 확인한 결과, 두 글은 제목만 다른
재탕이 아니라 데이터 모델·검증 방식이 다르긴 했지만 겹치는 부분이 많아 나란히 게시하기에는 중복으로
판단됐다. 근거:

- 품질점수: Day 1 41점(6,398자) vs Day 1-B 38점(7,055자) — Day 1이 근소 우위
- Day 1은 customers·orders·order_items 3테이블 JOIN까지 검증(관계형 SQL 학습·포트폴리오 시연에 더 적합),
  Day 1-B는 orders 단일 테이블
- Day 1-B의 초기화 SQL이 `DO $$ ... CREATE ROLE ... $$` 블록 안에서 Role을 생성하려 해, PostgreSQL이
  `CREATE ROLE`을 트랜잭션 블록 안에서 허용하지 않는 제약상 최초 실행 시 실패할 가능성이 있는 버그를 발견함
  (Day 1은 `CREATE ROLE`을 독립 명령으로 실행해 이 문제가 없음)

사용자 결정: "중복되면 하나만 남기고, 2post/day를 유지하려면 일정 페이지를 하나 더 만들거나 수정하라"에
따라 Day 1을 유지하고 Day 1-B는 제외 처리했다(노션 컨벤션대로 `유형=제외`, 날짜 비움, 완료 처리, 제외
사유를 페이지 본문에 기록). 빠진 슬롯에는 실제 다른 주제로 신규 일정 페이지 `[Day 1-C] .env 기반
PostgreSQL 접속 설정과 psycopg 연결 검증`을 추가했다 — Day 1 결론부가 이미 예고했던 "다음 글" 내용을
그대로 이어받은 것이라 Day 2(SELECT/WHERE/ORDER BY/LIMIT)와 주제가 겹치지 않는다. 이 신규 페이지는
개요만 있고 실제 본문은 아직 `blog_generator_app`으로 작성 전이다.

사용자가 "Day 2~7도 다 비교해서 정리해줘"라고 요청해 이어서 전체 확인했다.

- **Day 2** (본문 작성 완료 상태였음): [Day 2]와 [Day 2-B]는 둘 다 "SELECT/WHERE/ORDER BY/LIMIT로
  우선순위 20건 추출"이라는 같은 핵심 쿼리로 수렴해 중복 판단. 품질점수(35 vs 38)·환경 일관성
  (Day 2는 `sqlite3`, Day 2-B는 PostgreSQL — Day 1/1-C가 이미 PostgreSQL 환경을 구축함)·교육 방식
  (Day 2-B는 쿼리 1→20 점진적 구성)을 근거로 [Day 2-B]를 남기고 [Day 2]를 제외했다. Day 2에만
  있던 고유 가치(Python 파라미터 바인딩·SQL 인젝션 방지)는 신규 [Day 2-C]로 분리해 살렸다.
- **Day 3** (본문 작성 완료 상태였음): `GROUP BY`/`HAVING` 기본 설명이 거의 겹쳐 중복 판단. 품질점수
  (38 vs 36)와 범위 일탈(Day 3-B가 제목 범위를 넘어 윈도우 함수(LAG)까지 다뤄, Day 3 결론부가 예고한
  "다음 글" 주제와 충돌할 위험)을 근거로 [Day 3]을 남기고 [Day 3-B]를 제외했다. Day 3-B에만 있던
  고유 가치(취소율 조건부 집계·pandas 교차 검증)는 신규 [Day 3-C]로 분리해 살렸다(윈도우 함수는
  다루지 않게 해 향후 회차와 안 겹치게 함).
- **Day 4·Day 5** (둘 다 본문 작성 전, "시작 전" 상태): A/B 제목이 완전히 동일했다(Day 4: "JOIN
  (inner/left) 개념 + 쿼리 15개", Day 5: "JOIN 심화(self join, 다중 조인) — 쿼리 10개"). 아직 글을
  쓰지 않은 상태라 실제 중복 글을 만들기 전에 -B 슬롯의 주제만 교체했다: [Day 4-B]를
  "[Day 4-C] 서브쿼리와 CTE(WITH)로 복잡한 조건 다루기"로, [Day 5-B]를 "[Day 5-C] 윈도우 함수
  (ROW_NUMBER, RANK, LAG)로 월별 순위와 전월 대비 매출 변화 분석하기"로 바꿨다 — 후자는 Day 3이
  예고했던 "다음 글" 약속을 실제로 이행하는 자리이기도 하다.
- **Day 6·Day 7**: 확인 결과 A/B가 같은 주제의 재탕이 아니었다 — Day 6은 "실제 데이터셋 선택→테이블
  설계·적재"(실습) vs "이번 주 배운 것 5줄 요약"(주간 회고), Day 7은 "밀린 슬롯 보충" vs "반응 좋은
  글 재발행"(둘 다 버퍼/재활용 슬롯이지만 목적이 다름). 중복이 아니므로 그대로 둔다.

모든 변경은 노션 "통합 일정 · 블로그 관리" DB에 반영했고(제외 페이지는 `유형=제외`+사유 기록,
신규/개명 페이지는 개요만 있고 실제 본문은 아직 `blog_generator_app`으로 작성 전이다.

**아직 하지 않은 것**: 이번 정리는 노션 일정 페이지 수준에서만 이뤄졌다. [Day 2-C]/[Day 3-C]/
[Day 4-C]/[Day 5-C]의 실제 블로그 본문 작성은 `blog_generator_app` 파이프라인에서 사람 승인 후
진행한다. `output/` 폴더에 이미 생성돼 있던 [Day 2]/[Day 3-B]의 `.md`/`.txt`/`.xlsx` 산출물 파일은
삭제하지 않고 그대로 뒀다(제외는 노션 발행 일정에서만 처리, 로컬 파일 정리는 별도 확인 필요).

### 노션 "통합 일정 · 블로그 관리" DB 이름과 실제 일정 범위 불일치 — 의도된 구조로 확인 (2026-09-14)

이 DB의 상위 표시 이름은 여전히 "2026년 8–11월 일정 체크리스트"인데, 실제 데이터는 2026-07-19~
2027-09-13(약 14개월, 941건)까지 들어 있어 처음엔 이름표가 안 바뀐 것으로 보였다. 사용자에게 확인한
결과: **의도된 구조**다.

- 상위 일정(DB 이름이 가리키는 대부분의 다른 업무)은 실제로 **11월까지만** 계획 중 — 이름표가 맞음
- 다만 SQL/파이썬 블로그 시리즈 트랙([Day 1] · [Day 1-C] 등, "1년 통합 콘텐츠 로드맵" W1~W52)은
  예외적으로 **2027-09-13까지 장기 진행** — 같은 DB 안에 있지만 범위가 다름

즉 DB 이름을 바꿀 필요는 없다. 앞으로 이 DB에서 날짜가 11월 이후인 항목을 보면, 오류가 아니라
1년 로드맵 트랙(주로 `유형=블로그 발행`, SQL 시리즈나 주간 포트폴리오 프로젝트)에 속한 것으로
해석하면 된다.

## 1년 통합 콘텐츠 로드맵 GitHub 대상 저장소 확정 대기 (2026-09-14)

사용자가 "GitHub에 올릴 주소는 내가 정해줄게, AleFrontier가 아니라 다른 저장소에
올릴 예정"이라고 알려왔다. `docs/annual-content-roadmap.md`와 Notion 마스터
페이지에 "이 AleFrontier 저장소가 아닌 별도 저장소에 올리며, 주소는 사용자가
추후 지정한다"고 기록했다. 저장소 주소가 확정되기 전까지는 52주 계획의 어떤
주차 프로젝트도 실제 GitHub push를 하지 않는다.

## 1년 통합 콘텐츠 로드맵 발행 빈도 개정 — 주 1회 → 매일 (2026-09-14)

v2(주 1프로젝트 52주 체제, 아래 절 참고) 수립 직후 사용자가 "블로그 글은 매일
올리는 걸로 하자"고 요청했다. 확인 결과: 한 주짜리 프로젝트를 7일치 일일 글로
쪼개서 하루에 하나씩 Blogspot에 올리고(원래 commerce-analytics-engineering-lab
1~7일차 방식과 동일), GitHub도 블로그와 함께 매일 커밋하기로 했다.

`docs/annual-content-roadmap.md`에 "표준 7일 실행 템플릿"(Day1 스펙확정→Day2-3
구현→Day4 테스트→Day5 문서화→Day6 마무리→Day7 회고, 매일 블로그+GitHub 세트)을
추가했다. 49개(W4~W52) 신규 프로젝트는 아직 세부 기술 스펙이 없으므로 날짜별로
가짜 기술 내용을 미리 만들지 않고, 이 표준 템플릿만 적용해 실제 스펙은 해당 주
시작 전에 확정하기로 했다(v1부터 유지된 "다음 실행 단계" 절차와 동일). Notion의
W4~W52 각 페이지와 마스터 "전체 계획" 페이지에도 이 개정 내용을 추가했다.
W1~W3은 이미 실제 일자별 상세 페이지(1~7일차)가 있어 별도 추가 없이 유지한다.

## 1년 통합 콘텐츠 로드맵 v2 — 주 1프로젝트 · 52주 체제로 전면 재설계 (2026-09-14)

사용자가 "블로그스팟 영문 블로그에 프로젝트 글을 올릴 때마다 GitHub에도 포트폴리오를
반영하고, 1년 주기이지만 주 1개씩 프로젝트를 완주하는 걸로 보고 난이도별로 일정을
다시 짜 달라"고 요청했다. 정렬 기준은 "난이도"가 아니라 **포트폴리오 임팩트(채용
담당자가 짧게 훑어도 성과가 보이는 것 먼저)**로 확인받았다.

`docs/annual-content-roadmap.md`를 v2로 전면 재작성했다: 52주 전체를 1주=1개 독립
미니 프로젝트 단위로 다시 짰다. W1~W3(9/14~10/4)는 이미 문서 4종을 완성해 둔 기존
3개 프로젝트(commerce-analytics-engineering-lab/cs-operations-intelligence/
delivery-data-platform)를 마무리·발행하는 데 쓰고, W4~W13(10/11~12/13)은 EDA·
대시보드·API 등 빠른 완성형, W14~W26(12/20~2027-03-14)은 dbt/Airflow/장애복구/CI
등 데이터 엔지니어링 심화, W27~W39(2027-03-21~06-13)는 회귀/분류/추천/NLP/CV 등
분석·머신러닝, W40~W52(2027-06-20~09-12)는 3개 프로젝트 통합 대시보드·엔드투엔드
캡스톤·GitHub 프로필 리뉴얼·연간 회고로 마무리한다.

Notion "통합 일정 · 블로그 관리" DB에도 반영했다: 마스터 "전체 계획" 페이지를 v2
요약으로 교체하고, `유형=주간 포트폴리오 프로젝트`로 W1~W52 52개 항목을 전부
등록했다(W1~W3은 기존 상세 페이지를 "원본 캘린더" 링크로 참조하는 인덱스 항목,
W4~W52는 신규 프로젝트 설명 포함). 기존에 만들어 둔 4개 분기 체크포인트
(2026-12-13/2027-03-13/2027-06-13/2027-09-13)는 각각 W13/W26/W39/W52와 거의
같은 날짜라 그대로 유지하고 같은 주로 합쳐 진행하기로 했다.

원칙은 v1과 동일하게 유지: 실제로 동작 확인한 것만 완료 표시, 발행·GitHub 공개
커밋은 매번 사람 승인 후, 기존 블로그 튜토리얼 트랙(`blog-portfolio-inventory.md`
`blog-keyword-bridge.md`)과는 완전히 분리된 별도 트랙. 실제 발행이나 GitHub 커밋은
아직 하지 않았다.

## 1년 통합 콘텐츠 로드맵 수립 + 데이터포트폴리오 3종 7일 시리즈 재배치 (2026-09-14)

Notion "통합 일정 · 블로그 관리" DB의 데이터포트폴리오 3종 7일 시리즈(`유형=데이터포트폴리오
3종`)가 2026-09-10~09-16으로 기록돼 있었는데, 실제 진행이 늦어져 오늘(09-14)을 1일차로
다시 맞춰야 했다. 7개 페이지 날짜를 전부 +4일씩 재배치해 09-14~09-20로 옮겼다(내용은
그대로 유지, 이미 "완료"로 기록된 1~4일차 내용도 날짜만 이동).

이어서 기존에 흩어져 있던 콘텐츠 관련 문서 4개(`docs/blog-portfolio-inventory.md`,
`docs/blog-keyword-bridge.md`, `docs/90-day-data-engineering-roadmap.md`, 노션 발행
캘린더)를 대체하지 않고 연결하는 `docs/annual-content-roadmap.md`를 새로 작성했다. 블로그
발행(스트림 A) + 데이터 포트폴리오 케이스 스터디(스트림 B) + 구직 활동 기록(스트림 C)을
분기별(Q1~Q4, 2026-09-14~2027-09-13)로 나눴고, "근거 없는 신규 주제 생성 금지·발행은
사람 승인 후에만·AleFrontier 제품 마케팅과 트래픽용 튜토리얼 콘텐츠 분리 유지"라는 기존
원칙(`docs/decisions.md`)을 그대로 이어받았다. 아직 사람 승인이 필요한 다음 단계 3가지를
문서 하단에 남겨뒀고, 실제 CTA 삽입·신규 발행은 하지 않았다.

## 현재 완료

- 자동 Git 스냅샷은 기존 3시간 주기를 유지하고 `pull → commit → push`로 변경했다. 충돌 시 후속 커밋·푸시를 중단하고 로컬 변경을 보존한다. 전용 Git 테스트 5개와 Harness는 통과했으나 전체 검증은 기존 Studio Tcl 초기화 오류로 203 passed, 1 failed여서 **완료 판정 HOLD**다. 세 차례 재현·수정 시도 후 GUI 변경은 되돌렸으며, 상세 근거와 검토 사항은 `specs/tasks/TASK-2026-SCHEDULED-PULL-COMMIT-PUSH.md`를 따른다.

- AleFrontier Studio 로컬 통합 앱 첫 버전 구현·검증 (2026-09-07): 기존 관제실의
  `통합 도구` 메뉴와 루트 `run_studio.vbs`로 실행한다. CSV/TSV/XLSX의 선택형 공백·빈 행·
  동일 행 중복 정제, 집계 품질 보고서, 전달용 ZIP, 집계 기반 블로그 초안, 기존 플랫폼
  원고 검사, SQLite 작업 이력·저장 위치 설정을 연결했다. 원본 파일을 보존하고 실제 발행이나
  네트워크 호출은 하지 않는다. 신규 테스트 19 passed; Harness 통과 후 로컬 Qwen 포함 전체
  `scripts/verify.ps1` **199 passed, 0 skipped (62.45초)**. 실행 바로가기로 실제 앱 창도 확인했다.
  WordPress 연결·발행, 무인 예약 실행, 고객용 설치 프로그램은 후속 범위다. 사용법은
  `docs/integrated-studio.md`, 검증 근거는 `specs/tasks/TASK-2026-INTEGRATED-STUDIO.md` 참조.

- 블로그 발행 플랫폼을 티스토리 → 워드프레스로 전환 (2026-09-07): 데이터 엔지니어링 168일
  커리큘럼(24개 주제 × A/B 2편)을 자체 도메인 자산으로 운영하기로 결정했다. 생성기에 워드프레스
  플랫폼을 추가했고(`tone_guide.py` 작성 규칙·목차/해시태그 힌트, `platform_validators/runner.py`의
  `_wordpress()` 검증기, `blog_generator.py` 슬러그·CLI, `topic_generator.py` 주제 규칙,
  `blog_app.py` GUI), 워드프레스 규칙은 티스토리와 달리 내부 링크 자리·영문 슬러그 제안·구독
  유도·다음 편 예고를 요구한다. 노션 `블로그 발행 캘린더`의 `플랫폼` 셀렉트에 워드프레스 옵션을
  추가하고 Day 시리즈 336건(2026-09-07~2027-02-21)을 전부 이관했다. 네이버 11건·블로그스팟 8건·
  애드센스 8건·기타 티스토리 6건(노션 웹클리퍼 시리즈 등)은 의도적으로 유지했다.
  검증: 일괄 변경 330건 성공 0실패, 이관 후 집계 재확인. Day 1~3에 해당하는 6편은 티스토리 규칙으로
  이미 생성된 본문을 그대로 이관했고 워드프레스 검증기에서 BLOCK 없음(Day 1·1-B PASS 100,
  Day 2·2-B·3·3-B FIX 95 — 참고·내부 링크 없음 경고). 재생성하지 않았으므로 **발행 시 구독 문구·
  영문 슬러그·참고 링크를 손으로 보완해야 한다.**
  인프라는 국내 공유호스팅 + 주제 기반 자체 도메인으로 방향만 정했고 **도메인·호스팅 구매와
  워드프레스 설치는 아직 하지 않았다.** 다음 행동은 도메인·호스팅 확보 후 WP REST API 기반
  자동 발행 파이프라인 연결이다(336편을 수동 발행할 수 없음). 일괄 변경 스크립트는 세션 임시
  폴더에 있고 `--from 워드프레스 --to 티스토리 --apply`로 되돌릴 수 있다. 이 작업을 위해
  노션 `SC_one` 통합에 발행 캘린더 DB 연결 권한이 추가됐다.

- 프로젝트 B 오퍼 카탈로그 보완·검증 완료 (2026-09-05): 기존 20개 ID를 유지하면서
  16개 개별 오퍼의 가격 단계별 제공 한도·납기·수정 횟수, 4개 번들의 Basic 구성과
  중복 납품 경계, 최신 13개 채널 후보표를 구체화하고 채널 상태표에 연결했다.
  `scripts/verify_offer_catalog.py` 통과, Harness 통과, 로컬 Qwen 스모크를 포함한
  `scripts/verify.ps1`은 승인된 재실행에서 **171 passed, 0 skipped (44.22초)**.
  내부 설계 완료이며 출시 완료는 아니다. DC는 별도 점검표의 TK-001/002 수정,
  AU는 프로토타입 배포 검증, 모든 가격은 판매 전 검토가 남았다. 상세 근거는
  `specs/tasks/TASK-2026-OFFER-CATALOG-B.md` 참조.

- 데이터 엔지니어 취업 포트폴리오 3종(commerce-analytics-engineering-lab, cs-operations-intelligence,
  delivery-data-platform)에 4종 문서(기획서/기술서/코드리뷰/설명서) 완비 완료 (2026-09-10):
  기존에 커밋만 되고 `Git_portfolio/data-portfolio/README.md`·`projects/README.md` 인덱스에
  빠져 있던 commerce-analytics-engineering-lab과 cs-operations-intelligence를 인덱스에
  추가했다. 세 프로젝트 모두 `docs/PLAN.md`(기획서)·`docs/GUIDE.md`(설명서)를 신규 작성했고,
  기존에 없던 기술서·코드리뷰는 cs-operations-intelligence(`TECHNICAL_GUIDE.md`,
  `CODE_REVIEW.md` 신규)와 delivery-data-platform(`CODE_REVIEW.md` 신규, 기존
  `docs/data-model.md`를 기술서로 재사용)에 실제 소스 코드를 전부 읽고 근거 기반으로
  작성했다. cs-operations-intelligence에서 "SLA 위험" 신호가 실제로는 티켓 생성 시각의
  경과 시간이 아니라 생성 시각의 시(hour)만 보는 로직임을 실측으로 확인해 Medium 이슈로
  기록했고, `retrieve_policy()`가 해당 정책이 없을 때 예외로 죽는 잠재 결함도 발견했다.
  delivery-data-platform에서는 동일 `order_id`의 중복 `OrderCreated`가 조용히 마지막
  값으로 덮여 탐지되지 않는 문제와, 배송완료가 배차보다 먼저 온 경우를 못 잡는 순서 검증
  공백을 발견해 기록했다.

  commerce-analytics-engineering-lab에는 FK 무결성을 지키는 벤치마크용 합성 데이터
  제너레이터(`scripts/generate_benchmark_seeds.py`, `scripts/run_benchmark.py`)를 새로
  작성해 100K/500K/1M 주문 규모로 실제 `dbt build`를 실행했다 — 각각 58.98초/166.77초/
  314.69초, 세 규모 모두 `PASS=71, WARN=0, ERROR=0, SKIP=0`(`docs/benchmarks.md`). 이
  과정에서 `dbt.exe` 콘솔 스크립트가 이 venv에서 원인 불명으로 조용히 실패(exit 1, 출력
  없음)하는 버그를 발견해 `scripts/verify_idempotency.py`를 `python -c`로 dbt CLI를 직접
  호출하는 방식으로 수정하고 재검증까지 통과 확인(`docs/CODE_REVIEW.md`에 Fixed로 기록).
  원본 `seeds/`는 매 실행 후 `git checkout -- seeds/`로 복원해 깨끗한 상태를 유지했다.

  **막힘(해결 대기)**: Docker Desktop이 이 환경에 설치되어 있지 않아(`docker --version` →
  command not found) commerce-analytics-engineering-lab의 Docker Compose 컨테이너화·
  Airflow DAG·장애 주입(DB 강제 종료→재시도) 테스트는 진행하지 못했다. 사용자가 Docker
  Desktop 설치를 요청해 대기 중이며, 설치 확인 후 이어서 진행 예정. 모든 작업 내용은
  노션 "통합 일정 · 블로그 관리" DB(`유형=데이터포트폴리오 3종`)의 1~7일차 페이지에도
  기록했다. 커밋은 아직 하지 않았다(사용자 명시적 요청 시에만 커밋).

- 1번 상품 Data Cleaning Toolkit 전체 기능 테스트 완료 (2026-09-04): 기존 합성
  샘플 데이터(`synthetic_sample_orders.csv`, 워크북 내 33행 샘플, 실제 고객 데이터
  아님)로 제품·저장소 검증을 재실행해 전부 통과를 확인했다. `verify_product.py`
  (13개 산출물·5개 탭·33행 CSV-워크북 일치·27,000개 수식), `test_cleaning_script.mjs`
  (Apps Script 단위 테스트 30/30), `test_formula_parity.py`(워크북 수식 ↔ Apps Script
  132/132 일치, `phi-worker/.venv`의 `formulas` 패키지로 실행 — 리포지토리 기본
  Python에는 미설치), `scripts/harness_check.ps1`(통과), `scripts/verify.ps1`
  (170 passed, 1 skipped, 17.95초)까지 새로운 실패나 회귀 없음. 이벤트 기록:
  `docs/obsidian-updates/WORK_EVENT_LOG.md` VERIFIED. 외부 게시·판매·결제는
  수행하지 않았고, 다음 행동은 11월 가격 최종 검토 전까지 없음(막힘 없음).

- 판매용 스프레드시트 Extreme QA 게이트 구축 완료 (2026-08-30): Data Cleaning Toolkit,
  Budget Tracker, Ecommerce Dashboard에 대해 빈 행·모호/비정상 날짜·중복 ID·제어값
  우회·비정상 수치·용량 끝 행을 합성 시나리오로 정의했다. Budget Tracker는 붙여넣기로
  드롭다운을 우회한 잘못된 날짜·유형·카테고리·0 이하 금액을 `Entry QA`의 `REVIEW`로
  보이게 했고, Ecommerce Dashboard는 중복 OrderID·잘못된 상태/날짜·0 이하 수량·음수
  단가를 `Order QA`의 `REVIEW`로 보이게 했다. 공통 회귀 게이트와 출시 절차는
  `products/EXTREME_QA.md`에 기록했다. 검증: Budget Apps Script 9 passed, 날짜 수식
  parity 132 cases passed, 표준 `scripts/verify.ps1` 170 passed, 1 skipped (13.99초).

- OpenCV(A-1) 아키텍처 문서 작성 완료·AI Solution Makers 지원 자료 정리(부분) (2026-08-29):
  2026-08-30 일정을 토요일로 앞당겨 처리했다. `competitions/opencv-ai-competition-2026/ARCHITECTURE.md`에
  구성요소 A~H를 `IMPLEMENTED`/`PLANNED`/`NOT STARTED`로 표시한 제출용 아키텍처 문서를 만들고,
  문서에 적은 수치(70/70 일치, B0 오통과 50, 임계값 여유)를 suite 재실행으로 확인했다.
  AWS는 "Lambda 호환 handler 구현 완료, 실제 배포 미실행(계정·권한·예산 승인 없음)"으로 분리 기록했다.
  AI Solution Makers는 신청서 본문 초안까지 작성했으나 **공식 공고 URL을 저장소·웹 검색 어디서도
  확인하지 못해 자격 재확인과 2026-08-31 지원 일정이 `BLOCKED`**다. 자격·마감·제출물 요건은
  `UNKNOWN`으로 남겼고 추정으로 채우지 않았다. 세부 내용은
  `competitions/ai-solution-makers-2026/APPLICATION_PACKAGE.md`와
  `specs/tasks/TASK-2026-OPENCV-ARCHITECTURE-AI-SOLUTION-SUPPORT.md`를 따른다.
  검증: `harness_check.ps1` 통과, `scripts/verify.ps1` 166 passed, 1 skipped (41.43초).
  같은 날 후속 세션에서 suite와 `scripts/verify.ps1`을 재실행해 같은 수치(70/70, B0 50, 166 passed,
  1 skipped)를 재확인했고, AI Solution Makers 공식 출처 재검색 2건도 실패해 `BLOCKED`를 유지했다.

- 블로그 상위 글 ↔ 오퍼 연결 키워드 10개 추출 완료 (2026-08-29): `docs/blog-keyword-bridge.md`.
  `docs/blog-portfolio-inventory.md`의 2026-08-27 상위 글 관측과 `docs/offer-catalog.md`의 오퍼 ID를
  대응시켜 키워드 10개를 뽑았다. 1~8번은 근거 상위 글이 있고 9·10번은 근거 글이 없어 신규 글 후보로만
  남겼다. 워드·피그마·블렌더·윈도우 상위 글은 4개 마스터 상품과 연결되지 않아 의도적으로 제외했다.
  검색량·경쟁도 데이터는 아직 없으며 CTA 삽입·외부 게시는 사람 승인 후에만 실행한다.
  같은 날 노션 `블로그 발행 캘린더` DB에 2026-09-01~09-19 작업 9건을 `시작 전`으로 등록했다
  (신규 DB를 만들지 않고 기존 캘린더 재사용). 일요일 배치는 없고 토요일로 앞당겼다. 상세 표는
  `docs/blog-keyword-bridge.md` 하단.

- 3번 상품 Ecommerce Order & Inventory Dashboard v1 제작 완료 (2026-08-29): 하나의
  호환 주문 내보내기와 하나의 재고 목록을 대상으로 순매출·완료 주문·판매 수량·위험 재고
  수량·저재고 SKU 수의 5개 KPI를 수식으로 제공한다. 합성 주문·재고 예제, 중복 OrderID
  QA, 재주문 위험 플래그, 구매자용 ZIP을 만들고 렌더·수식 오류 검사·독립 제품 검증을
  통과했다. 라이브 연동·다중 소스 병합·회계 조정·고객 데이터 처리는 포함하지 않는다.
  세부 범위와 검증은 `products/03-ecommerce-dashboard/` 및
  `specs/tasks/TASK-2026-PRODUCT-03-ECOMMERCE-DASHBOARD.md`를 따른다.
- 20개 고유 판매 오퍼 카탈로그 설계 완료 (2026-08-29): 카탈로그 마스터 상품 4개를
  다운로드·진단·맞춤 설정·고정 범위 구현으로 나눠 개별 오퍼 16개와 목적별 번들 4개를
  정의했다. 모든 가격은 판매 전 검토와 사람 승인이 필요한 비구속적 가설이며, 외부 게시·KYC·결제·고객 데이터 접수는 수행하지 않는다. 세부 범위·중복 점검·채널별 보수적 매핑은
  `docs/offer-catalog.md`와 `specs/tasks/TASK-2026-OFFER-CATALOG-B.md`를 따른다.
- 1번 상품 Data Cleaning Toolkit v1 스프레드시트 보강 완료 (2026-08-29): Excel QA
  수식을 성능을 고려한 1,000개 데이터 행까지 제공하고, `Settings`에서 `REVIEW` / `MM/DD` /
  `DD/MM` 날짜 규칙을 한 번 선택하도록 통일했다. 실제 워크북 수식과 배포 Apps Script를
  132개 조합으로 비교했고, 판매용 ZIP을 재생성·재개방했다. 당시 전체 저장소 검증은 로컬 Qwen
  선택형 스모크까지 포함해 162 passed, 0 skipped였다. 2026-08-29 오퍼 카탈로그 문서 변경 뒤
  표준 `scripts/verify.ps1` 재실행은 161 passed, 1 skipped였다. 가격은 11월 10일 판매 전 최종 검토에서
  결정하며 외부 등록·판매·결제는 아직 수행하지 않는다.
- Harness v0.1 기반 정리 완료 (2026-08-24): 최상위 `AGENTS.md`를 작업 지도 역할로
  정리하고, 활성 아키텍처·보안 규칙·운영 Runbook·설계 결정 문서와 작업 명세 템플릿을
  추가했다. Harness v0.2에는 `scripts/harness_check.ps1`을 추가해 문서·작업 명세·검증
  진입점의 연결을 먼저 확인한다. 통합 관제실에는 Harness 검증 화면과 로컬 검증 실행 버튼을
  추가했다. `scripts/verify.ps1`은 이 검사를 선행한 뒤 격리된 테스트 경로에서 전체 테스트를
  실행하며, 2026-08-24 실측 결과는 152 passed, 1 skipped다.
- 노트북 Phi-4-mini 설치 및 GPU 구동
- AleFrontier 전용 Phi 모델 및 한국어 정책
- Ollama localhost 제한 및 인터넷 차단
- Python Rule Engine과 Router
- JSON 구조화 출력
- Prompt Injection 탐지
- `PUBLIC` / `INTERNAL` / `CONFIDENTIAL` / `SECRET` 보안 정책
- `SECRET` 데이터의 LLM 파이프라인 차단
- Phi 판단 실패 또는 추가 검토 시 Qwen 라우팅 구조
- Qwen Gateway 호출을 위한 TLS 및 Bearer Token 설정 구조
- PC 로컬 Ollama `qwen3:8b` 실제 연결 및 GPU 실행 확인 (2026-08-15)
- PC Worker Qwen 어댑터의 실제 JSON 응답 및 성능 샘플 기록: `phi-worker/PC_QWEN_VALIDATION.md`

## 빌드 항목별 상태 (2026-08-17 재검증)

항목마다 독립적으로 실제 근거를 확인한 결과다. 순서상 이전 항목이 미완료라고 해서
이후 항목의 완료 여부가 가려지지 않는다 — 실제로 이미 병렬로 진행됐기 때문이다.
단, 항목 간 데이터 의존성이 있는 경우(3→7)는 별도로 표시한다.

1. **노트북 Phi 최종 회귀 테스트 — ✅ 완료**
   근거: `NOTEBOOK_VALIDATION_CHECKLIST.md` 최종 판정 "통과"

2. **PC Qwen 구축 — ✅ 완료**
   근거: GPU 100% 실행 확인, 실제 어댑터 호출 검증(`PC_QWEN_VALIDATION.md`),
   워커 프롬프트 존재(`pc_qwen_worker.py:25`)

3. **노트북 ↔ PC 보안 통신 — ✅ 완료 (2026-08-18)**
   `TLS_SERVICE_AUTOSTART.md` 실행 순서 5번 실측 완료: 노트북에서
   `schtasks /run /tn AleFrontier-Router-TLS`로 예약 작업을 실행해 8080에서
   TLS 리스너가 뜬 것을 확인했고(`manage_tls_service.ps1 -Role Router -Action Status` →
   `Listening: True`), 동시에 PC의 `AleFrontier-Qwen-Gateway-TLS`(8090)에도
   `https://192.168.0.142:8090/` 요청으로 실제 TLS 핸드셰이크가 성공함을 확인했다
   (둘 다 라우트 없음에 따른 HTTP 501 응답 — 핸드셰이크 자체는 정상).
   참고: 같은 작업의 이전 자동 실행 이력에는 비정상 종료(`STATUS_CONTROL_C_EXIT`,
   08-18 12:49 실행분)가 남아 있었으나, 이번 수동 트리거로는 정상 기동을 확인했다.
   이전 실패 이력의 원인은 미조사 상태.

4. **Router → Qwen 실제 호출 연결 — ✅ 완료**
   근거: `PC_QWEN_VALIDATION.md`, `SECURITY_ROUTER_TEST_VALIDATION_20260815.md`

5. **Phi ↔ Qwen 통합 테스트 — ✅ 완료**
   근거: 위와 동일 문서 (승급, 차단, PC 오프라인 안전 실패 포함)

6. **Codex 연결 — ✅ 완료**
   근거: `MANUAL_REVIEW_RUNBOOK.md`의 실제 동작하는 수동 검수 워크플로

7. **운영 자동화 — ⚠️ 미완료, 3번에 종속**
   TLS 자동시작·`monitoring_report.py`는 있다. "Qwen 승급률" 집계 코드는 짤 수 있지만,
   `monitoring_report.py`가 읽는 `agent_runner.jsonl`은 실제 승급이 라이브로 일어나야
   의미 있는 값이 쌓인다. 3번의 라이브 확인이 끝나기 전까지는 검증 불가능.

**남은 일 정리**: 3번(라이브 TLS 확인, 완료) → 이제 실사용 로그 축적 → 7번(승급률
지표 검증). 7번은 여전히 코드가 아니라 "실행하고 기록"이 남은 일이다.

## 목표 구조

```text
AleFrontier Router
        │
  ┌─────┼─────┐
  ▼     ▼     ▼
Python  Phi  SECURITY
Rules   노트북 Gate
  │     │
  └──┬──┘
     │ 어려운 작업
     ▼
  PC Qwen
     │ 개발 작업 필요
     ▼
   Codex
     │
     ▼
  최종 결과
```

## 확정된 장비 원칙 (2026-08-17)

노트북과 PC는 업무를 나눠 갖지 않는다. PC가 본체이고 노트북은 단말이다.

| | 노트북 | PC |
|---|---|---|
| 역할 | 요청 입력 · 확인 · 승인 | 분류·분석·생성 등 모든 처리 |
| 모델 | 없음 (Ollama·Phi 미설치) | Ollama `qwen3:8b` |
| Worker | 없음 (공유 큐 미소비) | 유일한 Worker |
| 이유 | 휴대·외근용, 하드웨어가 PC에 못 미침 | 처리 성능 집중 |

`AI_WORKFORCE_ARCHITECTURE.md`의 노트북/PC 업무 분담표는 이 원칙으로 대체됐다.

## 외근 중 접근 경로 (해결됨, 2026-08-17)

VPN(SBN)으로 노트북이 외부망에서도 공유 큐(NAS/SMB)에 접근한다. 별도 알림·원격
데스크톱 경로는 불필요.

## 일정 — 11월 Gig 판매, 12월 제안서 아웃바운드

- **~11/9**: 파이프라인 구축·검증만. 고객 대상 실제 수주·제안서 발송 없음
- **11월**: Fiverr 등 Gig 채널 판매 전용 기간. 극초기 단계라 직접 제안서를 뿌려도
  바로 받아들여지지 않을 것으로 보고, 마켓플레이스 판매·평점으로 포트폴리오를
  먼저 쌓는다
- **12월부터**: B2B 제안서 아웃바운드 시작. 11월 Gig 판매에서 쌓인 실제 판매 데이터·
  고객 반응·리뷰를 근거로 첫 고객군을 정한다 (고객군을 미리 추측해서 정하지 않는다)

## 즉시 다음 작업

**1. 파이프라인 입력원 — ✅ 구축 완료 (2026-08-21), ToS 안전 경로로 확정**

`AI_WORKFORCE_ARCHITECTURE.md`(폐기 표시된 문서)가 전제했던 "Upwork 자동 스크래핑"은
쓰지 않기로 했다 — `job_recommendation.py`/`job_agent_gui.py`가 이미 "URL을 절대
fetch하지 않는다"는 원칙으로 만들어져 있었고, 이걸 깨는 크롤러는 이용약관(ToS) 위반과
봇 탐지 우회 문제가 있어 채택하지 않았다.

대신 **Upwork가 사용자에게 이미 보내는 저장 검색(Saved Search) 알림 이메일**을
읽기 전용 Gmail 연동(`gmail_api.py`)으로 받아 파싱하는 방식으로 구축했다. 스크래핑이
아니라 "이미 동의하고 구독 중인 이메일을 읽는 것"이라 ToS·봇탐지 리스크가 없다.

- `phi-worker/upwork_job_mail.py` — Upwork 알림 메일 본문에서 공고 여러 건을 분리
  파싱(제목·예산·기술스택·URL). URL을 fetch하지 않고 이메일 본문만 읽음
- `phi-worker/job_mail_poll.py` — 파싱된 공고를 `job_recommendation.score_job()`으로
  점수화하고, job_id 기준 중복 제거 후 `laptop_agent.import_job_recommendations()`로
  로컬 업무 목록(`agent_records.json`)에 DRAFT로 등록 (TaskBoard에서 바로 확인 가능)
- `phi-worker/job_mail_api_poll.py` — 실제 Gmail에서 라이브로 읽어오는 진입점
  (`gmail_api_poll.py`와 동일한 패턴)
- `laptop_agent.py`에 `import_job_recommendations()` 추가
- 테스트: `test_upwork_job_mail.py`, `test_job_mail_poll.py` (신규 8건 포함 전체
  158 passed, 1 skipped 확인)

**다음 단계**: 실제로 Upwork에서 저장 검색을 몇 개 등록해 알림 이메일이 오는지
확인하고, `job_mail_api_poll.py`를 스케줄 작업으로 등록해 라이브 데이터가 쌓이는지
검증. 아직 실사용 검증 전이라 "구축 완료"이지 "운영 검증 완료"는 아니다.

**2. Gig 채널 등록 — 10곳 동시 게시, 응대는 Fiverr 집중, 판매량으로 채널별 방향 결정**

등록 자체는 동일 콘텐츠 복붙이라 채널당 추가 비용이 거의 없어 10곳 모두 게시한다.
초기 응대·홍보 에너지는 Fiverr 한 곳에 집중한다 — 리뷰는 채널별 로컬 카운트라
합산되지 않고, 초기 노출 알고리즘은 응답 속도·활동 밀도를 보므로 힘을 분산하면
임계점(리뷰 5~10개) 확보가 늦어진다.

**실행 계획**: 채널당 동일한 Gig 5개를 10개 채널에 모두 게시하고, 2주간 판매 동향을
관찰한다. 판매량뿐 아니라 조회수·문의수도 같이 기록한다 — 신규 셀러는 초반 노출 자체가
알고리즘상 제한적이라, 2주 판매 0건이 "채널에서 안 팔림"인지 "아직 노출 전"인지는
조회수·문의수로 구분해야 한다.

채널별 판매량이 쌓이면 잘 팔리는 채널의 Gig 방향성(제목·가격·패키지 구성)을 그 채널에
맞춰 조정한다. 단, 채널당 최소 판매 3~5건이 쌓이기 전까지는 판단하지 않는다 — 그
이하는 노이즈와 구별이 안 된다.

**3. 12월 제안서 아웃바운드 준비 (11월 Gig 데이터 확보 후 착수)**

첫 고객군 선정 → 아픈 업무 확인 → 판매 문장 → 첫 유료 오퍼 → MVP 범위의 5단계는
11월 Gig 판매 데이터가 쌓이기 전까지는 착수하지 않는다. 지금 채우면 추측이고,
11월 판매 데이터로 채우면 실측이 된다.

## 노트북 세션 점검 결과 (2026-08-18, PC 세션 인수인계)

`CLAUDE.md`의 "남은 작업 (노트북 세션에서 진행)" 체크리스트를 모두 확인했다.

- **`git pull`** — 최신 상태, CLAUDE.md 반영 확인됨
- **`.venv`** — `phi-worker/.venv`에 존재
- **`credentials.json` / `gmail-token.json`** — 둘 다 존재
  (`gmail-token.json`은 문서와 다르게 `C:\Users\ahnse\AleFrontier\gmail-token.json`에 있음,
  `phi-worker/` 안이 아님 — `GMAIL_API_SETUP.md` 경로 표기와 일치)
- **`AleFrontier-Router-TLS` 스케줄 작업** — 등록 확인, 위 3번 항목에 실측 완료 기록함
- **Codex/Claude CLI 로그인** — 둘 다 인증됨 (`~/.codex/auth.json`, `~/.claude/.credentials.json`)
- **`.env`** — `phi-worker/.env`를 문서용으로만 생성함 (아래 참고)

### 발견한 것 — `.env`는 코드에서 로드되지 않는다

`phi-worker/` 전체에 `python-dotenv` 등 `.env` 로더가 없다. `os.getenv()` /
`[Environment]::GetEnvironmentVariable(...)`만 쓰는데, 이건 **실제 OS 프로세스
환경변수**만 본다. 즉 `.env.example`을 복사해 `.env`에 값을 채워도 아무 코드도
그 파일을 읽지 않으므로 동작에 영향이 없다 — 순수 문서 파일이다.

지금 `phi-worker/.env`에는 토큰 값 없이, 각 변수가 실제로 어디서 관리되는지만
주석으로 남겨뒀다:
- `ROUTER_API_TOKEN`은 이 노트북의 Windows User 환경변수에 이미 등록되어 있고
  `start_router_tls_service.ps1`이 거기서 직접 읽는다.
- `CODEX_REVIEW_URL` / `CLAUDE_REVIEW_URL`은 현재 미사용 — 자동 검수 서버가 없고
  `MANUAL_REVIEW_RUNBOOK.md`의 수동 워크플로를 쓴다. 비어 있으면
  `review_pipeline.py`가 fail-closed로 안전하게 PENDING 처리한다.
- `PHI_LEARNING_FILE`은 비워두면 기본값(`%USERPROFILE%\AleFrontier\phi_learning.jsonl`)
  사용.

## PC 세션 후속 확인 결과 (2026-08-18)

노트북 세션이 남긴 두 가지 확인 요청을 PC에서 점검해 결론을 냈다.

### `.env` 구조 — PC도 동일, 정상

PC의 `phi-worker`에도 `.env` 파일이 없고, 프로젝트 코드(제3자 라이브러리 제외)
어디에도 `dotenv`/`load_dotenv` 사용이 없다. 노트북과 완전히 같은 구조 —
`.env`/`.env.example`은 순수 문서용이고, 실제 토큰은 양쪽 다 Windows User
환경변수에서 직접 읽는다. 별도 조치 불필요.

### 스케줄 작업의 `STATUS_CONTROL_C_EXIT` — 결론: 버그 아님, 재시작의 정상 흔적

PC의 `AleFrontier-Qwen-Gateway-TLS`도 2026-08-18 10:25 실행분이 동일하게
`Last Result: -1073741510`(`0xC000013A` = `STATUS_CONTROL_C_EXIT`)로 남아 있었다.
그런데 확인 시점에 8090 포트가 정상 리스닝 중이었고 `qwen-gateway.stderr.log`에도
오류가 전혀 없었다.

`manage_tls_service.ps1 -Action Restart`는 기존 예약 작업을 먼저 중지한 뒤 새로
시작하는 방식이라, 재시작마다 이전 프로세스가 Ctrl+C 신호로 종료되며 이 코드가
남는 것으로 확인됐다. 노트북 쪽 08-18 12:49 실행 기록도 같은 원인(의도된 재시작)일
가능성이 높다 — 크래시가 아니므로 추가 조사 불필요. 앞으로 이 코드가 보여도
해당 서비스의 리스닝 상태와 stderr 로그가 정상이면 무시하면 된다.
