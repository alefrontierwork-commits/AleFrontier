# 노트북-PC 큐 직접 검증 기록

검증일: 2026-08-15

## 실행

격리된 테스트 큐와 합성 작업 보드 데이터를 사용했다. 운영 공유 큐와 실제 작업 보드 데이터는 사용하거나 변경하지 않았다.

```powershell
py -m pytest -q phi-worker\test_pc_sync.py phi-worker\test_pc_auto_worker.py -rA -p no:cacheprovider --basetemp %TEMP%\alefrontier-pc-queue-validation-20260815-elevated
```

결과: **15 passed in 0.61s**

재검증 범위에는 `test_pc_sync.py`와 `test_pc_auto_worker.py`를 포함했다. pytest의
격리 임시 디렉터리에서 실행했으며, 운영 공유 큐와 실제 작업 보드 데이터는 변경하지
않았다. 실행 중인 Python은 `Python 3.12.10`, pytest는 `9.1.1`이었다.

## 체크리스트

- [x] 미승인 작업 dispatch 차단
  - [x] 정리
  - [x] 직접 테스트
- [x] APPROVED 작업 dispatch
  - [x] 정리
  - [x] 직접 테스트
- [x] 큐 JSON 구조, 민감정보 제외 및 임의 명령 실행 경로 없음 확인
  - [x] 정리
  - [x] 직접 테스트
- [x] 단일 claim 및 중복 claim 테스트
  - [x] 정리
  - [x] 직접 테스트
- [x] COMPLETED·FAILED 결과 제출
  - [x] 정리
  - [x] 직접 테스트
- [x] 잘못된 상태·손상된 JSON·없는 큐 폴더 테스트
  - [x] 정리
  - [x] 직접 테스트
- [x] 노트북 sync 및 중복 sync 테스트
  - [x] 정리
  - [x] 직접 테스트
- [x] 작업 보드 상태와 큐 상태 일치 확인
  - [x] 정리
  - [x] 직접 테스트

## 통과 기준 및 결과

| 확인 항목 | 직접 검증 결과 |
| --- | --- |
| 미승인 작업 dispatch 차단 | `DRAFT` 상태 작업의 dispatch가 `RuntimeError`로 거부됐다. |
| APPROVED 작업 dispatch | 허용 단계의 `APPROVED` 작업이 `pc-work-1` 요청 JSON으로 생성됐다. |
| 큐 JSON 구조, 민감정보 제외 및 임의 명령 실행 경로 없음 | `schema_version: 2`, 작업 ID, 승인 상태를 가진 요청만 생성됐으며 원본 `input`의 이메일·secret 값은 JSON에 포함되지 않았다. `pc_sync.py`와 `pc_auto_worker.py`에서 `subprocess`, `os.system`, `Popen`, `shell=True`, `cmd.exe`, `powershell.exe` 사용도 0건이었다. 워커 테스트 6건은 모델·QA 결과를 모킹해 큐에서 임의 OS 명령을 실행하지 않고 로컬 모델 요청과 결과 저장만 수행하는 경로를 검증했다. |
| 단일 claim 및 중복 claim | 첫 워커만 요청을 `processing`으로 원자 이동해 claim했고, 두 번째 claim은 `None`을 반환했다. 중복 dispatch도 기존 요청 하나를 재사용했다. |
| COMPLETED·FAILED 결과 제출 | 두 최종 상태 모두 결과 JSON으로 저장됐다. `FAILED`는 `failed` 큐에도 기록됐고 보드의 원래 업무 상태는 `APPROVED`로 유지됐다. |
| 잘못된 상태·손상된 JSON·없는 큐 폴더 | `IN_PROGRESS` 결과 제출은 `ValueError`로 거부되고 결과 파일이 생기지 않았다. 손상된 요청/결과 JSON은 claim·sync를 막지 않았으며, 없는 큐 폴더는 필요한 하위 폴더와 함께 생성됐다. |
| 노트북 sync 및 중복 sync | 첫 sync는 결과를 보드 레코드에 반영했고, 두 번째 sync는 `updated: 0`으로 무변경 처리됐다. |
| 작업 보드 상태와 큐 상태 일치 | `COMPLETED` 결과는 `pc_sync.status: COMPLETED`와 검토 필요 플래그로 반영됐다. `FAILED`도 `pc_sync.status: FAILED` 및 검토 안내로 반영됐으며, 어느 경우든 자동으로 업무 보드 상태를 완료 처리하지 않았다. |

## 안전 결론

PC 큐는 승인된 허용 단계 작업만 수용하며, PC 결과는 비민감 요약으로만 보드에 동기화된다. 최종 결과를 받아도 업무 보드의 승인 상태를 자동 변경하지 않으므로 사람 검토가 계속 필요하다.
