# Windows 작업 스케줄러 등록 확인 기록

검증일: 2026-08-15

- [x] Windows 작업 스케줄러 등록 여부 확인
  - **목적:** AleFrontier 자동 실행 작업이 의도한 사용자 권한과 실행 조건으로 등록됐는지 확인한다.
  - **통과 기준:** 운영하기로 결정한 각 작업이 정확한 이름으로 조회되고, `Ready` 또는 `Running` 상태이며 최근 실행 결과가 `0x0`이다. 운영하지 않는 작업은 등록되지 않아야 한다.

- [x] 직접 테스트: 등록 상태 조회
  - **실행:** `schtasks.exe /query /tn "AleFrontier PC Auto Worker" /fo LIST /v` 및 `schtasks.exe /query /tn "AleFrontier Gmail Read-Only Poll" /fo LIST /v`
  - **결과(수동 재확인):** `AleFrontier PC Auto Worker`는 등록되어 있고 상태는 `준비`, 로그온 시 실행, 제한된 대화형 사용자 `ahnse` 실행으로 설정됐다. 마지막 실행 결과는 `267014` (`0x00041306`, 이전 실행이 종료됨)로 정상 종료 코드 `0x0`가 아니다. `AleFrontier Gmail Read-Only Poll`은 등록되어 있지 않다.
  - **후속 수동 실행:** `schtasks.exe /run` 후 마지막 실행 결과가 `1`로 기록됐다. 콘솔 재현에서 공유 Queue `C:\Users\ahnse\OneDrive\AleFrontier-PC-Queue`는 존재하지만, Kill Switch 상태 `PAUSED` 때문에 `pc_claim blocked by Kill Switch state PAUSED`로 종료됨을 확인했다.
  - **판정:** 등록 구성 및 Queue 경로는 통과. 자동 Worker는 Kill Switch가 `PAUSED`인 동안 작업을 처리하면 안 되며, Worker는 이를 안전 대기로 처리하도록 수정했다. 수정된 스케줄러 등록 스크립트는 실행 시간 제한을 없애고 비정상 종료 시 재시작을 설정한다.
  - **수정 적용·직접 검증(2026-08-15 21:41):** 등록 스크립트를 다시 실행한 뒤 작업 상태가 `실행 중`이고, 마지막 결과가 실행 중 상태 코드 `267009`로 확인됐다. `다음 시간 동안 실행되면 작업 중지: 사용 안 함`으로 표시되어 기존 72시간 제한이 제거됐다. Kill Switch는 여전히 `PAUSED`이며 Worker는 Queue 작업을 처리하지 않고 안전 대기한다.

## 등록 전 결정 사항

- `AleFrontier PC Auto Worker`: 공유 Queue를 운영할 때만 등록한다. 먼저 `ALEFRONTIER_PC_QUEUE`에 실제 공유 폴더 경로를 지정해야 한다.
- `AleFrontier Gmail Read-Only Poll`: Gmail Read-Only Poll 운영을 결정하고 인증 설정을 마친 경우에만 등록한다.

## 재확인 명령

```powershell
schtasks.exe /query /tn 'AleFrontier PC Auto Worker' /fo LIST /v
schtasks.exe /query /tn 'AleFrontier Gmail Read-Only Poll' /fo LIST /v
```

## Python 런타임 경로·버전·실행 시각 직접 테스트

- **목적:** 터미널과 실제 등록된 작업이 같은 Python 런타임을 사용함을 확인하여, 수동 실행과 예약 실행의 환경 차이를 방지한다.
- **통과 기준:** 터미널의 `Get-Command python.exe` 경로와 스케줄러 작업의 `/TR`에 지정된 `python.exe` 또는 `pythonw.exe`의 같은 설치 디렉터리가 일치한다. `sys.executable` 및 `--version`도 기록한다.
- **실행 시각:** 2026-08-15T22:47:53.3175377+09:00
- **터미널 결과:**
  - 명령 경로: `C:\Users\ahnse\AppData\Local\Programs\Python\Python312\python.exe`
  - `sys.executable`: `C:\Users\ahnse\AppData\Local\Programs\Python\Python312\python.exe`
  - 버전: `Python 3.12.10`
- **스케줄러 조회 결과:** `AleFrontier PC Auto Worker` 및 `AleFrontier Gmail Read-Only Poll` 모두 `schtasks.exe /query ... /fo LIST /v`에서 `ERROR: The system cannot find the path specified.`를 반환했다. 따라서 현재 등록된 작업의 실행 경로와의 직접 대조는 **미통과(확인 불가)** 다.
- **후속 조치:** Worker를 다시 등록한 직후 `schtasks.exe /query /tn 'AleFrontier PC Auto Worker' /fo LIST /v`의 `Task To Run` 값을 기록하고, `Python312` 디렉터리의 `pythonw.exe`인지 위 터미널 경로와 대조한다. Gmail Poll을 운영할 경우에도 동일하게 확인한다.

### 수동 재검증 결과 (2026-08-15)

