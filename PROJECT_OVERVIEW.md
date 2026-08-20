# AleFrontier 프로젝트 전체 개요

최종 갱신: 2026-08-20  
기준 문서: `PROJECT_STATUS.md`, `AGENTS.md`, `phi-worker/통합_관제실_사용법.md`

## 1. 프로젝트 목적

AleFrontier는 1인 사업을 위한 두 가지 사업 축을 함께 구축하는 저장소다.

1. **제품형 Gig 판매**: 한 번 제작해 반복 판매하는 다운로드 템플릿을 Fiverr 등 마켓플레이스에 판매한다.
2. **서비스형 B2B 운영 기반**: 로컬 AI와 사람 승인 절차를 결합해 외주·고객 업무를 안전하게 분석, 검수, 관리한다.

2026년 11월은 제품형 Gig 판매와 시장 검증에 집중한다. 12월부터 시작할 B2B 제안서 아웃바운드는 11월의 실제 판매, 문의, 조회, 리뷰 데이터를 바탕으로 준비한다. 아직 고객군이나 서비스 제안을 추측으로 확정하지 않는다.

## 2. 사업 운영 원칙

- Codex가 실제 제작과 정확한 코드·로직 구현을 주로 담당한다.
- Qwen은 합성 데이터, 카피 초안 등 대량·저정밀 작업을 보조한다. 복잡한 코드 생성 또는 자체 검수의 최종 판단자로 사용하지 않는다.
- Claude는 승인된 결과물의 최종 검수에 한정해 사용한다.
- 모든 코드·수식 산출물은 실행 가능한 테스트 또는 재계산 검증을 통과해야 한다.
- 합성 샘플 데이터만 상품에 포함한다. 공개 데이터셋은 패턴 참고용이며 원본 데이터를 재배포하지 않는다.
- 사람의 명시적 승인이 없는 외부 발송, 고객 DB 변경, 결제, 배포는 수행하지 않는다.

## 3. 판매 상품 로드맵

### 현재 구현 상품

| 순위 | 상품 | 위치 | 구성 | 상태 |
|---|---|---|---|---|
| 1 | Excel/CSV Data Cleaning Toolkit | `products/01-data-cleaning-toolkit/` | `.xlsx` 워크북, Google Apps Script, Gig 리스팅 | 구현됨 |
| 2 | Budget & Expense Tracker Dashboard | `products/02-budget-tracker/` | `.xlsx` 워크북, Google Apps Script, Gig 리스팅 | 구현됨 |

### 후속 상품 우선순위

3. 이커머스 주문·재고 통합 대시보드  
4. AI 자동화 스타터 팩  
5. 게임 스튜디오 리서치 템플릿

### 상품 1: Data Cleaning Toolkit

- 범용 키워드: Excel/CSV 데이터 클렌징
- 기능: 중복 레코드 탐지·제거, 결측 필드 표시, 날짜 형식 정규화, QA 플래그, 변경 요약
- Premium 차별화: 다채널 주문 병합, SKU 중복 매칭 등 이커머스 특화 기능
- 가격 초안: Basic $15 / Standard $29 / Premium $49
- 데모 데이터: 34행의 합성 데이터. UCI Online Retail, Olist, Superstore의 **패턴만** 참고했다.

### 상품 2: Budget & Expense Tracker

- 기능: 수입·지출 기록, 카테고리별 예산 대비 실적, 월간 현금흐름·저축률, 차트 대시보드
- 가격 초안: Basic $12 / Standard $24 / Premium $39
- 데모 데이터: 2026년 1~8월, 99행의 완전 합성 거래 데이터
- 안내: 개인 금융 관리 템플릿이며 투자·세무·법률 자문이 아니다.

### 판매 전략

- 5개 제품을 묶은 번들 가격은 $59를 목표로 한다.
- 10개 채널에 동일 Gig를 게시하되, 초기 응대와 활동은 Fiverr에 집중한다.
- 2주 단위로 판매량뿐 아니라 조회수와 문의 수를 기록한다.
- 채널별 최소 3~5건 판매 전에는 제목·가격·구성 변경을 성급하게 판단하지 않는다.

