# 안전한 Git 동기화

현재 공유 브랜치는 `main`이다. 사용자가 승인한 예약 작업은 **3시간마다 pull → commit → push** 순서로 실행한다. 아래 수동 `sync_git_safely.ps1` 도구는 별도로 유지한다.

## 3시간 자동 동기화

- 작업 이름: `AleFrontier Auto Commit Snapshot`
- 실행 경로: `run_auto_commit_snapshot.cmd` → `auto_commit_snapshot.ps1`
- `git pull --no-rebase --ff --autostash --no-edit`로 upstream을 먼저 병합한다. 로컬 커밋을 재작성하거나 강제 push하지 않는다.
- 추적 중인 미커밋 변경은 Git autostash로 임시 보관 후 복원한다. 미추적 파일은 그대로 두며, 원격 파일과 충돌하면 pull이 중단된다.
- pull 성공 및 충돌 없음 확인 후 기존 방식대로 `git add -A`, 변경 시 스냅샷 커밋, `git push`를 실행한다. 변경이 없어도 pull/push는 수행한다.
- pull 실패, 병합 충돌, autostash 복원 충돌, 진행 중인 Git 작업이 있으면 커밋·push를 중단한다. `git status`와 `git stash list`를 확인하고 사람이 해결한다. 자동 reset·stash 삭제·충돌 해결은 하지 않는다.
- 기존 예약 주기와 실행 조건은 유지한다. 현재 PC 작업은 로그인 세션과 전원 조건의 영향을 받으며, 중복 실행은 `IgnoreNew`로 막는다.
- 저장소 전체 스냅샷이므로 `.gitignore`와 Git 추적 파일 관리가 적용된다. 이 작업은 제품 출시 승인이나 검증 완료를 의미하지 않는다.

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
