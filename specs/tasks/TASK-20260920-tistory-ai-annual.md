# TASK-20260920: 티스토리 AI 연간 로드맵 상세화

## Goal

2026-09-14부터 2027-09-13까지 하루 2편, 365일 730편의 연재 계획을 기존 Notion 페이지에 연결한다. 본문 작성 범위는 사용자 확인 중이다.

## Scope

- 기존 Q1 182편과 주간 프로젝트 흐름 보존.
- Q2~Q4 프로젝트, 일별 제목, 작성 방향, 검증 기준 상세화.
- 52주 364일에 Day365 2편을 추가한다.
- 실제 발행 및 미래 실험 결과 작성은 제외한다.

## Inputs and evidence

- Notion 3ddae9408624815ba86dd2433fe9b030
- docs/content-calendar-tistory-ai.md
- docs/annual-content-roadmap-tistory-ai.md
- phi-worker/blog_generator_app/tone_guide.py, content_strategy.py, rule_checks.py

## Acceptance criteria

- [x] 날짜 365개, 하루 2편, 고유 ID 730개.
- [x] Q1 제목 182개 원문 보존 및 교정 필요 사항 별도 기록.
- [x] 주차별 산출물 및 검증 기준 존재.
- [x] Notion 저장 후 재조회 확인.
- [ ] scripts/harness_check.ps1 및 scripts/verify.ps1 통과.

## Risk and authority

- Risk level: LOW
- External action required: YES. 사용자가 지정 Notion 페이지에 작성하도록 명시적으로 요청함.
- Sensitive-data handling: 공개용 학습 기획만 사용.

## Forbidden

- 실행하지 않은 실험의 결과를 꾸며내지 않는다.
- 기존 원고 하위 페이지를 삭제하지 않는다.
- 관련 없는 변경을 덮어쓰지 않는다.

## Completion record

- 로컬 산출물: docs/tistory-ai-annual-20260920/ 및 연간 로드맵의 상세 계획 연결.
- Notion: 원본 페이지에 상세 로드맵·13개 기획 하위 페이지 연결. 각 페이지 재조회로 730개 글 ID를 순서까지 대조했다. 기존 원고 하위 페이지 2개 보존.
- 구조 검증: build_plan.py 통과, 365일·730편·고유 제목 730개·Q1 182개 보존·분기별 182/182/182/184편.
- scripts/harness_check.ps1: 통과, 필수 산출물과 정책 링크 10개 확인.
- scripts/verify.ps1: 실패. 별도 상품 delivery ZIP contains a stale copy of data_cleaning_toolkit.xlsx. 선행 JS 테스트 32개 통과. 이후 전체 테스트 미실행.
- 전체 검증 실패로 작업 완료 선언하지 않음. 무관한 상품 파일을 수정하지 않음.
- 본문 생성 수: 0. 730편 본문까지 필요한지 질문한 상태이며, 저장한 내용은 제목·개요·실습 방향·확인 기준이다.
- 근거: docs/tistory-ai-annual-20260920/validation.json 및 notion-receipts.json.
- Confidence: 구조·저장 확인 HIGH, 본문 품질은 평가 대상 없음.
