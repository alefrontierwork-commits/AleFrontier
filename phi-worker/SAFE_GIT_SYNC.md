# 안전한 Git 동기화

현재 공유 브랜치는 `main`이다. 3시간 예약 작업은 승인 목록에 고정된 파일만 수신·커밋·전송한다. 아래 수동 `sync_git_safely.ps1` 도구는 별도로 유지한다.

## 3시간 자동 동기화

- 작업 이름: `AleFrontier Auto Commit Snapshot`
- 실행 경로: `run_auto_commit_snapshot.cmd` → `auto_commit_snapshot.ps1`
- 실행 엔진은 `approved_snapshot.py`이다. 승인 목록은 저장소·OneDrive 밖 `%LOCALAPPDATA%\AleFrontier\auto-snapshot\approved.json`에 둔다. 빈 목록에서는 커밋·push하지 않는다.
- 승인 항목은 현재 `main` 커밋, 추적 중인 UTF-8 파일의 상대 경로, 바이트 수, SHA-256을 고정한다. 5MB를 넘거나 삭제·비밀정보 형식이 의심되는 파일은 거부한다. 승인된 경로만 스테이징한 뒤 실제 스테이징 범위와 Git blob을 재검사한다.
- 기존 스테이징·충돌·추적 파일 삭제·미전송 로컬 커밋이 있으면 중단한다. 원격에 새 커밋이 있고 로컬 변경도 있으면 병합하지 않고 중단한다. 로컬이 깨끗할 때만 원격을 fast-forward로 받는다.
- push 실패 시 로컬 커밋을 보존한다. 성공 후 사용한 승인 목록을 로컬에 보관하고 활성 목록은 비운다. 실행 결과와 중단 코드는 `%LOCALAPPDATA%\AleFrontier\auto-snapshot\snapshot.jsonl`에 남긴다. 로그에는 파일 본문과 인증정보를 넣지 않는다.
- 재검토할 파일은 사람이 변경 내용을 확인한 뒤 승인 목록의 경로·바이트 수·SHA-256을 갱신해야 한다. 목록을 편집하는 행위가 전송 승인이다. 자동 reset·clean·force push는 없다.
- 기존 예약 주기와 실행 조건은 유지한다. 현재 PC 작업은 로그인 세션과 전원 조건의 영향을 받으며, 중복 실행은 `IgnoreNew`로 막는다.
- 이 작업은 제품 출시 승인이나 검증 완료를 의미하지 않는다. 미추적 파일은 자동 전송 대상이 아니다.

## 수동 동기화 도구의 원칙

- 수정할 장치에서는 먼저 `Status`를 확인한다.
- `Update`는 작업 폴더가 깨끗하고, 이 장치에 미전송 커밋이 없을 때만 `git fetch`와 `git pull --ff-only`를 실행한다.
- 수정 파일·생성 로그·미완성 작업이 있으면 병합하지 않고 즉시 중단한다.
- 작업을 원격에 올릴 때는 파일을 검토한 뒤 사람이 명시적으로 `git add`, `git commit`, `git push`를 실행한다.

## 장치별 사용법

각 장치에서 `C:\AleFrontier\phi-worker`로 이동한 뒤 실행한다.

```powershell
# 변경 여부만 확인 (파일을 바꾸지 않음)
.\sync_git_safely.ps1 -Action Status

# 안전 조건을 만족할 때만 원격 변경 수신
.\sync_git_safely.ps1 -Action Update
```

`WorkingTreeClean : True`, `Ahead : 0`이면 Update가 가능하다. `Behind` 값은 Status에서는 마지막 fetch 시점 기준이며, Update가 최신 원격 상태를 확인한다.

## 코드 변경을 올리는 절차

```powershell
Set-Location C:\AleFrontier
git status --short
git add <검토한-파일-경로>
git commit -m "변경 내용"
git push
```

위 수동 도구는 자동 add·commit·push를 하지 않는다. 예약 스냅샷은 별도의 승인된 경로다. 토큰·인증서 등 비밀정보를 추적 파일에 넣지 않는다.

## Update가 중단된 경우

오류 메시지와 `git status --short` 결과를 확인한다. 스크립트는 stash, reset, merge를 자동으로 실행하지 않는다. 변경을 보존한 채 판단이 필요한 상황이므로, 결과를 공유한 뒤 다음 조치를 정한다.
