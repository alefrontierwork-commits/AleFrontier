# PC Agent 로그·모니터링

`monitoring_report.py`는 `agent_runner`의 내용 없는 감사 로그를 집계한다. 고객 요청 원문·토큰·개인정보는 읽거나 보고서에 넣지 않는다.

집계 항목:

- 승인 대기 완료 수, 차단 수, 실패 수, 성공률
- 평균·최대 처리시간
- 오류·차단 유형
- 로그 손상, 처리 지연, 실패 발생 경보

실행:

```powershell
Set-Location C:\AleFrontier\phi-worker
python monitoring_report.py --output .\reports\agent-monitoring-report.json
```

경보는 운영 검토를 위한 신호일 뿐, 자동 재시도·자동 배포·외부 작업을 수행하지 않는다.
