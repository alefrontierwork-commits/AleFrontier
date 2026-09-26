# AleFrontier 디스코드 관제 봇

## 현재 제공 범위

대표가 디스코드에서 장부에 기록된 팀별 진행 상태를 조회합니다. `/관찰`을 실행하면 본인에게만 보이는 응답을 15초마다 최대 10분 갱신하며 `/중지`로 종료합니다. 지정한 서버·채널·사용자만 이용할 수 있습니다. 봇 실행 PC의 전원과 인터넷 연결이 유지되어야 합니다.

이 버전은 명령형 대화 봇입니다. 자유로운 자연어 질문을 LLM으로 해석하거나, AI에 작업을 시키거나, 승인·발행을 수행하지 않습니다. 기존 장부와 관제실 파일을 읽으며 Codex 대화, Notion, 블로그 관리자 화면을 자동 수집하지 않습니다. 각 도구의 작업이 원본 장부에 기록되어야 조회에 반영됩니다.

## 명령

| 명령 | 결과 |
|---|---|
| `/현황` | 6개 팀의 단계별 상태와 장부 작업 수 |
| `/팀` | 팀 선택과 미완료 단계 최대 8개, 전체 합계 |
| `/블로그` | blog 업무의 제작·검증·외부 실행 단계 기록 |
| `/승인대기` | 초안 검토 후보와 외부 실행 대기 수. 확정 승인 요청과 구분 |
| `/상태` | 데이터 연결 여부, 실제 장부 이벤트 시각, 조회 시각 |
| `/관찰` | 15초 간격 현황 갱신. 한 사용자당 한 관찰, 최대 10분 |
| `/중지` | 내 관찰 종료 |
| `/도움말` | 명령과 제공 범위 |

## 서버가 없는 경우 준비 순서

