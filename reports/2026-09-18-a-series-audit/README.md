# A 코드 체계 전체 점검 (2026-09-18)

사용자 요청으로 Notion 통합 일정의 "프로젝트 A" 계열 전체를 대조했다. A-3(Hack Apertus)를
N2로 통합하면서, A 체계에 끝났거나 참가하지 않은 대회가 섞여 있다는 점이 확인돼 전체를
훑었다.

**대조 범위:** Notion 데이터소스 `통합 일정 · 블로그 관리`에서 일정명이 `프로젝트 A`로
시작하는 항목 39건(A 18건, A-1 2건, A-2 7건, A-3 5건, A-4 2건, A-5 1건, A-6 6건) +
로컬 `competitions/` 폴더 9개.

**이 문서는 "무엇이 어떤 상태인가"의 기록이며, 코드 재배정·일정 삭제 같은 처리 방향은
사람이 정한다.**

## 한눈에

| 코드 | 대회 | Notion 항목 | 판정 | 현황 문서 반영 |
|---|---|---|---|---|
| A | 일반 참가 해커톤 통합 운영 | 18건 (6완료) | 일일 운영 래퍼. 세부 작업이 MapleStory·SustainableFinance·Hack Apertus에 분산 | 항목 없음 |
| A-1 | OpenCV AI Competition 2026 | 2건 (2완료) | **참가하지 않음 — 등록 마감으로 제외 확정** | 항목 없음 |
| A-2 | Wanted AI Championship 2026 | 7건 (3완료) | **제출 완료(9/17)** — 일정 항목이 실제 상태보다 뒤처짐 | "Wanted" 항목 있음 |
| A-3 | Hack Apertus | 5건 (0완료) | **N2로 통합 완료** (2026-09-18) | N2 항목 있음 |
| A-4 | MapleStory Worlds 글로벌 개발 콘테스트 | 2건 (0완료) | **진행 중 · 출품 마감 10/7 11:00 KST** | **항목 없음 — 누락** |
| A-5 | AI Solution Makers | 1건 (0완료) | **실체 미확인으로 보류**, 예정 행사일 9/28~30 | 항목 없음 |
| A-6 | SustainableFinance.Live | 6건 (0완료) | 진행 중 | "SustainableFinance" 항목 있음 (코드 연결 없음) |

## 코드별 상세

### A — 일반 참가 해커톤 통합 운영 (18건, 8/29~10/22)

개별 대회가 아니라 날짜별 운영 래퍼다. 각 항목의 `세부 작업`이 그날 다룰 대회를 지정한다.
완료 6건(8/29~9/15), 미완료 12건(9/21~10/22).

미완료 12건의 세부 작업 분포:

| 날짜 | 세부 작업 |
|---|---|
| 9/21 | SustainableFinance 부트캠프 자료 정리 · MapleStory 핵심 루프 점검 |
| 9/24 | SustainableFinance 사용자 여정·MVP 입출력 설계 |
| 9/28 | SustainableFinance MVP 화면·판단 로직 설계 |
| 9/29 | MapleStory 핵심 루프 구현·플레이 불가 오류 수정 |
| 9/30 | Hack Apertus 트랙·제출 요건 확인 |
| 10/1 | Hack Apertus 트랙 공개 확인·Discord·저장소·팀 구성 확정 |
| 10/5 | MapleStory 출품 전 플레이 테스트·평가 기준 대조 |
| 10/7 | **MapleStory 11:00 KST 전 출품·접수 증빙 보관** |
| 10/10 | SustainableFinance 핵심 결과 개선 · Hack Apertus 통합 우선순위화 |
| 10/16 | Hack Apertus 제출 확인 · SustainableFinance 다음 실험 기록 |
| 10/17 | SustainableFinance 문제 정의·성공 지표·멘토 피드백 반영 |
| 10/22 | SustainableFinance 결과물 정리·후속 기회 기록 |

모든 A 항목의 `운영 원칙` 칸에 다음 문장이 들어 있다:
**"OpenCV AI Competition 2026은 등록 마감으로 일정에서 제외한다."**
A-1의 참가 여부는 이 문장으로 이미 결정돼 있었다.

### A-1 — OpenCV AI Competition 2026 (2건, 8/28~8/29, 모두 완료)

참가하지 않은 대회다. 등록 마감으로 제외 확정됐고, 그 결정이 A 항목들의 운영 원칙에 박혀
있다. 완료 체크는 "대회 참가 완료"가 아니라 그날의 준비 작업(아키텍처 문서 작성)이 끝났다는
뜻이다.

산출물은 남아 있다: `competitions/opencv-ai-competition-2026/`에 OpenProof 파이프라인
코드와 테스트가 있고, 이후 제품 계열(OpenProof)로 이어졌다. 즉 **대회는 무산됐지만 산출물은
재사용됐다.**

### A-2 — Wanted AI Championship 2026 (7건, 9/3~9/19)

