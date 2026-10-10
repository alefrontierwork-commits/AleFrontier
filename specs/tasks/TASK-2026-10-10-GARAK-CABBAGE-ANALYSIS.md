# TASK-2026-10-10: 가락도매시장 배추 가격 분석 과제

## Goal

이미 실제 API로 수집한 2015~2024년 배추 가격 2,644행을 과제 문항 2–4에 맞춰 전처리·시각화·해석한다.

## Inputs and boundaries

- 입력: `projects/garak-cabbage-prices/garak_cabbage_2015_2024.csv` (이전 실제 API 수집 결과).
- JSON은 이 CSV의 API 레코드를 직렬화한 것으로, 원본 HTTP 응답이라고 주장하지 않는다.
- 인증키 및 API 재호출은 이 분석에 필요 없다. 가격 단위는 모든 행에서 동일한 10kg 포장이다.

## Acceptance and result

- [x] JSON 레코드 → pandas DataFrame 변환, 2,644행·24컬럼의 기본 정보 출력.
- [x] 조사일에서 연도·계절(3–5월/6–8월/9–11월/12–2월) 추출 및 교차표 출력.
- [x] 연도별 평균 선그래프와 계절별 평균 막대그래프를 실제 데이터로 생성하고 수치 표시.
- [x] 데이터가 뒷받침하는 약 500자 해석과 원인 추론의 한계를 구분.

## Verification and evidence

- `powershell -ExecutionPolicy Bypass -File .\projects\garak-cabbage-prices\analyze.ps1`: 종료 0, `ANALYSIS_COMPLETE rows=2644 plots=2`; PNG 2개를 열어 한글·수치 확인.
- `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1`: 종료 0.
- `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1`: 종료 0, Python 293+18+1, JS 32, 수식 132 통과.
- 산출물: `analyze.py`, `analyze.ps1`, `ASSIGNMENT_2_TO_4.md`, `analysis_output/collected_records_from_csv.json`, `analysis_output/annual_mean_price.png`, `analysis_output/seasonal_mean_price.png`.
- 남은 사용자 작업: VS Code에서 분석 실행 결과를 캡처해 코드·두 그래프와 함께 과제에 첨부한다. 이미 확보한 문항 1-2 API 성공 기록은 별도 제출한다.
