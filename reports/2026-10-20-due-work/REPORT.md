# 2026-10-20 업무 진행 기록

기준: 한국시간 2026-10-20. Notion "통합 일정 · 블로그 관리"에서 `완료=NO`이고 날짜가 10/20 이하인 항목 중 블로그 업무("블로그 글 작성", "전체 블로그 관리")를 뺀 약 117건을 대상으로 했다. 10/19 기록([REPORT](../2026-10-19-due-work/REPORT.md))의 브랜치 `claude/blog-excluded-tasks-4880e1`(커밋 `ee447a8e`)이 main에 합쳐지지 않은 상태라, 그 작업 위에서 이어 하려고 이 브랜치로 merge했다.

## 사용자 결정 (2026-10-20)

- 처리 방식: 지금 할 수 있는 일은 실제로 진행하고, 지난 항목은 상태를 정리한다.
- N1 Monad Metropolis·N2 Hack Apertus: **둘 다 미제출** → 마감 경과로 종료.
- 프로젝트 G Galuxium Nexus V2: **참가 포기**.

## 1. Notion 상태 정리 (74건)

제목 앞에 태그를 붙이고 완료 체크했다(9/27 맥킨지 `[취소]` 처리와 같은 관례). **완료 체크는 종료 처리이며 제출·산출물 증빙이 아니다.**

| 태그 | 대상 | 건수 |
|---|---|---|
| `[마감 경과]` | N1 마감 + 제작 D02·D04~D14 | 13 |
| `[마감 경과]` | N2 마감 + HF_TOKEN + 제작 D03~D14 + 해커톤 일별 D31·D32·D38·D39·D42~D46 + 프로젝트 A-3(N2 중복) ×4 | 28 |
| `[포기]` | Galuxium Nexus V2 개발 1~21일차 | 21 |
| `[취소]` | MapleStory(해커톤 D33·D35·D36·D37, A-4) · SustainableFinance(D49·D50, A-6 ×3) | 10 |

N1·N2 마감 페이지와 Galuxium 1일차 페이지 맨 위에 사유를 적었다. 판단 근거가 없는 `FirstHack 2026 — 준비 시작`과 `해커톤 D27 · 공통 · 주간 회고`는 건드리지 않았다.

## 2. 오늘 수행한 업무

| 업무 | 결과 | 증거 |
|---|---|---|
| N3 제작 D06 상태·기록 기능 (10/20) | `sessionAttributes`로 읽은 위치·최근 요청 10개를 유지하고, `GetNextItemsIntent`("다음 알려줘")로 이어 읽기를 추가했다. 로컬 JSONL 기록은 requestId·type·intent·종료 여부·history 길이만 남긴다(발화·sessionId 저장 안 함). 깨진 세션 속성도 오류 없이 처리한다. 합성 요청 8 → 10개. **29 passed**(10/19 18개) | `logs/n3-tests.txt`, [N3 README](../../projects/amazon-developer-n3/README.md) 3일차 |
| 크런치 QA: Budget Tracker (10/20, 사람 실행) — 자동 부분 | 워크북 구조·99행·KPI PASS, Apps Script 9/9, 재계산 경계 53 PASS/0 FAIL/0 FINDING, 구매자 ZIP 빌드·재검사 PASS, 공통 극한 QA 테스트 PASS. 전용 수동 체크 문서가 없어서 [MANUAL_RELEASE_CHECK.md](../../products/02-budget-tracker/MANUAL_RELEASE_CHECK.md)를 새로 썼다(11단계, EXTREME_QA 행 포함) | `logs/p02-*.txt` |
| B-5 AI Automation Starter Pack (10/20) | 실패 처리의 빈틈을 고쳤다. 없는 파일·깨진 JSON·UTF-8이 아닌 파일이면 traceback 대신 한 줄 안내를 내고, UTF-8 BOM은 허용한다. 오퍼 AU-01 Premium이 약속한 "실패 사례 5개 + 문제 해결 가이드"를 `examples/failures/`와 `TROUBLESHOOTING.md`로 만들었다. **24 passed**(10/19 15개) | `logs/p04-tests.txt` |

## 3. Budget Tracker 검수에서 찾은 것

