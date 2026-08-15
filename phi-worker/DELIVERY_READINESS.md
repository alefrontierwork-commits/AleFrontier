# PC Agent 납품 전 최종 검수

`delivery_readiness.py`는 고객 납품 전 내부 검수 보고서를 만든다. 실제 배포·외부 발송·고객 DB 변경은 하지 않는다.

자동 확인:

- 합성 기능·안전 테스트 통과 여부
- 승인 대기 스모크 테스트
- 스모크 테스트의 외부 실행·DB 변경 0건
- 모니터링 보고서 존재
- 로컬 MVP의 중단·복구(실행 중지 및 감사 메타데이터 보존) 기준

사람이 확인할 항목:

- 고객별 사용 가이드, 지원 연락처, 변경 이력
- 고객 데이터·권한·배포 승인
- 고객별 보안 요구와 모니터링 경보 검토

실행:

```powershell
Set-Location C:\AleFrontier\phi-worker
python delivery_readiness.py --output .\reports\delivery-readiness-report.json
```

`automated_gate: PASS`여도 `final_status: HUMAN_APPROVAL_REQUIRED`가 정상이다. 사람의 고객별 승인 없이는 납품·배포할 수 없다.
