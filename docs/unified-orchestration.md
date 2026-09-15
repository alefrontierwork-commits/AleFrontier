# AleFrontier 통합 오케스트레이션

현재 조직·신규 계약은 [여섯 팀 + 공통 검수 운영 모델](six-team-operating-model.md)을 따른다. 아래 4/6단계 설명은 기존 version 1 기준이다. version 2는 verify와 report 사이 quality 단계가 추가된다.

## 목적과 현재 구현 범위

현재 상태: **여섯 팀·공통 검수 코드 반영, 운영 예약 연결 미활성**. 최신 전용 테스트 29개와 Harness 통과, 전체 검증은 232 passed / 1 skipped로 종료 코드 0이다. 과거 Studio 오류는 이번 실행에서 재현되지 않았다. 기존 오전 9시 예약은 변경하지 않았다. 아래 예약 적용 절차는 연결할 실행 계약이며, 이미 연결된 상태를 뜻하지 않는다.

DE·QA, 제품 제작, 블로그, 운영 작업을 하나의 실행 장부에서 관리한다. 예약은 언제 시작할지를 결정하고, 오케스트레이터는 어떤 작업을 누가 어떤 근거로 다음 단계에 넘길지를 관리한다. Codex가 실제 구현과 연결 도구 호출을 맡는다.

이번 버전은 로컬 SQLite 조정 계층과 CLI다. Python이 Codex·Qwen·Claude·Notion·Gmail API를 직접 호출하거나 PC 전원을 켜는 서버는 아니다. 검증 통과 후 기존 오전 9시 Codex 예약에 이 절차를 연결한다. 도구 연결이나 권한이 없으면 실패를 기록한다. GUI 관제실에는 아직 새 장부 화면을 넣지 않았다.

## 역할과 기존 구성 요소

운영·사업·CS 팀의 배정, 담당 업무, 인계 절차는 [팀 운영 명세](orchestration-teams.md)를 따른다. 운영/DE·QA는 운영팀, 사업/제품/블로그는 사업팀, 문의 분류·답변 초안은 CS팀에 배정한다. `teams`, `status --team`, `claim --team`, `handoff` 명령을 추가했다. 모델·고객 발송을 새로 자동 실행하지 않는다.

| 영역 | 담당 | 연결 방법 |
|---|---|---|
| 일정·요구사항 | Notion / 작업 명세 | 날짜, 안정적인 작업 ID, 출처, 승인 범위를 읽어 실행 계약을 등록 |
| 공통 조정 | `phi-worker/orchestration.py` | 의존 작업, 담당 역할, 점유, 재시도, 증거, 전달 receipt를 SQLite에 저장 |
| 실제 구현 | Codex | 제품·블로그·DE·QA 각 경로에서 구현하고 파일 근거를 남김 |
| 보조 생성 | 기존 `pc_auto_worker.py` | 필요할 때 합성 예시·초안 요청. 응답은 build 입력으로만 사용 |
| 검증 | 테스트 CLI / Codex | 실제 프로세스 종료 코드와 출력으로 판정 |
| 최종 검수 | Claude 등 승인된 검토자 | 필요한 인수 게이트에서 결과를 재현. 연결되지 않았으면 미실행으로 표시 |
| 원본 보고 | Notion 커넥터 | 전체 보고서 저장 및 fetch 대조. 로컬에 receipt 파일 보존 |
| 본인 보고 | Gmail 커넥터 | 원본 링크와 상세 본문 발송. 메시지 ID 보존 |
| 중단 제어 | 기존 `automation_control.py` | 기존 큐의 Kill Switch가 점유·heartbeat를 차단 |
| 운영 기록 | 기존 Obsidian 이벤트 스크립트 | 변경·검증·외부 결과의 메타데이터 기록 |

기존 `workflow_gates.py`는 Qwen 초안과 여러 검토자의 순서를 검사하는 별도 기능이다. 이를 이번 공통 실행 장부로 간주하지 않는다. 기존 큐와 관제실의 고객·작업 기록도 덮어쓰지 않는다.

