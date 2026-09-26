---
title: AleFrontier 운영 허브
updated: 2026-09-18
type: project-dashboard
status: active
---

# AleFrontier 운영 허브

## 현재 상태 — 프로젝트 원본

![[PROJECT_STATUS]]

[현재 상태 직접 열기](../../PROJECT_STATUS.md) · [수정 및 동기화 절차](../status-sync-contract.md) · [기존 Vault 대조](../../reports/2026-09-18-status-sync/VAULT_RECONCILIATION.md)

## 아래 내용은 2026-09-04 당시의 보존 기록

아래 표의 완료·미착수 표시는 당시 기록이다. 현재 판정은 위 원본만 따른다. 이후 이 노트에 상태를 따로 복사하지 않는다.

> 이 노트는 현재 프로젝트의 작업 결과, 근거 문서, 보류 항목을 한곳에서 찾기 위한 옵시디언 진입점이다. 완료는 실행 가능한 검증 근거가 있는 경우에만 표시하며, 외부 게시·결제·KYC·고객 데이터 처리는 사람 승인이 있어야 한다.

## 프로젝트 목적과 방향

AleFrontier는 검증된 디지털 데이터 업무 도구를 반복 제작·판매해 매출과 실제 고객 문제의 근거를 축적하는 1인 사업 생산 시스템이다.

- 2026년 11월: Fiverr 등을 포함한 Gig 채널에서 제품형 다운로드 상품의 구매 문제를 검증한다.
- 2026년 12월부터: 11월 판매·문의·리뷰 데이터를 근거로 B2B 제안서 아웃바운드를 시작한다.
- 취업 트랙: 게임 업계의 게임 기획자.
- 개발·사업 전문성: 데이터 사이언티스트, 데이터 분석가, 데이터 엔지니어.
- 취업은 AleFrontier의 대안이 아니라 실무 경험을 축적하는 경로다. 취업 여부와 관계없이 데이터 전문성 방향은 유지한다.

원본: [PROJECT_STATUS](../../PROJECT_STATUS.md), [프로젝트 개요](../../PROJECT_OVERVIEW.md), [활성 결정](../decisions.md)

## 2026-09-04 당시 상태

| 영역 | 상태 | 핵심 결과 | 다음 행동 |
| --- | --- | --- | --- |
| 제품 01 · Data Cleaning Toolkit | 완료 | 1,000행 QA, Excel/Google Sheets 지원, 날짜 규칙 parity 132개 통과, 배송 ZIP 생성 | 외부 리스팅·가격 확정은 사람 승인 후 |
| 제품 02 · Budget & Expense Tracker | 완료 | 99개 합성 거래·1,000행 입력 범위, 대시보드·검증기·Extreme QA | 외부 게시·가격 승인 대기 |
| 제품 03 · Ecommerce Dashboard | 완료 | 주문/재고 단일 내보내기용 5개 KPI, 중복 주문·저재고 QA, 배송 ZIP | 외부 리스팅 승인 대기 |
| 제품 04 · AI Automation Starter | 제작물 준비 | 워크플로 템플릿, 프롬프트 라이브러리, 검사기 | 제품 완성도·출시 게이트 확인 |
| 판매 오퍼 | 내부 초안 완료 | 개별 오퍼 16개 + 목적별 번들 4개 | 가격은 비구속 가설, 공개 전 승인 필요 |
| 채널 준비 | 조사 완료, 계정 상태 미확인 | 13개 채널의 공개 정책·KYC/정산 확인 항목 기록 | 사람 승인 후 한 채널씩 실제 대시보드 확인 |
| OpenProof · OpenCV | 아키텍처/회귀 완료 | 70 고정 시나리오, Lambda 형태 handler, AWS 배포 미실행 | AWS·등록·제출은 승인 필요 |
| Sustainable Finance Live | 신청 제출 | 개인 참가, 주최 측 상태 회신 대기 | 접수 메일 모니터링 |
| AI Solution Makers | 보류 | 지원서 본문 초안 완료 | 공식 공고 URL·자격·마감 확인 필요 |
| Wanted A-2 · SchemaLens | 결정/실험 완료 | 브라우저 우선 MVP 범위와 200개 합성 회귀 실행 | 구현·배포·등록은 아직 미시작 |
| Harness/AI 작업 환경 | 구축 완료 | PC 단일 처리 호스트, 보안 게이트·검증 진입점 | 실사용 로그 축적 후 운영 자동화 측정 |

