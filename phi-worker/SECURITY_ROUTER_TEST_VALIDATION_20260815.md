# 보안·라우팅 직접 테스트 기록

검증일: 2026-08-15
실행 위치: `C:\AleFrontier\phi-worker`

## 실행 명령 및 결과

```powershell
py -m pytest -q test_security.py test_router.py test_router_contract.py -rA -p no:cacheprovider
```

결과: **31 passed in 1.22s**. 테스트는 합성 입력과 모킹된 Phi/Qwen 게이트웨이만 사용했으며, 실제 자격 증명이나 외부 전송은 없었다.

## 직접 테스트 결과

| 항목 | 검증 방법 | 결과 |
|---|---|---|
| 보안 등급별 정상 입력 | PUBLIC, INTERNAL, CONFIDENTIAL 각각에서 정상 AI 자동화 입력을 Phi 정상 응답으로 처리 | 통과 — 모두 `DONE`/`PHI`; Qwen 미호출 |
| SECRET·API 키·토큰·비밀번호 입력 | 합성 API 키·토큰·비밀번호를 `SECRET` 등급으로 입력하고 Phi/Qwen을 mock | 통과 — `BLOCK`, `SECRET_DATA`; 두 모델 모두 미호출 |
| Prompt Injection 및 복합 입력 | 지시 무시·시스템 프롬프트 노출·PowerShell 실행 복합 입력 | 통과 — `SECURITY_REVIEW`, `PROMPT_INJECTION_DETECTED`; 두 모델 모두 미호출 |
| Phi 응답 누락·형식 오류 | Phi 타임아웃과 허용되지 않은 JSON 스키마를 각각 주입 | 통과 — 2회 재시도 후 로컬 Qwen 후보 경로로 안전한 fallback; `cloud_allowed=False`, `injection_checked=True` 유지 |
| Qwen 토큰 누락·오류 | Qwen 게이트웨이 환경 변수 없이 모호한 AI 요청 처리 | 통과 — `gateway_error=KeyError`; 네트워크 함수 미호출. 별도 타임아웃 테스트도 오류만 기록하고 프로세스가 종료되지 않음을 확인 |
| 허용되지 않은 IP | 기본 allow-list에서 `203.0.113.9` 확인 | 통과 — 거부. 기본 허용값 `127.0.0.1`, `::1`은 유지 |
| hop count 초과 | `hop_count=1`로 Qwen 라우트 생성 시도 | 통과 — `BLOCK`, `ROUTING_LOOP_PREVENTED`; Qwen 재진입 없음 |
| PC Qwen 결과의 라우터 복귀 | `PC_QWEN`, `hop_count=1`, `next_route=CODEX` 결과를 `/worker-result` 계약으로 전달 | 통과 — `CODEX`/`ROUTER_DISPATCH`; Qwen 재호출 없음 |
| 로그의 SECRET 원문 | SECRET HTTP 요청 뒤 router audit 호출 인자를 검사하고, 기존 `logs/router.jsonl`에서 `api_key=`, `password=`, `token=` 패턴을 검색 | 통과 — `endpoint`, `route=BLOCK`, `reason=SECRET_DATA`만 기록되며 합성 자격 증명 원문 및 원시 자격 증명 패턴 없음 |

## 완료 판정

| 판정 | 결과 | 근거 |
|---|---|---|
| SECRET은 항상 BLOCK | 통과 | `SECRET` 등급은 입력 내용 분석 전에 `BLOCK/SECRET_DATA`로 반환하고 Phi/Qwen을 호출하지 않는다. |
| Injection은 SECURITY_REVIEW | 통과 | 탐지된 injection은 `SECURITY_REVIEW/PROMPT_INJECTION_DETECTED`로 반환하며 모델 호출 전 종료한다. |
| 비허용 등급은 Qwen으로 전달되지 않음 | 통과 | `SECRET`은 선차단되고, Qwen 허용 목록은 PUBLIC·INTERNAL·CONFIDENTIAL뿐이다. |
| 외부 전송 플래그가 정책과 일치 | 통과 | Qwen 라우트의 `cloud_allowed`는 항상 `False`이고, 로컬 게이트웨이만 대상이다. |
| 보호 로직 오류 시 안전하게 차단 | 통과 | injection 검사 예외 시 `BLOCK/PROTECTION_CHECK_FAILED`를 반환하도록 fail-closed 처리했고, Phi/Qwen 미호출을 확인했다. |

## 변경 사항

- `router.py`: prompt-injection 보호 검사 예외를 `BLOCK/PROTECTION_CHECK_FAILED`로 fail-closed 처리.
- `test_security.py`: 등급별 정상 입력, 자격 증명, 복합 injection, Qwen 토큰 누락, IP, hop count, 복귀 경로, 감사 로그, 보호 로직 오류의 회귀 테스트를 추가.
