---
title: AleFrontier 자료 전체 색인
updated: 2026-09-04
type: source-index
---

# AleFrontier 자료 전체 색인

[[00 AleFrontier 운영 허브]]에서 현재 상태를 먼저 확인한다. 이 노트는 저장소에 남은 작업 근거와 산출물을 주제별로 빠짐없이 연결하는 색인이다. `.xlsx`, `.zip`, 코드, 이미지처럼 노트로 읽기 어려운 파일도 원본 위치를 기록한다.

## 최상위 사업·운영 문서

| 주제 | 원본 |
| --- | --- |
| 현재 목적, 완료 이력, 다음 단계 | [PROJECT_STATUS](../../PROJECT_STATUS.md) |
| 사업/프로젝트 개요 | [PROJECT_OVERVIEW](../../PROJECT_OVERVIEW.md) |
| AI 인력·작업 구조의 이전 문맥 | [AI_WORKFORCE_ARCHITECTURE](../../AI_WORKFORCE_ARCHITECTURE.md) |
| Qwen/PC 라우터 프로토콜 | [PC_QWEN_ROUTER_PROTOCOL](../../PC_QWEN_ROUTER_PROTOCOL.md) |
| 제품 품질 상향 기록 | [PRODUCT_QUALITY_UPGRADE_REPORT](../../PRODUCT_QUALITY_UPGRADE_REPORT.md) |
| 첫 달 매출 목표 | [FIRST_MONTH_REVENUE_TARGET_PLAN](../../FIRST_MONTH_REVENUE_TARGET_PLAN.md) |
| 수익 시나리오 | [PROJECT_REVENUE_SCENARIO_MODEL](../../PROJECT_REVENUE_SCENARIO_MODEL.md), [SALES_SCENARIO_MODEL](../../SALES_SCENARIO_MODEL.md), [채널 포트폴리오 시나리오](../../CHANNEL_PORTFOLIO_REVENUE_SCENARIOS.md) |
| 상향 시나리오 실행안 | [UPPER_SCENARIO_EXECUTION_PLAN](../../UPPER_SCENARIO_EXECUTION_PLAN.md) |
| 기존 작업 지침/세션 문맥 | [AGENTS](../../AGENTS.md), [CLAUDE](../../CLAUDE.md) |
| 일정 파일 | [AleFrontier 수정 일정](../../alefrontier_revised_plan_2026.ics), [Gig 판매 일정](../../gig_sales_plan_2026.ics), [해커톤 일정](../../hackathon_daily_plan_2026.ics), [운영 일정](../AleFrontier_운영일정_2026-08-11.ics) |

## Harness·보안·검증

| 주제 | 원본 |
| --- | --- |
| 활성 아키텍처·책임 경계 | [architecture](../architecture.md) |
| 보안·데이터·승인·실패 규칙 | [security](../security.md) |
| 표준 작업 수명주기/검증 명령 | [runbook](../runbook.md) |
| 자율성 단계와 검증 순서 | [harness-roadmap](../harness-roadmap.md) |
| 활성·폐기 설계 결정 | [decisions](../decisions.md) |
| 표준 작업 명세 양식 | [TASK-TEMPLATE](../../specs/tasks/TASK-TEMPLATE.md) |
| 현재 검증 진입점 | [harness_check](../../scripts/harness_check.ps1), [verify](../../scripts/verify.ps1) |
| PC worker 상세 운영/보안/테스트 문서 | [phi-worker 폴더](../../phi-worker/) |

## 판매 제품 및 전달물

| 제품 | 문서·코드·파일 |
| --- | --- |
| 01 Data Cleaning Toolkit | [범위](../../products/01-data-cleaning-toolkit/PRODUCT_SCOPE.md), [Quick Start](../../products/01-data-cleaning-toolkit/QUICK_START.md), [리스팅](../../products/01-data-cleaning-toolkit/LISTING.md), [배송 경계](../../products/01-data-cleaning-toolkit/DELIVERY_PACKAGE.md), [최종 폴더 구조](../../products/01-data-cleaning-toolkit/FINAL_FOLDER_STRUCTURE.md), [워크북](../../products/01-data-cleaning-toolkit/data_cleaning_toolkit.xlsx), [Apps Script](../../products/01-data-cleaning-toolkit/cleaning_script.gs), [검증 코드](../../products/01-data-cleaning-toolkit/verify_product.py), [배송 ZIP](../../products/01-data-cleaning-toolkit/dist/data-cleaning-toolkit-v1.zip) |
| 02 Budget & Expense Tracker | [완료 기록](../../products/02-budget-tracker/WORKBOOK_COMPLETION_RECORD.md), [리스팅](../../products/02-budget-tracker/LISTING.md), [워크북](../../products/02-budget-tracker/budget_expense_tracker.xlsx), [Apps Script](../../products/02-budget-tracker/budget_tracker_script.gs), [검증기](../../products/02-budget-tracker/verify_workbook.mjs) |
| 03 Ecommerce Dashboard | [범위](../../products/03-ecommerce-dashboard/PRODUCT_SCOPE.md), [Quick Start](../../products/03-ecommerce-dashboard/QUICK_START.md), [리스팅](../../products/03-ecommerce-dashboard/LISTING.md), [워크북](../../products/03-ecommerce-dashboard/ecommerce_order_inventory_dashboard.xlsx), [검증기](../../products/03-ecommerce-dashboard/verify_product.py), [배송 ZIP](../../products/03-ecommerce-dashboard/dist/ecommerce-order-inventory-dashboard-v1.zip) |
| 04 AI Automation Starter | [Quick Start](../../products/04-ai-automation-starter/QUICK_START.md), [프롬프트 라이브러리](../../products/04-ai-automation-starter/PROMPT_LIBRARY.md), [워크플로 템플릿](../../products/04-ai-automation-starter/workflow_template.json), [워크플로 검사기](../../products/04-ai-automation-starter/workflow_checker.py) |
| 공통 출시 품질 | [Extreme QA](../../products/EXTREME_QA.md) |

