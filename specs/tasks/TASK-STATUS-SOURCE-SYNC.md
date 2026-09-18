# 현재 상태와 문서 원본 통일

## Goal
2026-09-18 사용자 승인에 따라 폴더·Notion·Obsidian의 현재 판정, 보류일, 근거를 일치시킨다.

## Scope
- PROJECT_STATUS.md는 현재 상태만 관리하고 기존 전문은 같은 루트의 날짜별 이력으로 보존한다.
- B-2, DE·QA D05/D06/D08, Wanted, 확인한 블로그 원고의 현재 상태를 정정한다.
- Notion의 상단 현재 상태 영역만 추가/갱신한다. B-2 완료 속성만 해제한다.
- 기존 Vault의 프로젝트 Markdown은 대조 후 원문 보관하고, C:\AleFrontier를 직접 여는 Vault로 전환한다.

## Inputs / evidence
- 사용자가 승인한 이번 대화의 수정 표와 동기화 순서.
- 기존 PROJECT_STATUS.md, 작업별 증거, Notion 페이지 재조회, 기존 Vault 원문.
- reports/2026-09-18-status-sync/의 실행 로그·원문 해시·Notion 반영 영수증.

## Acceptance criteria
- [x] 이전 현황 전문 및 Vault 원문을 보존하고 해시로 확인한다.
- [x] 현재 판정·보류일·근거가 로컬과 Notion에서 일치한다.
- [x] D05/D06 완료 체크 및 10/16 일정, U01/U02 재개 보류를 유지한다.
- [x] D08 실행 결과와 전체 PAUSED를 분리한다.
- [x] 블로그 발행 완료에 실제 게시 URL을 요구한다.
- [x] Obsidian이 프로젝트 원본 파일을 직접 사용하는 Vault 경로로 등록됐다. GUI 미실행.
- [x] harness_check.ps1 다음 verify.ps1 실행 결과를 기록한다.
- [x] 이번 범위 변경을 Git에 보존한다.

## Risk / authority
사용자가 문서 수정 및 Notion 반영을 명시적으로 승인했다. 기존 Vault와 앱 설정은 작업 폴더 밖에 있으므로 쓰기 단계에서 실행 권한이 필요하다. 원문 백업 후 추가만 하며 기존 Vault 등록을 지우지 않는다.

## Forbidden
기존 일정·보류 결정 임의 변경, 미검증 완료 승격, 과거 본문 삭제, 외부 발행·대회 제출, 자동 재개, 무관한 작업 변경을 금지한다.

## Completion record
문서·Notion 13페이지·Vault 경로 반영 및 대조 PASS. scripts/harness_check.ps1 다음 scripts/verify.ps1의 승인된 샌드박스 밖 실행은 exit 0이며 D08 전용 13건도 통과했다. 샌드박스 Tcl 실패 및 통과 실행의 인코딩 경고 8건을 보존했다. 상세 영수증은 reports/2026-09-18-status-sync/README.md. Git 내용 보존 커밋: ad618a208d26db527943299694c79b44ecd5705e. 이 완료 기록은 후속 커밋에 보존한다.