현황 문서 기준 **2026-09-17 제출 완료**(9/18 사용자 확인). 마감은 9/19 23:59였다.

그런데 Notion 일정에는 미완료 항목 4건이 남아 있다:

| 날짜 | 항목 | 문제 |
|---|---|---|
| 9/17 | 프로젝트 A-2 | 미완료 |
| 9/18 | 프로젝트 A-2 | 미완료 |
| 9/19 | A-2 · 원티드 사용자 테스트·제출 설명·이미지·AI 활용 내역 작성 | 제출이 끝났는데 미완료로 남음 |
| 9/19 | A-2 · 원티드 과제 제출·외부 접속 확인 — 23:59 마감 | 제출이 끝났는데 미완료로 남음 |

제출은 이미 끝났으므로 이 4건은 실제 할 일이 아니라 **일정표가 실제 상태를 따라오지 못한
것**이다. 다만 "완료로 체크한다"는 판단은 접수 증빙 확인 원칙과 얽혀 있어 사람이 정한다.

산출물: `competitions/wanted-ai-championship-2026/` (제출 노트, AI 활용 기록, 배포 문서).

### A-3 — Hack Apertus (5건, 9/16~10/15)

**2026-09-18 N2로 통합 완료.** 상세는
[competitions/hack-apertus-2026/DECISION_RECORD.md](../../competitions/hack-apertus-2026/DECISION_RECORD.md)
참고. Notion A-3 항목 5개에는 정본 이관 안내를 넣었고 갱신하지 않는다.

### A-4 — MapleStory Worlds 글로벌 개발 콘테스트 (2건, 9/26·10/6)

**가장 급한 항목이다.**

- **출품 마감: 2026-10-07 11:00 KST.** 근거:
  `Git_portfolio/maplestory-worlds-core-loop/ACCELERATED_EXECUTION_PLAN.md`,
  Notion "프로젝트 A" 10/7 항목("MapleStory Worlds 11:00 KST 전 출품·접수 증빙 보관").
- 계획상 **9/16에 제작 완료**, 9/17~10/6은 QA·결함 수정·출품 요건 검증만 하기로 돼 있었다.
- **현황 문서(`PROJECT_STATUS.md`)에 항목 자체가 없다.** 9/18 전체 일정 점검의 "보류 사유
  미기록 항목"에도 잡히지 않았다.
- 로컬에 `competitions/maplestory-worlds-*` 폴더가 없다. 관련 자산은 두 군데에 흩어져 있다:
  - `Git_portfolio/maplestory-worlds-core-loop/` — 브라우저 원형(HTML/JS), 가속 계획, 코어 루프 설계
  - `specs/tasks/TASK-2026-MAPLESTORY-WORLDS-D10-PROTOTYPE.md` — 원형 제작 태스크

**확인이 필요한 것:** 위 원형은 명세상 "로컬 브라우저 원형"이고 **MapleStory Worlds 업로드는
범위 밖(out of scope)**으로 적혀 있다. 즉 실제 MapleStory Worlds 월드가 제작·공개 상태인지는
이 저장소만으로 확인할 수 없다. 9/16 제작 완료 기준 충족 여부도 증거가 없다.

### A-5 — AI Solution Makers (1건, 9/26)

**실체가 확인되지 않은 대회다.** `competitions/ai-solution-makers-2026/APPLICATION_PACKAGE.md`
(2026-08-29) 기록:

- 지원서 본문 초안은 작성됨.
- 그러나 **공식 URL이 어디에도 없다.** 저장소 전체 검색에서 해커톤 계획표의 한 줄
  ("일반 지원 가능, 선발형 / 9/28~9/30 온라인")이 유일한 언급.
- 한국어·영어 웹 검색 모두 같은 명칭의 프로그램을 찾지 못함.
- 판정: **자격 재확인과 실제 제출 보류.**

예정 행사일이 9/28~9/30이라 **열흘 안에 지나간다.** 실체가 확인되지 않은 채로 지나가면
자동으로 무산되는 항목이다.

### A-6 — SustainableFinance.Live (6건, 10/3~10/28)

현황 문서에 "SustainableFinance" 항목으로 이미 있으나 **A-6라는 코드 연결이 없다.**

`competitions/sustainable-finance-live-2026/APPLICATION_STATUS.md` 기준:
- 상태 **SUBMITTED** — 주최 측 결정 대기. 접수 영수증은 있으나 합격·불합격 통보 없음.
- 공식 일정(주최 측 공개 기준): 프로그램 9/1~10/28, 부트캠프 10/16, 해커톤 10/16~27,
  하이브리드 컨퍼런스 10/20, 제출 10/27 14:00~15:00, 피치·심사·시상 10/28.
- 공식 페이지가 시간대를 표기하지 않아 한국 시간 환산은 기록하지 않음.

## 정리하면

