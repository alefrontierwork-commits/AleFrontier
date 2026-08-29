# TASK-2026-OPENCV-SCENARIOS-BASELINE: S-01~07·B0 합성 평가

## Goal

고정 시드 합성 장면 70개에서 B0 edge-only 기준선과 OpenProof 증거 게이트를 비교하고, 각 증거 공백에 맞는 다음 행동을 검증한다.

## Scope

- In scope: S-01~07 생성, B0, OpenCV feature 측정, Lambda event validation, local test gate.
- Out of scope: 실제 안전 인증·CCTV·고객 데이터, AWS 배포, 일반화 성능 주장.

## Acceptance criteria

- [x] 7개 scenario × 10 fixed variants = 70 cases are generated in code.
- [x] OpenProof decisions and next actions match the fixed synthetic expectations.
- [x] B0 false-sufficient count is fixed at 50 for this contract.
- [x] All 70 evidence events pass Lambda; Lambda rejects missing, wrong-type, unknown, and mismatched decision/action events.
- [x] Grayscale input is rejected because it cannot preserve the required risk channel.
- [x] `scripts/verify.ps1` passes with the OpenProof tests included (166 passed, 1 skipped).

## Risk and authority

- Risk level: LOW
- External action required: NO
- Sensitive-data handling: 코드 생성 합성 장면만 사용한다.

## Completion record

- Files changed: `openproof_pipeline.py`, `openproof_contract.py`, `openproof_lambda.py`, `test_openproof_pipeline.py`, `README.md`, `LICENSE`, `.python-version`, `requirements.txt`, and `scripts/verify.ps1`.
- Verification command and result: `python -m pytest -q test_openproof_pipeline.py -p no:cacheprovider` -> 5 passed; `python openproof_pipeline.py --suite --output .test-tmp/opencv-a1/suite.json` -> 70 cases, expected decision/action pairs 70/70, all 70 Lambda events accepted, B0 false-sufficient cases exactly 50; `scripts/harness_check.ps1` -> passed; `scripts/verify.ps1` -> 166 passed, 1 skipped (37.41s).
- Evidence produced: suite JSON, unit tests, standard verification output, and scenario contract in `README.md`.
- Remaining risks: synthetic contract demonstrates regression behavior only; it does not establish real-world safety performance.
- Confidence: HIGH for fixed synthetic regression behavior; LOW for real-world safety performance and AWS deployment, which were not attempted.
