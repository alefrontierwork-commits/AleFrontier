# PC Agent 강도 높은 로컬 시뮬레이션

이 테스트는 Qwen을 실제 호출하지 않고 모의 응답과 합성 데이터만 사용한다. 고객 데이터·외부 메시지·DB 변경·배포는 없다.

검증 범위:

- 입력·출력 계약과 승인 대기 상태
- 개인정보·비밀키·법률 민감 정보 차단
- 프롬프트 인젝션 차단
- 모델 출력에 포함된 민감정보 차단
- Qwen 장애·형식 오류 안전 종료
- 100개 퍼즈 입력
- 32개 동시 요청
- 승인·반려 생명주기

```powershell
Set-Location C:\AleFrontier\phi-worker
python agent_simulation.py --output .\reports\agent-simulation-report.json
```

`release_gate: PASS`는 PC 내부 시뮬레이션 통과를 뜻한다. 실제 고객 파일럿·외부 시스템 연결·배포 승인은 포함하지 않는다.
