# AleFrontier AI 업무 분담 및 조직 구조

> **[2026-08-17] 폐기된 초기 구상안. 구현 기준 아님.**
>
> **Harness status: archived reference only.** Do not use this document to
> assign work or define permissions. The current operating architecture is
> `docs/architecture.md`; active decisions are in `docs/decisions.md`.
>
> 이 문서는 노트북(Phi)과 PC(Qwen)가 **일을 나눠 갖는** 구조를 전제로 쓰였다.
> 확정된 실제 원칙은 그 반대다.
>
> - 노트북 = 요청 입력 · 확인 · 승인 전용 단말 (처리 안 함, 하드웨어 부족)
> - PC = 분류·분석·생성 등 **모든** 실제 처리
> - 노트북에는 Ollama·Phi·Worker를 두지 않는다
>
> 현재 기준 문서는 [`phi-worker/통합_관제실_사용법.md`](phi-worker/통합_관제실_사용법.md).
> 아래 내용 중 "노트북 Phi 1차 처리", "노트북/PC 업무 분담표", "능력·권한 분리"는
> 참고용 기록으로만 남긴다.

응. 지금이 정확히 나눌 시점이야. 핵심은 **“노트북 = 현장·관제·1차 처리”, “PC = 고성능·심층 처리”**로 고정하는 거야. 그래야 Phi와 Qwen이 서로 일을 뺏지 않아.

## PC / 노트북 업무 분담안

| 영역 | 노트북 — Phi | PC — Qwen |
|---|---|---|
| 역할 | Front Worker / Controller | Deep Worker |
| 항상 켜두기 | 권장 | 필요할 때 |
| 외주 공고 수집 후 1차 처리 | ★ 주담당 | 보조 |
| 단순 정보 추출 | Python | X |
| 공고 관련성 필터 | Python + Phi | X |
| 간단한 분류 | ★ | X |
| JSON 정규화 | ★ | 보조 |
| 중복 제거 | ★ | X |
| 위험 입력 탐지 | ★ Router | 재검증 |
| 보안 등급 판정 | ★ Router | 변경 금지 |
| 애매한 공고 분석 | 승급 | ★ |
| 복잡한 요구사항 분석 | 승급 | ★ |
| 프로젝트 난이도 평가 | 간단한 것 | ★ |
| 구현 방법 설계 | X | ★ |
| 시스템 아키텍처 | X | ★ |
| 긴 문서 분석 | X | ★ |
| 복잡한 코드 분석 | X | ★ |
| RAG 설계 | X | ★ |
| Agent 설계 | X | ★ |
| 최종 기술 검토 | X | ★ |
| SECRET | BLOCK | BLOCK |

## 노트북은 '비서'보다 '관제소'

현재 만든 Router를 중심으로 노트북이 입구가 되는 구조가 좋아.

```text
인터넷/외주 플랫폼
        ↓
     노트북
        ↓
┌─────────────────┐
│ Security Gate   │
│ Python Rules    │
│ Phi             │
│ Router          │
└────────┬────────┘
         │
   쉬움 ─┴─ 어려움
    ↓         ↓
  완료      PC Qwen
```

예를 들어 하루에 외주 공고 1,000개가 들어왔다고 해보자.

노트북이 먼저:

```text
1,000개
 ↓
중복/무관 공고 제거
 ↓
AI 관련 150개
 ↓
Phi 1차 분류
 ↓
명확한 공고 110개
 ↓
애매하거나 중요한 공고 40개
```

1,000개를 PC Qwen에 전부 던지는 게 아니라 정말 Qwen이 필요한 것만 보내는 것이 목표야.

## PC Qwen은 '두뇌'

PC는 반대로 작은 일을 하면 안 돼.

예를 들어:

```text
Budget $500
```

에서 500을 추출하려고 Qwen을 돌리는 건 낭비야.

PC에는 이런 질문이 와야 해.

```text
이 프로젝트는
AI_AUTOMATION과 COMPANY_AI 양쪽 성격이 있다.

고객 요구사항을 분석하고
구현 난이도와 필요한 기술 구조를 평가하라.
```

그러면 Qwen이 심층 분석하는 거지.

결국:

```text
노트북
"무슨 일이지?"
"위험하지 않아?"
"내가 처리할 수 있어?"
        ↓
       YES → 처리
        ↓ NO
PC
"그럼 내가 깊게 분석할게."
```

## 보안 권한도 다르게 주자

여기가 특히 중요해.

### 노트북 Phi

| 권한 | 상태 |
|---|---|
| 파일 임의 접근 | X |
| Shell 실행 | X |
| 인터넷 | X |
| SECRET | X |
| 최종 의사결정 | X |
| PC 호출 | Router만 |

### PC Qwen

| 권한 | 상태 |
|---|---|
| 인터넷 | 기본 X |
| SECRET | X |
| 노트북 전체 접근 | X |
| 허용된 작업 데이터 | O |
| 심층 추론 | O |
| 긴 Context | O |
| 코드 분석 | O |

즉 Qwen이 더 똑똑하다고 더 많은 권한을 주는 건 아니야.

능력과 권한을 분리해야 해.

## Codex는 제3영역

나중에 Codex까지 연결하면 업무가 아주 명확해져.

```text
노트북
Python + Phi
= 분류 / 정리 / 보안 / 관제
        │
        ▼
PC
Qwen
= 분석 / 추론 / 설계
        │
        ▼
Codex
= 실제 코드 작업
```

예를 들어 외주 하나가 들어오면:

```text
① 노트북
"AI Agent 프로젝트다."
Budget $1,500
Deadline 10일
위험 없음

        ↓

② PC Qwen
"중간 난이도.
Python + FastAPI + RAG 필요.
예상 구현 구조는 이것."

        ↓

③ Codex
repository 생성
코드 작성
테스트 작성
버그 수정

        ↓

④ Qwen
결과 기술 검토

        ↓

⑤ 사람
최종 승인
```

이렇게 역할을 나누면 Phi와 Qwen과 Codex가 서로 중복해서 같은 일을 하는 문제가 크게 줄어들어.

## Git 구조

그리고 Git 문제도 이 구조에 맞춰 정리할 수 있어. 노트북과 PC에 서로 다른 Git을 만드는 방식보다는 하나의 AleFrontier 저장소를 공유하되 작업 영역을 디렉터리와 브랜치로 분리하는 방향이 좋아.

```text
AleFrontier/
│
├─ router/             ← 노트북 중심
├─ phi-worker/         ← 노트북
├─ security/           ← 노트북
│
├─ qwen-worker/        ← PC
├─ deep-analysis/      ← PC
│
├─ codex-worker/       ← Codex
│
├─ shared/
│   ├─ schemas/
│   ├─ policies/
│   └─ protocols/
│
└─ tests/
```

한 Git 저장소 + 장비별 명확한 책임 영역이 지금 상황에서는 가장 관리하기 쉬워.

## 결론

결론적으로 앞으로 원칙은 노트북은 최대한 많이 처리하는 기계가 아니라 최대한 싸고 안전하게 걸러주는 기계, PC는 걸러진 어려운 문제에 계산 능력을 집중하는 기계로 잡는 걸 추천해.

## 다음 질문

Q1. 그럼 노트북 Phi와 PC Qwen의 업무를 더 세부적으로 50개 정도로 나눠보자.

Q2. 이 구조에 맞춰 Git 폴더와 브랜치 구조도 확정하자.

Q3. Codex까지 포함해서 AleFrontier 전체 AI 조직도를 만들어보자.