## 전체 흐름

```mermaid
flowchart TD
  S[오전 9시 Codex 예약 또는 사용자 요청] --> I[일정·승인된 작업 계약 확인]
  I --> Q[공통 장부: 의존성·중복·중단 상태 확인]
  Q --> P[plan: 요구사항과 완료 기준]
  P --> B[build: 제품 / 블로그 / DE·QA / 운영]
  B --> V[verify: 실제 테스트·근거 대조]
  V --> R[report: 상세 결과와 쉬운 설명]
  R --> N[archive: Notion 원본 저장 확인]
  N --> M[mail: 본인 발송과 메시지 ID]
  B --> F[실패·중단: 작업은 미완료 유지]
  V --> F
  F --> IR[독립 장애 보고: 결과·원인·다음 행동]
  IR --> N
```

archive와 mail은 `deliver=true`로 명시된 계약에만 포함된다. 이 값은 승인 자체를 만들지 않는다. 실제 커넥터 호출 전 원래 사용자 승인 범위와 수신자를 확인한다. 이미 승인된 DE·QA 보고는 매번 재승인하지 않는다.

## 네 가지 작업의 구체적 연결

| 종류 | 입력과 실행 경로 | verify에 필요한 근거 | 종료 경계 |
|---|---|---|---|
| `deqa` | 당일 Notion 상세 명세 → `learning/90-day-data-engineering-extreme-qa/` | 해당 기능 테스트 + Harness + 전체 검증 | 당일 보고 및 승인된 본인 메일 |
| `product` | 승인된 제품 작업 명세 → `products/` 또는 Studio 결과물 | 제품별 수식/데이터/경계 검증 + 저장소 검증 | 내부 제작물·보고. 마켓 등록/판매는 별도 승인 |
| `blog` | 승인된 발행 일정의 작성 과제 → 기존 블로그 생성기/플랫폼 검사기 | 출처·내용·플랫폼 규칙·파일 결과 점검 | 검증된 원고·보고. WordPress 실제 게시는 별도 승인 |
| `operations` | 승인된 운영/수정 요청 → 해당 관리 스크립트 | 해당 기능·복구 테스트 + 저장소 검증 | 가역적인 내부 결과·보고. 보안 변경은 별도 승인 |

제품과 블로그의 실행 시각·분량을 임의로 새로 정하지 않는다. 기존 일정에서 당일 작업을 가져오거나 승인된 manifest의 due에 따른다. 날짜가 없는 아이디어·작업 명세 초안은 자동 제작 대상으로 승격하지 않는다. 다른 예약·수동 작업도 이 장부를 사용해야 상호 배제가 적용된다. 기존 독립 Git 스냅샷이나 사용자의 편집을 OS 수준으로 잠그지는 않는다.

## 상태와 복구

| 상태 | 뜻 | 다음 행동 |
|---|---|---|
| PENDING | 아직 점유하지 않음 | 선행 단계·날짜·역할 확인 |
| RUNNING | 한 실행자가 토큰으로 점유 | 15분 만료 전에 heartbeat |
| DONE | 근거와 필요한 receipt가 있음 | 후속 단계 허용 |
| FAILED | 근거 있는 실패, 3회 미만 | 원인에 따른 수정 후 재시도 |
| HOLD | 점유 만료 또는 3회 실패 | 자동 개발 중단, 실제 프로세스 상태·증거 검토 |
| UNKNOWN | 외부 요청 결과 불명확 | Notion/보낸편지함 조회, 재전송 금지 |

한 장부 전체에서 RUNNING은 한 개만 허용한다. 따라서 저장소를 수정하는 여러 업무가 동시에 실행되지 않는다. 작업이 오래 걸리면 단계 사이 또는 긴 도구 호출 전에 heartbeat로 점유를 갱신한다. 기본 15분이 지났다면 예전 토큰으로 완료할 수 없다.

