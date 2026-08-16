# Python 런타임 및 pytest 직접 검증 기록

검증일: 2026-08-15

## 목적과 통과 기준

- 새 PowerShell에서 `python.exe`가 의도한 설치 경로와 버전으로 실행돼야 한다.
- 수동 `pytest`가 정상 시작·완료되고 실패가 없어야 한다.
- `run_tests.cmd`와 수동 실행은 같은 Python 및 pytest 인수로 같은 결과를 반환해야 한다.
- 작업 스케줄러는 터미널 Python과 같은 설치 디렉터리의 실행 파일을 사용해야 한다.

## 직접 테스트 결과

- **실행 시각:** 2026-08-15T22:50:21.9083613+09:00 (새 PowerShell 확인), 2026-08-15T22:52:10.9534842+09:00 (최종 경로·버전 재확인)
- **새 PowerShell Python:**
  - 명령 경로 및 `sys.executable`: `C:\Users\ahnse\AppData\Local\Programs\Python\Python312\python.exe`
  - 버전: `Python 3.12.10`
  - 판정: **통과**
- **수동 pytest:** `ALEFRONTIER_PC_QUEUE`·`TEMP`·`TMP`를 `run_tests.cmd`와 동일하게 설정하고 같은 pytest 인수로 실행했다.
  - 결과: `121 passed, 1 skipped in 2.28s`
  - 판정: **통과**
- **`run_tests.cmd`:**
  - 결과: `121 passed, 1 skipped in 2.31s`
  - 판정: **통과**
- **결과 일치:** 두 실행 모두 실패 0건, `121 passed, 1 skipped`다. 실행 시간 차이는 허용 범위다.
  - 판정: **통과**
- **작업 스케줄러 실행 경로:** 사용자의 수동 조회 결과에서 `AleFrontier PC Auto Worker`는 다음 작업을 사용한다.
  - `C:\Users\ahnse\AppData\Local\Programs\Python\Python312\pythonw.exe C:\AleFrontier\phi-worker\pc_auto_worker.py --interval 5`
  - 터미널의 `python.exe`와 같은 `Python312` 설치 디렉터리다.
  - 판정: **통과**

## 참고: 샌드박스 재현 시 권한 오류

제한된 실행 환경에서 생성된 pytest 임시 폴더는 `WinError 5`를 일으킬 수 있었다. 일반 사용자 권한으로 재실행한 위 두 직접 테스트는 모두 통과했으므로, 이는 프로젝트 테스트 실패가 아니라 제한된 실행 환경의 임시 폴더 ACL 차이로 판정한다.

## Python 실행 경로 재검증 (2026-08-16)

- **실행 시각:** 2026-08-16 (Asia/Seoul)
- **`where.exe python`:**
  - `C:\Users\ahnse\AppData\Local\Programs\Python\Python312\python.exe`
  - `C:\Users\ahnse\AppData\Local\Microsoft\WindowsApps\python.exe`
- **`where.exe py`:** `C:\Users\ahnse\AppData\Local\Programs\Python\Launcher\py.exe`
- **직접 실행:**
  - `python --version` → `Python 3.12.10`
  - `py --version` → `Python 3.12.10`
  - `python -c "import sys; print(sys.executable)"` → `C:\Users\ahnse\AppData\Local\Programs\Python\Python312\python.exe`
  - `py -3.12 -c "import sys; print(sys.executable)"` → `C:\Users\ahnse\AppData\Local\Programs\Python\Python312\python.exe`
- **판정:** `python` 및 `py` 명령이 정상 Python 3.12.10 설치본으로 실행된다. Python 3.11 이상 기준과 실행 경로 복구 기준을 모두 **통과**했다.
