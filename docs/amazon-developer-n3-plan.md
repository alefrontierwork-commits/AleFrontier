# Project N3 — Amazon Developer 무료 환경 검증 기획서

## 1. 목표

Amazon Developer 생태계에서 개인 결제, 자동 충전, 유료 클라우드 리소스 없이 개발을 시작하고
테스트할 수 있는 최소 경로를 검증한다. 1차 목표는 제품 출시가 아니라, 무료 개발 트랙과
시뮬레이터·에뮬레이터가 실제 개발 흐름을 지원하는지 증거로 확인하는 것이다.

현재 작업 가설은 **Alexa Skills Kit(ASK) 기반 Custom Skill**이다. Notion 원문에는 세부
제품 아이디어나 대상 플랫폼이 없으므로, 이 가설은 첫 단계의 조사·결정 대상이며 확정된
요구사항으로 취급하지 않는다.

## 2. 배경과 문제

Amazon Developer 프로젝트는 계정·클라우드 구성·배포 과정에서 의도하지 않은 비용 또는
개인 결제 수단 연결이 생길 수 있다. 따라서 실제 Amazon 계정 또는 AWS 리소스를 만들기 전에
로컬에서 요청·응답 계약과 대화 흐름을 재현하고, 개발자 콘솔 시뮬레이터가 필요한 범위를
정확히 확인해야 한다.

## 3. 성공 기준

### 무료 환경 검증 완료

다음 조건을 모두 충족하면 “무료 개발 환경 검증 완료”로 기록한다.

1. 무료 개발자 계정, 개발자 콘솔 시뮬레이터, 로컬 도구의 공식 제공 여부를 링크와 함께
   기록한다.
2. 고객·결제·개인정보 없이 만든 합성 요청 5개 이상을 로컬 핸들러에 입력해 정상·오류
   응답을 재현한다.
3. 대화 모델의 invocation, intent, slot, 예외 처리와 예상 응답을 버전 관리 파일로 만든다.
4. 실제 AWS 리소스·결제 수단·자동 충전·외부 게시 없이 로컬 테스트 결과를 남긴다.
5. 개발자 콘솔 시뮬레이터를 사용해야 하는 항목과 로컬 테스트로 충분한 항목을 구분한다.

### 이번 단계에서 하지 않는 일

- Amazon Developer 또는 AWS 계정 생성·프로필 설정
- AWS Lambda, S3, DynamoDB 등 리소스 생성·배포
- 결제 수단, 자동 충전, 유료 API 또는 유료 구독 연결
- Alexa Skills Store 공개, 베타 초대, 외부 사용자 테스트
- 실제 고객 데이터·음성·개인정보 수집 또는 전송

## 4. 대상 플랫폼 결정 게이트

| 후보 | 무료 검증 수단 | 적합 조건 | 현 상태 |
|---|---|---|---|
| Alexa Custom Skill | Developer Console Alexa Simulator, ASK CLI, 로컬 요청 fixture | 음성 명령과 intent 기반 경험이 핵심일 때 | 1차 가설 |
| Alexa+ Add-on | 개발자 콘솔·지원 환경 확인 필요 | Alexa+ 전용 기능이 제품 요구사항일 때 | 요구사항 미확정 |
| Amazon Appstore 앱 | Android/Fire 환경과 앱 배포 요건 조사 필요 | 모바일·Fire TV 앱 자체가 제품일 때 | 요구사항 미확정 |
| AWS 백엔드 서비스 | 로컬 모의 구현과 단위 테스트 | Alexa 외 별도 API·저장소가 필수일 때 | 이번 무료 검증 범위 밖 |

첫 조사 결과가 음성 인터페이스와 무관하면 Alexa 가설을 폐기하고, 새 대상 플랫폼의 공식
무료 개발 경로를 별도 기획서로 다시 작성한다.

## 5. 최소 프로토타입 설계

### 사용자 시나리오

사용자가 “알레프론티어 오늘 할 일 알려줘”와 같은 **합성 예시 발화**를 입력하면, 스킬은
정해진 합성 작업 목록에서 오늘의 항목을 읽어 준다. 실제 일정·Notion·이메일·고객 정보에는
접속하지 않는다.

### 대화 계약

