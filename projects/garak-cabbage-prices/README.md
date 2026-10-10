# 서울 가락도매시장 배추 일별 가격 수집

공공데이터포털의 [한국농수산식품유통공사 일별 도·소매 가격정보 조회](https://www.data.go.kr/data/15156057/openapi.do) API를 사용합니다. 과제의 URL 형식에 따라 도매 `02`, 채소류 `200`, 배추 `211`, 상품 등급 `04`, 서울 `1101`, 가락도매 `0110211`, 품종 `01` 봄·`02` 여름(고랭지)·`03` 가을·`06` 월동을 모두 요청합니다. 한 페이지에 200행씩 받아 모든 페이지를 확인합니다.

PowerShell에서 다음 스크립트를 실행하세요. 인증키 입력은 화면에 표시되지 않고, 파이썬 실행 뒤 프로세스 환경변수에서 제거됩니다.

```powershell
powershell -ExecutionPolicy Bypass -File "C:\AleFrontier\projects\garak-cabbage-prices\run.ps1"
```

실행기는 인증키 입력 안내를 영문으로 표시하고, Python 출력은 UTF-8로 내보냅니다. 기존 터미널에서 글자가 깨졌다면 `Ctrl+C`로 종료한 뒤 위 명령으로 다시 실행하세요.

환경변수를 직접 설정하려면 같은 PowerShell 창에서 다음을 실행합니다.

```powershell
$key = Read-Host 'Enter data.go.kr service key (hidden)' -AsSecureString
$env:DATA_GO_KR_SERVICE_KEY = [System.Net.NetworkCredential]::new('', $key).Password
python "C:\AleFrontier\projects\garak-cabbage-prices\collect.py"
Remove-Item Env:DATA_GO_KR_SERVICE_KEY
```

코드는 인코딩 인증키도 입력받지만 내부에서 한 번만 인코딩해 요청합니다. 인증키를 코드, CSV, 로그, Git, 캡처 이미지에 넣지 마세요. 요청 URL에는 인증키가 포함되므로 브라우저 주소창이나 HTTP 디버그 로그도 캡처하지 마세요.

기본 실행은 2015-01-01부터 2024-12-31까지 연도 × 4품종을 조회하고 모든 페이지를 수집합니다. 성공 시 `API_CALL_SUCCESS`가 연도·품종별로 출력되고 마지막에 `COLLECTION_COMPLETE`와 총 행 수가 표시되며 `garak_cabbage_2015_2024.csv`가 생성됩니다. 수정 조건으로 실제 재실행한 결과 2015년 봄배추는 과제 예시와 같은 66건, 전체는 40개 조합 2,644행이었습니다. CSV는 조사일, 품종, 등급, 단위, 시장, 조사 가격, 환산 가격 등 공식 응답 컬럼을 보존합니다. 가격이 없는 조사일은 임의로 생성하지 않으며, 포장 단위가 다른 행은 합치지 않습니다.

이전 실행의 5,288행 CSV는 등급 필터가 없어 제출 기준과 다릅니다. 원본 해시를 확인한 뒤 `.local-backup/garak_cabbage_2015_2024_all_grades.csv`로 보존했습니다. 과제 제출에는 수정된 코드로 다시 실행하여 생성한 2,644행 CSV와 새 실행 화면을 사용하세요.

처음에는 `--start-year 2024 --end-year 2024`로 키와 응답을 점검할 수 있습니다. **과제 제출 캡처는 기본 실행(2015–2024)의 성공 결과**를 사용하세요. 인증키를 설정하지 않은 상태의 실행, 단위 테스트 또는 예시 출력은 실제 API 호출 성공의 증거가 아닙니다.

문항 2–4는 기존 수집 CSV만 사용하므로 API 재호출이나 인증키가 필요 없습니다. `powershell -ExecutionPolicy Bypass -File "C:\AleFrontier\projects\garak-cabbage-prices\analyze.ps1"`을 실행하고 [ASSIGNMENT_2_TO_4.md](ASSIGNMENT_2_TO_4.md)의 출력·그래프·해석을 확인하세요. 필요한 라이브러리는 `pandas`, `matplotlib`입니다. 분석용 JSON은 이전 API 수집 CSV로부터 재구성한 레코드이며 원본 HTTP 응답은 아닙니다.

```powershell
python -m unittest .\projects\garak-cabbage-prices\test_collect.py -v
```