## 4. AI 운영 아키텍처

현재 확정된 원칙은 **PC가 유일한 실제 처리 장치이고, 노트북은 입력·확인·승인 단말**이라는 것이다.

```text
요청 / 메일 / 작업 입력
        |
        v
보안 게이트 + Python 규칙 + Router
        |
        +-- 단순·안전 입력 --> 규칙/로컬 처리 결과
        |
        +-- 복잡·애매 입력 --> PC Qwen 분석
                                      |
                                      v
                                Codex 기술 검수
                                      |
                                      v
                                Claude 품질 검수
                                      |
                                      v
                                  사람 최종 승인
```

| 구성 요소 | 역할 |
|---|---|
| 노트북 | 요청 입력, 결과 확인, 승인. 모델·Worker·큐 소비를 하지 않음 |
| PC | Qwen 실행, 큐 소비, 분류·분석·생성 등 모든 실제 처리 |
| Codex | 구현, 테스트, 보안·실현 가능성 관점의 기술 검수 |
| Claude | 최종 품질 검수 및 검증 확인 |
| 사람 | 외부 행동·납품·학습 반영의 최종 승인 |

`AI_WORKFORCE_ARCHITECTURE.md`는 이전 노트북 Phi 중심 설계 기록이며, 현재 구현 기준이 아니다.

## 5. phi-worker 구성

`phi-worker/`는 로컬 AI 운영 및 관제 시스템의 중심이다.

### 요청 분석과 보안

- `router.py`: 입력 보안 등급 확인, 프롬프트 인젝션 탐지, 예산·기한·기술 추출, Phi/Qwen 라우팅, HTTP Router 제공
- `router_gateway.py`: 토큰 인증 Router Gateway
- `pc_qwen_worker.py`: PC 로컬 Ollama `qwen3:8b` 호출 어댑터
- `agent_runner.py`: 안전한 입력 → Qwen 분석 → 승인 대기 결과 → 내용 없는 감사 로그의 최소 Agent 실행 흐름
- `spec_generator.py`: 안전한 요구사항으로부터 기술 명세 초안 생성

### 작업 큐와 복구

- `pc_sync.py`: 승인된 업무를 공유 PC 큐에 전송하고, claim, heartbeat, 결과 적재, 동기화, 재시도, stale 작업 복구를 관리한다.
- `pc_auto_worker.py`: PC에서 큐를 폴링해 승인된 업무를 순차 처리한다.
- `automation_control.py`: 자동화 중단·복구 상태 및 Kill Switch를 관리한다.
- `monitor_status.py`, `monitoring_report.py`, `operations_monitor.py`: 큐·워커·운영 상태를 점검하고 보고한다.

### 검수와 학습

- `review_pipeline.py`: Qwen → Codex → Claude → 사람 승인 순서를 강제한다.
- `review_packet.py`: Claude 검수용 비식별 패킷의 생성·검증을 담당한다.
- `workflow_gates.py`: 요구사항, 설계, 개발, 테스트, 운영, 납품 단계별 검수 증빙을 관리한다.
- `learning_agent.py`: 최종 승인된 비식별 개선 사항만 학습 예시로 축적한다.

### 관제실과 업무 데이터

- `control_center_core.py`: 로컬 JSON 기반의 고객, 업무, 입금, 설정 저장소와 트랜잭션 저널을 제공한다.
- `control_center_services.py`: 분석 결과를 업무 초안으로 변환한다.
- `control_center_gui.py`: Tkinter 관제실 GUI다.
- 데이터는 버전된 컬렉션 스키마, 원자적 파일 교체, 메타데이터 전용 감사 로그, 백업·마이그레이션 미리보기로 관리한다.

### 메일과 블로그 보조 도구

- `gmail_api.py`, `gmail_poll.py`, `gmail_sync.py`: Gmail 읽기 전용 수집, 분석, 업무 추천 및 중복 방지를 수행한다.
- `blog_generator_app/`: 주제 풀, 중복 제목 검사, 플랫폼별 콘텐츠 검증, 통계, Notion 동기화를 제공한다.

## 6. 보안·운영 제약

