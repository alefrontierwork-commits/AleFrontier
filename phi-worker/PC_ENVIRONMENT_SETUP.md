# PC 기준 개발 환경

AleFrontier PC의 기준 런타임은 **Python 3.12.x**다. 개발·테스트·작업 스케줄러는 프로젝트 가상환경을 사용한다.

## 처음 한 번 설정

PowerShell에서 다음을 실행한다.

```powershell
Set-Location C:\AleFrontier\phi-worker
.\setup_pc_environment.ps1
```

이 스크립트는 Python 3.12를 확인하고 `.venv`를 생성한 뒤, 루트의 `requirements-lock.txt`에 고정된 의존성을 설치하고 전체 테스트를 실행한다. `requirements-dev.txt`는 사람이 검토하기 쉬운 직접 의존성 목록이고, 잠금 파일이 양쪽 PC의 재현 기준이다.

패키지만 설치하고 테스트는 나중에 실행하려면 다음을 사용한다.

```powershell
.\setup_pc_environment.ps1 -SkipTests
.\run_tests.cmd
```

## 동기화 규칙

- Git에는 코드, 테스트, 문서, `.env.example`, `requirements-dev.txt`만 반영한다.
- `.env`, 인증서, 토큰, OAuth 자격 증명, 큐, 로그, 보고서, 가상환경, 임시 테스트 폴더는 로컬에만 둔다.
- 실제 환경값은 `.env.example`의 변수 이름을 기준으로 각 PC에서 개별 설정한다.