## 제품 관련 작업 명세

- [제품 01 범위](../../specs/tasks/TASK-2026-PRODUCT-01-SCOPE.md), [품질 보강](../../specs/tasks/TASK-2026-PRODUCT-01-QUALITY.md), [최종 폴더 구조](../../specs/tasks/TASK-2026-PRODUCT-01-FINAL-FOLDER-STRUCTURE.md), [스프레드시트 보강](../../specs/tasks/TASK-2026-PRODUCT-01-SPREADSHEET-HARDENING.md)
- [제품 03 Ecommerce Dashboard](../../specs/tasks/TASK-2026-PRODUCT-03-ECOMMERCE-DASHBOARD.md)
- [제품 04 AI Automation Starter](../../specs/tasks/TASK-2026-PRODUCT-04-AI-AUTOMATION-STARTER.md)
- [Extreme QA](../../specs/tasks/TASK-2026-PRODUCT-EXTREME-QA.md)
- [Gig 마스터 제품](../../specs/tasks/TASK-2026-GIG-PRODUCTS.md)

## 판매·채널·공개 포트폴리오

| 주제 | 원본 |
| --- | --- |
| 20개 오퍼 카탈로그 | [offer-catalog](../offer-catalog.md), [작업 명세](../../specs/tasks/TASK-2026-OFFER-CATALOG-B.md) |
| 13개 채널 계정/KYC/정산 준비 | [channel-readiness-b1](../channel-readiness-b1.md), [작업 명세](../../specs/tasks/TASK-2026-CHANNEL-READINESS-B1.md) |
| GitHub 공개 원칙 | [github-portfolio-blueprint](../github-portfolio-blueprint.md), [작업 명세](../../specs/tasks/TASK-2026-GITHUB-PORTFOLIO-FOUNDATION.md), [공개 템플릿](../../portfolio-public-template/README.md) |
| 블로그 성과·주제 인벤토리 | [blog-portfolio-inventory](../blog-portfolio-inventory.md) |
| 블로그↔오퍼 키워드 | [blog-keyword-bridge](../blog-keyword-bridge.md) |
| 90일 실행 계획 | [90-day-data-engineering-roadmap](../90-day-data-engineering-roadmap.md) |
| 기존 옵시디언 판매 노트 | [Gig 판매 전략](0.%20Gig%20판매%20전략.md), [플랫폼 판매 전략](2.%20플랫폼%20판매%20전략.md), [GitHub 업로드 및 제작](GithubStart%20업로드%20및%20제작.md) |

## 대회·지원·실험

| 프로젝트 | 원본 |
| --- | --- |
| OpenProof / OpenCV AI Competition | [README](../../competitions/opencv-ai-competition-2026/README.md), [아키텍처](../../competitions/opencv-ai-competition-2026/ARCHITECTURE.md), [관련 작업 명세](../../specs/tasks/TASK-2026-OPENCV-ARCHITECTURE-AI-SOLUTION-SUPPORT.md), [기존 상세 노트](프로젝트%20A-1%20OpenCV%20AI%20Competition%202026.md) |
| OpenProof 초기 제품 문맥 | [products/opencv-openproof 아키텍처](../../products/opencv-openproof/ARCHITECTURE.md) |
| AI Solution Makers | [지원 자료](../../competitions/ai-solution-makers-2026/APPLICATION_PACKAGE.md), [준비 패킷](../ai-solution-makers-application-pack.md), [작업 명세](../../specs/tasks/TASK-2026-OPENCV-ARCHITECTURE-AI-SOLUTION-PREP.md) |
| Sustainable Finance Live | [신청 상태](../../competitions/sustainable-finance-live-2026/APPLICATION_STATUS.md), [작업 명세](../../specs/tasks/TASK-2026-SUSTAINABLE-FINANCE-LIVE-APPLICATION.md) |
| Wanted A-2 SchemaLens | [결정 문서](../wanted-a2-schemalens-decision.md), [작업 명세](../../specs/tasks/TASK-2026-WANTED-A2-SCHEMALENS-DECISION.md), [합성 실험](../../competitions/wanted-ai-championship-2026/README.md) |

## 경력 역량 자산

- [데이터 엔지니어링 90일 로드맵](../90-day-data-engineering-roadmap.md)
- [Data/engineering career-document skill 작업 명세](../../specs/tasks/TASK-2026-CAREER-SKILLS-DS-DEV.md)
- [로컬 데이터 사이언스 경력 문서 skill](../../skills/data-science-career-docs/SKILL.md)
- [로컬 소프트웨어 엔지니어링 경력 문서 skill](../../skills/software-engineering-career-docs/SKILL.md)

## 색인 유지 규칙

새 작업이 완료되면 다음 네 가지를 함께 갱신한다.

1. 원본 작업 명세의 Completion record
2. 상태의 단일 출처인 `PROJECT_STATUS.md` 또는 해당 제품 완료 기록
3. 이 색인 또는 운영 허브의 상태·링크
4. 재현 가능한 검증 명령과 실제 결과

외부 행동의 결과는 개인정보·키·고객 원문 없이 상태, 날짜, 공식 근거, 다음 사람 행동만 남긴다.
