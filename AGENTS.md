# AleFrontier — Codex 작업 지침

## Harness map

This file is the entry point, not a full operating manual. Read only the
documents needed for the task:

- `PROJECT_STATUS.md`: current business and implementation status
- `docs/architecture.md`: active Harness architecture and component ownership
- `docs/security.md`: evidence, approval, and data-handling boundaries
- `docs/runbook.md`: task lifecycle and verification commands
- `docs/decisions.md`: active decisions and retired designs
- `docs/harness-roadmap.md`: verification order and autonomy milestones
- `specs/tasks/`: task-specific goals and acceptance criteria

For any code or operational change, use the smallest safe change, run
`scripts/harness_check.ps1` followed by `scripts/verify.ps1`, and report the commands and results. A failed or skipped
verification is never a completed task. Do not treat a model response as
evidence. High-risk or external actions always require explicit human approval.

## Obsidian event record

Record observable work events with `scripts/log_obsidian_event.ps1`; this is
not a task-completion declaration. After each saved modification, log
`MODIFIED` with its artifact path. After an external upload attempt, log
`UPLOAD_ATTEMPTED`; log `UPLOADED` only after recording a receipt, URL, or
other success evidence. After every verification command, log `VERIFIED` or
`VERIFY_FAILED` with the actual result. Do not enter customer data,
credentials, or private contact details in an event record.

## 사업 맥락

1인 사업. 11월은 Fiverr 등 10개 채널에 **제품형 Gig**(한 번 만들어 반복 판매하는 다운로드
템플릿) 판매 테스트 기간. 12월부터 B2B 제안서 아웃바운드(서비스형) 시작. 상세 배경은
`PROJECT_STATUS.md` 참고.

## 생산 파이프라인에서 Codex의 역할

**Codex가 실제 제작 대부분을 맡는다.** Qwen(로컬)은 대량·저정밀 콘텐츠 보조, Claude는
최종 검수만 (토큰 비용 최소화가 목적 — Codex는 구독제라 여기서 만드는 게 제일 쌈).

작업 결과는 **반드시 실행 가능한 검증**을 동반해야 한다 (테스트 통과, 재계산 통과 등).
Claude의 최종 검수는 "코드를 다시 읽는" 게 아니라 "그 검증을 실행해서 확인하는" 방식이다.

## 지금까지 결정된 것

- **1번 상품**: `products/01-data-cleaning-toolkit/` — Excel/CSV 데이터 클렌징 Google
  Sheets 템플릿. `data_cleaning_toolkit.xlsx`(워크북), `cleaning_script.gs`(Apps Script),
  `LISTING.md`(Gig 리스팅 카피) 참고.
- **가격 포지셔닝**: 제목·키워드는 범용("Excel/CSV Data Cleaning")으로 노출을 넓게 잡고,
  니치(이커머스 특화)는 Premium 티어에서만 차별화. 처음부터 니치로 좁히면 리뷰 0개 상태에서
  검색량 자체가 부족해짐.
- **참고 데이터**: UCI Online Retail 실데이터(54만 행)를 확보해 결측·중복·취소 패턴을
  검증함 — 결측 CustomerID 비율이 실제로는 약 25%로 예상보다 높음. 새 상품의 합성 데이터를
  만들 때 이 비율을 참고할 것.
- **제품 우선순위**: ① 데이터 클렌징 템플릿 ② 예산/지출 관리 시트 ③ 이커머스 주문·재고
  통합 대시보드 ④ AI 자동화 스타터 팩. 게임 스튜디오 리서치 템플릿은 제외한다.

## 작업 방식 원칙

- 블로그 글 검수 결과에는 메타 문장(메타 설명)과 키워드 목록을 반드시 명시한다. 원고에 없으면 작성해서 포함한다.
- 코드에 로직·엣지케이스가 있으면(파싱, 계산 등) 정확도가 최우선 — 임시방편으로 대충 만들지
  말 것. 이전에 Qwen이 만든 날짜 파싱 함수가 죽은 코드/깨진 로직으로 실패한 사례가 있음.
  Codex가 만든 버전은 실제 테스트 8/8 통과로 검증됨 — 그 수준을 유지할 것.
- 합성 샘플 데이터를 만들 때는 실제 고객 데이터를 쓰지 않는다. UCI 데이터셋 등 공개
  데이터셋은 "패턴 참고용"으로만 쓰고, 그 데이터 자체를 재배포하지 않는다(라이선스 문제).
- 이모지·불필요한 주석 없이 전문적인 산출물로 만들 것 (판매용 상품이므로).
