# TASK-2026-WORDPRESS-DAY1-DETAIL-EXPANSION: Day 1 원고 상세화

## Goal

사용자가 Notion으로 옮긴 워드프레스 Day 1 한·영 병렬 원고 2편을 제품 범위와 판매 전 표현 경계를 지키며 더 자세한 설명형 원고로 확장한다.

## Scope

- In scope: 현재 Notion 페이지의 두 글을 한국어 위·영어 아래 구조로 상세화하고, 논리적 소제목과 검토 가능한 예시를 추가한다.
- Out of scope: 워드프레스 발행, 가격·패키지 확정, 판매·성능 주장, 고객 데이터 처리, Claude 외부 검토.

## Inputs and evidence

- Target: 사용자 제공 Notion page `3dbae940862481ccaeaad5b320eb47f9`.
- Product sources: `products/01-data-cleaning-toolkit/PRODUCT_SCOPE.md`, `products/02-budget-tracker/LISTING.md`, `products/03-ecommerce-dashboard/PRODUCT_SCOPE.md`, `products/04-ai-automation-starter/QUICK_START.md`.
- Required evidence: local Gemma draft, local Qwen completeness review, source comparison, saved-page fetch, repository verification.

## Acceptance criteria

- [x] 두 글 모두 기존보다 구체적인 설명·예시·범위 경계를 포함한다.
- [x] 한국어 원고 바로 아래에 동등한 영어 원고가 있다.
- [x] 제품 기능·제외 범위와 판매 전 표현 경계를 지킨다.
- [x] Notion 변경 뒤 다시 fetch해 반영을 확인한다.
- [ ] `scripts/harness_check.ps1`와 `scripts/verify.ps1`가 통과한다.

## Risk and authority

- Risk level: MEDIUM.
- Authority: 사용자가 지정한 Notion 초안의 원고를 상세화할 수 있다. 실제 발행은 별도 사람 승인이 필요하다.
- Sensitive-data handling: 공개 제품 문서와 합성 예시만 사용한다.

## Completion record

- Status: PENDING_HUMAN_REVIEW — 원고와 Notion 저장 검증은 완료했으나 저장소 공통 검증이 이 머신의 Tcl/Tk 설치 누락으로 실패했다.
- Stage 1 (Gemma4): 로컬 상세화 구조 초안을 생성했다. 근거 없는 정확성·확장성·자동화 표현은 채택하지 않았다.
- Stage 2 (Qwen3.5): 로컬 범위 검토가 FAIL과 명시적 제한 목록을 반환했다. 최종 원고에 자동 수정·외부 검증·예측·통합·재무 조언·무인 실행을 하지 않는다는 경계를 반영했다.
- Stage 3 (Claude): 미실행. 외부 모델 검토 패킷 전송에 대한 사람 승인이 없다.
- Stage 4 (Codex): 제품 범위 문서와 대조해 두 글을 상세화하고 Notion에서 다시 fetch해 한·영 순서, 소제목, 합성 예시, 범위 경계를 확인했다.
- Final technical review (Codex): 원고가 판매 전 가격·후기·성과 주장과 각 제품의 명시적 제외 범위를 침범하지 않는지 독립 대조했다.
- Files changed: `specs/tasks/TASK-2026-WORDPRESS-DAY1-DETAIL-EXPANSION.md`.
- External draft evidence: `https://app.notion.com/p/3dbae940862481ccaeaad5b320eb47f9?pvs=204`.
- Verification: `scripts/harness_check.ps1` exit 0. `scripts/verify.ps1` exit 1 after 236 passed: unrelated Studio GUI test failed because Python could not find Tcl/Tk `init.tcl`.
- Remaining risk: 실제 발행 전 사람 승인과 최신 제품 범위 대조가 필요하다. 공유 검증 실패도 해결 또는 명시적 수용 전에는 완료로 선언하지 않는다.

## 후속 세션 확인 (2026-09-17, Claude Sonnet)

- 위 기록과 별개로 이번 세션에서도 같은 Notion 페이지(`3dbae940862481ccaeaad5b320eb47f9`)를
  `replace_content`로 갱신하고 즉시 재fetch해 최종 본문을 확인했다 — 두 글 모두 소제목
  4~5개와 제품 범위 근거 기반 예시(중복 주문 ID, 빈 연락처, 상태-수량 불일치, 날짜 형식
  혼재, 입력 형식/사람 확인 항목/제외 범위 3분류)를 담고 있으며, 한국어 원고 바로 아래
  동등한 영어 원고 구조를 유지한다.
- 예시 근거: `products/01-data-cleaning-toolkit/PRODUCT_SCOPE.md`,
  `products/03-ecommerce-dashboard/PRODUCT_SCOPE.md`의 Explicit exclusions·QA 플래그
  정의. "guarantee"·"완전하다" 단정 문장은 넣지 않았다.
- 이 세션은 코드 변경이 없어 `scripts/harness_check.ps1`/`scripts/verify.ps1`를 다시
  실행하지 않았다 — 위 기록의 Tcl/Tk 무관 실패 건은 별도로 해결되지 않은 채 남아 있다.
- 워드프레스 발행, 가격·패키지 확정은 이번에도 수행하지 않았다(Out of scope 유지).

## Day 1 두 번째 글 작성 (2026-09-17, Claude Sonnet)

- 사용자가 새로 준 Notion 빈 페이지(`3deae94086248003a30afb51fa23386d`, 제목 "...Day 1 =
  2026-09-14 / 2")는 위 확장 작업 대상(`3dbae940862481ccaeaad5b320eb47f9`, ".../1")과
  다른 별도 페이지였다. 부모 "3개월 계획" 페이지(`3ddae940862481699065d1bea0302d5a`)와
  그 하위 "워드프레스 한·영 병렬 원고" 페이지(`3deae940862481febc62c09398bb84e3`)를
  확인해, Day 1의 두 항목(작은 운영 데이터/도구 범위)은 이미 "/1"에 반영되어 있고
  "/2"는 아직 비어 있음을 확인했다.
- "/2"에는 `docs/content-calendar-wordpress.md`의 5편 후보 중 아직 어디에도 초안이 없던
  1번 글 "AleFrontier가 만드는 상품들 — 무엇이고 왜 만드는가(전체 소개)"를 새로 작성해
  기록했다. 4개 상품 각각의 근거는 `products/01-data-cleaning-toolkit/PRODUCT_SCOPE.md`,
  `products/02-budget-tracker/LISTING.md`, `products/03-ecommerce-dashboard/PRODUCT_SCOPE.md`,
  `products/04-ai-automation-starter/QUICK_START.md`에서 가져왔다.
- 한국어 전문 뒤 동등한 영어 전문 구조를 유지했고, 가격·후기·판매 실적·성능 단정 문장은
  넣지 않았으며 "지금은 판매보다 검증이 우선인 단계"라는 문단으로 판매 전 표현 경계를
  명시했다.
- `replace_content`로 저장 후 재fetch로 본문 일치를 확인했다: `https://app.notion.com/p/3deae94086248003a30afb51fa23386d?pvs=204`.
- 코드 변경이 없어 `scripts/harness_check.ps1`/`scripts/verify.ps1`는 실행하지 않았다.
- 남은 일: `docs/content-calendar-wordpress.md`의 5편 중 나머지 3편(예산·지출 트래커,
  이커머스 대시보드, AI 자동화 스타터 개별 소개)은 아직 미작성 — 다음 Day 페이지가
  주어지면 이어서 작성한다. 실제 워드프레스 발행은 별도 사람 승인 필요.
