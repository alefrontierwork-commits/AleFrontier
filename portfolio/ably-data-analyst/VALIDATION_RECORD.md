# 데이터 검증 기록 — 에이블리 데이터 분석가 포트폴리오 초안

## 범위

- **자산:** `portfolio/ably-data-analyst/PORTFOLIO_DRAFT.md`
- **용도:** 공개 데이터만 이용한 데이터 분석가 지원 포트폴리오 원고
- **입력:**
  - `Git_portfolio/data-portfolio/projects/customer-repurchase-analytics/outputs/summary.json`
  - `Git_portfolio/public-clickstream-behavior-analysis/outputs/summary.json`
  - 각 프로젝트의 `README.md`, 분석 코드 및 UCI 원천 안내
- **수용 기준:** 포트폴리오의 관측 수치가 분석 산출물과 일치하고, 실제 기업 성과·인과 효과·A/B 테스트 결과를 주장하지 않으며, 원천과 재현 경로를 명시한다.

## 규칙 및 결과

| 규칙 | 결과 | 근거 |
| --- | --- | --- |
| 재구매 프로젝트의 고객 수·성능 지표가 원본 결과와 일치 | PASS | `summary.json`: 3,357명, ROC-AUC 0.735, 상위 10% 336명/95.5%/321명 |
| 클릭스트림 프로젝트의 이벤트·세션·탐색 지표가 원본 결과와 일치 | PASS | `summary.json`: 165,474 클릭, 24,026 세션, 평균 6.89회 |
| 원천 데이터의 공개 출처와 라이선스/제약을 표기 | PASS | UCI 원천 링크, 원 프로젝트 README, 포트폴리오 4·7·10절 |
| 실제 캠페인 증분 효과·전환율·매출·A/B 테스트 결과로 오인될 표현 배제 | PASS | 포트폴리오 1·5·6·7·9·10절에 명시적 한계 표기 |
| 공개 원천의 원시 행을 새 포트폴리오 폴더에 재배포하지 않음 | PASS | 새 폴더에는 원고와 검증 기록만 포함 |

## 프로파일

| 측정값 | 고객 재구매 분석 | 클릭스트림 분석 |
| --- | ---: | ---: |
| 분석 입력 단위 | 정제 거래 397,884행 | 클릭 165,474행 |
| 분석 엔터티 | 고객 4,338명 | 세션 24,026개 |
| 최종 평가/집계 대상 | 최종 평가 고객 3,357명 | 전체 세션 24,026개 |
| 원천의 핵심 공백 | 캠페인 노출·마진·동의 정보 없음 | 구매·매출·실험군·장기 식별자 없음 |

## 재현 및 확인 절차

1. 클릭스트림 원천 CSV를 UCI에서 내려받고 `node Git_portfolio/public-clickstream-behavior-analysis/src/analyze_clickstream.js --input "경로/e-shop clothing 2008.csv"`를 실행한다.
2. UCI Online Retail 원천 XLSX를 내려받고 `python Git_portfolio/data-portfolio/projects/customer-repurchase-analytics/src/analyze_repurchase.py --input "경로/Online Retail.xlsx"`를 실행한다.
3. 두 `outputs/summary.json`의 수치가 포트폴리오 원고에 정확히 반영됐는지 확인한다.
4. 저장소 표준 검증으로 `scripts/harness_check.ps1`, 이어서 `scripts/verify.ps1`을 실행한다.

## 독립 검산

- 재구매 분석: 동일한 검토 용량 336명에서 `321 - 265 = 56`명 추가 포착을 원고에 반영했다.
- 클릭스트림: 탐색 깊이 세션 합계 `5,042 + 5,940 + 5,032 + 8,012 = 24,026`으로 전체 세션 수와 일치한다.

## 남은 불확실성

- UCI 원천을 재다운로드하여 재실행할 때 의존성 또는 파일 인코딩 차이 없이 동일 수치가 나오는지는 이번 원고 작성 중에 재실행하지 않았다.
- 공개 데이터의 2008년/2010~2011년 시장 특성이 현재 에이블리 사용자 행동을 대표하는지는 `UNKNOWN`이며, 그렇게 주장하지 않는다.
- 실제 온라인 실험, 운영 정책, 고객 영향은 검증하지 않았다.
