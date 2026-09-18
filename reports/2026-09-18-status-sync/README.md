# 2026-09-18 현재 상태 대조 기록

문서·Notion·Vault 반영과 재조회 완료. 원본은 PROJECT_STATUS.md이며 이 문서는 당시 관찰과 실행 영수증을 보존한다. Git 보존 결과는 작업 명세의 완료 기록을 따른다.

## 관찰과 정정

- B-2: 본문은 TK-001~005 완료, TK-006·007 및 게시 승인 10/15 이후 보류인데 상단 완료는 YES였다. 상단을 NO로 정정하고 재조회했다.
- D05/D06: Notion 완료 YES와 예정/실행 근거 빈칸이 충돌한다. 로컬 evidence/day-05.md·day-06.md도 없다. 완료 근거 미확인으로 표시하고 기존 체크는 유지한다. 별도 대조 일정 2026-10-16을 조회해 확인했다.
- D08: 9/18 전체 PASS라는 진행 서술과 9/17 실패만 있는 로컬 증거 문서가 불일치했다. 과거 서술은 보존하며 이번 실제 실행 로그를 추가한다. 전체 운영 PAUSED 및 10/16 U01·U02 일정은 유지한다.
- Wanted: TASK-EVIDENCEFIT-VERCEL.md에 실제 배포 식별자와 URL이 있다. D20 접수 결과 필드는 비어 있고 제출 체크도 비어 있다. 배포와 대회 접수를 분리한다. 기존 상단 체크는 승계 기록으로만 보존한다.
- 블로그: docs/blog-publication-status.md의 6개 원고 페이지를 조회했다. 원고·검수 기록을 게시 URL의 증거로 사용하지 않는다.
- Vault: VAULT_RECONCILIATION.md와 로컬 manifest에 원문·해시·대조 분류를 보존한다. 과거 주장을 새 완료 근거로 승격하지 않는다.

## 검증 및 반영

| 확인 | 결과·근거 |
|---|---|
| 기존 현황 보존 | PROJECT_HISTORY_2026-09-18.md에 수정 전 전체 바이트 보존, SHA-256 일치 |
| 기존 Vault 병합 | 110개 Markdown 원문 해시 일치. 기존 진입 노트는 안내문만 앞에 추가, 원문 보존 |
| Notion 재조회 | [NOTION_RECEIPTS.json](NOTION_RECEIPTS.json): 13페이지 현재 판정·보류일·근거 URI 일치, 과거 본문·보호 대상 속성 보존 |
| 동일 파일 Obsidian | [OBSIDIAN_RECEIPT.json](OBSIDIAN_RECEIPT.json): C:\AleFrontier 등록 확인, 기존 Vault 등록 유지 |
| harness_check.ps1 → verify.ps1 | 샌드박스: Tcl 오류로 실패. 승인된 샌드박스 밖 동일 순서 재실행: 모두 exit 0 |
| 전체 검증 | [verify-unrestricted.txt](verify-unrestricted.txt): 제품 32건·산출물·parity132 통과, pytest 236+18+1 PASS. cp949 스레드 디코딩 경고 8건 보존 |
| D08 전용 검증 | [d08-tests.txt](d08-tests.txt): 13건 OK, exit 0 |
| 원본 동기화 검사 | [source-sync-check.txt](source-sync-check.txt): 원문 해시·13개 재조회·보류 일정·파일 경로 PASS, exit 0 |

원문 보존 비교 시 Notion 이미지의 일시 서명 URL과 Markdown 이스케이프는 정규화했다. 본문을 다시 작성하거나 이미지 파일을 복사하지 않았다. 상단 체크 변경은 B-2 한 페이지뿐이다.

Notion 도구가 obsidian:// 하이퍼링크를 잘못 변환하여 로컬 경로와 열기 URI를 인라인 코드로 보존했다. URI를 복사해 열 수 있으며, Notion에서 한 번 클릭해 여는 링크 지원은 확인하지 못했다. Obsidian은 등록된 AleFrontier Vault를 선택하면 같은 파일을 사용한다. GUI 화면 자체를 열어 확인한 결과는 아니다.

원문 가져오기는 일회성이다. 개인 Vault 원문·앱 설정 백업은 local/과 docs/obsidian-archive/에만 보관하고 Git에서 제외했다. 운영 자동화나 예약 재개, 블로그 발행, 대회 제출은 이번 수정에 포함되지 않는다.
