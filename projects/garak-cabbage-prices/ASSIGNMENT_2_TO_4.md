# 문항 2–4 제출 자료와 해석

실행: VS Code PowerShell 터미널에서 `powershell -ExecutionPolicy Bypass -File "C:\AleFrontier\projects\garak-cabbage-prices\analyze.ps1"`. 이 분석은 이미 성공적으로 수집한 2,644행 CSV를 사용하므로 인증키나 API 재호출이 필요 없다. `pandas`와 `matplotlib`가 설치되어 있어야 한다.

## 문 2-1: JSON → DataFrame 및 기본 정보

`analyze.py`의 `export_json_records()`는 API에서 수집해 검증한 CSV의 20개 원래 필드와 2,644개 행을 JSON 레코드 배열 `analysis_output/collected_records_from_csv.json`으로 직렬화한다. **이 파일은 원본 API HTTP 응답을 저장한 것이 아니라 수집 CSV로 재구성한 JSON**이다. `prepare()`가 `json.loads()`와 `pd.DataFrame(records)`로 DataFrame을 생성한다. 실행 화면에는 `JSON_TO_DATAFRAME_SUCCESS`, `shape=(2644, 24)`, `df.info()`에 해당하는 컬럼·자료형·비결측 개수, 첫 5행이 나온다. 이 부분과 코드를 캡처한다.

## 문 2-2: 연도·계절 전처리

`exmn_ymd`를 `%Y%m%d` 날짜로 변환하고 `date.dt.year`를 `year`로 지정한다. `date.dt.month`를 봄 3–5월, 여름 6–8월, 가을 9–11월, 겨울 12–2월로 매핑한다. `season`은 **조사일의 계절**이며 API의 `vrty_cd` 품종 구분과 다르다. 실행 화면의 첫 5행과 `year/season counts`를 캡처한다.

## 문 3-1, 3-2: 시각화

- `analysis_output/annual_mean_price.png`: 연도별 행 평균을 꺾은선으로 표시하고 연도별 수치를 붙였다.
- `analysis_output/seasonal_mean_price.png`: 전체 기간 계절별 행 평균을 막대로 표시하고 수치를 붙였다.

두 그래프의 가격은 `exmn_dd_prc`이며 **10kg 그물망 3포기 포장 단위의 원화 가격**이다. kg당 가격으로 해석하지 않는다. 모든 행의 `unit`과 `unit_sz`가 같은지 검사한 뒤 평균을 냈다. 그래프 자체를 과제에 첨부하고 `plot_annual()`·`plot_seasonal()` 코드를 캡처한다.

## 문 4: 분석 및 해석(약 500자)

2015~2024년 서울 가락도매시장 배추 상품 등급의 연도별 평균 가격은 일정하게 상승하지 않고 큰 폭으로 오르내렸다. 2015년 약 5,930원에서 2016년 약 10,708원으로 올랐고, 2019년에는 약 7,632원으로 낮아졌다. 2020년 약 11,439원으로 다시 오른 뒤 2021년 약 8,514원으로 내려갔으며, 2022년 약 13,095원, 2023년 약 11,712원, 2024년 약 15,846원으로 최근 연도에 높은 수준을 보였다. 조사일 기준 계절 평균은 가을 약 12,928원으로 가장 높고 겨울 약 7,572원으로 가장 낮다. 여름은 약 11,121원, 봄은 약 9,498원이다. 여름 고랭지 배추의 작황·출하량, 고온·폭우·태풍 같은 기상 조건, 김장철 수요, 저장 물량 등이 공급·수요를 바꿔 가격 변동에 영향을 줬을 가능성이 있다. 다만 이 데이터에는 실제 출하량·기상·수요 지표가 없어 원인을 입증할 수 없다. 계절에 따라 유통 품종도 바뀌므로 계절 평균의 차이를 기상 요인 하나로 해석해서는 안 된다.

## 제출 전 확인

`collect.py`와 앞서 받은 실제 `API_CALL_SUCCESS` 화면은 문 1-2 근거로, `analyze.py`와 이번 분석 실행 화면은 문 2 근거로 각각 사용한다. `ANALYSIS_COMPLETE rows=2644 plots=2`가 보이는 화면과 두 PNG를 문 2–3에 첨부한다. JSON 출처는 위 설명대로 명시하고 인증키가 보이는 화면은 첨부하지 않는다.