HOLD/UNKNOWN은 일반 작업 점유를 막는다. 중단된 프로세스가 실제로 종료되었는지 확인하기 전 재점유하지 않는다. 장애 보고 계약(`incident_for`)은 독립적으로 보고·저장·메일만 수행할 수 있어 실패한 구현이 보고까지 막지 않는다. 장애 보고가 끝나도 원래 구현 상태는 HOLD/FAILED로 남는다. Notion 장애 때문에 메일까지 갈 수 없는 경우에는 기존 예약의 로컬 대기 보고 및 실패 메일 절차를 사용하고 장부는 미완료로 보존한다.

외부 동작이 발생하지 않았다는 증거를 확인한 경우만 `reconcile`한다. 이미 성공한 외부 동작의 receipt를 찾았으면 `confirm_delivery`로 완료를 복원하고 재발송하지 않는다. 실패 3회 뒤 `reconcile`로 횟수를 초기화할 수 없다. 새 근거와 사용자 판단에 따른 새 수정 계약을 원래 작업과 연결한다.

## 실행자용 CLI

작업 위치는 `C:\AleFrontier`. 기존 Python 환경을 사용한다. 공통 상태 위치는 `.orchestration/`. 운영 큐 경로는 기존 `ALEFRONTIER_PC_QUEUE` 설정을 유지한다. 기본 경로와 운영 큐가 다르면 `--queue`로 정확한 기존 경로를 전달한다. 테스트 전용 큐를 운영에 지정하지 않는다.

```powershell
.\phi-worker\.venv\Scripts\python.exe .\phi-worker\orchestration.py --root .orchestration status
.\phi-worker\.venv\Scripts\python.exe .\phi-worker\orchestration.py --root .orchestration enqueue .orchestration\inbox\approved-task.json
.\phi-worker\.venv\Scripts\python.exe .\phi-worker\orchestration.py --root .orchestration claim --owner codex-daily --role codex
```

manifest 예시: 아래 문서는 형식 예시이며 실제 작업 등록·완료 증거가 아니다.

```json
{
  "key": "DEQA-2026-09-09",
  "workflow": "deqa",
  "source": "실제로 조회한 일정의 Notion URL",
  "authority": "사용자 승인 대화 또는 승인된 작업 명세 경로",
  "due": 0,
  "priority": 80,
  "prerequisites": [],
  "deliver": true
}
```

`due`는 Unix 초다. 0은 이미 실행 시점이 된 요청에만 사용한다. 미래 작업은 실제 시각을 넣는다. 같은 key·같은 계약을 다시 넣으면 기존 작업을 돌려준다. 같은 key로 범위·의존성·전달 설정을 바꾸면 충돌로 거절한다. 선행 계약을 먼저 등록해야 하므로 순환 의존성을 만들 수 없다.

claim이 반환한 `id`, `token`, `kind`, `source`, `authority`를 읽고 해당 단계만 실행한다. `role`은 Codex가 수행할 모드 선택이며 새로운 AI 에이전트나 권한을 생성하지 않는다. `verification`은 실제 테스트 실행, `notion`·`gmail`은 기존 커넥터 호출을 의미한다. Qwen을 반드시 호출하는 단계는 없다.

```powershell
# 반환된 실제 값으로 STEP_ID와 TOKEN을 대체한다.
.\phi-worker\.venv\Scripts\python.exe .\phi-worker\orchestration.py --root .orchestration heartbeat --step STEP_ID --token TOKEN
.\phi-worker\.venv\Scripts\python.exe .\phi-worker\orchestration.py --root .orchestration finish --step STEP_ID --token TOKEN --evidence .orchestration\evidence\actual-result.json
# 외부 단계는 실제 Notion URL 또는 Gmail message ID를 --receipt로 추가한다.
# 실패 시 finish 대신 fail, 응답 불명확 시 fail --uncertain을 사용한다.
```

