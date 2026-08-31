# TASK-2026-LINE-FINTECH-RISK-PORTFOLIO: LINE형 핀테크 리스크 예측 사례

## Goal

공개 시뮬레이션 거래 데이터를 이용해, LINE Financial 지원용 데이터 사이언스
포트폴리오 사례의 재현 가능한 분석 근거와 문서 초안을 만든다.

## Scope

- In scope: 데이터 출처·한계 문서화, 시간 기준 분할, 베이스라인과 트리 모델 비교,
  불균형 분류 지표 및 오류 검토, Canva 사례에 넣을 요약.
- Out of scope: 실제 고객 데이터, 신용 승인·한도 결정, 모델 서빙, 온라인 실험,
  실시간 파이프라인.

## Inputs and evidence

- 공개 데이터: Fraud Detection Handbook `simulated-data-transformed` 저장소,
  commit `6e3ca5849b4681430388056d3f1dcfb41d4e8269`.
- 데이터는 로컬 분석에만 사용하고 저장소에 재배포하지 않는다.
- 근거: `portfolio/line-fintech-risk-prototype/`의 분석 코드, 결과 JSON, 사례 초안.

## Acceptance criteria

- [ ] 공개 시뮬레이션 데이터라는 범위와 한계를 사례에 명시한다.
- [ ] 예측 시점, 레이블 지연, 시간 기준 검증 분할을 코드와 문서에서 일치시킨다.
- [ ] `TX_FRAUD_SCENARIO`와 식별자를 모델 입력에서 제외한다.
- [ ] 로지스틱 회귀와 트리 모델의 PR-AUC·Precision@100·Recall@100·Brier score를 기록한다.
- [ ] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: LOW
- External action required: NO
- Sensitive-data handling: 공개 시뮬레이션 데이터만 사용한다. 실제 고객 정보는 사용하지 않는다.

## Forbidden

- Do not claim production deployment, financial approval impact, or customer-data access.
- Do not redistribute the source dataset.
- Do not access credentials or SECRET data.

## Completion record

- Files changed: `portfolio/line-fintech-risk-prototype/` 분석 코드·결과·차트·사례 초안,
  `.gitignore`, 이 작업 명세.
- Verification command and result: `python -m pytest portfolio/line-fintech-risk-prototype/tests -q`
  → 3 passed; `scripts/harness_check.ps1` → passed; `scripts/verify.ps1` →
  170 passed, 1 skipped.
- Evidence produced: 1,754,155행 데이터 품질 프로필, 시간 분할 모델 비교 결과,
  금액·시간대·주말 세그먼트 오류 분석, 한국어 사례 초안, 6페이지 압축 구성과 차트 3종.
- Remaining risks: Canva 편집본은 사용자 확인 뒤 저장해야 하며, 마지막 페이지의 템플릿
  연락처 요소는 별도 정리가 남아 있다. 실제 금융 운영·공정성·온라인 효과는 미검증이다.
- Confidence: HIGH for reproducible offline evidence; LOW for any production inference.
