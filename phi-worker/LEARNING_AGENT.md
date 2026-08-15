# PC Qwen 지속 개선 Agent

`learning_agent.py`는 운영 메타데이터를 분석해 Qwen에게 개선 후보 10개를 생성하도록 요청하는 PC용 내부 Agent다. 이 프로그램은 분석 전용이며 모델 재학습, 운영 설정 변경, 외부 메시지 발송, 배포를 수행하지 않는다.

## 입력 규칙

입력은 JSONL이며, 다음과 같은 비식별 운영 메타데이터만 허용한다.

```json
{"event_type":"classification","component":"sales-agent","outcome":"ok","duration_ms":240,"occurred_on":"2026-08-13"}
```

이메일·전화번호·주민등록번호·비밀키·토큰·비밀번호·법률·의료·범죄·해킹 등 민감 또는 위험 신호가 있는 레코드는 전체가 제외된다. 불명확한 원본 고객 데이터는 입력하지 않는다.

## 실행

```powershell
Set-Location C:\AleFrontier\phi-worker
python learning_agent.py .\data\safe_observations.example.jsonl --output .\reports\improvement-candidates.json
python -m unittest test_learning_agent.py
```

Qwen/Ollama는 `OLLAMA_URL`, `QWEN_MODEL` 환경 변수로 설정한다. 보고서는 후보 10개와 제외 건수만 포함하며 원본 데이터는 저장하지 않는다.

실제 운영을 시작하면 `safe_observations.example.jsonl`을 복사해 별도의 `safe_observations.jsonl`을 만들고, 승인된 비식별 메타데이터만 추가한다. 원본 고객 데이터·대화·문서는 이 입력 파일에 넣지 않는다.

## 개선 재학습 루프

Qwen은 네 개발 영역(실행 기반, 테스트, 로그·모니터링, 최종 검수)의 초안을 만든다. Claude와 Codex는 10개 각각에 의견을 남긴다. 그 의견은 안전 필터를 거쳐 Qwen의 **다음 개선 버전 생성**에 반영된다.

```powershell
python learning_agent.py .\data\safe_observations.example.jsonl --reviews .\data\review-opinions.example.json --output .\reports\improvement-candidates-v2.json
```

`--reviews` 파일에는 비식별화된 의견만 넣는다. 고객명, 고객 문서 원문, 개인정보, 비밀키, 내부 주소, 계약·분쟁 정보는 넣지 않는다. 이 과정은 프롬프트·지식·개선안의 재학습 루프이며, 모델 가중치를 바꾸는 파인튜닝은 아니다.

## 승인 흐름

1. Qwen: 개선 후보 10개 및 네 개발 영역의 초안 생성
2. Claude: 10개 각각에 고객 범위·업무 품질·안전성 의견과 보완 사항 기록
3. Codex: 10개 각각에 구현 가능성·보안·테스트·롤백 의견 기록
4. Qwen: 검수 의견을 반영한 다음 개선 버전 생성
5. 사람: 구현·비용·배포·고객 반영 최종 승인

승인 전 어떤 후보도 코드나 운영 환경을 변경해서는 안 된다.
