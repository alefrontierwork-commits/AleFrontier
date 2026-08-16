# PC Qwen 실제 연결 검증 기록

검증일: 2026-08-15

- [x] 실제 Qwen 연결 — Qwen 모델 설치 및 설정 필요
  - **정리:** PC Worker는 로컬 Ollama의 `http://127.0.0.1:11434/api/generate`만 사용하며, 모델은 `qwen3:8b`로 고정한다. 외부 모델 서비스나 원격 URL을 사용하지 않는다.
  - **확인 결과:** Ollama `0.32.13`, `qwen3:8b` (`500a1f067a9f`, 5.2 GB)가 설치되어 있다. `ollama ps`에서 모델이 100% GPU로 실행되는 것을 확인했다.

- [x] 직접 테스트: 로컬 Qwen 호출·응답 확인
  - **설정:** `PC_QWEN_URL=http://127.0.0.1:11434/api/generate`, `PC_QWEN_MODEL=qwen3:8b`
  - **실행:** `pc_auto_worker._model_json()`을 통해 실제 Ollama API에 JSON 응답을 요청했다.
  - **결과:** `{"summary":"local Qwen adapter verified","output":{}}`를 반환해 Worker 어댑터 → 로컬 Qwen 연결이 통과했다.
  - **성능 샘플:** `qwen_benchmark.py --runs 1`에서 3.492초, 생성 속도 37.32 token/s, 프롬프트 29토큰/생성 15토큰을 기록했다.

- [x] 직접 테스트: 실제 PC Worker Queue 통합 실행
  - **실행:** 운영 PC PowerShell에서 `ALEFRONTIER_RUN_PC_QWEN_SMOKE=1`로 `py -m pytest -q test_pc_execution_smoke.py -rA`를 실행했다.
  - **결과:** `test_real_qwen_worker_writes_one_final_result_to_an_isolated_queue` 통과 (`1 passed in 3.29s`). 실제 Queue 처리, Worker의 Qwen 실행·QA, 최종 결과 파일 저장을 검증했다.

- [x] 직접 테스트: 운영 공유 큐 단발 실행·노트북 보드 동기화
  - **실행 시각:** 2026-08-15 13:00 UTC
  - **사전 확인:** Ollama `0.32.13`이 실행 중이며, `ollama list`에서 `qwen3:8b` (`500a1f067a9f`, 5.2 GB)를 확인했다. `PC_QWEN_MODEL=qwen3:8b`이고 `PC_QWEN_URL`은 기본 localhost 생성 API(`http://127.0.0.1:11434/api/generate`)를 사용했다.
  - **실행:** 비민감성 `LOW` 위험도 테스트 작업 `work-00003`을 `APPROVED`로 전달한 뒤 `run_pc_auto_worker.cmd --once`를 실행했다.
  - **결과:** `pc-work-00003`이 `pc-main` 워커에서 `COMPLETED`로 저장됐고, 로컬 Qwen 처리와 QA를 통과했다. 이어서 `run_pc_sync.cmd sync`에서 `updated: 1`을 반환했으며, 작업 보드의 `work-00003.pc_sync.status`도 `COMPLETED`로 반영됐다.
  - **안전 상태:** 단발 검증이 끝난 뒤 공유 큐 Kill Switch를 다시 `PAUSED`로 복귀했다. 큐에는 대기 요청·처리 중 작업·실패 작업이 각각 0건이다.

## 재실행 명령

## 재검증 기록 (2026-08-15)

운영 공유 큐와 실제 작업 보드는 변경하지 않고, `codex-pc-qwen-direct-20260815`
격리 큐와 합성 비민감 데이터로 다음을 다시 확인했다.

- Ollama `0.32.13` 실행 및 `ollama list`에서 `qwen3:8b` (`500a1f067a9f`, 5.2 GB)를 확인했다.
- 환경 변수 `PC_QWEN_MODEL=qwen3:8b`, 기본 로컬 생성 URL을 사용했다.
- 실제 Qwen 분석 호출과 QA 호출을 포함한 승인 작업 `pc-direct-qwen-20260815`가 `COMPLETED`로 끝났다. 결과 동기화는 `updated: 1`, 테스트용 작업 보드 레코드의 `pc_sync.status`는 `COMPLETED`였다.
- 큐 요청 JSON을 검사해 합성 원문 입력과 `SECRET` 문자열이 없음을 확인했다. 최종 큐 상태는 requests/processing/failed가 모두 0건이었다.
- 모델 응답 오류·손상 JSON·QA 거부·필수 결과 필드 오류·민감 결과 로그 비노출과 보안 차단 회귀는 `test_pc_auto_worker.py`, `test_pc_sync.py`, `test_security.py`에서 **41 passed**로 확인했다.
- 25,000자 합성 결과를 격리 큐에 저장하는 테스트도 `COMPLETED`로 통과해 긴 응답이 최종 결과 저장을 막지 않음을 확인했다.
- 미청취 localhost 포트로 연결 불가 상태를 재현했다. 워커는 중단되지 않고 `FAILED` 최종 결과(`PC worker failed: URLError`)를 저장했다.
- Ollama 서버 프로세스를 잠시 중지하는 직접 테스트도 수행했다. 이 PC에서는 서비스가 0.5초 이내 자동으로 재시작되어, 같은 격리 작업이 `COMPLETED`로 처리됐다. 따라서 자동 복구 동작은 확인됐지만, 지속적인 종료 상태는 만들지 않았다.

참고: 직접 pytest 실행은 샌드박스 임시 폴더 권한 문제로 실패할 수 있으므로, 권한이 보장된 격리 임시 경로에서 실행했다. 이는 Qwen 호출 또는 워커 동작 실패가 아니다.

```powershell
$env:PC_QWEN_URL = 'http://127.0.0.1:11434/api/generate'
$env:PC_QWEN_MODEL = 'qwen3:8b'
py C:\AleFrontier\phi-worker\qwen_benchmark.py --runs 1
```

`test_pc_execution_smoke.py`는 실제 Queue까지 포함한 opt-in 통합 테스트이며, 운영 PC에서 통과했다. 재검증할 때는 아래 명령을 사용한다.

```powershell
$env:ALEFRONTIER_RUN_PC_QWEN_SMOKE = '1'
py -m pytest -q C:\AleFrontier\phi-worker\test_pc_execution_smoke.py
```