## 운영 원칙

1. Codex가 실제 제작을 담당하고, Qwen은 대량·저정밀 초안, Claude는 최종 검수에 한정한다.
2. 실제 고객 데이터는 합성 샘플 및 공개 데이터의 패턴 참고로 대체한다. 공개 데이터 원본도 제품에 재배포하지 않는다.
3. `SECRET` 데이터는 어떤 LLM 파이프라인에도 전달하지 않는다.
4. 모델 응답은 근거가 아니다. 코드·수식·상품 완료에는 재현 가능한 테스트 또는 재계산 결과가 필요하다.
5. 외부 게시, 계정 생성, KYC, 결제·정산 연결, 고객 데이터 수집, AWS 배포·공모전 제출은 명시적 사람 승인 후에만 한다.

원본: [보안 규칙](../security.md), [아키텍처](../architecture.md), [운영 Runbook](../runbook.md), [Harness 로드맵](../harness-roadmap.md)

## 제품 노트

### 01 · Data Cleaning Toolkit v1

- 대상: Excel/CSV 데이터를 정리하려는 일반 사용자. 제목과 키워드는 범용으로 두고, Premium에서 이커머스 특화를 차별점으로 쓴다.
- 산출물: Excel 워크북, Google Sheets Apps Script, 사용 안내, 합성 예제, 판매용 ZIP.
- 품질 경계: `REVIEW`/`MM/DD`/`DD/MM` 설정을 한 번 선택하며, 1,000 데이터 행까지 QA 수식을 제공한다.
- 검증: 날짜 수식과 Apps Script의 132개 조합 parity, 배송 ZIP 재개방, Extreme QA.

원본: [제품 범위](../../products/01-data-cleaning-toolkit/PRODUCT_SCOPE.md), [Quick Start](../../products/01-data-cleaning-toolkit/QUICK_START.md), [배송 경계](../../products/01-data-cleaning-toolkit/DELIVERY_PACKAGE.md), [리스팅 초안](../../products/01-data-cleaning-toolkit/LISTING.md), [보강 작업 기록](../../specs/tasks/TASK-2026-PRODUCT-01-SPREADSHEET-HARDENING.md)

### 02 · Budget & Expense Tracker

- 산출물: Transactions, Categories, Monthly Summary, Dashboard, Instructions 시트와 선택적 Apps Script.
- 합성 데이터만 포함한다. 99개 예제 거래와 1,000행 입력 범위, 입력 QA와 월별 KPI/차트를 제공한다.
- 마지막 검증 기록: Apps Script 9개 통과, Extreme QA 4개 통과, 저장소 검증 170 passed / 1 skipped.

원본: [완료 기록](../../products/02-budget-tracker/WORKBOOK_COMPLETION_RECORD.md), [리스팅 초안](../../products/02-budget-tracker/LISTING.md)

### 03 · Ecommerce Order & Inventory Dashboard

- 범위: 호환 주문 내보내기 1개와 재고 목록 1개를 입력받아 순매출·완료 주문·판매 수량·위험 재고·저재고 SKU의 5개 KPI를 계산한다.
- 제공: 합성 주문·재고 예제, 중복 OrderID QA, 재주문 위험 플래그, 배송 ZIP.
- 제외: 라이브 연동, 다중 소스 병합, 회계 조정, 고객 데이터 처리.

원본: [제품 범위](../../products/03-ecommerce-dashboard/PRODUCT_SCOPE.md), [Quick Start](../../products/03-ecommerce-dashboard/QUICK_START.md), [리스팅 초안](../../products/03-ecommerce-dashboard/LISTING.md), [작업 명세/완료 기록](../../specs/tasks/TASK-2026-PRODUCT-03-ECOMMERCE-DASHBOARD.md)

