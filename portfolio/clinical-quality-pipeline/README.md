# Clinical Quality Pipeline

두 기관의 합성 검사 데이터를 정리하고 **실패한 배치가 이전 데이터를 훼손하지 않는지** 검증하는 데이터 엔지니어링 포트폴리오입니다.

핵심 사례는 ① 기관별 입력 차이를 명시적 계약으로 다루기 ② 불량 행과 키 충돌을 구분하기
③ 일별 스냅샷을 원자적으로 교체하고 재실행·장애 복구를 검증하기입니다.

## 실행

Python 3.12에서 다음 명령을 프로젝트 폴더 안에서 실행합니다.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider
.\.venv\Scripts\python.exe demo.py --rows 5000 --output evidence/demo.json
```

macOS/Linux에서는 `.venv/Scripts/python.exe` 대신 `.venv/bin/python`을 사용합니다.
데모는 임시 DB를 만들고 재실행·지연 도착·장애 복구를 검사한 뒤 결과 JSON만 남깁니다.
임시 DB는 종료 시 삭제합니다. 데이터를 직접 조회하려면 다음 경로를 사용합니다.

```powershell
.\.venv\Scripts\python.exe clinical_pipeline.py generate --folder data/landing/2026-09-25 --date 2026-09-25 --rows 1000
.\.venv\Scripts\python.exe clinical_pipeline.py run --folder data/landing/2026-09-25 --database data/clinical.duckdb --date 2026-09-25
```

모든 입력은 자체 생성한 합성 데이터입니다. 외부 병원 데이터나 공개 데이터셋을 재배포하지 않습니다.

## 설계와 증거 읽는 순서

1. [데이터 계약과 설계](docs/DESIGN.md): 입력, 품질 차단 기준, 트랜잭션, 개인정보 경계.
2. [테스트](test_pipeline.py): 재전송, 충돌, 날짜, NaN, 키 변경, 다른 날짜 보존, 롤백.
3. [실행 증거](evidence/demo.json): 환경, 입력/정상/중복/격리 건수, 스냅샷 해시, 처리 시간.
4. [검증 상태](docs/VALIDATION.md): 실제 실행 결과와 미확인 항목.
5. [포트폴리오 원고](docs/PORTFOLIO.md): 지원용 사례 구성 초안과 근거 연결.

## 컨테이너 실행 정의

```sh
docker compose run --build --rm tests
docker compose run --build --rm demo
```

빌드에는 패키지 다운로드가 필요하고 실행 시 네트워크를 차단합니다.
Linux에서는 호스트 `evidence/`를 컨테이너 UID 10001이 쓸 수 있어야 합니다.
2026-09-28 Docker 29.8.0(Windows, WSL2)에서 두 명령 실행 확인: 테스트 39건 통과, 데모 GX 감사 통과.
로그: `evidence/docker-tests.log`, `evidence/docker-demo.log`, 결과 `evidence/docker-demo.json`. Linux 호스트 실행은 미확인.

Embulk 비교(Docker 필요): `python embulk_compare.py --rows 5000` → `evidence/embulk-compare.json`.

## Airflow 연결 정의

`airflow/clinical_daily.py`는 Airflow 3용 `inspect_source → validate_and_publish` DAG입니다.
Python 모듈을 Airflow의 import 경로에 설치하고 동일 requirements의 DuckDB가 필요합니다.
`CLINICAL_DATA_ROOT/landing/YYYY-MM-DD/`에 기관별 파일을 준비합니다.
`CLINICAL_DATA_ROOT` 기본값은 `/opt/airflow/clinical-data`이며 같은 루트에 DB를 만듭니다.

명시적인 UTC 일별 data interval을 사용합니다. 9/26 00:00 실행은 9/25를 처리합니다.
catchup=False, max_active_runs=1이며 LocalExecutor처럼 공유 파일시스템을 쓰는 단일 호스트를 전제합니다.
분산 worker 환경과 원격 객체 저장소를 지원한다고 주장하지 않습니다.
품질 오류는 즉시 실패하고 내부 오류는 설정된 재시도 대상으로 남깁니다.
DAG 파일은 제공하지만 이 PC에서는 Airflow 파싱·스케줄러 실행을 검증하지 않았습니다.

## 에비드넷 공고와 연결

| 요구 역량 | 이 프로젝트의 근거 | 현재 경계 |
|---|---|---|
| 데이터 품질·정합성 | 행 검증, 충돌 차단, SQL 참조 검사, 건수 대사 | 합성·당일 검사 입력 |
| 멱등성·복구 | 반복 실행 해시 동일성, 실패 주입 롤백, 지연 도착 재처리 | 로컬 단일 DB |
| DuckDB·SQL | staging, DISTINCT, GROUP BY 충돌 검사, JOIN 검증, 트랜잭션 | 대규모 운영·쿼리 최적화 실적 아님 |
| Linux·Docker | non-root Dockerfile와 Compose | 실행 미확인 |
| Airflow | 날짜 구간, 의존성, 품질 실패, 재시도 어댑터 | 런타임 미확인 |
| 의료 데이터 표준화 | 기관별 날짜·단위 정규화, 환자–방문–검사 관계 | 독자 모델, 정식 OMOP-CDM 아님 |
| 비식별화 | 기관별 HMAC 토큰, 원문 식별자 없는 격리 기록 | 공개 데모 키; 법적 비식별 검증 아님 |
| Great Expectations | `gx_check.py`: 적재 후 스냅샷을 GX 1.23 스위트 16개 항목으로 독립 감사(토큰 형식=원본 ID 유출 검사, 건수 대사, 키 유일성, 값 범위). 우회 쓰기·행 누락을 잡는 테스트 3건 | 적재 후 감사이며 커밋 차단 단계 아님 |
| Embulk 수집 | `embulk/`(Embulk 0.11.5, Docker·네트워크 차단) → 착지 CSV. `embulk_compare.py`: 직접 입력과 Embulk 경로의 스냅샷 해시 동일(5,000행×2기관). 첫 실행에서 병렬 출력 태스크가 같은 파일을 덮어써 10,008행 중 884행만 남은 문제를 이 비교가 잡았고 `min_output_tasks: 1`로 해결 | 수집 전용(형식 검증은 Python 한 곳). 원천 건수 manifest 검사는 다음 단계 |
| Digdag / Kubernetes | 미구현 | 사용 기술에 기재하지 않음 |

## 다음 검증 순서

1. Docker가 있는 Linux/WSL 호스트에서 두 Compose 명령 실행 및 로그 보존.
2. 같은 환경에서 Airflow DAG import, 날짜별 실행·백필·품질 실패 확인.
3. Embulk 수집 어댑터를 붙인다면 기존 CSV 직접 입력과 정제 결과가 같은지 비교.
4. 기관별 완료 manifest·불변 입력·규모별 벤치마크로 입력 완전성과 성능 검증 확대.
5. 정식 OMOP 확장은 버전 고정 DDL·표준 vocabulary·매핑 검증을 별도 범위로 수행.

## 작성·검증 주체

이 초안의 코드·테스트·문서는 사용자 요청에 따라 Codex가 작성·실행했습니다.
Great Expectations 감사, Embulk 수집·비교, Docker 실행 확인은 Claude Code가 추가·실행했습니다(2026-09-28). Docker 설치는 사용자가 직접 했습니다.
지원자가 직접 수행한 설계 판단, 수정, 설명 가능 범위는 별도 확인 전이며,
독립 구현·의료 실무·운영 경험으로 그대로 옮겨 적지 않습니다.