| 항목 | 판정 | 내용 |
|---|---|---|
| 실제 Excel/Google Sheets 수동 확인 | **사람 몫** | `MANUAL_RELEASE_CHECK.md` 1~11단계를 화면에서 실행하고 스크린샷을 남겨야 한다 |
| EXTREME_QA Budget Tracker 행 | 자동 PASS, 화면 확인 남음 | 빈 행·잘못된 날짜·유형·카테고리·0 이하 금액·1,005행 경계는 수식·재계산 검사로 통과. 화면 재확인은 위 수동 체크 3~8단계 |
| 오퍼 BG-01 Basic | 충족 | 구매자 ZIP 3파일(xlsx·gs·Quick Start)이 카탈로그 정의와 일치 |
| 오퍼 BG-01 Standard·Premium | **미충족 (판매 차단)** | LISTING이 약속한 "대시보드 검토 가이드", "카테고리·예산 개인화 워크시트", "커스터마이즈 가이드" 파일이 없다 |
| 오퍼 BG-02~04 (서비스) | 해당 없음 | 주문별 서비스라 패키지 파일이 아니라 범위표가 기준. 카탈로그 주석대로 판매 전 패키지별 acceptance check 필요 |
| 판매 이미지·리스팅 | 존재 | `LISTING.md`, `preview_*.png` 5장. 판매 전 단계라 내용 검토는 보류 |
| 검증기 종료 코드 | **발견** | `verify_workbook.mjs`가 PASS JSON을 출력한 뒤 종료 단계에서 네이티브 크래시(Windows 0xC0000409, bash에서는 127)가 난다. 렌더 라이브러리 정리 단계 문제로 보이며 결과 자체는 PASS. `verify.ps1`에는 이 스크립트가 없어서 게이트에는 영향이 없다 |

## 4. 오늘 진행하지 못한 10/20 항목

| 항목 | 이유 |
|---|---|
| 프로젝트 AleFrontier (10/20) "상품 파일을 다른 기기에서 열어보기" | 다른 기기에서 사람이 직접 해야 한다 |
| 크런치 QA Budget Tracker 완료 체크 | 수동 화면 확인이 남아 있어 완료 처리하지 않았다 |

## 5. 그대로 남긴 지난 항목

- "종일" 프로젝트 반복 항목(B-1·B-3·B-4·A·D-3·AleFrontier 날짜별): 날짜별 작업 기록이 없어 소급 완료 처리하지 않았다. B-1은 계정·KYC라 사람 몫이고, AleFrontier 판매 자산 항목은 검증 우선 원칙에 따라 보류한다(10/19 기록 5절과 같은 판단).
- 크런치 QA Data Cleaning Toolkit (10/15): TK-006~008과 Publication gate가 사람 몫이다.

## 실행 검증

| 명령 | 결과 |
|---|---|
| `python -m pytest projects/amazon-developer-n3/tests` | 29 passed |
| `python -m pytest products/04-ai-automation-starter/test_workflow_checker.py` | 24 passed |
| `node products/02-budget-tracker/verify_workbook.mjs` | PASS 출력, 종료 시 네이티브 크래시(3절) |
| `node products/02-budget-tracker/test_budget_tracker_script.mjs` | 9/9 |
| `python products/02-budget-tracker/recalc_boundary_check.py` | 53 PASS / 0 FAIL / 0 FINDING |
| `python products/02-budget-tracker/build_delivery_package.py` | PASS (3파일, 5탭) |
| `pytest phi-worker/test_product_extreme_qa.py -k budget` | 1 passed |
| `scripts/harness_check.ps1` | PASS, 종료 0 |
| `scripts/verify.ps1` (`PC_QWEN_MODEL=qwen3:8b`) | **종료 1**: 제품 게이트·JS·수식 132 통과, Python 292 passed / 1 failed. 실패는 실제 로컬 모델을 부르는 `test_pc_execution_smoke.py`이며, `ollama list`에 `qwen3:8b`가 없다(설치돼 있는 것은 `qwen3.5:9b` 등) |
| 같은 스모크 테스트를 `PC_QWEN_MODEL=qwen3.5:9b`로 단독 재실행 | 1 passed (`logs/qwen-smoke-qwen35.txt`). 오늘 변경과 무관한 환경 문제로 판단하지만, 문서화된 설정으로는 verify가 **통과하지 않은 상태**다 |

모든 검증은 로컬에서 합성 데이터로만 했다. 외부 게시·결제·계정 조작은 하지 않았다. worktree에 `phi-worker/.venv`가 없어 메인 저장소 venv에 junction(gitignore 대상)을 연결했고, 1번 상품 ZIP은 gitignore된 빌드 산출물이라 verify 전에 다시 빌드했다.

## 후속: qwen3:8b 설치 후 재검증 (같은 날)

`ollama pull`은 방화벽 규칙 `AleFrontier - Block Ollama Internet`(아웃바운드 차단 2개)에 막혔다. 방화벽 변경은 사람 몫이라, `scripts/download_local_assistant_model.ps1`의 허용 모델에 `qwen3:8b`를 추가하고 사용자가 관리자 PowerShell에서 직접 실행했다. 결과 기록 `outputs/local-ai-install/qwen3-8b/download-result.json`: `download_ok: true`, `firewall_restored: true`. 차단 규칙 2개가 다시 켜진 것을 따로 확인했다.

| 명령 | 결과 |
|---|---|
| `scripts/harness_check.ps1` | PASS, 종료 0 (`logs/harness-rerun.txt`) |
| `scripts/verify.ps1` (`PC_QWEN_MODEL=qwen3:8b`) | **PASS, 종료 0**. Python 293 + 18 + 1, 수식 132, 제품 게이트 통과 (`logs/verify-rerun.txt`) |