### 04 · AI Automation Starter Pack

- 범위: 안전한 샘플 입력, 승인 흐름, 검토 프롬프트와 워크플로 검사를 제공하는 스타터 제품이다.
- 외부 시스템을 자동 실행하거나 고객 데이터를 처리하는 제품으로 표현하지 않는다.

원본: [Quick Start](../../products/04-ai-automation-starter/QUICK_START.md), [프롬프트 라이브러리](../../products/04-ai-automation-starter/PROMPT_LIBRARY.md), [작업 명세](../../specs/tasks/TASK-2026-PRODUCT-04-AI-AUTOMATION-STARTER.md)

### 공통 출시 QA

세 제품은 빈 행, 모호/비정상 날짜, 중복 ID, 제어값 우회, 비정상 수치, 용량 끝 행을 합성 공격 시나리오로 검사한다. 대시보드가 정상이어도 원본 데이터가 완전·정확하다는 뜻은 아니다. 의심스러운 입력은 눈에 보이게 실패해야 한다.

원본: [Extreme QA 출시 게이트](../../products/EXTREME_QA.md), [Extreme QA 작업 기록](../../specs/tasks/TASK-2026-PRODUCT-EXTREME-QA.md)

## 판매·포트폴리오·콘텐츠

- 오퍼 구조: 4개 마스터 제품을 다운로드·진단·맞춤 설정·고정 범위 구현으로 분리한 16개 개별 오퍼와 4개 목적별 번들. 가격은 판매 전 검토용 가설이다.
- 11월 채널 운영: 동일한 Gig를 다수 채널에 게시하되 초기 응대와 최적화는 Fiverr에 집중한다. 판매 0건도 조회·문의와 함께 보며 최소 2주 및 충분한 관측 전에는 단정하지 않는다.
- 13개 채널 준비표는 공개 정책 조사 결과일 뿐, 가입/KYC/정산/세금/실제 등록 한도는 모두 미확인이다.
- GitHub에는 판매 완제품이 아닌 문제 정의, 합성 예제, 검증 방법, 결과 화면, 기술 판단을 공개한다. 공개 전 보안·실행·라이선스·링크 게이트가 필요하다.
- 블로그 글은 데이터 정리·예산·주문/재고·승인형 자동화 주제만 관련 오퍼와 연결한다.

원본: [오퍼 카탈로그](../offer-catalog.md), [채널 준비 상태표](../channel-readiness-b1.md), [GitHub 포트폴리오 청사진](../github-portfolio-blueprint.md), [블로그 키워드 연결](../blog-keyword-bridge.md), [블로그 인벤토리](../blog-portfolio-inventory.md), [기존 Gig 판매 전략](0.%20Gig%20판매%20전략.md), [플랫폼 판매 전략](2.%20플랫폼%20판매%20전략.md)

## 대회·지원·경력 프로젝트

### OpenProof / OpenCV AI Competition

OpenCV 5 분석과 AWS 소비자를 버전 관리되는 JSON evidence contract로 분리했다. OpenCV 검증과 Lambda 호환 handler는 구현되어 있으며, 실제 AWS Lambda/API Gateway/CloudWatch 배포와 OpenCV Lambda 패키징은 미시작이다. 고정 70개 시나리오와 B0 비교가 회귀 근거다.

원본: [아키텍처](../../competitions/opencv-ai-competition-2026/ARCHITECTURE.md), [README](../../competitions/opencv-ai-competition-2026/README.md), [기존 옵시디언 상세 노트](프로젝트%20A-1%20OpenCV%20AI%20Competition%202026.md)

### Sustainable Finance Live 2026

개인 참가 신청은 2026-08-31에 공식 Microsoft Forms로 제출했고, 주최 측 상태 회신을 기다린다. 신청자 연락처나 확인 화면은 저장소에 복사하지 않는다.

