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
- `skills/resume-ref-add/SKILL.md`: verified resume references and portfolio links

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

The script writes each event to both `docs/obsidian-updates/WORK_EVENT_LOG.md` and the live Obsidian
vault daily folder (`Obsidian Vault\AleFrontier\자동 커밋 기록\YYYY-MM-DD\WORK_EVENT_LOG.md`; override with env
`ALEFRONTIER_VAULT_LOG_DIR`). A vault failure only warns; the repo log is kept. Calls with `-VaultPath` write
only to that path. Before an hourly commit, run `scripts/mirror_status_to_obsidian.ps1` (copies the newest
PROJECT_STATUS section there, verified by read-back); if it exits non-zero, do not commit or push.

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

## 블로그 글 수정·검수 (사용자 요청, 2026-09-17)

- **워드프레스 우선 규칙 (사용자 명시, 2026-09-19): 워드프레스는 제품 설계 글이다.**
  판매용 포트폴리오 연재로서 문제 정의 → 설계 이유와 선택 → 실제 구현 → 검증 근거와 범위 → 한계를 설명한다.
  기존 Day 2 글을 문체·설명 밀도·한영 병렬 형식의 기준으로 삼는다:
  https://app.notion.com/p/3deae9408624800fac97c9c231c784f1
  차분한 설명체("~합니다")를 유지하고, 일반 초보자 튜토리얼이나 상품 사용 설명서로 바꾸지 않는다.
  아래 생성기 기본 규칙보다 이 워드프레스 규칙이 우선한다. 실습 1개·Q&A 3개·클릭 단계·구독 문구를
  형식 충족만을 위해 강제로 삽입하지 않는다. 설계를 설명하는 데 필요한 예시와 검증 결과를 사용한다.
  한영 병렬은 한국어 문단 바로 아래에 의미가 대응하는 영어 문단을 둔다. 한국어 2,000자 제한 때문에
  설계 설명을 축약하지 않으며, 번역 요청만으로 구조·논지·설명 밀도를 변경하지 않는다.
  실제 구현과 미구현 기능, 수식·코드 검토와 실행 검증, 로컬 테스트와 실제 앱 검증을 구분한다.
- 앞으로 블로그 글 수정이나 검수를 요청받으면 기존 생성기의 규칙을 기본 기준으로 적용한다.
  작업 전에 `phi-worker/blog_generator_app/tone_guide.py`의 공통·플랫폼·언어 규칙과
  `get_revise_prompt`, `get_quality_check_prompt`, `content_strategy.py`의 난이도 규칙,
  `rule_checks.py`를 읽는다. 경로는 모두 같은 `blog_generator_app` 폴더 기준이다.
- 플랫폼·언어·난이도는 원문과 요청 맥락을 우선 따른다. 사용자가 이번 작업에서 명시한
  수정 범위·형식이 생성기 기본값보다 우선한다. 검수만 요청하면 원문을 덮어쓰지 않는다.
- 기본 구조는 서론 → 본문1(개념) → 본문2(실습 정확히 1개) → Q&A(정확히 3개) → 결론.
  개념 3~5개, 개념당 4~6문장, 실습 5단계 이상, Q&A 답변당 5줄 이상을 확인한다.
  한국어는 Q&A 제외 1,500자 이상, 한영 병렬은 한국어 본문 2,000자 이하와 블록별 번역,
  영어는 별도 분량 제한 없이 의미와 구조를 유지하는 원문 규칙을 적용한다.
- 편안한 존댓말, 짧고 명확한 문장, 금지 서두·마무리, 플랫폼별 SEO·메타·태그 규칙을
  확인한다. UI 경로는 방향과 `[메뉴] → [옵션]`, 클릭 순서는 ①②③으로 명시한다.
  실습에는 오류 재현·원인·해결을 담고, 중급 이상은 입력·출력·검증 기준·재사용 산출물을 포함한다.
- 수정은 `get_revise_prompt`처럼 문제 부분을 중심으로 하고 잘 작성된 부분은 유지한다.
  검수는 주제 일치도·난이도·자연스러움·실습 완성도·플랫폼 적합도를 확인한다.
  가능한 규칙 검사는 실제로 실행하고, 자동 검사에 없는 항목은 별도로 확인한다.
  검사 통과만으로 사실성이나 모든 작성 규칙 충족을 단정하지 않는다.
- 생성기에 고정된 연도 문구를 사실 검증 없이 덮어씌우지 않는다. 최신 버전·UI·가격은
  공식 자료로 확인하고 실제 역사적 날짜는 보존한다. 실행하지 않은 예제를 실행했다고 쓰지 않는다.

## 작업 방식 원칙

### 창작 시리즈 분기 규칙

- 창작 시리즈는 전개 2부터 각 분기점을 5지선다로 구성하고, 사용자가 별도 변경을 요청하지 않는 한 이 규칙을 다른 시리즈에도 적용한다. 이미 작성된 전개 1의 분기에는 소급 적용하지 않는다. (사용자 명시 요청, 2026-10-22)

### Blogspot 기록 필수 항목 (사용자 요청, 2026-09-19)

- Blogspot 글을 작성하거나 Notion·로컬 문서에 기록할 때 본문과 함께 `메타 설명 / Meta description`과 `라벨 / Labels`를 반드시 포함한다.
- 메타 설명은 글의 핵심 내용과 독자 이점을 담은 자연스러운 문장으로 공백 포함 150자 이내로 작성한다. 라벨은 관련 주제를 쉼표로 구분해 Blogger에 옮기기 쉽게 제공하며, 본문 해시태그로 대체하지 않는다.
- 메타 설명과 라벨은 본문과 구분된 게시 설정 영역에 명시한다. 영문 블로그용 값은 영어로 제공하고, 한영 병렬 기록에는 한국어 설명도 함께 제공한다. 저장 후 두 필드의 존재와 실제 내용을 확인한다.

- 블로그 글 검수 결과에는 메타 문장(메타 설명)과 키워드 목록을 반드시 명시한다. 원고에 없으면 작성해서 포함한다.
- 코드에 로직·엣지케이스가 있으면(파싱, 계산 등) 정확도가 최우선 — 임시방편으로 대충 만들지
  말 것. 이전에 Qwen이 만든 날짜 파싱 함수가 죽은 코드/깨진 로직으로 실패한 사례가 있음.
  Codex가 만든 버전은 실제 테스트 8/8 통과로 검증됨 — 그 수준을 유지할 것.
- 합성 샘플 데이터를 만들 때는 실제 고객 데이터를 쓰지 않는다. UCI 데이터셋 등 공개
  데이터셋은 "패턴 참고용"으로만 쓰고, 그 데이터 자체를 재배포하지 않는다(라이선스 문제).
- 이모지·불필요한 주석 없이 전문적인 산출물로 만들 것 (판매용 상품이므로).
