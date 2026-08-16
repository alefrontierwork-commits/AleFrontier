# TLS 서비스 자동 시작

이 문서는 수동으로 검증한 Router와 Qwen Gateway를 로그인 후 자동으로 실행하는 방법이다.

## 구성

- **노트북:** `AleFrontier-Router-TLS` 작업이 `start_router_tls_service.ps1`을 실행한다.
- **PC:** `AleFrontier-Qwen-Gateway-TLS` 작업이 `start_qwen_gateway_tls_service.ps1`을 실행한다.
- 두 시작 스크립트는 사용자 환경 변수에서 토큰을 읽고, 인증서 파일이 있는지 확인한 뒤 프로젝트 `.venv`의 Python 3.12을 실행한다.
- 표준 출력과 오류는 Git에 올리지 않는 `C:\AleFrontier\service-logs\`에 기록된다. 토큰 내용은 기록하지 않는다.

## 실행 순서

1. 새 스크립트를 두 장치에 동기화한다.
2. 기존 수동 Gateway와 Router를 `Ctrl+C`로 종료한다.
3. PC에서 관리자 PowerShell을 열고 `register_qwen_gateway_tls_task.ps1`을 실행한다.
4. 노트북에서 관리자 PowerShell을 열고 `register_router_tls_task.ps1`을 실행한다.
5. 각 장치에서 작업을 한 번 실행하고, 8090/8080 리스너와 TLS 통합 테스트를 확인한다.

기존 `AleFrontier-Router` 작업은 이전 Python 및 인증서 설정을 사용하므로 계속 **Disabled** 상태로 둔다. 새 `AleFrontier-Router-TLS` 작업이 확인된 뒤에도 기존 작업을 다시 활성화하지 않는다.

## 상태 조회

```powershell
schtasks.exe /query /tn 'AleFrontier-Qwen-Gateway-TLS' /fo LIST /v
schtasks.exe /query /tn 'AleFrontier-Router-TLS' /fo LIST /v
Get-Content C:\AleFrontier\service-logs\qwen-gateway.stderr.log -Tail 50
Get-Content C:\AleFrontier\service-logs\router.stderr.log -Tail 50
```