A 체계는 "구식 코드"가 아니다. 6개 중 **A-4·A-5·A-6 세 개는 A 코드에만 기록이 있고**,
N1~N5 체계에는 대응 항목이 없다. A를 통째로 폐기하면 MapleStory·AI Solution Makers·
SustainableFinance 기록이 사라진다.

| 구분 | 코드 |
|---|---|
| 끝났거나 참가하지 않음 | A-1(OpenCV, 제외 확정), A-2(Wanted, 제출 완료) |
| N 체계로 이관됨 | A-3 → N2 |
| A에만 있고 진행 중 | **A-4(MapleStory, 마감 10/7)**, A-6(SustainableFinance) |
| 실체 미확인 | A-5(AI Solution Makers) |

## 처리 결과 (2026-09-18 사용자 결정, 같은 날 전부 결정됨)

아래 "사람이 정해야 할 것" 5개는 모두 결정됐다.

| 항목 | 결정 | 기록 |
|---|---|---|
| A-4 MapleStory | **참가 포기.** 초안만 있고 실 제작 착수 전 — 마감까지 19일 중 실질 가용 12일로 완주 불가 판단. 원형·설계 자산은 보존 | [competitions/maplestory-worlds-2026/DECISION_RECORD.md](../../competitions/maplestory-worlds-2026/DECISION_RECORD.md) |
| A-5 AI Solution Makers | **일정 제외.** 실체 끝내 미확인, `BLOCKED` 해제 조건 미충족 | [competitions/ai-solution-makers-2026/APPLICATION_PACKAGE.md](../../competitions/ai-solution-makers-2026/APPLICATION_PACKAGE.md) 4절 |
| A-2 Wanted 잔여 4건 | **일정 제외.** 9/17 제출로 이미 소화된 항목 | Notion 4개 항목에 기록 |
| N 코드 부여 | **하지 않음.** 메이플 포기로 A-4는 불필요, A-6은 이미 이름으로 관리 중 | — |
| 캘린더 정리 | **사람 몫으로 남음** (아래 참고) | — |

Notion 항목 11개에 제외 기록을 넣었다: A-4 2건(9/26·10/6), `프로젝트 A` 중 MapleStory 작업
4건(9/21·9/29·10/5·10/7), A-5 1건(9/26), A-2 4건(9/17·9/18·9/19×2). 9/21 항목은
SustainableFinance 작업이 함께 적혀 있어 **MapleStory 부분만 제외**로 기록했다.

**A 체계에서 진행 중인 항목은 A-6 SustainableFinance 하나만 남는다.**

### 이 점검이 놓쳤던 것 (같은 날 보완)

이 점검은 일정명이 `프로젝트 A`로 시작하는 항목만 대조했다. 그 결과 **`해커톤 D` 시리즈에
있는 MapleStory 항목 5건(D29 9/29, D33 10/3, D35 10/5, D36 10/6, D37 10/7)을 빠뜨렸다.**
N2 일정을 다시 짜면서 발견해 같은 날 제외 기록을 넣었다.

교훈: 같은 대회가 여러 일정 시리즈(`프로젝트 A-n`, `해커톤 Dn`, `Project Nn`)에 걸쳐
있으므로, 대회 단위로 정리할 때는 **일정명이 아니라 대회명으로 검색해야 한다.**

### 캘린더 정리 (사람 몫)

A 계열은 Google 캘린더 동기화 일정이라 Notion 본문에 제외를 적어도 캘린더 일정과 알림은
그대로 남는다. 아래 날짜를 캘린더에서 직접 지워야 알림이 뜨지 않는다.

| 날짜 | 항목 |
|---|---|
| 9/19 | 원티드 관련 2건 |
| 9/26 | A-4 MapleStory, A-5 AI Solution Makers |
| 9/29 · 10/5 · 10/7 | `프로젝트 A` 중 MapleStory 작업 |
| 10/6 | A-4 MapleStory |

9/21의 `프로젝트 A`는 SustainableFinance 작업이 함께 있으므로 **지우지 말 것.**

## (참고) 결정 전 정리했던 항목

1. **A-4 MapleStory를 현황 문서에 정식 항목으로 올릴지, 그리고 실제 월드 제작 상태가
   어떤지.** 마감까지 19일 남았고 지금 현황 문서에 없다. 가장 먼저 정할 것.
2. **A-5 AI Solution Makers를 일정에서 제외할지.** 실체 미확인이고 예정일이 9/28~30이다.
3. **A-2 Wanted 잔여 일정 4건(9/17·9/18·9/19×2)을 완료 처리할지 제외할지.**
4. **A-4·A-6에 N 코드를 부여할지, A 코드를 그대로 둘지.** N1~N5가 현행 체계이나, A-6은
   이미 "SustainableFinance"라는 이름으로 현황 문서에 있어 코드 부여가 꼭 필요하지는 않다.
5. A 계열 항목은 Google 캘린더 동기화 일정이라, 일정에서 빼려면 캘린더 쪽도 사람이 직접
   정리해야 한다.
