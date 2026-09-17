# TASK-2026-WORDPRESS-BILINGUAL-WEEKLY-DRAFTS: 워드프레스 한·영 주간 원고

## Goal

워드프레스 판매용 포트폴리오 채널을 위해 7일간 하루 2편, 총 14편의 한글·영문 상하 병렬 원고를 작성하고, 사용자가 제공한 Notion 계획 페이지 아래에 검토용 초안으로 저장한다.

## Scope

- In scope: 현재 완성된 4개 상품과 AleFrontier의 제품 방향을 근거로 한 14편의 교육·설명형 원고, 각 원고의 한국어 원문과 그 아래 영어 병렬본, 사실·범위 검수, Notion 초안 저장.
- Out of scope: 워드프레스 실제 발행, 가격·패키지 확정, 판매·성능 효과 주장, 고객 데이터 처리, 외부 모델 Claude 검토.

## Inputs and evidence

- Source pages: 사용자 제공 Notion 3개월 플랜과 `docs/content-calendar-wordpress.md`.
- Product evidence: `products/01-data-cleaning-toolkit/PRODUCT_SCOPE.md`, 각 제품의 `LISTING.md` 또는 `QUICK_START.md`.
- Required evidence: 로컬 Gemma 초안, 로컬 Qwen 범위·모순 검토, 사실 대조, Notion 저장 확인, 저장소 공통 검증 성공 결과.

## Acceptance criteria

- [x] 7일 × 2편, 총 14편의 초안이 있다.
- [x] 매 글은 한국어 본문 뒤에 같은 의미의 영어 본문이 바로 이어진다.
- [x] 제품 기능·제한은 근거 문서와 일치하며, 판매 전 효과·가격·후기를 단정하지 않는다.
- [x] 실제 외부 발행이 아닌 Notion 검토용 초안으로만 저장된다.
- [ ] `scripts/harness_check.ps1`와 `scripts/verify.ps1`가 통과한다.

## Risk and authority

- Risk level: MEDIUM.
- Authority: 사용자가 제공한 Notion 페이지 아래에 검토용 원고를 저장할 수 있다. 실제 워드프레스 발행은 별도 사람 승인이 필요하다.
- Sensitive-data handling: 공개 제품 문서와 합성 예시만 사용한다. 비밀정보, 자격 증명, 개인식별정보, 원본 고객 데이터는 모델 프롬프트와 Notion 원고에 넣지 않는다.

## Completion record

- Status: PENDING_HUMAN_REVIEW — 원고와 Notion 저장 검증은 완료했으나 저장소 공통 검증이 이 머신의 Tcl/Tk 설치 누락으로 실패했다.
- Stage 1 (Gemma4): 로컬 주제 초안을 생성했다. 일부 과장·범위 이탈 후보는 채택하지 않았다.
- Stage 2 (Qwen3.5): 로컬 범위 검토가 PASS 대신 과도한 위험 표현 목록을 반환했다. 해당 우려 중 제품 사실과 일치하는 표현만 반영해, 실시간·예측·성과 보장 표현을 제거했다.
- Stage 3 (Claude): 미실행. 외부 모델로 보내는 검토 패킷에 대한 사람 승인이 없다.
- Stage 4 (Codex): 제품 범위 문서와 대조해 14편을 작성하고 Notion 하위 페이지로 저장했다. Notion fetch로 부모·제목·14개 한·영 쌍을 확인했다.
- Final technical review (Codex): 원고가 가격·후기·판매·성능 주장, 통합·예측·무인 실행 주장을 피하고 각 제품의 명시적 제외 범위를 반영함을 독립 대조했다.
- Files changed: `specs/tasks/TASK-2026-WORDPRESS-BILINGUAL-WEEKLY-DRAFTS.md`.
- External draft evidence: `https://app.notion.com/p/3deae940862481febc62c09398bb84e3?pvs=204`.
- Verification: `scripts/harness_check.ps1` exit 0. `scripts/verify.ps1` exit 1 after 236 passed: unrelated Studio GUI test failed because Python could not find Tcl/Tk `init.tcl`.
- Remaining risk: do not publish the drafts until a person approves each article and the shared verification failure is resolved or explicitly accepted.