| 요소 | 초기값 |
|---|---|
| Invocation | `알레프론티어 도우미` (콘솔 가용성 확인 전 가안) |
| Intent | `GetTodayPlanIntent`, `HelpIntent`, `StopIntent`, `FallbackIntent` |
| Slot | 초기 버전에서는 없음 |
| 정상 응답 | 합성 목록의 항목 1~3개와 다음 질문 안내 |
| 오류 응답 | 이해하지 못한 발화임을 알리고 도움말을 제시 |
| 데이터 | 저장소의 합성 fixture만 사용 |

### 로컬 구조

```text
synthetic utterance fixture
  -> interaction-model validator
  -> local request fixture
  -> skill handler
  -> response schema validator
  -> test report
```

핸들러는 Alexa 요청·응답 형식을 흉내 낸 JSON만 처리한다. 외부 API, AWS 자격 증명,
네트워크 호출, 영속 저장소는 사용하지 않는다.

## 6. 단계별 실행 계획

| 순서 | 작업 | 산출물 | 검증·중단 기준 |
|---|---|---|---|
| N3-01 | 공식 무료 트랙·시뮬레이터·계정 조건 조사 | 근거 링크와 비용 경계 표 | 카드·AWS 계정·리소스 생성이 필요하면 사람 승인 전 중단 |
| N3-02 | 대상 플랫폼 확정 | 결정 기록 | 음성 제품 요구가 없으면 Alexa 가설 폐기 |
| N3-03 | 합성 대화 모델과 요청·응답 fixture 작성 | interaction model, fixtures, 테스트 명세 | 고객·개인·결제 데이터가 있으면 거절 |
| N3-04 | 로컬 핸들러와 스키마 검증 구현 | 실행 가능한 최소 프로토타입 | 정상·오류 경로 테스트가 모두 통과해야 함 |
| N3-05 | 콘솔 시뮬레이터 필요성 재평가 | 로컬/콘솔 검증 매트릭스 | 콘솔 사용은 계정 생성 승인 후에만 |
| N3-06 | 무료 개발 가능 여부 판정 | 증거 기반 결과 기록 | `FREE_LOCAL_VALIDATED`, `APPROVAL_REQUIRED`, `NOT_FEASIBLE` 중 하나 |

## 7. 비용·보안 경계

- 무료 개발자 계정 또는 AWS 무료 티어 표기는 비용 상한이나 무과금 보증이 아니다.
- AWS Lambda는 공식 문서상 대다수 Alexa Skill 개발에 무료 티어가 충분할 수 있으나,
  계정 생성·결제 수단 등록·리소스 생성은 모두 사람의 명시적 승인 뒤에만 수행한다.
- AWS access key, 토큰, 계정 번호, 결제 정보, 개인식별정보, 원본 고객 데이터는 파일·로그·모델
  프롬프트에 기록하지 않는다.
- 외부 콘솔에 입력하는 내용은 공개 가능한 합성 데이터로 제한한다.

## 8. 확인할 공식 근거

- [Alexa Developer Console에서 Skill 생성](https://developer.amazon.com/en-US/docs/alexa/devconsole/create-a-skill-and-choose-the-interaction-model.html): 개발자 콘솔, 백엔드 선택, AWS 무료 티어 안내.
- [Alexa Skill 테스트와 디버그](https://developer.amazon.com/en-US/docs/alexa/test/test-your-skill-overview.html): Developer Console Alexa Simulator와 ASK CLI 테스트 수단.
- [AWS Lambda로 Custom Skill 호스팅](https://developer.amazon.com/en-US/docs/alexa/custom-skills/host-a-custom-skill-as-an-aws-lambda-function.html): Lambda 무료 티어의 범위와 계정 필요 조건.
- [ASK CLI 시작](https://developer.amazon.com/en-US/docs/alexa/smapi/quick-start-alexa-skills-kit-command-line-interface-beta.html): 무료 Amazon 개발자 계정 및 로컬 CLI 조건.

## 9. 완료 판정과 다음 결정

N3-01~N3-04가 완료되면 다음 중 하나를 선택한다.

- `FREE_LOCAL_VALIDATED`: 로컬 계약·테스트로 개발 시작 가능성이 확인됐다. 실제 콘솔 검증은
  별도 승인 후 진행한다.
- `APPROVAL_REQUIRED`: 콘솔 시뮬레이터 또는 실제 endpoint 검증에 계정·권한·결제 설정이
  필요하다. 필요한 정확한 행동과 비용 위험을 제시하고 사람 승인을 기다린다.
- `NOT_FEASIBLE`: 제품 요구사항이 유료 서비스나 실제 기기 없이 검증되지 않는다. 요구사항을
  줄이거나 다른 플랫폼을 선택한다.
