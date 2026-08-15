# PC Agent 테스트 환경

합성 데이터만 사용하는 자동 테스트 환경이다. 결과 보고서에는 원문 입력을 남기지 않는다.

테스트 범위:

- 정상 입력
- 누락 입력
- 모호한 입력
- 중복 입력
- 개인정보 포함 입력 차단
- 지원하지 않는 요청 유형 차단

실행:

```powershell
Set-Location C:\AleFrontier\phi-worker
python agent_test_harness.py .\data\agent-test-cases.example.json --output .\reports\agent-test-report.json
```

`release_gate`가 `PASS`여야 다음 단계(로그·모니터링 또는 배포 전 검수)로 넘어갈 수 있다. 이 테스트는 외부 메시지 발송과 DB 변경이 0건인지도 확인한다.
