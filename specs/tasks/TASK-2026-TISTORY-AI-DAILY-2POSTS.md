# TASK-2026-TISTORY-AI-DAILY-2POSTS: 티스토리(AI) 하루 2편 고정

## Goal

티스토리(AI) 채널의 발행 주기를 하루 1편에서 하루 2편으로 고정하고, Q1(1~13주,
기존 91개 제목)에 두 번째 편 91개를 추가해 계획 문서와 Notion 로드맵에 반영한다.

## Scope

- In scope: `docs/content-calendar-tistory-ai.md`(Q1 91개 제목)에 두 번째 편
  91개 추가, `docs/annual-content-roadmap-tistory-ai.md`의 발행 수·Q2~Q4 설계
  원칙 갱신, Notion 로드맵 페이지(`3ddae9408624815ba86dd2433fe9b030`) 업데이트.
- Out of scope: 실제 본문 작성·발행, Q2~Q4 상세 주차 제목 확정(아직 미배정 구간),
  `phi-worker/blog_generator_app/topic_pool.json` 코드 반영.

## Inputs and evidence

- User request: "일주일 동안 작성할 글의 주제를 선정해줄래" → "7개를 추가로 만들어야해
  이건 하루에 2개씩 올라갈거야" → "전체 일정을 하루 2편으로 고정해줘" (2026-09-17).
- Source: `docs/content-calendar-tistory-ai.md`(기존 Q1 91개 제목, W1~W13),
  Notion `🤖 티스토리(AI) 1년 로드맵` 페이지.

## Acceptance criteria

- [x] W1(09-14~09-20) 7개 날짜 각각에 2편 주제가 있다.
- [x] W2~W13(09-21~12-13) 나머지 84개 날짜 각각에도 2편 주제가 있다 — Q1 총
      91편 → 182편.
- [x] 2편 주제가 같은 날 1편의 개념·실습을 반복하지 않고, 다른 주차에 이미
      예정된 세부 주제(few-shot·CoT·temperature·환각·PII·샌드박스 등)를
      앞당겨 다루지 않는다.
- [x] 매주 Day7의 2편은 그 주 용어 셀프 점검 퀴즈로 고정했다.
- [x] `docs/annual-content-roadmap-tistory-ai.md`의 Q1 산출물 수치, Q2 설계
      원칙 문구를 182편/하루 2편 기준으로 갱신했다.
- [x] Notion 로드맵 페이지를 갱신하고 재fetch로 반영을 확인했다.
- [ ] Q2~Q4 상세 주차 제목 확정 시 하루 2편 구조 적용 확인(각 분기 시작 전
      별도 작업).

## Risk and authority

- Risk level: LOW — 계획 문서·Notion 갱신만 수행했으며 실제 발행이나 코드
  변경은 없다.
- Authority: 사용자가 채널 발행 주기 변경을 직접 요청했다.
- Sensitive-data handling: 해당 없음(공개 학습 콘텐츠 주제 목록).

## Completion record

- Status: DONE (2026-09-17, Claude Sonnet).
- W1(7개)은 이전 턴에서 이미 추가했고, 이번 턴에서 W2~W13(84개)을 추가해 Q1
  전체 182개 제목을 완성했다. 각 항목은 `docs/content-calendar-tistory-ai.md`의
  해당 주차 절에 "N-2. (DayN-2편) ..." 형식으로 반영했다.
- `docs/annual-content-roadmap-tistory-ai.md`: 개정 이력 추가, Q1 산출물
  "91편"→"182편", Q2 절에 "182개(1편+2편) 구조로 설계" 문구, 참고 절에 하루
  2편 확정 사실을 반영했다.
- Notion 페이지(`3ddae9408624815ba86dd2433fe9b030`)는 분량상 W1 7개 2편만
  표로 유지하고, W2~W13의 78개는 로컬 문서를 근거로 링크·서술로만 반영했다 —
  재fetch로 본문 갱신을 확인했다.
- 코드 변경이 없어 `scripts/harness_check.ps1`/`scripts/verify.ps1`는
  실행하지 않았다.
- 남은 일: Q2(2026-12-14~) 상세 주차 제목을 확정할 시점에 하루 2편 구조로
  처음부터 설계할 것 — 이번 작업에서는 다루지 않았다. 실제 본문 작성·발행은
  `blog_generator.py` 파이프라인과 매번의 사람 승인이 필요하다.
