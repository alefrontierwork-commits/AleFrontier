# 노트북-PC 동기화 런북

이 기능은 승인된 업무만 안전하게 PC 큐로 전달하고, PC 처리 결과를 노트북에서 수집하기 위한 기본 동기화 절차입니다.  
메일 본문/첨부/고객 개인식별 정보/자격증명은 큐와 결과 파일에 저장되지 않습니다.

## 공유 큐 폴더(OneDrive 미사용)

노트북과 PC가 동시에 읽고 쓸 수 있는 하나의 공용 폴더를 사용합니다. 예:

```powershell
\\NAS01\AleFrontier\pc_queue
```

### SMB(권장) 접속 방식

- UNC 직접 사용(권장): `\\NAS01\AleFrontier\pc_queue`
- 영구 매핑:

```powershell
net use P: \\NAS01\AleFrontier /persistent:yes /user:DOMAIN\svc_alefrontier
```

실행 전 양쪽 장치에서 동일 값으로 설정:

```powershell
$env:ALEFRONTIER_PC_QUEUE = '\\NAS01\AleFrontier\pc_queue'
```

동일 사용자 권한으로 접근되지 않으면 아래로 즉시 점검하세요.

```powershell
net use
cmdkey /list
Test-Path "\\NAS01\AleFrontier\pc_queue"
Test-Path "\\NAS01\AleFrontier\pc_queue\\requests"
```

운영에서 고정하려면 Windows 환경변수 등록 또는 `control_center_profile.json`에 값을 저장한 뒤 앱을 재시작합니다.

## 표준 워크플로

1. 노트북에서 업무 단계(`Agent 설계·구축`, `테스트·데모`, `운영·개선`)를 `APPROVED`로 변경
2. 업무를 PC 큐로 전송

```powershell
C:\AleFrontier\phi-worker\run_pc_sync.cmd dispatch --work-id work-00001
```

3. PC에서 다음 작업을 수락

```powershell
C:\AleFrontier\phi-worker\run_pc_sync.cmd claim --worker-id pc-main
```

```powershell
# claim 결과가 null이면 즉시 중단(아직 처리할 요청이 없음)
$claimed = .\run_pc_sync.cmd claim --worker-id pc-main
if (-not $claimed) {
  Write-Host "현재 처리 대기 큐가 비어 있습니다."
  return
}
$task = $claimed | ConvertFrom-Json
if (-not $task.task_id) {
  Write-Host "유효하지 않은 claim 응답입니다."
  $claimed
  return
}
.\run_pc_sync.cmd complete --task-id $task.task_id --summary "테스트 완료" --next-action "검수"
```

## 먼저 후보를 먼저 확인하고 보내기 (권장)

```powershell
Set-Location 'C:\AleFrontier\phi-worker'
$env:ALEFRONTIER_AGENT_DATA = 'C:\Users\ahnse\AleFrontier\agent_records.json'
$env:ALEFRONTIER_PC_QUEUE = 'C:\AleFrontier\pc_queue'

# 현재 바로 PC로 보낼 수 있는 APPROVED 항목만 출력
.\run_pc_sync.cmd eligible
```

4. PC 작업 완료 후 결과 보고

```powershell
.\run_pc_sync.cmd complete --task-id pc-work-00002 --summary "테스트 통과" --next-action "릴리스 검수"
```

실패 시에는 `complete` 대신 `fail` 사용:

```powershell
.\run_pc_sync.cmd fail --task-id pc-work-00002 --summary "요건 미충족" --next-action "요건 보완 필요"
```

5. 노트북에서 동기화 반영

```powershell
C:\AleFrontier\phi-worker\run_pc_sync.cmd sync
```

> PowerShell에서 `C:\Users\ahnse\` 같은 사용자 홈 경로에서 `python pc_sync.py ...`를 바로 실행하면 `pc_sync.py`를 찾지 못합니다.
> `run_pc_sync.cmd`는 항상 스크립트 폴더로 이동해서 실행하므로, 가능하면 꼭 `run_pc_sync.cmd`를 사용하세요.

> `<task-id>` 표기는 자리표시자입니다. 실제 명령에서는 `pc-work-xxxxx`처럼 실제 값으로 바꿔야 합니다.

> Windows마다 스크립트 버전이 다를 수 있어 `pc_sync.py --help`의 액션 목록이 달라질 수 있습니다.
> 예전 빌드에서는 `scan-recovery`만 보일 수 있습니다. 지금은 `recover`를 사용하지만, 호환성을 위해 `scan-recovery`도 지원합니다.

## 운영 경계

- 현재는 1대 PC 워커 동작을 기준으로 합니다.
- PC는 큐 항목의 임의 실행을 하지 않으며, 큐는 이미 안전 처리된 사양만 전달받아 결과만 기록합니다.
- 다중 PC/동시 워커가 필요해질 경우 서버형 큐로 확장하세요.