내부 파일 단계는 비어 있지 않은 증거 파일이 필요하다. verify 단계는 다음 형식의 JSON이 추가로 필요하다. 실제 명령 출력 전체는 별도 로그에 저장하고 SHA-256을 계산한다. 예시 문자열을 그대로 제출하면 검증 근거가 되지 않는다.

```json
{"checks":[{"command":["실제로 실행한 프로그램", "인수"],"exit_code":0,"skipped":0,"log":"실제 로그 절대 경로","sha256":"그 로그의 실제 SHA-256"}]}
```

모든 필수 검증을 checks에 포함한다. 실패·건너뜀·해시 불일치는 완료를 막는다. 전체 검증에 기존 선택적 테스트 건너뜀이 있더라도 현재 엄격한 게이트는 HOLD를 유지한다. 검증을 누락하거나 결과를 만들어 통과시키지 않는다. 범위를 바꾸려면 별도 검토가 필요하다.

이 계층은 제출한 증거의 존재·해시·형식을 검사한다. 명령의 실제 실행 여부나 필수 검증 목록 전체를 암호학적으로 보증하는 독립 검증 서버는 아니다. 실제 도구 호출 결과를 저장하는 실행자의 책임은 그대로이며 모델 자기평가 JSON은 증거로 사용하지 않는다. SQLite와 증거 디렉터리는 신뢰된 로컬 실행자가 관리한다.

## 매일 예약에서 적용할 절차

1. 기존 당일 일정 조회와 승인 확인을 유지한다. 이미 보고·발송 완료한 과거 작업을 장부 도입 때문에 재실행하지 않는다.
2. 아직 미실행인 당일 DE·QA와, 승인된 `.orchestration/inbox/`의 product/blog/operations 계약을 공통 장부에 등록한다. source·authority를 실제로 읽고 승인·날짜·범위를 확인한다.
3. 역할별 claim을 확인한다. 모든 역할에서 null이면 미래 일정 또는 선행 작업/중단 상태를 확인하고 상태를 보고한다. 무한 폴링하지 않는다.
4. 단계별 산출물, 실제 테스트 로그, 원본 보고서, 외부 receipt를 저장하며 finish/fail을 호출한다. 같은 토큰을 다른 프로세스에 넘기지 않는다.
5. 장애 시 `incident_for`에 원래 key를 지정한 `operations` 보고 계약을 등록해 원래 작업을 미완료로 유지한 채 상세 보고를 남긴다.
6. 같은 날 여러 업무가 끝났다면 날짜·업무별 실행키로 연결하고, 이메일은 중복 여부를 확인한다. 기존 DE·QA 보고서 형식과 본인 수신자 승인을 유지한다.
7. 모든 저장·검증·외부 쓰기는 기존 Obsidian 이벤트 스크립트로 기록한다. 메일주소·원문 개인정보·비밀을 상태 장부의 source/authority나 이벤트에 넣지 않는다.

## 아직 자동으로 연결하지 않은 영역

- 제품/블로그 Notion 일정의 범용 자동 수집기는 없다. 현재 실행자는 커넥터에서 일정과 승인 범위를 읽어 계약으로 변환한다.
- 기존 관제실 GUI, 독립 Qwen 큐, Git 자동 스냅샷은 새 SQLite 장부를 자동 사용하지 않는다.
- Claude 자동 호출·최종 인수는 미연결이다. 호출하지 않았는데 검수 완료라고 쓰지 않는다.
- 외부 저장과 로컬 완료 사이에는 원자적 트랜잭션이 없다. UNKNOWN/receipt 조회로 복구하며 정확히 한 번 전송을 보장하지 않는다.
- 제품 판매, WordPress 게시, 고객 발송을 위한 별도 승인·전달 어댑터는 이번 버전에 없다.

이 경계 안에서 먼저 실제 일일 실행을 관찰하고, 검증된 경로부터 기존 관제실과 입력 어댑터를 연결한다.
