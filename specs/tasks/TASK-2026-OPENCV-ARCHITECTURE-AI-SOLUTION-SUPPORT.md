# TASK-2026-OPENCV-ARCHITECTURE-AI-SOLUTION-SUPPORT: OpenCV 아키텍처 문서·AI Solution Makers 지원 자료

## Goal

OpenProof의 구현 상태를 그대로 반영한 제출용 아키텍처 문서를 만들고, AI Solution Makers 지원에 필요한 자격 재확인과 신청서 본문을 확인 가능한 근거만으로 정리한다.

## Scope

- In scope: 대회 제출용 아키텍처 문서(구성요소·OpenCV 5 사용 지점·판정 순서·증거 계약·AWS 상태·한계), AI Solution Makers 자격 재확인 시도 기록과 신청서 초안, 작업 기록 갱신.
- Out of scope: AWS 리소스 생성·배포, Devpost 등록·제출, AI Solution Makers 실제 지원 폼 제출, 새 대회 기능 구현, 임계값 변경.

## Inputs and evidence

- 일정: `hackathon_daily_plan_2026.ics` 2026-08-30 "OpenCV 아키텍처 작성·AI Solution 지원 자료 정리" (일요일 회피 원칙에 따라 토요일인 2026-08-29에 앞당겨 실행)
- 코드: `competitions/opencv-ai-competition-2026/openproof_pipeline.py`, `openproof_contract.py`, `openproof_lambda.py`, `test_openproof_pipeline.py`
- 계획서: `docs/obsidian-updates/0. 해커톤 지원 계획.md`
- 선행 작업: `TASK-2026-OPENCV-ENVIRONMENT-PIPELINE.md`, `TASK-2026-OPENCV-SCENARIOS-BASELINE.md`

## Acceptance criteria

- [x] 아키텍처 문서의 모든 구성요소가 `IMPLEMENTED` / `PLANNED` / `NOT STARTED` 중 하나로 표시된다.
- [x] OpenCV 5가 각 판정 필드에 실제로 쓰이는 지점이 함수·호출 단위로 기록된다.
- [x] 판정 순서·임계값·증거 이벤트 스키마가 실제 코드와 일치한다.
- [x] AWS 구성요소는 구현된 부분과 미실행 부분이 분리 기록되고, 미실행 사유가 명시된다.
- [x] 문서에 적은 측정값(70/70, B0 오통과 50, 임계값 여유)이 재실행으로 확인된다.
- [x] AI Solution Makers 자격 재확인 결과가 확인 항목별로 기록되고, 미확인 항목은 `UNKNOWN`으로 남는다.
- [x] 신청서 본문 초안이 저장소에서 검증된 값만으로 작성된다.
- [x] `scripts/verify.ps1` passes

## Risk and authority

- Risk level: LOW
- External action required: NO. Devpost 등록·AWS 리소스 생성·AI Solution Makers 폼 제출은 사람 승인이 필요한 별도 외부 행동으로 분리한다.
- Sensitive-data handling: 실제 고객 데이터·CCTV·자격증명을 사용하지 않는다. 지원서의 연락처 등 개인정보는 저장소에 기록하지 않고 폼에만 입력한다.

## Forbidden

- Do not bypass tests or validation.
- Do not access credentials or SECRET data.
- Do not claim an AWS deployment, a submission, or a receipt screen that does not exist.
- Do not fill an unverified competition requirement with an assumption instead of `UNKNOWN`.

## Completion record

- Files changed: `competitions/opencv-ai-competition-2026/ARCHITECTURE.md` (신규), `competitions/ai-solution-makers-2026/APPLICATION_PACKAGE.md` (신규), this task file, `docs/obsidian-updates/프로젝트 A-1 OpenCV AI Competition 2026.md`, `PROJECT_STATUS.md`, `docs/decisions.md`.
- Verification command and result: `openproof_pipeline.py --suite` -> 70 cases, 70/70 expected decision+action, B0 false-sufficient exactly 50, OpenCV `5.0.0`; scenario margins re-measured as S-04 sharpness 4.54–4.88, S-05 coverage 0.398–0.414, S-07 red pixels 435; `scripts/harness_check.ps1` -> passed; `scripts/verify.ps1` -> 166 passed, 1 skipped.
- Evidence produced: 제출용 아키텍처 문서, 재실행된 suite 측정값, AI Solution Makers 자격 재확인 시도 기록과 신청서 초안.
- Remaining risks: AI Solution Makers 공식 출처를 찾지 못해 자격·마감·제출물 요건이 `UNKNOWN`이다. 2026-08-31 지원 일정은 사람이 공식 URL을 제공할 때까지 `BLOCKED`다. AWS 배포는 여전히 미실행이며 대회 필수 요건으로 남아 있다.
- Re-verification (2026-08-29, 후속 세션): suite 재실행으로 70 cases / 70 match / B0 오통과 50 /
  OpenCV `5.0.0`, S-04 sharpness 4.54–4.88, S-05 coverage 0.398–0.414, S-07 red 435를 다시 확인했다.
  `scripts/verify.ps1` -> harness check passed, 166 passed, 1 skipped (52.99초).
  AI Solution Makers 공식 출처는 한국어·영어 재검색 2건을 추가로 시도했으나 여전히 미발견 —
  `BLOCKED` 유지. 시도 기록은 `APPLICATION_PACKAGE.md` 1절 표에 추가했다.
- Confidence: HIGH for the OpenCV architecture record because every claim was re-measured; LOW for AI Solution Makers eligibility because no official source was reachable.
