# D01 기준 실행 기록

기준 일정일: 2026-09-08  
실행 기록 작성일: 2026-09-10  
코드 기준: Git `0edbf68`  
입력: `samples/valid_records.csv`, `samples/invalid_records.csv` (학습용 합성 데이터만 사용)

## 실행 전 예상

| 입력 | 예상 판정 | 예상 상세 |
| --- | --- | --- |
| `valid_records.csv` | `ACCEPTED` | 2행 수락, 이슈 없음 |
| `invalid_records.csv` | `REVIEW` | 빈 `record_id`, 0 금액, 비 ISO 날짜를 2행 이슈로 보고 |

## 입력 프로필

| 파일 | 행 | 열 | 빈 필수값 | 중복 행 | 관찰값 |
| --- | ---: | ---: | ---: | ---: | --- |
| `valid_records.csv` | 2 | 3 | 0 | 0 | `record_id`는 `SYN-001`, `SYN-002`; 금액은 양수 소수; 날짜는 ISO-8601 |
| `invalid_records.csv` | 1 | 3 | 1 | 0 | 빈 `record_id`, `amount` 0, `event_date` `09/01/2026` |

## 실제 실행과 비교

| 명령 | 종료 코드 | 실제 결과 | 판정 |
| --- | ---: | --- | --- |
| `& .\phi-worker\.venv\Scripts\python.exe --version` | 0 | `Python 3.12.10` | PASS |
| `& .\phi-worker\.venv\Scripts\python.exe learning\90-day-data-engineering-extreme-qa\csv_intake.py learning\90-day-data-engineering-extreme-qa\samples\valid_records.csv` | 0 | `{"status": "ACCEPTED", "accepted_rows": 2, "issues": []}` | PASS |
| `& .\phi-worker\.venv\Scripts\python.exe learning\90-day-data-engineering-extreme-qa\csv_intake.py learning\90-day-data-engineering-extreme-qa\samples\invalid_records.csv` | 0 | `{"status": "REVIEW", "accepted_rows": 0, "issues": ["line_2:blank_record_id", "line_2:non_positive_amount", "line_2:invalid_event_date"]}` | PASS |
| `& .\phi-worker\.venv\Scripts\python.exe -m unittest learning\90-day-data-engineering-extreme-qa\test_csv_intake.py -v` | 0 | 2 tests passed | PASS |

## 현재 계약과 범위

`csv_intake.py`는 `record_id`, 양수 `amount`, ISO-8601 `event_date`를 요구한다. 한 행이라도 계약을 위반하면 전체 파일은 `REVIEW`가 되고 `accepted_rows`는 0이다. 실패 데이터를 자동 수정하거나 저장하지 않는다.

## 남은 불확실성

`record_id`의 형식·중복 허용 여부, 대용량 파일 처리, 인코딩 오류, 헤더만 있는 CSV의 운영 정책은 현재 계약에서 확인하지 않았다. 이 D01의 범위 밖이므로 추정으로 추가하지 않았다.

## 다음 행동

D02에서 계약 테스트를 추가하거나 변경하기 전, 이 문서의 정상·실패 출력과 종료 코드를 기준선으로 사용한다.