원본: [신청 상태](../../competitions/sustainable-finance-live-2026/APPLICATION_STATUS.md), [작업 명세](../../specs/tasks/TASK-2026-SUSTAINABLE-FINANCE-LIVE-APPLICATION.md)

### AI Solution Makers 2026

지원서 본문 초안은 있으나 공식 공고 URL, 자격, 마감, 제출물 요건을 확인하지 못했다. 이 항목은 `BLOCKED`이며, 사람에게서 공식 URL이 제공되기 전까지 실제 제출을 진행하지 않는다.

원본: [지원 자료](../../competitions/ai-solution-makers-2026/APPLICATION_PACKAGE.md), [지원 준비 패킷](../ai-solution-makers-application-pack.md), [기존 해커톤 계획](0.%20해커톤%20지원%20계획.md)

### Wanted AI Championship 2026 · SchemaLens AI

주문 CSV를 브라우저에서 로컬 분석하고, KPI 위험·정책 질문·사용자 답변을 검토 가능한 데이터 계약으로 만드는 서비스로 범위를 결정했다. 200개 케이스/200만 합성 행의 결정론적 로컬 프로파일러 회귀는 통과했지만, 서비스 구현·호스팅·AI 어댑터·등록·제출은 아직 하지 않았다.

원본: [서비스 결정](../wanted-a2-schemalens-decision.md), [작업 명세](../../specs/tasks/TASK-2026-WANTED-A2-SCHEMALENS-DECISION.md), [실험 README](../../competitions/wanted-ai-championship-2026/README.md)

## AI 작업 환경과 운영 이력

- 처리 호스트는 PC 하나이며, 노트북은 요청 입력·결과 확인·사람 승인만 맡는다.
- Router는 규칙과 보안 게이트로 입력을 분류하고 SECRET을 모델에 전달하지 않는다.
- PC Qwen은 분석·저정밀 초안을 제안만 하며, Codex는 구현·기술 검토를 담당한다.
- 노트북↔PC SMB 공유 접근과 TLS 핸드셰이크는 실측 확인했다. 운영 자동화는 실제 승급 로그가 쌓인 뒤 측정한다.
- Upwork 자동 스크래핑은 ToS 위험 때문에 채택하지 않았고, 사용자가 구독한 Saved Search 알림을 읽기 전용 Gmail로 처리하는 입력 경로를 구축했다. 실사용 스케줄 검증은 남아 있다.

원본: [프로젝트 상태](../../PROJECT_STATUS.md), [PC-Qwen 라우터 프로토콜](../../PC_QWEN_ROUTER_PROTOCOL.md), [phi-worker 운영 문서](../../phi-worker/), [Harness 아키텍처](../architecture.md)

## 우선순위와 보류 목록

1. 사람 승인 뒤 판매자 대시보드에서 13개 채널의 실제 가입·KYC·정산·세금·등록 한도를 확인한다.
2. 11월 판매 시작 전 제품 ZIP, Quick Start, QA 경고, 가격·리스팅을 최종 검토한다.
3. 실제 Upwork Saved Search 알림으로 Gmail 읽기 전용 입력 파이프라인을 운영 검증한다.
4. Sustainable Finance Live 주최 측 회신을 확인한다.
5. AI Solution Makers의 공식 URL이 확보되면 자격·마감·제출 요건을 다시 검증한다.
6. SchemaLens는 합성 fixtures를 유지한 채 로컬 CSV profiler부터 구현한다. 외부 서비스화는 별도 승인 뒤에만 한다.

## 검증 실행법

코드나 운영 문서를 변경할 때는 아래 순서를 따른다.

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1
powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1
```

`verify.ps1`는 Harness 검사를 먼저 실행하고, 격리된 임시 경로에서 전체 테스트를 수행한다. 실패·건너뜀은 완료로 표시하지 않는다.

## 원문·산출물 전체 색인

이 허브의 주제별 원문 경로를 빠짐없이 목록화한 노트: [AleFrontier 자료 전체 색인](AleFrontier%20자료%20전체%20색인.md)