1. 디스코드 계정으로 로그인합니다. 왼쪽 서버 목록의 **서버 추가 + → 직접 만들기**에서 `AleFrontier` 서버를 만듭니다. [공식 서버 생성 안내](https://support.discord.com/hc/en-us/articles/204849977-How-do-I-create-a-server)
2. 서버에 비공개 텍스트 채널 `alefrontier-관제`를 만듭니다. 본인과 설치할 봇이 채널을 볼 수 있도록 설정합니다. [공식 채널 권한 안내](https://support.discord.com/hc/en-us/articles/10543994968087-Channel-Permissions-Settings-101)
3. [Discord Developer Portal](https://discord.com/developers/applications)에서 **New Application**으로 전용 앱 `AleFrontier Status`를 만듭니다. **Bot**에서 봇 계정을 확인하고 필요할 때 **Reset Token**으로 토큰을 준비합니다. 기존 다른 용도의 앱을 재사용하지 않는 편이 관리하기 쉽습니다.
4. 앱의 **OAuth2 → URL Generator**에서 `bot`, `applications.commands`를 선택하고 서버에 설치합니다. 이 봇에는 채널 보기와 응답에 필요한 권한만 부여합니다. 관리자 권한, 멤버 목록·메시지 내용 관련 Privileged Intents는 필요하지 않습니다. 서버의 채널 권한에서도 봇의 접근을 허용합니다. [discord.py 공식 봇 생성·설치 안내](https://discordpy.readthedocs.io/en/stable/discord.html)
5. 이 구현은 Gateway 방식입니다. 앱의 **Interactions Endpoint URL**은 비워 둡니다. [Discord 상호작용 수신 방식](https://docs.discord.com/developers/interactions/receiving-and-responding)
6. 디스코드 **사용자 설정 → 고급 → 개발자 모드**를 켭니다. 서버 아이콘, 관제 채널, 본인 프로필의 메뉴에서 각각 ID를 복사합니다. 실행기에 서버 ID, 채널 ID, 본인 사용자 ID를 차례로 입력합니다. [공식 ID 확인 안내](https://support.discord.com/hc/en-us/articles/206346498-Where-can-I-find-my-User-Server-Message-ID)
7. 아래 최초 연결 명령을 실행합니다. 토큰은 실행기의 숨김 입력창에만 입력합니다. 소스 파일이나 채팅에 붙여넣지 않습니다. 입력한 토큰은 파일에 저장하지 않고 해당 실행 프로세스에만 전달하며 종료 후 임시 환경 변수에서 제거합니다.
8. 연결 메시지가 뜨면 지정 채널에서 `/도움말`, `/상태`, `/현황`, `/관찰`, `/중지` 순서로 확인합니다. 서버 설치·토큰 입력·실제 디스코드 응답은 사용자의 설정 후에 검증할 수 있습니다.

## 실행

PowerShell에서 프로젝트 폴더로 이동합니다.

```powershell
Set-Location C:\AleFrontier
```

라이브러리는 현재 작업 환경에 설치했습니다. 다른 PC나 새 가상환경에는 먼저 설치합니다.

```powershell
& .\phi-worker\.venv\Scripts\python.exe -m pip install -r .\phi-worker\requirements-discord.txt
```

외부 접속 없이 현재 원본을 확인하는 로컬 미리보기입니다.

```powershell
powershell -ExecutionPolicy Bypass -File .\phi-worker\run_discord_status_bot.ps1
```

최초 연결은 아래 명령으로 실행합니다. 입력한 서버에 8개 명령을 등록하고 봇을 연결합니다. 등록은 같은 이름의 명령만 추가·갱신하며 다른 명령을 일괄 삭제하지 않습니다.

```powershell
powershell -ExecutionPolicy Bypass -File .\phi-worker\run_discord_status_bot.ps1 -Connect -RegisterCommands
```

이후 연결은 `-RegisterCommands`를 생략할 수 있습니다. 종료는 실행창에서 `Ctrl+C`입니다.

```powershell
powershell -ExecutionPolicy Bypass -File .\phi-worker\run_discord_status_bot.ps1 -Connect
```

관제실의 업무 파일을 함께 조회하려면 실제 `work_items.json` 위치를 지정합니다. 아래 경로는 예시이므로 사용하는 경로로 바꿉니다.

```powershell
powershell -ExecutionPolicy Bypass -File .\phi-worker\run_discord_status_bot.ps1 -Connect -WorkItems 'C:\AleFrontier\Shared\Data\work_items.json'
```

다른 장부는 `-Ledger '절대경로\orchestration.sqlite3'`로 지정합니다. 기본 장부는 `C:\AleFrontier\.orchestration\orchestration.sqlite3`입니다. 파일이 없거나 손상되면 연결 안 됨·오류를 표시하고 정상 작업 0건으로 처리하지 않습니다.

자동화된 실행 환경에서는 다음 환경 변수를 미리 설정할 수 있습니다. 토큰을 영구 환경 변수나 설정 파일에 저장하는 절차는 이 버전에서 제공하지 않습니다.

- `ALEFRONTIER_DISCORD_GUILD_ID`
- `ALEFRONTIER_DISCORD_CHANNEL_ID`
- `ALEFRONTIER_DISCORD_USER_IDS` — 여러 ID는 쉼표로 구분
- `ALEFRONTIER_DISCORD_BOT_TOKEN` — 프로세스 범위에서 전달

## 팀 표시 방식

기존 7개 팀 장부를 마이그레이션하지 않고, 단계별 기능을 새 조직의 조회 화면에 투영합니다. 팀 합계는 직원 수나 프로젝트 수가 아니라 단계 수입니다.

| 기존 workflow 또는 단계 | 표시하는 팀 |
|---|---|
| discovery | 기획·리서치팀 |
| research, rnd | 연구개발팀 |
| technical, product, deqa | 제품·개발팀 |
| blog | 마케팅·판매팀 |
| operations, business, cs | 운영·관리팀 |
| 모든 workflow의 verify, quality 단계 | 품질·검수팀으로 우선 분류 |
| 그 외 알 수 없는 workflow | 미분류로 별도 집계 |

동일 작업의 제작과 검증이 다른 팀에 보일 수 있습니다. `/현황`의 고유 장부 작업 수와 단계 수를 구분합니다. 관제실 파일은 별도 집계하며 두 원본을 합산하지 않습니다.

## 표시와 권한의 한계

- RUNNING 임대가 만료되었으면 실행 중 대신 임대 만료로 표시합니다. 조회가 원본 상태를 바꾸지는 않습니다.
- 최근 장부 이벤트가 5분 이상 없으면 작업자 생존 여부 확인 불가라고 표시합니다. 조회 성공이 AI 작업자의 실제 실행을 증명하지 않습니다.
- `DRAFT`는 검토 후보이고 외부 `PENDING`은 선행 작업을 기다릴 수도 있습니다. 명시적 승인 요청 상태가 없어 확정 승인 대기 수를 제공하지 않습니다.
- 블로그 단계의 DONE은 발행 완료를 보장하지 않습니다. 발행 URL·플랫폼 통계·Notion 일정은 미연결입니다.
- 디스코드에는 고정 상태명, 합계, 시간, 작업 식별자의 해시 참조만 전달합니다. 제목, 원문, 고객 정보, 토큰, 로컬 경로, 증거 파일 내용은 전송하지 않습니다.
- 본인 전용 응답도 Discord 서비스로 전송되는 데이터입니다. 서버·채널·사용자 ID로 접근을 제한하고, 전체 메시지 내용을 읽는 권한은 사용하지 않습니다.
- 관찰 갱신은 해당 명령에서 시작한 제한된 세션입니다. 종료 뒤 자동 알림이나 예약 작업은 남지 않습니다. 봇 프로세스가 꺼지면 새 명령에 응답할 수 없습니다.

## 검증 결과와 남은 단계

2026-09-20 기준 봇 단위·어댑터 테스트 28개, 기존 orchestration 관련 테스트를 합한 60개가 통과했습니다. 네트워크 호출은 모의 처리했고 합성 데이터로 검증했습니다. `audioop` 관련 경고 1개는 discord.py의 Python 3.12 상위 라이브러리 경고이며 음성 기능은 사용하지 않습니다.

`scripts/harness_check.ps1`은 통과했습니다. `scripts/verify.ps1`은 기존 제품 01의 배송 ZIP과 워크북 불일치에서 중단되었습니다. 이 때문에 저장소 전체 검증은 통과로 표시하지 않습니다. 기존 제품 파일은 변경하지 않았습니다.

실제 장부를 로컬 미리보기로 읽는 것은 확인했습니다. 디스코드 로그인, 명령 등록, 서버 권한, 휴대폰 응답, 10분 실제 관찰은 서버와 앱을 만든 뒤 확인해야 합니다. 연결 전에는 실시간 운영 완료로 판단하지 않습니다.

Discord는 최초 응답에 시간 제한이 있고 상호작용 토큰은 15분 동안 유효하므로, 봇은 먼저 비공개 응답을 보류 처리하고 관찰을 10분으로 제한합니다. [공식 상호작용 응답 규칙](https://docs.discord.com/developers/interactions/receiving-and-responding)
