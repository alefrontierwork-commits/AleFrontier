# Tri-AI Studio + STEP 4 local service

원본 스튜디오의 화면을 유지하면서 실행 로직과 Python·n8n 내보내기를 수정했습니다. 기존 간단한 로컬 검토 화면도 계속 제공합니다. 원본 결함과 수정 대응표는 REVIEW.md 및 INTEGRATION.md를 참고하세요.

## 실행

Ollama가 실행되고 `qwen3.5:9b`가 설치된 상태에서:

```powershell
node C:\AleFrontier\tools\local-step4\server.cjs
```

[전체 스튜디오](http://127.0.0.1:8766/studio) 또는 [간단한 로컬 화면](http://127.0.0.1:8766)을 엽니다. 재부팅 후에는 위 명령으로 다시 실행해야 합니다. 터미널에서 실행했다면 Ctrl+C로 종료합니다. `localhost` 대신 지정된 `127.0.0.1` 주소를 사용합니다. 단독 HTML 파일을 더블클릭하면 오프라인 화면과 Python·n8n 내보내기를 볼 수 있으며, 실제 실행은 화면의 **로컬 스튜디오 열기** 링크를 사용합니다.

1. 비밀정보와 고객 원본 데이터를 제거한 요구사항·설계·코드·매뉴얼을 입력합니다.
2. 제거 확인 후 **로컬 모델로 원문 검토**를 누릅니다.
3. 검토 의견과 실행 테스트 결과를 직접 비교합니다. 모델은 코드를 실행하지 않습니다.
4. 보관할 경우 미검증 후보 저장 확인 후 **현재 검토를 후보 JSONL에 추가**를 누릅니다.

`data/candidates.jsonl`에 원문과 모델 의견을 평문 저장합니다. 중복 원문은 추가하지 않으며 브라우저·서버 재시작 후에도 파일은 남습니다. 서버 재시작 후 새 후보 저장은 재검토가 필요합니다. data 폴더는 Git에서 제외됩니다. 별도 동기화 프로그램이나 PC 백업에 의한 유출까지 통제하지는 않습니다.

후보에는 `training_approved: false`, `UNVERIFIED_CANDIDATE`를 기록합니다. JSONL 저장은 학습이 아닙니다. 실제 SFT 전에는 권리 확인, 개인정보 검수, 실행 검증, 오답 수정, 중복 제거, 학습/평가 분리, 학습 도구에 맞는 스키마 변환 및 명시적 승인이 필요합니다. 이 앱은 trusted memory나 모델 가중치를 갱신하지 않습니다.

Modelfile 다운로드는 고정 검토 프롬프트와 기본 모델 설정만 포함합니다. 프로젝트 원문을 SYSTEM에 삽입하지 않습니다. `ollama create`를 실행해도 이 파일만으로 파인튜닝되지는 않습니다.

## 보안 경계와 제한

- 브라우저는 같은 로컬 서버에만 연결합니다. 외부 스크립트, 폰트, CDN이 없습니다. 기본 로컬 모드는 클라우드 API를 호출하지 않습니다. 전체 스튜디오에서 클라우드 모드와 전송 승인을 명시적으로 선택하면 서버가 해당 공급자로 요구사항·설계·코드를 전송합니다.
- 서버는 `127.0.0.1:8766`에만 바인딩하며, 고정 `127.0.0.1:11434` Ollama API에만 연결합니다. 리다이렉트와 원격 모델 메타데이터는 거부합니다.
- Host/Origin 검사, 세션 토큰, CSP를 적용합니다. 이는 같은 PC의 악성 프로그램으로부터의 보호나 사용자별 인증은 아닙니다.
- 개인정보/비밀정보 패턴 검사는 보조 장치이며 완전한 DLP가 아닙니다. 의심 패턴 발견 시 전체 입력을 거부합니다.
- 입력 최대 12KB, 컨텍스트 16,384, 출력 최대 2,048토큰입니다. 자동 절단 대신 입력을 거부하며, 출력 한도 종료·빈 응답·통신 실패는 완료로 처리하지 않습니다.
- 긴 프로젝트는 범위를 나눠 검토해야 합니다. 나눈 검토가 전체 정합성 감사와 같다는 뜻은 아닙니다.
- 모델 의견은 오탐·과장·프롬프트 주입 영향을 받을 수 있습니다. 실행 증거와 인간 검토를 대체하지 않습니다.

## 검증

```powershell
node --test C:\AleFrontier\tools\local-step4\test.cjs
powershell -ExecutionPolicy Bypass -File C:\AleFrontier\scripts\harness_check.ps1
powershell -ExecutionPolicy Bypass -File C:\AleFrontier\scripts\verify.ps1
```

회귀 테스트는 임시 폴더와 가짜 모델만 사용합니다. 실제 모델 연결 시험에는 합성 덧셈 예제만 사용했으며 운영 후보 파일에는 저장하지 않았습니다.

## 구독 CLI 자동화

스튜디오의 실행 모드에서 **구독 CLI · Codex 제작 → Claude 검수 → 로컬 검토**를 선택합니다. 요구사항과 단일 Python 소스 납품 형태를 정하고 민감정보 제거 확인, 구독 CLI 전송·생성 코드 실행 동의를 체크한 뒤 **선택한 모드 실행**을 누릅니다. 이 모드에는 웹 화면의 API 키나 n8n 설정을 사용하지 않습니다.

현재 범위는 표준 라이브러리만 사용하는 작은 단일 파일 Python 도구입니다. Codex가 설계·구현·매뉴얼·unittest를 만들고, Claude가 같은 테스트를 재실행하여 검수합니다. 실제 CLI 명령·테스트 도구 결과가 확인돼야 로컬 STEP 4로 넘어갑니다. 설치, 배포, GUI 패키징, 대형 프로젝트는 이 자동 공정의 범위가 아닙니다.

작업은 data/jobs/<작업 ID>/에 보관합니다. 브라우저 새로고침은 실행 중인 CLI 작업을 취소하지 않으므로 완료까지 탭을 유지하세요. 각 CLI는 최대 15분 후 중단하며 자동 재시도하지 않습니다. 실패한 작업을 완료로 표시하지 않습니다. JSONL 후보 저장은 검토 후 별도로 승인해야 합니다.

Codex는 ChatGPT 로그인, Claude는 claude.ai 구독 로그인을 확인합니다. CLI 자식 프로세스에서는 API 인증·공급자 주소 환경변수를 제외하며 PC의 원래 환경변수는 변경하지 않습니다. 구독 한도·계정 정책은 그대로 적용됩니다. 1~3단계 입력과 산출물은 OpenAI·Anthropic에 전송됩니다. STEP 4 추론만 로컬입니다.

이 모드는 로컬 Windows CLI 구성을 사용하며 Python/n8n 내보내기의 기존 API 모드와 구별됩니다. 현재 공식 문서: [Codex 비대화형 실행](https://learn.chatgpt.com/docs/non-interactive-mode), [Claude Code 프로그램 실행](https://code.claude.com/docs/en/headless).

## Python 내보내기 사용

스튜디오에서 **현재 원문 패킷 JSON 다운로드**와 **multi_ai_runner.py 다운로드**를 선택한 뒤:

```powershell
python multi_ai_runner.py --input artifacts.json --sanitized --output-dir step4-results
```

검토한 원문을 미검증 후보로 보관하려면 `--save-candidate`를 명시합니다. 서버의 단일 누적 파일에 중복 없이 저장하고, 누적 내용을 결과 폴더의 `4_local_llm_training_dataset.jsonl`로 내보냅니다. 출력은 자동 학습에 사용하지 않습니다.

클라우드 생성은 `--cloud`가 있어야 작동합니다. 이때 GEMINI_API_KEY, OPENAI_API_KEY, ANTHROPIC_API_KEY 및 GEMINI_MODEL, OPENAI_MODEL, ANTHROPIC_MODEL 환경변수를 직접 설정해야 합니다. 모델 ID는 계정에서 사용할 수 있는 값을 지정합니다. 모델의 이용 가능성은 별도 확인이 필요합니다. 인증·통신·응답 완결성 오류 시 시뮬레이션으로 대체하지 않고 exit 1로 종료합니다.

## n8n 내보내기

이 폴더의 n8n 2.43.8은 Node 24에서 실행합니다. 런타임 의존성은 `npm ci`로 복원할 수 있습니다. Docker Desktop을 켜거나 Ollama를 외부 주소에 바인딩할 필요가 없습니다.

```powershell
powershell -ExecutionPolicy Bypass -File C:\AleFrontier\tools\local-step4\start_n8n.ps1 -Action import
powershell -ExecutionPolicy Bypass -File C:\AleFrontier\tools\local-step4\start_n8n.ps1 -Action publish
powershell -ExecutionPolicy Bypass -File C:\AleFrontier\tools\local-step4\start_n8n.ps1
```

스튜디오 n8n 탭에 `http://127.0.0.1:5678/webhook/tri-ai-pipeline`을 넣고 **모델 호출 없는 Ping**으로 확인한 뒤 **이 탭에서 연동 사용**을 선택합니다. 전체 실행 버튼은 선택한 모드에 따라 로컬 검토 또는 승인된 클라우드 1~3단계 생성 후 로컬 검토를 수행합니다. 브라우저는 n8n에 직접 연결하지 않고 같은 출처의 로컬 서버를 거칩니다.

모델을 호출하는 Webhook 요청은 로컬 서버의 유효한 `X-Local-Token`이 필요합니다. 스튜디오 서버가 이를 자동 전달합니다. Ping은 모델이나 후보 저장을 호출하지 않습니다. 직접 HTTP 클라이언트를 만들 경우 먼저 로컬 서버 `/api/session`에서 세션을 얻어야 합니다. 서버 재시작 시 토큰이 바뀝니다.

클라우드 분기는 n8n의 Gemini·Codex·Claude HTTP 노드에서 인증을 **Generic Credential Type → Header Auth**로 변경하고 각각 자격증명을 선택해야 합니다. 헤더 이름은 `X-Provider-Key`, 값은 해당 공급자의 키입니다. 내보낸 JSON에는 키가 없으며, 기본 로컬 분기는 이 자격증명을 필요로 하지 않습니다. 모델 ID는 스튜디오 설정 탭의 세 입력값을 사용합니다. 외부 API를 사용하려면 별도 명시적 전송 승인이 필요합니다.

외부 Webhook 주소, 임의 포트, 쿼리 문자열은 거부합니다. n8n Cloud 및 Docker 네트워크 연결은 이 구성의 지원 범위가 아닙니다. n8n 관리 화면 초기 계정 설정은 사용자가 직접 진행합니다. 스크립트는 사용자 계정을 만들지 않습니다.

n8n의 실행 데이터 저장·진단·버전 알림은 비활성화됩니다. 설치된 2.43.8 CLI 게시와 일치하도록 지원되는 시작 활성화 경로(`N8N_USE_WORKFLOW_PUBLICATION_SERVICE=false`)를 사용합니다. 새 버전으로 올릴 때 Webhook 등록을 다시 검증해야 합니다. 현재 버전은 네이티브 실행과 내부 JS runner를 지원하지만 향후 버전에서 폐기 예정 경고를 냅니다. Python runner는 사용하지 않습니다.

## 배포 파일 재생성

```powershell
cd C:\AleFrontier\tools\local-step4
npm run css
node build_studio.cjs
```

`studio.html`, `studio.js`, `studio-ui.js`, `pipeline.js`가 유지보수용 소스입니다. `build_studio.cjs`가 단독 HTML과 n8n JSON을 만듭니다. `prepare_studio.py`는 최초 원본 레이아웃 가져오기 기록이므로 수정 완료된 원본에 다시 실행하지 않습니다.

`verify_runtime.cjs`는 포트 8766·5678이 비어 있을 때만 실행하는 격리 통합 시험입니다. 실제 n8n과 로컬 Ollama를 사용하며 클라우드 공급자는 합성 응답으로 차단합니다. 테스트 데이터는 `verification/` 아래에만 기록됩니다. 운영 서버와 동시에 실행하지 마세요.

## 작업 모델 (2026-10-20)

- 구독 CLI 제작: `gpt-5.6-terra`; 최종 검수: `claude-sonnet-5-5`. 실행 명령에 모델을 명시합니다.
- API·n8n 기본값: `gemini-3.8-flash`, `gpt-5.6-terra`, `claude-sonnet-5-5`. n8n은 스튜디오 입력 모델을 전달합니다.
- Python 내보내기는 같은 기본값을 사용합니다. `GEMINI_MODEL`, `OPENAI_MODEL`, `ANTHROPIC_MODEL` 환경변수로 덮어쓸 수 있습니다.
- 설정 탭의 모델 입력은 API·n8n에만 적용됩니다. 구독 CLI에서는 Gemini를 호출하지 않습니다.
- `node tools/local-step4/verify_models.cjs`: 도구 없이 짧은 실제 Codex·Claude 구독 호출 확인. API 키 환경변수는 자식 프로세스에서 제거됩니다. Gemini API 실호출 검증은 포함하지 않습니다.
