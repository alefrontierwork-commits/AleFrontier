# AleFrontier 로컬 업무 보조 AI

Gemma4 12B 기반 업무 모델은 `alefrontier-local`이며, Qwen3.5 9B 기반 업무 모델은
`alefrontier-qwen`입니다.
설치 성공 여부와 검증 결과는 `specs/tasks/TASK-2026-LOCAL-ASSISTANT-INSTALL.md`에서 확인합니다.
진행 중인 설치의 실제 상태는 `outputs/local-ai-install/gemma4-12b/installation-status.json`에
기록됩니다. `waiting_for_download`는 다운로드 대기, `verified`는 검증 성공,
`failed`는 오류 확인이 필요한 상태입니다. 다운로드 중에는 노트북을 켜 두고 절전을 피합니다.

## 사용

설치 후 Ollama 앱에서 `alefrontier-local`을 선택하거나 터미널에서 실행합니다.

```powershell
ollama run alefrontier-local --think=false
```

Qwen 기반 모델을 사용하려면 다음을 실행합니다.

```powershell
ollama run alefrontier-qwen --think=false
```

일반 업무는 추론을 끈 상태로 시작합니다. 복잡한 계획을 검토할 때는 채팅에서
`/set think`로 켜고, `/set nothink`로 끕니다. 추론을 켜면 응답 시간이 늘어날 수 있습니다.
`/bye`로 종료합니다. 문맥 기본값은 8,192토큰이며 출력 상한은 2,048토큰입니다.

예시 요청:

- "아래 가상 문의에서 요구사항·누락 정보·확인 질문을 정리해줘: …"
- "데이터 클렌징 템플릿의 제공 기능은 다음과 같아. 과장 없이 FAQ 초안을 작성해줘: …"
- "아래는 코드가 계산한 검사 결과야. 고객에게 설명할 문장과 확인할 사항을 작성해줘: …"
- "아래 주간 업무를 우선순위와 완료 기준으로 나눠줘. 없는 일정은 추측하지 마: …"

모델은 작업 폴더나 최신 Notion 내용을 자동으로 읽지 않습니다. 관련 자료를 직접
제공해야 하며, 원본 고객 데이터·인증정보 대신 가상 또는 비식별 자료를 사용합니다.
현재 구성은 채팅과 초안 작성용입니다. 파일 편집·메일 발송·게시·명령 실행 도구는
연결되어 있지 않습니다. 기존 Phi 라우터와 PC Qwen 운영 설정은 그대로 유지합니다.

## 재구성

기본 모델을 다운로드한 후 저장된 설정으로 다시 만들 수 있습니다.

```powershell
ollama create alefrontier-local -f C:\AleFrontier\phi-worker\local-assistant\Modelfile
```

모델 지침은 파인튜닝이나 자동 학습이 아닙니다. 바뀐 사업 맥락을 반영하려면
Modelfile을 수정하고 위 명령으로 다시 생성합니다.

이 기기는 Ollama의 인터넷 연결을 방화벽으로 차단하고 있습니다. 기본 모델을
새로 다운로드할 때는 명시적 승인 후 관리자 권한으로
`scripts/download_local_assistant_model.ps1`을 실행합니다. 이 스크립트는 확인된
차단 규칙 2개만 잠시 비활성화하고 정상 종료·오류 시 `finally`에서 복원합니다.
강제 종료나 전원 차단 후에는 두 규칙의 활성화 여부를 직접 확인해야 합니다.

## 검증

```powershell
C:\AleFrontier\phi-worker\.venv\Scripts\python.exe C:\AleFrontier\phi-worker\local-assistant\smoke_check.py
ollama ps
powershell -ExecutionPolicy Bypass -File C:\AleFrontier\scripts\harness_check.ps1
powershell -ExecutionPolicy Bypass -File C:\AleFrontier\scripts\verify.ps1
```

스모크 검사는 합성 입력의 정보 추출, 누락값, 한국어 설명을 확인합니다.
업무 전반의 정확성을 보증하는 평가가 아니며, 계산·코드·수식은 별도 실행 검증이
필요합니다. 결과와 생성 속도는 `outputs/local-ai-install/smoke-result.json`에 저장됩니다.

## 공식 자료

- https://ollama.com/library/gemma4:12b
- https://docs.ollama.com/modelfile
- https://docs.ollama.com/capabilities/thinking
