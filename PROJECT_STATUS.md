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

## 다음 작업 순서

### 1. 노트북 Phi 최종 회귀 테스트

- 기존 테스트 전체 통과 확인
- email, retail 등 AI 오탐 테스트
- `SECRET` 입력이 실제로 Phi를 호출하지 않는지 확인
- Ollama 인터넷 차단 상태 재확인

### 2. PC Qwen 구축

PC의 CPU, RAM, GPU, VRAM을 먼저 확인한 뒤 적절한 Qwen 7B/14B/30B급 모델을 선정한다.

- GPU 가속 확인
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

#### Worker 중복 실행 점검 — 노트북 기준

- [x] 노트북 작업 스케줄러에 `PC Auto Worker`/Worker 작업이 등록·실행되지 않음
- [x] 노트북에서 `pc_auto_worker.py`가 실행 중이지 않음
- [x] 노트북은 공유 Queue를 소비하지 않음
- [x] 노트북의 `AleFrontier-Client`, `AleFrontier-Router`만 각각 1개씩 실행 중
- [x] Worker 중복 실행 없음 확인
- [ ] PC 작업 스케줄러에 PC Worker 작업이 등록·실행 중인지 확인
- [ ] PC에서 `pc_auto_worker.py`가 단일 프로세스로 실행 중인지 확인
- [ ] PC Worker만 공유 Queue를 소비하고 있는지 확인
- [ ] PC와 노트북 사이에 Queue 소비자 중복이 없는지 확인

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

## 테스트 기록

PC와 노트북 간 결과 차이를 추적하기 위해 실행 환경별로 아래 기록을 누적한다.

| 실행 환경 | 실행 일시 (KST) | Python | 총 테스트 | passed | skipped | failed |
|---|---|---|---:|---:|---:|---:|
| 현재 작업 환경 | 2026-08-15 17:32:10 +09:00 | 3.12.13 | 81 | 81 | 0 | 0 |
| 현재 작업 환경 (추가 직접 테스트) | 2026-08-15 18:53:35 +09:00 | 3.12.13 | 87 | 87 | 0 | 0 |
| PC | 미실행 | - | - | - | - | - |

- [x] 테스트 총 수와 실패 수 기록
- [x] 직접 테스트 결과 기록
- [ ] PC와 노트북 간 테스트 결과 차이 비교

### 감사 로그 생성 및 실패 이벤트 기록

- [x] 목적·통과 기준 정리
- [x] 직접 테스트 완료 — `phi-worker/test_audit_log.py`: `1 passed` (2026-08-15, KST)
- [x] 수동 테스트 완료 — `manual_test` / `FAILED` / `TIMEOUT` 이벤트가 `C:\AleFrontier\manual-audit.jsonl`에 정상 기록됨 (2026-08-15, KST)
- 확인 내용: `FAILED` 상태와 `TIMEOUT` 오류 코드가 JSONL 감사 로그에 기록되고, 프롬프트·메일 본문이 기록되지 않음
- 참고: 전체 회귀 테스트는 81개가 모두 통과했으나, pytest 종료 단계에서 Windows 임시 디렉터리 정리 권한 오류가 발생해 프로세스 종료 코드는 1로 반환됨

### 암호화 백업 생성·복호화·복원 일치 확인

- [x] 목적·통과 기준 정리
- [x] 직접 테스트 완료 — `phi-worker/test_encrypted_backup.py`: `2 passed` (2026-08-15, KST; pytest 종료 시 Windows 임시 디렉터리 권한 오류로 프로세스 코드는 1)
- 확인 내용: Fernet 암호화 백업을 생성한 뒤 복호화하고 별도 디렉터리에 복원했으며, 5개 백업 대상 파일의 내용이 원본과 모두 일치함

### 작업 생성·상태 변경·승인 상태 확인

- [x] 목적·통과 기준 정리
- [x] 직접 테스트 완료 — 임시 데이터 디렉터리 및 GUI에서 작업 생성 → `DRAFT` 확인 → `APPROVED` 상태 변경 → 승인 상태 확인 (2026-08-15, KST)
- 확인 내용: `work-00001`이 생성되고 초기 상태가 `DRAFT`였으며, 상태 변경 후 `APPROVED`가 유지됨. 검수 상태 화면에서 최종 승인 `PENDING`, Phi 학습 `WAITING_FOR_APPROVAL`을 확인함. Codex/Claude 검수 URL 미설정 경고는 확인했으나 본 테스트 범위에는 영향 없음
- 회귀 확인: `test_usage_flow.py`, `test_task_board.py`, `test_review_pipeline.py`에서 14개 테스트 통과. pytest 종료 단계의 Windows 임시 디렉터리 권한 오류로 프로세스 종료 코드는 1

### 잘못된 작업 ID와 필수 필드 누락 처리

- [x] 목적·통과 기준 정리
- [x] 직접 테스트 완료 — `test_pc_sync.py`, `test_job_recommendation.py`에서 잘못된 작업 ID와 `job_id`·`title`·`description` 누락을 각각 검증 (2026-08-15, KST)
- 확인 내용: 존재하지 않는 PC 작업 ID는 `KeyError`, 필수 입력 필드 누락·빈 값은 `ValueError`로 거부됨

### 추천 결과의 JSON 형식과 필수 필드 확인

- [x] 목적·통과 기준 정리
- [x] 직접 테스트 완료 — `test_job_recommendation.py`에서 추천 결과의 필수 키와 값 구조를 확인 (2026-08-15, KST)
- 확인 내용: `job_id`, `platform`, `title`, `score`, `recommendation`, `reasons`, `risks`, `next_action`, `requires_human_approval` 필드가 JSON 직렬화 가능한 결과에 포함됨
- 수동 테스트 완료 — PowerShell에서 추천 결과 생성 및 `json.dumps` 직렬화를 직접 실행 (2026-08-15 18:56:50 KST)
- 수동 확인 내용: 완전한 입력은 `RECOMMEND` 및 필수 필드를 반환했고, 예산·기한 없는 입력도 `SKIP` 결과를 정상적으로 JSON 직렬화함