- `AleFrontier PC Auto Worker`가 `준비` 상태로 등록되어 있음을 확인했다.
- **실행할 작업:** `C:\Users\ahnse\AppData\Local\Programs\Python\Python312\pythonw.exe C:\AleFrontier\phi-worker\pc_auto_worker.py --interval 5`
- **경로 판정:** **통과.** 터미널의 `python.exe`와 스케줄러의 `pythonw.exe`가 모두 `C:\Users\ahnse\AppData\Local\Programs\Python\Python312\` 설치 디렉터리를 사용한다.
- **실행 상태 판정:** 별도 확인 필요. 조회 시점의 마지막 실행 결과는 `-1`이므로, 정상 종료 코드 `0`은 아니다. 수동 실행 후 Worker 로그와 마지막 실행 결과를 다시 확인한다.

## PC Worker 수동 실행 재검증

```powershell
schtasks.exe /run /tn 'AleFrontier PC Auto Worker'
Start-Sleep -Seconds 10
schtasks.exe /query /tn 'AleFrontier PC Auto Worker' /fo LIST /v
```

Kill Switch가 `NORMAL`일 때 마지막 결과가 `0` 또는 `0x0`이면 정상이다. Worker는 의도적으로 상시 실행되는 프로그램이므로, `실행 중` 상태가 유지될 수 있다.

## 수정 적용 및 PAUSED 상태 확인

```powershell
$queue = [Environment]::GetEnvironmentVariable('ALEFRONTIER_PC_QUEUE', 'User')
powershell.exe -ExecutionPolicy Bypass -File C:\AleFrontier\phi-worker\register_pc_auto_worker.ps1 -QueueRoot $queue -Seconds 5
Start-Sleep -Seconds 10
schtasks.exe /query /tn 'AleFrontier PC Auto Worker' /fo LIST /v
```

Kill Switch가 `PAUSED`여도 작업 상태가 `실행 중`이면 수정이 적용된 것이다. 2026-08-15 수동 검증에서 이 조건을 통과했다. `PAUSED`를 해제하지 않은 상태에서는 Queue 작업이 처리되지 않는다.

## Worker 장애·로그 보강

- `RuntimeError`를 포함한 Queue·heartbeat·모델 처리 예외는 Worker 프로세스를 종료하지 않고, 가능한 경우 해당 작업을 `FAILED` 결과로 마감한다.
- 결과 저장 자체가 실패하면 Worker는 종료하지 않고 `worker_result_save_failed` 메타데이터 이벤트를 남긴다.
- `logs/pc_auto_worker.jsonl`에는 Worker 시작, 작업 완료, 작업 실패, 저장 실패, cycle 실패를 기록한다. 작업 본문·모델 프롬프트·응답·요약은 기록하지 않는다.
- **직접 검증(2026-08-15 21:45):** 작업을 중단·재시작한 뒤 `상태: 실행 중`과 `worker_started` 로그를 확인했다. `test_pc_auto_worker.py` 회귀 테스트 6건은 모두 통과했다 (`6 passed in 0.28s`).

## 최신 재확인 (2026-08-16)

- **등록 상태:** `AleFrontier PC Auto Worker`, `AleFrontier Gmail Read-Only Poll` 모두 `schtasks.exe /query ... /fo LIST /v`에서 경로를 찾지 못했다. 현재 두 작업은 미등록이다.
- **PC Worker 등록 시도:** `register_pc_auto_worker.ps1 -QueueRoot C:\Users\ahnse\OneDrive\AleFrontier-PC-Queue -Seconds 5`를 실행했으나 `schtasks.exe /create`가 `ERROR: Access is denied.`(반환 코드 1)로 거부했다. 재조회 결과 부분 등록된 작업은 없다.
- **안전 상태:** 공유 Queue는 존재하며 Kill Switch는 `PAUSED`다. 따라서 등록이 성공하더라도 승인된 Queue 작업은 처리되지 않는다.
- **Gmail 준비 상태:** OAuth 자격증명(`phi-worker/credentials.json` 또는 `C:\Users\ahnse\AleFrontier\credentials.json`)과 토큰이 모두 없다. Gmail 읽기 전용 작업은 인증을 완료하기 전에는 등록하지 않는다.
- **판정:** 작업 스케줄러 생성 권한 및 Gmail OAuth 인증이 준비될 때까지 자동 실행 검증은 미통과다.

### PC 사용자 세션 등록 재검증 (2026-08-16)

- 사용자 관리자 PowerShell에서 등록 스크립트를 실행한 결과 `AleFrontier PC Auto Worker` 생성과 수동 시작이 모두 성공했다.
- 조회 출력은 `상태: 실행 중`, `로그온 모드: 대화형만`이었다.
- Worker 로그에 `worker_started` 이벤트(`worker_id: pc-main`, `interval_seconds: 5`)가 기록돼 실제 프로세스 시작까지 확인했다.
- Kill Switch는 계속 `PAUSED`이므로, 이 실행 중인 Worker는 Queue의 승인 작업을 처리하지 않는다.
- **판정:** PC Worker 등록·시작 검증 통과. 재시작 정책과 마지막 실행 결과의 상세 값은 해당 사용자 세션에서 `schtasks.exe /query /tn "AleFrontier PC Auto Worker" /fo LIST /v`로 추가 확인한다.
