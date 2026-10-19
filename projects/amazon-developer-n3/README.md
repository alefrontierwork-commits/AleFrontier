# N3 Amazon Developer — 로컬 프로토타입

기획: [docs/amazon-developer-n3-plan.md](../../docs/amazon-developer-n3-plan.md) · 일정: [압축 일정](../../competitions/amazon-developer-n3-schedule-2026-09-18.md)

계정·AWS·결제·네트워크 없이 Alexa 형식 요청 JSON을 로컬에서 처리한다. 데이터는 `fixtures/`의 합성 값만 쓴다.

## 1일차 (D02+D03, 10/17 예정 → 10/19 수행)

**D02 개발 환경 검증**: Python 3.14.5, pytest 9.1.1, 표준 라이브러리만 사용. ASK CLI·AWS SDK는 설치하지 않았다(무료 개발자 계정이 필요하므로 사람 승인 대상).

**D03 사용자 흐름**

```text
LaunchRequest ─▶ 인사 + 도움말 (세션 유지)
  "오늘 할 일 알려줘" ─▶ GetTodayPlanIntent ─▶ 오늘 항목 최대 3개 + 남은 개수 (세션 유지)
  "도움말" ─▶ HelpIntent (세션 유지)
  알 수 없는 발화·intent ─▶ Fallback: 이해 못함 + 도움말 (세션 유지)
  "그만" ─▶ Stop/Cancel ─▶ 종료 인사 (세션 종료)
형식 오류 요청 ─▶ 안전 거절 (세션 종료)
```

## 2일차 (D04+D05, 10/19)

| 파일 | 내용 |
|---|---|
| `interaction_model/ko-KR.json` | invocation, `GetTodayPlanIntent`(샘플 5), 내장 Help/Stop/Cancel/Fallback |
| `fixtures/requests/*.json` | 합성 요청 8개(정상 5, 미등록 intent, 세션 종료, 형식 오류) |
| `skill.py` | `handle()` 핸들러, 대화 모델 검증, 응답 스키마 검증 |
| `tests/test_skill.py` | 18개 테스트 |

실행:

```bash
python -m pytest -q -p no:cacheprovider projects/amazon-developer-n3/tests
```

2026-10-19 결과는 **18 passed**다.

## 로컬 검증과 콘솔 검증 구분 (N3-05)

| 항목 | 로컬로 충분 | 콘솔·계정 필요 |
|---|---|---|
| 핸들러 분기·응답 형식 | ✅ | |
| 대화 모델 구조(필수 intent, 중복 발화) | ✅ | |
| 실제 한국어 음성 인식·intent 매칭 정확도 | | ✅ Alexa Simulator |
| invocation 이름 사용 가능 여부 | | ✅ 콘솔 빌드 |
| Lambda 엔드포인트 연결 | | ✅ AWS 계정(범위 밖) |

## 판정

현재 판정은 `FREE_LOCAL_VALIDATED`(로컬 범위)다. 콘솔 검증은 무료 Amazon 개발자 계정을 만들어야 해서 `APPROVAL_REQUIRED`로 남긴다. 3~5일차(D06~D14 통합)는 10/20 이후 일정이다.
