# AleFrontier 구축 현황 및 다음 단계

## 현재 완료

- 노트북 Phi-4-mini 설치 및 GPU 구동
- AleFrontier 전용 Phi 모델 및 한국어 정책
- Ollama localhost 제한 및 인터넷 차단
- Python Rule Engine과 Router
- JSON 구조화 출력
- Prompt Injection 탐지
- `PUBLIC` / `INTERNAL` / `CONFIDENTIAL` / `SECRET` 보안 정책
- `SECRET` 데이터의 LLM 파이프라인 차단
- Phi 판단 실패 또는 추가 검토 시 Qwen 라우팅 구조
- Qwen Gateway 호출을 위한 TLS 및 Bearer Token 설정 구조
- PC 로컬 Ollama `qwen3:8b` 실제 연결 및 GPU 실행 확인 (2026-08-15)
- PC Worker Qwen 어댑터의 실제 JSON 응답 및 성능 샘플 기록: `phi-worker/PC_QWEN_VALIDATION.md`

## 다음 작업 순서

### 1. 노트북 Phi 최종 회귀 테스트

- 기존 테스트 전체 통과 확인
- email, retail 등 AI 오탐 테스트
- `SECRET` 입력이 실제로 Phi를 호출하지 않는지 확인
- Ollama 인터넷 차단 상태 재확인

### 2. PC Qwen 구축 (로컬 모델 연결 완료)

로컬 Ollama `qwen3:8b` 모델을 설치하고 PC Worker 기본값으로 설정했다. 실제 어댑터 호출과 GPU 실행은 확인했다. 더 큰 모델로 변경할 때만 PC의 CPU, RAM, GPU, VRAM을 재확인해 14B/30B급 모델을 재선정한다.

- GPU 가속 확인 (완료: `ollama ps`에서 100% GPU)
- Qwen 전용 System Prompt 작성
- Phi보다 강한 추론 능력을 허용하되 권한은 제한
- 외부 인터넷 접근을 기본 차단

### 3. 노트북 ↔ PC 보안 통신

- PC에 Qwen Gateway 구축
- 노트북에서 PC로 향하는 연결만 허용
- 인증서 기반 TLS 적용
- Bearer Token 인증
- 허용 IP와 포트를 최소화
- Prompt Injection 입력 자동 전달 금지
- `SECRET` 데이터 전송 금지

### 4. Router에서 실제 Qwen 호출 연결

최종 흐름은 다음과 같다.

```text
Phi 판단 어려움
    ↓
Router
    ↓
보안 정책 검사
    ↓
PC Qwen Gateway
    ↓
Qwen
    ↓
JSON 결과
    ↓
Router
```

### 5. Phi ↔ Qwen 통합 테스트

- 쉬운 문제는 Phi에서 종료
- 어려운 문제는 Qwen으로 승급
- 무관 공고는 Python Rule Engine에서 종료
- Injection은 `SECURITY_REVIEW`
- `SECRET`은 `BLOCK`
- PC가 꺼져 있어도 안전하게 실패

### 6. Codex 연결

Codex는 코드 작성, 수정, 리팩터링, 테스트, 디버깅 등 개발 작업을 전담한다. Codex로 전달하기 전에도 동일한 보안 게이트를 통과시킨다.

### 7. 운영 자동화

- Windows 시작 시 필요한 서비스 자동 실행
- 로그 및 실패 기록
- 모델별 처리량 측정
- Qwen 승급률 측정
- `SECURITY_REVIEW` 기록
- 장애 발생 시 안전 종료

## 목표 구조

```text
AleFrontier Router
        │
  ┌─────┼─────┐
  ▼     ▼     ▼
Python  Phi  SECURITY
Rules   노트북 Gate
  │     │
  └──┬──┘
     │ 어려운 작업
     ▼
  PC Qwen
     │ 개발 작업 필요
     ▼
   Codex
     │
     ▼
  최종 결과
```

## 즉시 다음 작업

PC 사양(CPU, RAM, GPU, VRAM)을 확인하고, 그 결과에 따라 가장 적합한 Qwen 모델을 선정한다. 이후 인터넷 차단을 기본값으로 두고 PC Qwen을 보수적으로 구축한다.
