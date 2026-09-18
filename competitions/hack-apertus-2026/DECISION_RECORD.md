# Hack Apertus 2026 — 결정 기록 (A-3)

**작성일:** 2026-09-16
**대회:** [Hack Apertus](https://hackapertus.devpost.com/) — 온라인 단계 2026-10-01 ~ 2026-10-16 12:00 CEST
**선택 트랙:** 2B. Own Project (직접 문제 정의 + Apertus 기반 프로토타입)

## 트랙 선택 근거

4개 서브트랙(1A Red-Teaming, 1B Swiss Voices, 2A Academia Challenges, 2B Own Project) 중
2B를 선택했다. 1A/1B는 결함 발견·지역화 평가 중심이라 완주해도 재사용 가능한 산출물이
남지 않는다. 2A는 파트너사 과제 목록이 아직 공개되지 않아 의존 위험이 있다. 2B는
AleFrontier의 "검증된 데이터 업무 도구" 생산 방향과 직접 연결되고, 기존 자산
(`products/01-data-cleaning-toolkit`, `products/opencv-openproof`의 증거 게이트 설계)을
재사용해 제출까지의 위험을 줄일 수 있다.

## 문제 정의

지저분한 표 형태 데이터(CSV/스프레드시트)를 정리할 때, 규칙 기반 스크립트는 "이 셀이
왜 의심스러운지"를 사람이 이해할 수 있는 말로 설명하지 못한다. 사용자는 자동 수정 결과를
근거 없이 신뢰하거나 전부 수동으로 재검토해야 한다.

**해결 방향:** Apertus를 "설명 계층"으로 붙여, 규칙 기반 정리 스크립트(기존
`data_cleaning_toolkit`)가 표시한 의심 셀마다 (1) 왜 의심스러운지, (2) 어떤 수정을
제안하는지를 자연어로 생성하게 하고, 사람이 각 제안을 수락/거부하는 검증 루프를 만든다.
모델은 최종 수정 여부를 결정하지 않는다 — OpenProof와 동일하게 "증거 + 제안"까지만 하고
사람이 판단한다.

## 대상 사용자

소상공인·1인 셀러 수준의 스프레드시트 운영자. 데이터 엔지니어링 배경이 없어 정리 스크립트의
출력(에러 코드, 로그)을 그대로 이해하기 어렵고, "왜"를 알아야 스스로 판단해서 수락할 수 있는
사람.

## 성공 지표

- 합성(비고객) 더러운 CSV 표본에서, Apertus가 생성한 설명 중 사람이 "말이 된다"고 판단하는
  비율 (질적 평가, 표본 수와 판정 기준을 결과 기록에 남긴다)
- 모델이 원본 규칙 기반 스크립트가 잡아내지 못한 의심 셀을 추가로 찾아내는지 여부 (있다면
  사례로 기록)
- 제출 마감(10/16)까지 실행 가능한 데모 1개 + 결정 기록 1개를 완성하는 것 — 등수·상금은
  성공 지표에 포함하지 않는다

## 범위 밖 항목

- 실제 고객 데이터 사용 금지 — 합성 데이터만 사용 (AleFrontier 운영 원칙)
- 모델의 자동 수정 실행(사람 승인 없는 쓰기 작업)은 만들지 않는다
- Apertus 파인튜닝/가중치 수정은 하지 않는다 — 프롬프트 기반 활용만
- 1A(Red-Teaming), 1B(Swiss Voices), 2A(Academia Challenges) 트랙 작업은 하지 않는다
- 실시간/대량 처리 파이프라인은 만들지 않는다 — 오프라인 배치 데모로 충분

## 모델 접근 방식 확정 (2026-09-18 후속)

사전 연구를 진행해 모델 접근 방식을 결정했다.

- **모델 카드 확인 완료**: Apertus는 EPFL·ETH Zurich·Swiss National Supercomputing
  Centre가 만든 완전 공개 모델(1000개 이상 언어 지원, 15T 토큰 사전학습, xIELU 활성화
  함수). 2025-09-02 **Apache 2.0**(상업적 이용 가능) 라이선스로 공개. 체크포인트는
  8B/70B 각각 base·Instruct 버전 존재(`swiss-ai/Apertus-8B-Instruct-2509`,
  `swiss-ai/Apertus-70B-Instruct-2509` 등).
- **로컬 실행은 배제**: 8B도 24GB+ VRAM GPU를 권장하는 규모라 이 기기(GPU 없음 전제)에서
  로컬 실행은 비현실적.
- **HF Inference API(Serverless) 직접 호출은 불가**: Apertus는 HF 표준 서버리스 추론
  API를 지원하지 않음.
- **채택: HF Inference Providers의 Public AI 경로** — Public AI Inference Utility(공공
  AI 인프라를 지원하는 비영리 프로젝트, Swiss AI Initiative 등 참여)를 Hugging Face
  Inference Providers를 통해 호출하면 **현재 무료**(카드 등록 불필요, HF 무료 계정의
  Read 토큰만 필요). "예산은 절대 들어가지 않는 방향으로" 원칙(Wanted SchemaLens에서
  Gemini 무료 티어를 선택한 것과 같은 기준)에 부합한다. `huggingface_hub`
  `InferenceClient(provider="publicai", ...)`로 호출하며 `swiss-ai/Apertus-8B-Instruct-2509`
  모델을 1차로 사용(70B보다 응답이 빠르고 무료 한도 내에서 반복 실험에 유리; 필요 시
  70B로 교체 검토).
- 이 기기에 `huggingface_hub`(v1.32.0, 요구 버전 0.34.6+ 충족) 설치 완료.
- 최소 호출 테스트 스크립트 작성 완료: `scripts/apertus_smoke_test.py` (아래 "막힌 항목"
  참고 — 아직 실행 전).

## 막힌 항목 / 남은 위험 (2026-09-18 갱신)

- **`HF_TOKEN` 발급 대기 (사람이 직접 해야 함)**: Hugging Face 계정 생성·로그인이
  필요한 작업이라 Claude가 대신 할 수 없다. 사람이 https://huggingface.co/join 에서
  무료 계정을 만들고 https://huggingface.co/settings/tokens 에서 Read 토큰을 발급해
  환경변수 `HF_TOKEN`으로 설정해야 `scripts/apertus_smoke_test.py`를 실제로 실행할 수
  있다. 이 단계 전까지는 Apertus 실제 호출 검증이 불가능하다.
- **심사 기준 미공개:** 대회 측이 "곧 공개"라고만 밝혀, 산출물 형식(리포트/데모 영상 등)을
  아직 확정할 수 없다. 공개되면 이 기록에 반영한다.
- **2A 과제 목록 미확인:** 2B로 확정했지만, 혹시 2A 과제 목록이 공개돼 더 적합한 과제가
  나오면 이 결정을 재검토할 조건으로 남겨둔다.
- **Public AI 무료 한도 미검증**: 자체 API 키 기준 "분당 20개 요청" 제한이 문서화돼
  있으나, HF Inference Providers 경유 시의 정확한 한도는 실제 호출 전까지 확인 못함.

## 다음 행동

1. ~~Hugging Face에서 Apertus 모델 카드 확인~~ — 완료 (2026-09-18, 위 참고)
2. **(사람) `HF_TOKEN` 발급** → 그다음 `python scripts/apertus_smoke_test.py` 실행해
   최소 호출 검증
3. `products/01-data-cleaning-toolkit`의 합성 샘플(`synthetic_sample_orders.csv`)로
   설명 생성 프롬프트 1차 실험 (스모크 테스트 통과 후)
4. 대회 심사 기준 공개 여부 주기적으로 확인

## 후속 일정 확정 (2026-09-18 사용자 승인)

기존 알람이 9/30 하나뿐이라 공식 제작 시작일(10/1)과 완충이 0일이었다. 사용자 승인으로
9/23 1차 알람을 앞에 추가하고, 9/30은 참가 유지·포기를 정하는 결정 게이트로 역할을 바꿨다.

| 날짜 | 할 일 | 알람 |
|---|---|---|
| 2026-09-23 (수) 09:00 | (사람) HF 계정 생성 + `HF_TOKEN` 발급. 같은 날 World Bank 신청 알람과 묶어 처리 | `n2-hackapertus-hftoken-reminder-0923` |
| 2026-09-24~25 | 토큰 확보 시 `scripts/apertus_smoke_test.py` 실행 + 합성 샘플 1차 실험 | — |
| 2026-09-30 (수) 09:00 | 미발급 시 참가 유지·포기 결정. 심사 기준 공개 여부도 확인 | `n2-hackapertus-hftoken-reminder` |
| 2026-10-01 | 공식 제작 착수 (준비 완료 시에만) | — |
| 2026-10-16 12:00 CEST | 제출 마감 (한국시간 10/16 19:00) | — |

앞당긴 근거: 10/1~10/16 구간에 10/3 넥토리얼 시험, 10/3~4 World Bank 해커톤,
10/13 N1 마감, 10/2~15 N3 스프린트가 겹쳐 실제 제작에 쓸 수 있는 날이 적다.

**미해결:** 이 기록은 A-3 코드로 작성됐고 Notion에는 같은 대회가 N2로도 관리되고 있다.
어느 쪽을 정본으로 둘지는 아직 사람이 정하지 않았다 — 위 일정은 양쪽에 같이 적용한다.
