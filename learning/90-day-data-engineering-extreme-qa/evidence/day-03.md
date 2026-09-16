# D03 CSV 헤더 검증 실행 기록

기준 일정일: 2026-09-10  
실제 실행일: 2026-09-14  
입력: 새 합성 CSV 4개와 기존 정상 합성 CSV 1개  
고객 데이터·자격 증명·외부 서비스 호출: 없음

## 1. 목적과 계약

D03은 CSV의 필수 열 세 개(`record_id`, `amount`, `event_date`)가 순서와 관계없이 한 번씩만
있고, 계약 밖 열이 없는지 확인한다. 허용되지 않은 헤더 구조는 행을 읽거나 데이터를
저장하기 전에 파일 전체를 `REVIEW`로 반환해야 한다.

## 2. 실행 전 예상

| 사례 | 파일 | 예상 판정 | 예상 이슈 | 이유 |
| --- | --- | --- | --- | --- |
| 정상 헤더 | `valid_records.csv` | `ACCEPTED` | 없음 | 필수 열 3개가 한 번씩 있고 행도 유효 |
| 열 순서 변경 | `d03_reordered_columns.csv` | `ACCEPTED` | 없음 | 열 이름이 같으면 순서는 계약에 영향 없음 |
| 필수 열 누락 | `d03_missing_column.csv` | `REVIEW` | `missing_columns:event_date` | event_date가 없어 행을 판정할 수 없음 |
| 중복 열 | `d03_duplicate_column.csv` | `REVIEW` | `duplicate_columns:record_id` | 같은 이름 두 개는 어느 값을 써야 할지 모호함 |
| 계약 밖 열 | `d03_unexpected_column.csv` | `REVIEW` | `unexpected_columns:source_system` | 버전 없는 입력 계약 확장을 허용하지 않음 |

## 3. 구현

`csv_intake.py`에서 `csv.DictReader`가 행을 읽기 전에 `reader.fieldnames`를 검사한다.

1. `_duplicates()`가 중복 열 이름을 처음 발견한 순서로 한 번씩 수집한다.
2. 중복 열이 있으면 `duplicate_columns:<name>` 이슈와 함께 즉시 `REVIEW`를 반환한다.
3. 필수 열이 빠졌으면 기존의 `missing_columns:<name>` 이슈를 반환한다.
4. 계약 밖 열이 있으면 `unexpected_columns:<name>` 이슈와 함께 즉시 `REVIEW`를 반환한다.
5. 이 세 헤더 검사를 통과한 경우에만 기존 행별 검사를 실행한다.

이 순서는 중요하다. `DictReader`는 중복 헤더에서 마지막 열 값을 덮어쓸 수 있으므로, 행을
먼저 읽으면 원래 CSV 구조의 모호함을 잃을 수 있다.

## 4. 실제 실행 결과

| 명령 또는 확인 | 종료 코드 | 실제 결과 | 판정 |
| --- | ---: | --- | --- |
| `csv_intake.py valid_records.csv` | 0 | `ACCEPTED`, 2행, 이슈 없음 | PASS |
| `csv_intake.py d03_reordered_columns.csv` | 0 | `ACCEPTED`, 1행, 이슈 없음 | PASS |
| `csv_intake.py d03_missing_column.csv` | 0 | `REVIEW`, `missing_columns:event_date` | PASS |
| `csv_intake.py d03_duplicate_column.csv` | 0 | `REVIEW`, `duplicate_columns:record_id` | PASS |
| `csv_intake.py d03_unexpected_column.csv` | 0 | `REVIEW`, `unexpected_columns:source_system` | PASS |
| `python -m unittest learning/90-day-data-engineering-extreme-qa/test_csv_intake.py -v` | 0 | 6 tests passed | PASS |
| `scripts/harness_check.ps1` | 0 | 필수 산출물·정책 링크 10개 확인 | PASS |
| `scripts/verify.ps1` | 0 | 179 passed, 1 skipped, 42.95초 | PASS |

## 5. 완료 판단과 한계

D03의 다섯 헤더 사례는 모두 예상 판정과 실제 판정이 일치했고, 기존 정상·오류 행 검증은
회귀하지 않았다. 따라서 D03의 완료 기준을 충족한다.

이 변경은 헤더 구조만 다룬다. `record_id` 값의 형식 또는 파일 안에서 같은 record_id가 두 번
나왔을 때의 정책, 빈 파일·헤더만 있는 파일의 정책, 파일 읽기 실패의 `FAILED` 상태는 아직
구현하지 않았다. 이 항목들은 실패가 아니라 D04 이후의 별도 작업이다.

## 6. 다음 행동

D04에서 `record_id` 형식과 중복 허용 정책을 먼저 문서화하고, 합성 경계 사례의 예상 결과를
정한 뒤 최소 코드·테스트 변경을 진행한다.
