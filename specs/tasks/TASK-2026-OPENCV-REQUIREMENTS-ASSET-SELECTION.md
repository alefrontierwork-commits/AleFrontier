# TASK-2026-OPENCV-REQUIREMENTS-ASSET-SELECTION: OpenCV 요구사항 체크리스트·재사용 자산 선정

## Goal

OpenCV AI Competition 2026의 공식 요구사항을 실행 가능한 체크리스트로 고정하고, 현재 저장소에서 안전하게 재사용할 자산과 제외할 자산을 결정한다.

## Scope

- In scope: 공식 공고·규정의 요구사항, 제출 증빙, 자산 재사용 여부, 다음 작업 입력값 기록.
- Out of scope: Devpost 등록, AWS 계정·리소스 생성, 외부 제출, 대회 기능 구현.

## Inputs and evidence

- 공식 공고: `https://opencv26.devpost.com/`
- 공식 규정: `https://opencv26.devpost.com/rules`
- 작업 기록: `docs/obsidian-updates/프로젝트 A-1 OpenCV AI Competition 2026.md`
- Required schemas, tests, or source evidence: 공식 URL의 요구사항과 저장소 파일 경로를 재열어 확인한다.

## Acceptance criteria

- [x] OpenCV 5·AWS·제출물·선택 수상 경로 요구사항이 상태별로 기록됐다.
- [x] 재사용·제외·보류 자산과 근거가 기록됐다.
- [x] 외부 승인 필요 항목, 막힌 항목, 위험, 다음 작업 입력값이 기록됐다.
- [x] `scripts/verify.ps1` passes

## Risk and authority

- Risk level: LOW
- External action required: NO (Devpost 등록 및 AWS 사용은 별도 human approval 필요)
- Sensitive-data handling: 실제 고객 데이터·자격증명·비공개 키를 사용하거나 기록하지 않는다.

## Forbidden

- Do not bypass tests or validation.
- Do not access credentials or SECRET data.
- Do not create cloud resources or submit/register externally.
- Do not reuse product-specific code as OpenCV competition code without a separate compatibility review.

## Completion record

- Files changed: `docs/obsidian-updates/프로젝트 A-1 OpenCV AI Competition 2026.md`, this task file.
- Verification command and result: `powershell -ExecutionPolicy Bypass -File .\\scripts\\harness_check.ps1` passed; `powershell -ExecutionPolicy Bypass -File .\\scripts\\verify.ps1` passed (160 passed, 1 skipped).
- Evidence produced: official requirement checklist and asset decision record.
- Remaining risks: deadline display discrepancy and registration/AWS configuration are not yet independently verified.
- Confidence: HIGH for recorded official requirements; MEDIUM for deadline time until pre-submission verification.

## Follow-up decision record (2026-08-29)

- The selected project direction is OpenProof: an active visual-evidence gate for evacuation-route observations. It evaluates whether visual evidence is sufficient for human review and requests a specific next observation when it is not.
- The first prototype uses only self-generated synthetic scenes and labels, OpenCV 5.0.0 (Apache-2.0), and AWS CDK (Apache-2.0). External images, videos, pre-trained models, and 3D assets are excluded from the initial prototype.
- Market research verified existing evacuation-route inspection products. The claim that competition is very low is `REJECTED`; the next-best-observation workflow remains a `HYPOTHESIS` pending baseline comparison.
- The S-01~07 synthetic scenarios and B0 single-frame baseline were implemented and evaluated in `TASK-2026-OPENCV-SCENARIOS-BASELINE.md`; the next task is to improve the fixed synthetic contract only when a measured failure requires it, or to seek approval for AWS deployment verification.
