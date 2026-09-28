# 검증 기록 — 2026-09-27

## 판정

**핵심 로컬 ETL 구현·전용 검증 통과. 전체 작업은 미완료.**
저장소 공통 검증이 기존 상품 배포 ZIP 불일치로 실패했고 Docker/Airflow 실행 근거가 없다.
지원용 완성본, 의료 운영 경험, 대규모 운영 검증으로 해석하지 않는다.

## 실행 환경

- Windows 11, Python 3.12.13, DuckDB 1.4.4, pytest 8.3.5.
- 실행 인터프리터: `C:\AleFrontier\.tmp\clinical-pipeline-venv\Scripts\python.exe`.
- 모두 자체 생성 합성 데이터. DB·입력은 데모 종료 시 임시 폴더와 함께 제거하며 JSON 증거는 보존.
- 최초 pytest는 sandbox 임시 디렉터리 접근 오류로 실패했고 권한 승인 후 실행했다.

## 실행한 검증

| 명령 | 실제 결과 |
|---|---|
| `python -m pytest -q -p no:cacheprovider --basetemp C:\AleFrontier\.test-tmp\clinical-tests-04` | **36 passed in 4.65s**, exit 0 |
| `python demo.py --rows 5000 --output evidence/demo.json` | 7회 배치 시도: 성공 5회, 의도적 실패 2회. 모든 결과 비교 통과, exit 0 |
| `python benchmark_staging.py --rows 1000 --output evidence/staging-benchmark.json` | 두 경로 각각 3회, 정렬 결과 해시 동일, exit 0 |
| 5개 Python 파일 `ast.parse` | 문법 통과. Airflow import/DagBag 검증은 아님 |
| `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` (저장소 루트) | 10개 필수 산출물·정책 링크 통과, exit 0 |
| `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` (저장소 루트) | JS 검사 32개 통과 후 **실패**, exit 1. 아래 참조 |

## 최종 데모 결과

원본: [demo.json](../evidence/demo.json)

- 입력 **10,008행 = 정상 고유 10,000 + 중복 2 + 제외 6**.
- 제외 사유: 식별자 누락 2, 잘못된 날짜 2, 알 수 없는 단위 2.
- 환자 snapshot 5,000행, 방문 10,000행, 검사 10,000행, 참조 누락 0.
- 같은 입력 재실행: 정렬 결과 해시 동일.
- 검사 한 행을 뺀 뒤 다시 포함한 지연 도착 시나리오: 최초 전체 입력 해시 복구.
- DELETE 직후 / INSERT 직후 장애 주입: 두 경우 모두 기존 스냅샷 보존.
- 실패 후 재시도: 최초 해시와 동일.
- 최초 전체 배치 **0.9279초**, 입력 기준 약 10,785.9행/초.
- 위 시간은 이 PC에서 한 번 측정한 작은 로컬 합성 배치이며 운영 SLA·최대 처리량이 아니다.

## 적재 구간 비교

원본: [staging-benchmark.json](../evidence/staging-benchmark.json)

- 정규화된 1,000행, 메모리 DB, 경로별 3회, 실행 순서 번갈아 배치.
- 행별 INSERT 중앙값 **9.9424초**, 타입 지정 JSON 일괄 삽입 **0.010888초**.
- JSON 직렬화 시간은 포함, CSV 읽기·필드 검증·HMAC·디스크 커밋은 제외.
- 출력 해시가 같다는 검산을 통과했다. 날짜·Decimal 값은 명시 타입으로 변환한다.
- 같은 PC에서 다른 검증도 진행되었으므로 통제된 전용 성능 실험이 아니다.
  배수 수치를 제품 성능이나 전체 ETL 개선율로 옮기지 않는다.
- 초기 행별/열 배열 1만 행 전체 데모는 느린 적재 경로 확인 후 중단했다.
  해당 실행은 실패/중단으로 기록했으며 최종 결과는 JSON 방식으로 다시 실행한 값만 사용한다.

## 공통 검증 차단 사유

[repository-verify.log](../evidence/repository-verify.log)의 오류:

```text
AssertionError: delivery ZIP contains a stale copy of data_cleaning_toolkit.xlsx
```

`products/01-data-cleaning-toolkit/dist/data-cleaning-toolkit-v1.zip` 안의 워크북이
현재 원본과 일치하지 않아 상품 검증에서 중단된다. 따라서 뒤에 있는 저장소 Python 전체 테스트는
이번 공통 명령으로 실행되지 않았다. 의료 프로젝트 전용 테스트 통과와 구분한다.
PROJECT_STATUS.md에서 상품 작업이 보류 상태라 이번 프로젝트 범위를 넘어 배포 ZIP을 수정하지 않았다.

## 남은 항목

- Docker 이미지 빌드·컨테이너 테스트와 Linux 파일 권한 확인.
- Airflow DAG import, data interval, 재시도, 백필 실제 실행.
- 기관별 완료 manifest와 입력 스냅샷 불변성 확보.
- Embulk 수집 어댑터, 정식 OMOP/vocabulary 매핑은 미구현.
- 사용자가 코드·설계·검증을 직접 설명하고 기여 범위를 확정.
- 제출용 Canva 편집본/PDF는 아직 제작·업로드하지 않았다.
- 공통 검증 실패 해소 후 전체 완료 판단.
