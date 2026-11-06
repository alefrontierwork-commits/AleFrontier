# AleFrontier 변경사항 검토 (2026-11-04)

기존 변경사항을 보존하기 위한 분류다. 커밋이나 스테이징 변경을 지시하지 않는다.

1. 충돌 해결과 기록: `PROJECT_STATUS.md`, `docs/obsidian-updates/WORK_EVENT_LOG.md`. 스테이징된 기존 내용과 이후 추가된 작업 트리 내용을 함께 확인한다.
2. 블로그: `docs/blog-channel-operating-model.md`, `docs/blog-year2-weekly-roadmap.md`, 블로그 초안과 관련 명세. 상태 문서가 주간 로드맵을 참조하므로 함께 검토한다.
3. 사업 운영: `phi-worker/orchestration.py`, 테스트, `docs/business-team/`, `tools/business-team-dashboard/`, 관련 명세와 상태 문서.
4. 상품 및 대회: `products/`, `competitions/`, 해당 보고서와 관련 스크립트·명세. 04 상품의 스테이징된 코드와 아직 추적하지 않는 테스트·예시는 함께 검토한다.
5. 실험실: `lab/`의 설명, 동기화 스크립트와 백업·복구 자료. `lab/sync-preview/`와 복원 검사용 폴더는 별도 Git 저장소이므로 상위 저장소에 무작정 추가하지 않는다. Unity `Library/`, `Temp/`, Unreal `DerivedDataCache/`, `Intermediate/`, `Saved/` 같은 생성물은 소스와 구분한다. 삭제하지 않는다.
6. 그 밖의 문서·도구·보고서는 해당 작업 목적과 공개 범위를 개별 확인한다. 변경 목록만으로 모든 내용의 정확성이나 민감정보 유무를 보증할 수 없다.

현재 분류는 검토용이며, 실제 커밋 전 각 파일의 내용과 의존 관계를 다시 확인한다.

## 후속 정리: 커밋 후보와 보류 조건

- **완료된 블로그 방향:** `docs/blog-channel-operating-model.md`와 `docs/blog-year2-weekly-roadmap.md`는 로컬 커밋 `74f5c1e4`에 포함됐다. 다른 블로그 원고와 명세는 별개 작업이며 아직 추적되지 않는다.
- **프로젝트 상태·기록:** `PROJECT_STATUS.md`와 `docs/obsidian-updates/WORK_EVENT_LOG.md`는 스테이징 내용과 이후 작업 트리 변경이 모두 있다. 두 버전을 비교해 보존하고 후속 기록까지 검토한다. `AGENTS.md`의 창작 분기 규칙은 별도 지침 변경으로 분리한다.
- **상품 04:** 스테이징된 `workflow_checker.py`, `QUICK_START.md`와 추적되지 않는 `test_workflow_checker.py`, `EXAMPLES.md`는 함께 검토해야 한다. 이 작업의 `specs/tasks/TASK-DUE-NONBLOG-20261019.md`에는 `No commit or push`가 기록돼 있다.
- **사업팀:** 스테이징된 `phi-worker/orchestration.py`, `phi-worker/test_orchestration.py`와 추적되지 않는 `docs/business-team/`, `tools/business-team-dashboard/` 및 해당 명세의 관계를 검토한다. 판매 채널 상태 문서와 기존 보고서는 별도의 근거 묶음으로 확인한다.
- **대회·제품 후속:** `competitions/amazon-developer-local/`, `competitions/hack-apertus-2026/` 및 `competitions/monad-metropolis-2026/`의 미추적 실험 파일과 `reports/2026-10-19-due-work/`, `reports/2026-10-19-followup/`, 빌드 스크립트·명세는 해당 작업별로 분리한다. 제출·외부 공개와 로컬 준비를 혼동하지 않는다.
- **블로그 원고:** `docs/blog-drafts/`의 미추적 초안 및 `specs/tasks/TASK-BLOG-W03-W04-20261012.md`, `TASK-BLOG-W05-W06-20261012.md`는 이전에 커밋한 채널 운영 계획과 별도로 원고·검증 결과·게시 상태를 확인한다.
- **실험실과 임시 파일:** `lab/sync-preview/`는 독립 Git 저장소이고 복원 검사용 저장소도 별도로 존재한다. 백업 bundle, 복구 전 원본, Unity `Library/`·`Temp/`와 Unreal `DerivedDataCache/`·`Intermediate/`·`Saved/`는 각각 목적을 확인한다. 상위 저장소 전체 추가나 삭제는 하지 않는다. `lab/README.md`의 초기 확인은 과거 시점 기록이므로 현재 상태로 간주하지 않는다.

2026-11-04 후속 점검 시 Git 충돌 항목은 없었고, 기존 스테이징 8개 파일을 보존했다. 이 목록은 작업 분류이며 민감정보 검사나 모든 코드의 재검증을 뜻하지 않는다.
