# TASK-2026-OPENCV-ENVIRONMENT-PIPELINE: OpenCV 5·AWS 개발환경과 최소 파이프라인 검증

## Goal

OpenProof의 합성 대피 동선 입력을 OpenCV 5로 분석하고 AWS Lambda 호환 결과 계약으로 전달하는 최소 파이프라인을 로컬에서 재현 가능하게 검증한다.

## Scope

- In scope: OpenCV 5 고정, 자체 생성 합성 프레임, Lambda 호환 handler, 성공·실패 경로 테스트와 기록.
- Out of scope: AWS 계정·CDK 부트스트랩·리소스 생성·배포, Devpost 등록·제출, 실제 고객 또는 CCTV 데이터.

## Inputs and evidence

- 공식 공고: https://opencv26.devpost.com/
- OpenCV Python package: https://pypi.org/project/opencv-python-headless/5.0.0.93/
- Code: `competitions/opencv-ai-competition-2026/`
- Required evidence: OpenCV 5 import, route-marker/blank-frame 결과, Lambda contract rejection.

## Acceptance criteria

- [x] `opencv-python-headless==5.0.0.93`로 OpenCV 5.0.0 import를 검증한다.
- [x] 합성 route marker가 `EVIDENCE_SUFFICIENT` 결과와 Lambda-compatible 응답을 만든다.
- [x] blank frame과 잘못된 event가 안전하게 `REOBSERVE` 또는 예외로 처리된다.
- [x] `scripts/verify.ps1` passes with the OpenProof tests included (166 passed, 1 skipped).

## Risk and authority

- Risk level: LOW
- External action required: NO. AWS 리소스 생성·비용 발생·외부 배포는 사람 승인 필요.
- Sensitive-data handling: 프레임은 코드가 생성하며 실제 고객·CCTV·자격증명은 사용하지 않는다.

## Completion record

- Files changed: `competitions/opencv-ai-competition-2026/`, `scripts/verify.ps1`, this task file, `TASK-2026-OPENCV-SCENARIOS-BASELINE.md`, and the A-1 work record.
- Verification command and result: `python -m pytest -q competitions/opencv-ai-competition-2026/test_openproof_pipeline.py -p no:cacheprovider` -> 5 passed; `powershell -NoProfile -ExecutionPolicy Bypass -File .\\scripts\\harness_check.ps1` -> passed; `powershell -NoProfile -ExecutionPolicy Bypass -File .\\scripts\\verify.ps1` -> 166 passed, 1 skipped (31.08s), including the OpenProof test file.
- Evidence produced: OpenCV/Lambda local handoff JSON, 70-case suite, five unit tests, and standard verification output.
- Remaining risks: AWS 환경에서 아직 실행하지 않았고 Lambda deployment package 크기·운영 권한은 미검증.
- Confidence: HIGH for local environment and contract behavior; LOW for AWS deployment because it is intentionally unexecuted.