- 보안 등급은 `PUBLIC`, `INTERNAL`, `CONFIDENTIAL`, `SECRET`이다.
- `SECRET` 입력은 Phi, Qwen, 외부 서비스로 전달하지 않고 즉시 차단한다.
- 모든 입력은 신뢰할 수 없는 값으로 취급해 인젝션 검사를 거친다.
- PC Gateway는 TLS와 Bearer Token을 사용하며, 유효하지 않은 등급·토큰·허용되지 않은 IP를 거부한다.
- 감사 로그에는 고객 원문, 메일 본문, 인증정보, 모델 원문 응답을 남기지 않는 것이 원칙이다.
- 공유 작업 큐는 OneDrive가 아닌 NAS 또는 SMB 공유 경로를 기준으로 운영한다.

## 7. 구현 및 검증 상태

### 완료 또는 확인된 항목

- PC 로컬 Ollama `qwen3:8b` GPU 실행
- Router의 규칙·보안 게이트·구조화 JSON 응답
- PC Qwen Gateway와 Router 간 TLS/Bearer Token 통신
- Router → Qwen 호출 및 Phi/Qwen 통합 흐름
- Qwen 오프라인·실패 시 안전 실패 처리
- Codex 수동 검수 절차
- Control Center Epic 1 기반: 고객·업무·입금 저장소, 상태 전이, 저널, 백업

### 아직 남은 항목

1. 외주 공고 약 1,000건을 수집할 입력 파이프라인을 11월 10일 전 확정·구축
2. 실제 사용 로그 축적 후 Qwen 승급률·운영 지표 검증
3. 10개 Gig 채널 게시 및 2주 단위 성과 기록
4. 11월 판매 데이터에 근거한 12월 B2B 첫 고객군·제안서 준비

## 8. 실행 진입점

| 목적 | 파일 또는 명령 |
|---|---|
| 관제실 GUI | `phi-worker/run_control_center.cmd` 또는 `control_center_gui.py` |
| PC Agent 최소 실행 | `python agent_runner.py .\\data\\agent-request.example.json --output .\\reports\\agent-result.json` |
| 납품 준비도 보고서 | `python delivery_readiness.py --output .\\reports\\delivery-readiness-report.json` |
| Claude 검수 패킷 생성 | `python review_packet.py prepare --spec .\\reports\\technical-spec-draft.json --output .\\reports\\claude-review-packet.json` |
| 워크플로 게이트 생성 | `python workflow_gates.py create development --output .\\reports\\development-workflow-gate.json` |
| Control Center 빌드 | `phi-worker/build_control_center.cmd` |

## 9. 저장소 관리 메모

- 세션 시작 시 `PROJECT_STATUS.md`를 먼저 확인하고, 중요한 결정·상태 변화를 그 문서에 갱신한다.
- 최근 Git 이력은 자동 스냅샷 커밋을 포함한다.
- `pc_sync.py`에는 과거 구현 누적으로 보이는 함수 중복 정의가 있어, 기능 변경 전 유효한 최종 정의를 확인하고 향후 정리하는 것이 좋다.
- 일부 과거 검증용 디렉터리는 현재 환경에서 접근 권한이 제한될 수 있다. 전체 pytest 실행 시 이 폴더들과 Windows pytest 임시 폴더 접근 문제를 분리해 점검해야 한다.

## 10. 핵심 기준 문서

| 문서 | 용도 |
|---|---|
| `PROJECT_STATUS.md` | 최신 사업·기술 진행 상황과 다음 작업의 기준 |
| `AGENTS.md` | 사업 맥락과 제작 원칙 |
| `phi-worker/통합_관제실_사용법.md` | PC/노트북 운영과 공유 큐의 현재 기준 |
| `phi-worker/PC_QWEN_VALIDATION.md` | PC Qwen 실연결 검증 기록 |
| `phi-worker/REVIEW_WORKFLOW.md` | Claude 검수 패킷 절차 |
| `phi-worker/WORKFLOW_GATES.md` | Qwen·Codex·Claude·사람 검수 순서 |
| `products/*/LISTING.md` | 각 판매 상품의 Gig 카피와 가격 구성 |

