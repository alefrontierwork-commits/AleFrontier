# PC Agent 실행 기반

`agent_runner.py`는 첫 PC 내부 Agent의 최소 실행 기반이다.

```text
안전 입력 → Qwen 분석 → 결과 초안 → APPROVAL_PENDING → 내용 없는 감사 로그
```

이 버전은 외부 메시지 발송, 고객 DB 변경, 결제, 배포를 하지 않는다. 개인정보·비밀정보·법적/위험 신호가 있는 입력은 Qwen에 보내기 전에 차단한다.

## 실행

```powershell
Set-Location C:\AleFrontier\phi-worker
python agent_runner.py .\data\agent-request.example.json --output .\reports\agent-result.json
```

`APPROVAL_PENDING` 결과만 정상 완료다. 사람의 명시적 승인이 없는 한 외부 실행 기능은 후속 단계에서도 추가하지 않는다.
