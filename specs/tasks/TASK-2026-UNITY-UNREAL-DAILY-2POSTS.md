# TASK-2026-UNITY-UNREAL-DAILY-2POSTS: Unity·Unreal 하루 2편 고정(주제 선정)

## Goal

블로그스팟 한글(Unity·Unreal) 채널의 Q1(1~13주, 기존 91개 제목)에 두 번째 편
91개를 추가해 하루 2편 체제의 주제를 선정한다. 실제 원고 작성은 포함하지 않는다.

## Scope

- In scope: `docs/content-calendar-blogspot-kr-unity-unreal.md`(Q1 91개 제목)에
  두 번째 편 91개 추가, `docs/annual-content-roadmap-blogspot-kr-unity-unreal.md`의
  발행 수·Q2 설계 원칙 갱신, Notion 로드맵 페이지(`3ddae94086248149a911ea8be08e3fa0`)
  업데이트.
- Out of scope: 실제 원고 작성·발행, Q2~Q4 상세 주차 제목 확정(아직 미배정
  구간), `phi-worker/blog_generator_app/topic_pool.json` 코드 반영, Unreal
  Engine 실습 환경 설치 확인.

## Inputs and evidence

- User request: "이것도 하루 2개씩 글을 작성할 수 있도록 주제만 먼저
  선정해줄래" (2026-09-17), 티스토리(AI) 채널의 하루 2편 고정 선례를 그대로
  적용하라는 취지.
- Source: `docs/content-calendar-blogspot-kr-unity-unreal.md`(기존 Q1 91개
  제목, W1~W13, 홀수 주 Unity/짝수 주 Unreal), Notion
  `🎮 Unity·Unreal 1년 로드맵` 페이지.

## Acceptance criteria

- [x] Unity 주(W1,3,5,7,9,11,13) 각 49개 날짜에 2편 주제가 있다.
- [x] Unreal 주(W2,4,6,8,10,12) 각 42개 날짜에 2편 주제가 있다 — Q1 총
      91편 → 182편.
- [x] 2편 주제가 같은 날 1편의 개념·실습을 반복하지 않고, 엔진을 섞지
      않는다(Unity 주는 Unity만, Unreal 주는 Unreal만).
- [x] 매주 Day7의 2편은 그 주 배운 내용 셀프 체크로 고정했다.
- [x] "실제로 실행/재생해서 확인한 부분"과 "설계만 하고 미실행인 부분"을
      구분하는 채널 원칙 문구를 2편에도 명시했다.
- [x] `docs/annual-content-roadmap-blogspot-kr-unity-unreal.md`의 Q1 산출물
      수치, Q2 설계 원칙 문구를 182편/하루 2편 기준으로 갱신했다.
- [x] Notion 로드맵 페이지를 갱신하고 재fetch로 반영을 확인했다.
- [ ] Q2~Q4 상세 주차 제목 확정 시 하루 2편 구조 적용 확인(각 분기 시작 전
      별도 작업).

## Risk and authority

- Risk level: LOW — 계획 문서·Notion 갱신만 수행했으며 실제 발행이나 코드
  변경, 엔진 실습은 없다.
- Authority: 사용자가 채널 발행 주기 변경을 직접 요청했다(티스토리 채널
  선례와 동일 적용).
- Sensitive-data handling: 해당 없음(공개 학습 콘텐츠 주제 목록).

## Completion record

- Status: DONE (2026-09-17, Claude Sonnet).
- Unity 주 7개(W1,3,5,7,9,11,13) × 7일 = 49개, Unreal 주 6개(W2,4,6,8,10,12) ×
  7일 = 42개, 총 91개 2편 주제를 추가해 Q1 182개 제목을 완성했다. 각 항목은
  `docs/content-calendar-blogspot-kr-unity-unreal.md`의 해당 주차 절에
  "N-2. (DayN-2편) ..." 형식으로 반영했다.
- `docs/annual-content-roadmap-blogspot-kr-unity-unreal.md`: 개정 이력 추가,
  Q1 산출물 "91편"→"182편", Q2 절에 "182개(1편+2편) 구조로 설계" 문구, 참고
  절에 하루 2편 확정 사실을 반영했다.
- Notion 페이지(`3ddae94086248149a911ea8be08e3fa0`)는 Q1 산출물 수치를
  182편으로 갱신하고, 분량상 W1 7개 2편만 표로 남겼다 — 재fetch로 본문 갱신을
  확인했다.
- 코드 변경이 없어 `scripts/harness_check.ps1`/`scripts/verify.ps1`는
  실행하지 않았다.
- 남은 일: Q2(2026-12-14~) 상세 주차 제목을 확정할 시점에 하루 2편 구조로
  처음부터 설계할 것. 실제 원고 작성은 사람이 주제 하나씩 요청할 때 진행한다
  (예: "Unity Hub 설치와 프로젝트 생성에 대한 글을 작성해줄래").

## Day1-1편 원고 작성 (2026-09-17, Claude Sonnet)

- 사용자가 새 Notion 페이지(`3deae94086248074beccf4f35ab19eb0`, "...Day 1/A")에
  W1 Day1 1편 제목("Unity Hub 설치와 프로젝트 생성 — 2026년 최신 버전 기준")을
  직접 추가해두고 이를 근거로 원고 작성을 요청했다.
- `tone_guide.py`의 블로그스팟 특화 규칙(결론 먼저 제시, 섹션 요약, 영문 병기,
  FAQ Schema형 Q&A, 구독 유도+영문 태그)과 고정 구조(서론/본문1개념 4개/본문2
  실습 STEP 5개/FAQ 3개/결론)를 따랐다. 본문(FAQ 제외) 2,905자.
- 채널 원칙("실제로 실행/재생해서 확인한 부분"과 "설계만 하고 미실행인 부분"
  구분)에 따라, 이 세션에서 Unity Hub를 실제로 설치·실행하지 않았다는 점과
  라이선스 매출 기준선 등 확인 불가능한 수치를 단정하지 않았다는 점을 페이지
  하단 검증 메모에 명시했다.
- `replace_content`로 저장 후 재fetch로 본문 일치를 확인했다:
  `https://app.notion.com/p/3deae94086248074beccf4f35ab19eb0?pvs=204`.
- 코드 변경이 없어 `scripts/harness_check.ps1`/`scripts/verify.ps1`는
  실행하지 않았다. 실제 블로그스팟 발행 전 사람 승인 필요.
