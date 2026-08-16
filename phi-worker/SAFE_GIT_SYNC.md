# 안전한 Git 동기화

이 프로젝트는 두 장치가 같은 `codex/alefrontier-baseline-20260816` 브랜치를 사용한다. 자동화는 **원격 변경을 안전하게 받는 것**까지만 담당한다. 자동 커밋이나 자동 push는 하지 않는다.

## 원칙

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

자동으로 모든 파일을 add하거나 커밋하지 않는다. 토큰, 인증서, `.venv`, 로그, 결과 파일은 Git에 올리지 않는다.

## Update가 중단된 경우

오류 메시지와 `git status --short` 결과를 확인한다. 스크립트는 stash, reset, merge를 자동으로 실행하지 않는다. 변경을 보존한 채 판단이 필요한 상황이므로, 결과를 공유한 뒤 다음 조치를 정한다.
