# AleFrontier 현재 상태

## 2026-11-14 15:05 시간별 동기화
- 02:11 동기화 커밋(`457771e2`) push 완료 확인. 이후 저장소 변경은 작업 이벤트 로그의 직전 주기 UPLOADED 기록(4줄)뿐이며 신규 작업 변경·원격 신규 커밋 없음.
- 16:12 갱신: 15:05 커밋(`0d7bf7f0`) push 완료 확인. 이후도 UPLOADED 로그 4줄 외 신규 작업 없음.
- 18:01 갱신: 16:12 커밋(`91315922`) push 완료 확인. 이후도 UPLOADED 로그 4줄 외 신규 작업 없음.

## 2026-11-14 02:11 시간별 동기화
- 11-13 23:56 동기화 커밋(`4a505d44`) push 완료 확인. 이후 저장소 파일 변경은 작업 이벤트 로그뿐이다.
- 11-14 00:46~01:38 언리얼 Blueprint 연재 작업(Notion): 1편 페이지 생성 후 11월 16일 원고·2주 목록에 연결, 2~10편 원고 생성, 날짜별 원고 링크와 2주 전체 목록 링크 수정. Notion 재조회로 9개 링크·메타·FAQ 3개·FAQ 전 1500자 이상 확인. 로컬 `rule_checks.py`는 샌드박스에서 Python/pwsh 실행 불가로 실패해 재실행이 필요하다.

## 2026-11-13 22:44 시간별 동기화
- 20:46 실행에서 정리한 아래 변경분은 커밋되지 않은 채 남아 있었다(21:59 다른 자동화 실행은 원격 사전 점검 실패로 스테이징 없이 종료). 이번 실행에서 같은 변경분(Unity 연습 프로젝트 경로 이동 85개 삭제·새 경로 추가, 블로그 문서·프로젝트 패키지·작업 명세, `.gitignore` 캐시 패턴)을 커밋한다. 원격 신규 커밋 없음.
- 새 경로 안에 중첩 폴더 `Practice_Blog/Unity_Practice/Unity_Practice/`(Assets·ProjectSettings와 IDE 생성 `.csproj`·`.slnx` 포함)가 있다. 캐시 폴더는 `.gitignore` 패턴으로 제외됐다. 중첩 구조가 의도된 것인지는 사용자 확인이 필요하다.
- 22:58 재실행: 22:44 실행이 준비한 변경분이 여전히 미커밋이어서 같은 변경분을 다시 검증해 커밋한다. 원격 신규 커밋 없음. 미추적 파일 372개에서 비밀정보 패턴과 50MB 초과 파일은 찾지 못했다.
- 23:56 재실행: 22:44·22:58 실행은 검증·이벤트 기록 후 커밋 전에 멈춰 변경분이 그대로 남아 있었다. 이번 실행에서 커밋·push한다. 원격 신규 커밋 없음. Unity가 자동 생성하는 `.csproj`·`.sln`·`.slnx`는 `.gitignore`에 `Practice_Blog/**/` 패턴으로 추가해 제외했다.

## 2026-11-13 20:46 시간별 동기화
- 11-12~11-13에 쌓인 미커밋 작업을 이번에 커밋한다: 블로그 2주·50편·첫해 운영 문서(`docs/blog-*-20261116.md`, `docs/naver-template-weekly-plan-20261112.md`), 프로젝트 패키지 3개(`projects/blog-20261116/`, `projects/blog-demand-20261116/`, `projects/robotics-blog-20261116/`), 작업 명세 8개(`specs/tasks/*-20261112.md`, `TASK-BLOG-PROJECTS-20261116.md`), `phi-worker/control_center_profile.json`.
- Unity 연습 프로젝트를 `Practice_Blog/Unity_Unreal_Practice/`에서 `Practice_Blog/Unity_Practice/`로 옮긴 변경(기존 경로 85개 삭제)을 반영했다. 새 경로의 Unity 캐시(Library·Temp·Logs·UserSettings·.vs 등 약 4만 개)는 `.gitignore`에 `Practice_Blog/**/` 패턴으로 추가해 제외했다.
- 이전 보류 사유(`ALEFRONTIER_VAULT_LOG_ROOT` 미설정)는 여전하다. 갱신된 자동 작업 지침에 따라 저장소 내부 `docs/obsidian-updates/WORK_EVENT_LOG.md` 기록을 Obsidian 기록으로 보고 커밋을 진행했다.

## 2026-11-12 전담 블로그 발행 빈도 정정
- 티스토리와 블로그스팟 4곳은 **각각 평일 매일 1편**, 합계 하루 5편·주 25편·2주 50편을 작성·발행 목표로 한다. 기존 10편 표는 채널당 주 1개 프로젝트를 뜻하며 글 10편을 뜻하지 않는다. [50편 주제표](docs/blog-demand-first-50-post-calendar-20261116.md)에 평일별 독립 검색 질문을 정리했다. 아직 50편 원고를 작성하거나 발행하지 않았다.

## 2026-11-12 월 300만 원 반복 수익 기준으로 주제 재선정
- 전체 블로그 합산 **매월 300만 원 이상**이 1차 수익 목표다. 누적 수익이 아니다. 네이버 일 방문자는 약 100명 안팎이고 다른 전담 블로그는 조회 기반이 사실상 없다. 실제 RPM·검색량·전환율이 없어 목표 달성 시점은 예측하지 않는다.
- 11/16~11/29의 신규 프로젝트 후보를 검색 문제 해결형으로 재배정했다. [수요 우선 2주 주제표](docs/blog-demand-first-two-week-plan-20261116.md)의 10개 후보는 실측 수요 확인 전 가설이며, 로보틱스 프로젝트·원고 10편은 기술 학습 초안으로 보관한다. 네이버와 워드프레스 운영은 유지한다.

## 2026-11-12 로보틱스 중심 2주 전환
- 실물 로봇 없이 가상 2륜 차동구동 이동 로봇을 공통 주제로 삼아 2026-11-16~11-29의 전담 블로그 5곳 프로젝트 10개와 한국어 원고 초안 10편을 `projects/robotics-blog-20261116/`에 준비했다. 세부 순서는 `docs/blog-robotics-two-week-plan-20261116.md`를 따른다.
- Python 로컬 검사 7건과 원고 구조 검사 10편, Unity 에디터 배치 검사, Unreal 5.8 Editor C++ 빌드를 확인했다. Play Mode, UMG 화면, Claude 실제 응답, AWS 배포, ROS 2·Isaac Sim 실연동은 확인하지 않았다. 외부 블로그 발행은 하지 않았다.
- 아래 `projects/blog-20261116/` 범용 패키지는 이전 기획 기록으로 보존한다. 첫 2주 실제 제작 기준은 로보틱스 패키지와 갱신된 Notion `전체 블로그 관리` 일정이다.

## 2026-11-12 전담 블로그 2주 프로젝트·원고 초안
- `projects/blog-20261116/`에 티스토리(Anthropic), Unity, NVIDIA, AWS, Unreal 전담 채널의 2주치 프로젝트 10개와 한국어 원고 초안 10편을 준비했다. 프로젝트별 코드·합성 입력·검증 상태는 패키지 `README.md`와 `specs/tasks/TASK-BLOG-PROJECTS-20261116.md`에 기록했다.
- Python 로컬 검사 7건과 원고 기본 규칙 검사 10편 통과. Unity 저장 기능은 에디터 배치 검사, Unreal C++은 5.8 에디터 모듈 빌드로 확인했다. Claude 모델 응답, AWS 실제 정책·배포, NVIDIA GPU 측정, Unity/Unreal 플레이 검증은 아직 완료되지 않았다. 외부 블로그 발행도 하지 않았다.
- 기존 `docs/blog-two-week-plan-20261116.md`의 주제표는 초기 기획 기록이며 최신 Notion `전체 블로그 관리` 일정과 이번 프로젝트 패키지가 제작 기준이다. 2주차 NVIDIA 주제는 실제 산출물에 맞춰 행렬 연산 시간 비교로 좁혔다.

## 2026-11-12 블로그 채널 운영 변경
- 첫해 방향 확정: 2026-11-16~2027-11-15에는 NVIDIA·Unreal·AWS·Anthropic 네 분야의 공식 인정·강사 프로그램에 도전할 기술 글과 커뮤니티 기여 근거를 쌓는다. Unity 블로그의 주간 운영은 유지한다. [첫해 운영안](docs/blog-year1-recognition-plan-20261116.md)은 지원·선발 완료를 뜻하지 않는다.
- 사용자 추가 제약: 초기 2주는 새 지출 0원으로 시작한다. Claude API 종량제 호출, AWS 리소스 생성, 유료 에셋·라이선스·도메인 구매를 2주 운영안에서 제외했다. Claude·AWS 글은 로컬 검증 범위를 명시하고 NVIDIA는 기존 GPU 유무에 따라 실제 측정 또는 합성 사례를 구분한다.
- 11/16~11/29 전담 블로그 5곳에 채널별 주 1개씩, 총 10개 작은 프로젝트와 글을 배정한 [2주 운영안](docs/blog-two-week-plan-20261116.md)을 작성했다. 날짜는 게시 후보이며 실제 발행·수익 발생을 뜻하지 않는다. 엔진·GPU 실행 환경과 NVIDIA·Unreal 공개 주소는 착수 전 확인이 필요하다.
- 추가 목표: 각 전담 블로그에서 개발자 수요가 큰 문제를 주 1개 프로젝트로 구현·검증해 글을 발행한다. 단기 수익은 운영 중인 전체 블로그 합산 월 300만 원 이상, 중기는 지속적인 월 500만 원 이상을 목표로 한다. 중기에는 AWS Hero 등 전담 분야 최상위 앰배서더 도전의 기반을 마련하고, 장기에는 실제 선발 이후 고급 기술 시리즈와 커뮤니티 활동으로 역할을 지속한다. 모두 목표이며 달성·선발 사실이 아니다. 상세 기준은 [블로그 채널 운영 원칙](docs/blog-channel-operating-model.md)에 기록했다.
- 채널 연결 정정: 티스토리 Anthropic은 `raphaelstory777.tistory.com`, 블로그스팟 1 Unity는 `ochosblogg.blogspot.com`, 블로그스팟 3 AWS는 `raphaelcomsatstation.blogspot.com`을 사용자 제공 주소로 기록했다. 블로그스팟 2 NVIDIA는 Blogger 관리 ID `3808850431409373122`, 블로그스팟 4 Unreal은 관리 ID `8873194940901951088`이다. 네이버 링크는 개인 블로그가 아닌 블로그 홈이다. NVIDIA·Unreal 공개 주소는 미확인. 상세 범위는 [블로그 채널 운영 원칙](docs/blog-channel-operating-model.md)을 따른다.
- 사용자 최종 정정: 네이버와 WordPress는 기존 방식 유지. 티스토리는 Anthropic·Claude 전담, 블로그스팟 1 Unity, 2 NVIDIA, 3 AWS, 4 Unreal 전담이다. 앞서 기록한 별도 Anthropic 블로그스팟과 번호 미정 NVIDIA 채널은 현재 구성에 없다.
- 기존 1·2년 차 로드맵과 미발행 초안은 당시 기획 기록으로 보존한다. NVIDIA·Unreal 공개 주소, 기존 초안 재배정은 미확정이며 게시·Notion 변경은 하지 않았다.

## 2026-11-12 00:29 시간별 동기화 (커밋·push 보류)
- 11-10 커밋 반영: PC1 3시간 자동 스냅샷을 승인 파일 목록 방식으로 제한했다(`phi-worker/approved_snapshot.py`, `specs/tasks/TASK-2026-APPROVED-SNAPSHOT.md`, `phi-worker/SAFE_GIT_SYNC.md`). 런북에서 OneDrive fallback을 없애고 PC마다 `ALEFRONTIER_VAULT_LOG_ROOT`를 직접 설정하도록 바꿨다.
- 11-11 새벽 작업(이벤트 로그 기준): PC 큐 경로를 `live-20261111` 공유 폴더로 바꾸고 `phi-worker/control_center_profile.json`(새 파일)을 만들었다. 노트북1→데스크톱 큐 테스트 요청 1건이 COMPLETED로 돌아왔다. 샌드박스에서는 `verify.ps1` pytest 9건 오류로 멈췄지만, 일반 PC 환경에서는 통과했다(301+18+1).
- 보류 사유: 이 PC에 `ALEFRONTIER_VAULT_LOG_ROOT`가 설정돼 있지 않아 `mirror_status_to_obsidian.ps1`이 종료 1로 실패했다. 런북 규칙("do not commit or push an hourly sync")에 따라 이번 실행은 커밋·push하지 않았다. 이 PC에 Vault 경로를 설정해야 다음 동기화에서 커밋할 수 있다.
- 2026-11-12 22:03 재확인: `ALEFRONTIER_VAULT_LOG_ROOT`(프로세스·User·Machine)와 `ALEFRONTIER_VAULT_LOG_DIR`이 여전히 비어 있어 같은 이유로 커밋·push를 보류했다. 그 사이 블로그 2주 계획·프로젝트 패키지(`projects/*-20261116/`), 작업 명세 8개(`specs/tasks/*-20261112.md`)가 추가됐으나 모두 미커밋 상태다.
- 2026-11-12 23:13 재확인: Vault 경로 변수 3곳 모두 여전히 비어 있어 커밋·push 보류를 유지했다. 그 사이 추가된 50편 주제표·수요 우선 2주 주제표·Figma 썸네일(`projects/blog-demand-20261116/`)도 미커밋 상태다.
- 2026-11-13 01:05 재확인: 원격 신규 커밋 없음, 23:43 이후 새 파일 변경 없음. Vault 경로 변수가 여전히 비어 있어 보류를 유지했다.

## 2026-11-10 13:11 시간별 동기화
- OneDrive 이전 작업(`specs/tasks/TASK-onedrive-migration-20261109.md`, 진행 중): PC1·연구소 PC 보존 ZIP과 목록이 Google Drive에 도착한 것을 확인했고, 일부 ZIP은 해시를 대조했다. PC2 저장소는 OneDrive 밖으로 옮겼다. 이벤트 기록·상태 미러링 스크립트에 `ALEFRONTIER_VAULT_LOG_ROOT` 지원을 추가했다(`scripts/log_obsidian_event.ps1`, `scripts/mirror_status_to_obsidian.ps1`, `docs/runbook.md`, 테스트 `phi-worker/test_obsidian_vault_root.py`). 실제 환경 변수 전환은 아직 하지 않았고 OneDrive fallback을 유지한다.
- 실험실 양방향 동기화(`specs/tasks/TASK-lab-bidirectional-sync-20261109.md`): `lab/auto_sync.py`에 fast-forward 수신을 추가하고, 후보 스크립트와 테스트(`lab/auto_sync_bidirectional_candidate.py`)를 추가했다. 세 PC 송수신 확인 기록이 있으며 `lab/sync-preview` 서브모듈 포인터를 갱신했다.
- 기타: 블로그 썸네일 `outputs/blog-thumbnails/google-sheets-raw-staging-clean.png`, 줄바꿈 백업 `lab/line-ending-backup-20261109/`를 추가했다.
- 2026-11-10 18:11 커밋: 위 13:11 정리분은 그때 커밋되지 않았고, 이번 실행에서 커밋했다. 13:11 이후 새 작업 기록은 없다. 검증: `harness_check.ps1` 종료 0, `verify.ps1` 종료 0(Python 297+18+1 통과).

## 2026-11-06 21:51 시간별 동기화
- 검증: `harness_check.ps1` 종료 0, `verify.ps1` 종료 0(Python 294+18+1 통과).
- 동시 실행 확인: 같은 시간대의 다른 동기화 실행이 20:30에 작업 파일 전체(10/19 로컬 작업 산출물 포함)를 이미 push했다(원격 `94e1d382`, 중복 정리 `c8e39108`). 이번 실행 시작 시점의 판단(`TASK-DUE-NONBLOG-20261019.md`의 "No commit or push" 명시로 해당 산출물 보류)과 달리 결과적으로 이미 원격에 올라가 있다. 외부 게시·제출·결제 게이트는 여전히 미해제이며, 해당 명세의 "No commit or push" 문구 정리는 사용자 결정 필요.

## 2026-11-06 20:30 시간별 동기화

- 신규/변경 반영: 로컬 후속 산출물(`tools/local-step4/`, `tools/business-team-dashboard/`, `docs/business-team/`, `lab/`), 대회 오프라인 실험 스크립트(hack-apertus, monad-metropolis, amazon-developer-local), 블로그 초안 3종과 `reports/2026-10-19-*`·`2026-10-26-weekly-data-portfolio/`, 신규 TASK 명세 8건, 상품 보조문서(BUYER_SUPPORT_PLAYBOOK, LOCAL_LISTING_SUPPLEMENT, EXAMPLES), phi-worker orchestration·workflow_checker 수정.
- 검증: harness_check.ps1 통과, verify.ps1 종료 0(Python 294+18+1 통과). 비밀정보·50MB 초과·엔진 캐시 폴더 해당 없음.
- 이전(11-04) 기록의 '커밋·푸시하지 않음' 보류분은 이번 자동 동기화로 함께 커밋된다. 외부 게시·제출·결제 게이트는 여전히 미해제.

## 2026-11-06 20:12 시간별 동기화

- 10/19~10/20 로컬 후속 작업 산출물(오프라인 실험 스크립트, `competitions/amazon-developer-local/`, 상품 04 테스트·EXAMPLES, `products/BUYER_SUPPORT_PLAYBOOK.md`·`LOCAL_LISTING_SUPPLEMENT.md`, `reports/2026-10-19-*`, `reports/2026-10-26-weekly-data-portfolio/`, `tools/business-team-dashboard/`·`tools/local-step4/`, `docs/business-team/`, 관련 `specs/tasks/TASK-*`)과 11/04 실험실 `lab/`를 저장소에 함께 반영했다. 이전에 "커밋하지 않음"으로 보류했던 항목이 이번 자동 동기화로 처음 커밋된다.
- 이전 10/19 verify 실패(Qwen 워커 스모크)는 이번 실행에서 재현되지 않았다. harness_check 종료 0, verify.ps1 종료 0(Python 294+18+1 통과).
- `lab/engine-smoke/`의 Unity `Library/`, Unreal `Intermediate/` 등 엔진 캐시는 .gitignore에 추가해 제외했다.

## 2026-11-04 실험실과 저장소 현황

- 노트북 실험실을 구성하고 Unity·Unreal 및 GPU 실행을 확인했다. VR 기기가 없어 실기기 검증은 보류했다.
- 비공개 experiment-lab 저장소와 Google Drive를 통한 다른 Windows PC의 자동 수신을 시험 파일로 확인했다. Git 백업은 해당 시점까지만 보관했으며 별도 독립 백업과 자동 백업은 미완료다.
- AWS 사용 예산은 0원이며 로그인·기존 과금 상태 확인은 보류했다. 유료 자원을 생성하지 않았다.
- AleFrontier 저장소의 충돌 두 건은 양쪽 내용을 보존해 해결했고 전체 검증을 통과했다. 다른 기존 변경사항은 보존 중이며 커밋·푸시하지 않았다.
- Obsidian 11월 4일 이벤트는 기존 기록을 보존하면서 저장소에만 있던 항목을 보충했다. 향후 작업에서는 최신 현황을 이 문서 맨 위의 새 섹션으로 기록해야 상태 복사 스크립트가 최신 항목을 가져간다.

## 2026-10-20 15:00 시간별 동기화
- DE·QA 90일 학습: D43(2026-10-20) 일일 점검 보고(`reports/2026-10-20/`)가 생성됐다. 활성 일정 0건, D42 회고의 G2/G3 보류와 U01/U02 재개 결정 대기가 유지되며 판정은 차단, 기능 개발·테스트는 미실행이다. 10/14~10/19 보고 폴더와 계획 문서 3종의 D42 회고 추가도 이번에 함께 반영했다. 기존 보류 결정은 해제하지 않았다.
- 구직: `job-hunt-skill-20261020.html`(2026-10-20 지원 가능 공고 재확인)과 `skills/resume-ref-add/`(이력서 참고자료 스킬, AGENTS.md에 문서 포인터 추가), 메가존클라우드 Game Sales 지원 산출물(`outputs/megazone_game_sales_20261017/`, 수정본 PDF·PPTX, `specs/tasks/TASK-MEGAZONE-GAME-SALES-APPLICATION-DRAFT.md`)을 저장소에 반영했다. 제출은 성찬님이 직접 한다. `.lo_megazone_verify/`는 LibreOffice 임시 프로필(cache/crash/user)이다.
- 근거: git status/diff(2026-10-20 15:00 기준), 위 파일들. 이번 동기화에서 별도 검증·재빌드는 하지 않았다.

## 2026-10-17 메가존클라우드 AWS Cloud Game Sales 지원 준비
- 공고: career.megazone.com/job_posting/XBGvXeFS, 경력 1~6년, 채용 시 마감. 지원서 8번(이력서·경력기술서·자소서 필수), 9번 포트폴리오(선택)는 제출하기로 결정. 직무 전환(기획→클라우드 영업)이라 "유관경력"은 영업·고객 접점 기간만 정직하게 기재(허위 시 전형 취소).
- 자소서: Trinity Values 중 Active Learning 1순위(Customer-First 보조). 이력서 양식은 캔바 EAF_jyjM-mA(이력서)+EAHOUVsqZsc(경력기술서) 후보.
- 포트폴리오 6쪽 확정 구조: 1 표지·동기 / 2 게임사 클라우드 과제 지도 / 3~4 가상 게임사 제안(기점: CBT·론칭 준비, 론칭 3~6개월 전) / 5~6 게임 경력을 고객·유저 접점으로 번역. 학습 결과물 쪽은 제외. 가상 사례 명시, 미확인 AWS 수치 금지.
- 미정: 5~6쪽 실제 접점 사례, 가상 사례 장르(기본 MMORPG/모바일 라이브). 제출은 성찬님이 직접.
- 2026-10-18 포트폴리오 수정본 8→10쪽 확장: 4~8쪽을 가상 시나리오 ①~⑤(스튜디오 A 질문·확인 자료·실행 계획·마케팅 채널·목표/KPI/30·60·90일)로 재구성, 3쪽 넥슨 사례 원문 대조, 5쪽 메가존 게임 페이지 기준 서비스 반영. 9쪽 실제 KATKIT 장면과 표지 연락처는 성찬님이 직접 작성. 수정본 PDF는 재내보내기 필요.

## 2026-10-17 AICE 도식 요약 페이지 (Notion)
- (추가) 초급·중급·고급 도식 요약+정정표를 'AICE 정리' 최상단 페이지에 직접 넣고(하위 페이지 신규 생성 중단), 3개 하위 페이지의 오류·오탈자도 본문에서 수정함(AdaBoost 가중치 합, base_estimator→estimator, 문제번호 겹침, 독립/상관 표현 등).
- 'AICE 정리' 하위에 '🗺️ AICE 한눈에 보기 (도식 요약)' 생성(본문 0~7장+교재 오류를 mermaid·표로 재구성). 같은 내용의 HTML 버전은 Claude Artifact로 별도 게시(비공개). 초급·중급·고급·연습문제는 포함하지 않음.
## 2026-10-19 블로그 제외 후속 로컬 작업

- 사용자 지시: 가능한 후속 업무를 순서대로 수행하되 블로그 제외, 노션 수정 금지, 로컬 결과만 유지. 기존 노션 진행 기록 초안은 반영하지 않기로 확정했다.
- 수행: 판매 카드 PNG/SVG 4종과 정확한 구성의 검토 ZIP 4개, N3 세션 이력·중복 완료 처리와 7단계 재생, N1 합성 결정 재생, N2 로컬 실험 실행기와 실패 원인 기록, 추가 상품 QA, G 기획안, D3 단독 HTML 포트폴리오, 사람 실행 체크리스트.
- 확인: N3 11건, N1/N2 준비 각 2건, 자동화 5건 통과. verify_local_followup.ps1 최종 종료 0. harness_check.ps1 후 verify.ps1 최종 종료 0(Python 293+18+1, JS32, 수식132). 최초 Git 테스트 준비 오류는 보존했고, 분리 5건과 전체 재검사가 통과했다. N2 실제 생성은 Ollama 채팅 템플릿 파서 오류로 실패해 미완료다. G는 미등록·제품 미선정으로 구현하지 않았다.
- 근거: reports/2026-10-19-followup/REPORT.md 및 명령별 로그. 실제 계정/Sheets/게시/제출 게이트는 남아 있다. 전체 저장소 검증 결과는 후속 보고서의 최종 기록을 따른다.

## 2026-10-19 블로그 제외 기한 업무 실행

- 실행: 노션 미완료 후보 122개와 전체 계획 2개를 읽고 블로그·포기 대회·중복·사람 실행 조건을 구분했다. N1/N2는 사용자 확인에 따라 로컬 준비만, G는 미등록·제품 미정으로 요건·기획만 진행했다.
- 산출물: N3 로컬 대화 처리기·모델·테스트, N1 합성 피드백 초안, N2 합성 실험 입력, B5 입력 검증·덮어쓰기 방지 수정과 프롬프트/복구 예시, 예산·자동화 검토 ZIP, 공통 고객 대응·FAQ, 크몽 초안과 이커머스 포트폴리오 근거.
- 검증: N3 8건, N1/N2 각 2건, B5 5건, B3 재계산 53건·파서 9건, B4 패턴 16건 통과. harness_check.ps1 후 verify.ps1 최종 종료 0(Python 293+18+1, JS32, 수식132). 최초 샌드박스 오류와 서버 미실행 실패를 보존하고, 승인 후 기존 Ollama 서버를 시작해 설치된 기본 alefrontier-qwen:latest로 검증했다.
- 미완료: B1 계정 실측·KYC·정산, 실제 Google Sheets 릴리스 검수, 판매 이미지·채널 게시 승인, N1/N2 외부 실행·제출, G 실제 개발은 완료가 아니다. 노션 11개 페이지 진행 기록은 로컬 초안이며 승인 전 외부 반영하지 않았다. 블로그·고객 발송·결제·게시·Git 업로드는 실행하지 않았다.
- 근거: reports/2026-10-19-due-work/REPORT.md, coverage.json, verify-final.txt, package_receipts.json. 전체 일정 완료가 아닌 로컬 진행·검증 결과다.

## 2026-10-19 20:15 시간별 동기화 (이벤트 로그 충돌 정리)
- 완료: 10/12 이후 남아 있던 `docs/obsidian-updates/WORK_EVENT_LOG.md` autostash 충돌을 사용자 지시로 정리했다. 원격·로컬 양쪽 항목을 모두 보존하고(원격 블록 → 로컬 블록 순) 충돌 마커만 제거했으며, 반영 확인 후 autostash 2건을 삭제했다. 원격 `31ffee74`(10/14)까지 fast-forward 했다.
- 반영: W3-W4·W5-W6 블로그 원고 작업 산출물(`docs/blog-drafts/w03-w04-20261012/`, `docs/blog-drafts/w05-w06-20261012/`, `docs/blog-drafts/nv-w01-3-sample/`)과 작업 명세 `specs/tasks/TASK-BLOG-W03-W04-20261012.md`, `TASK-BLOG-W05-W06-20261012.md`. Notion 게시는 초안 저장까지이며 공개 블로그 발행은 하지 않았다.
- 제외(진행 중): `specs/tasks/TASK-DUE-NONBLOG-20261019.md` 작업이 다른 세션에서 진행 중이고 명세에 "No commit or push"가 적혀 있어, 그 산출물(`competitions/amazon-developer-local/`, `competitions/hack-apertus-2026/offline_experiment.py` 등, `competitions/monad-metropolis-2026/offline_feedback.py` 등, `products/04-ai-automation-starter/` 변경·테스트, `products/BUYER_SUPPORT_PLAYBOOK.md`)은 이번 커밋에 넣지 않았다.
- 검증·보류: `scripts/harness_check.ps1` 종료 0, `scripts/verify.ps1`는 2회 연속 종료 1(292 통과, 1 실패: `phi-worker/test_pc_execution_smoke.py::test_real_qwen_worker_writes_one_final_result_to_an_isolated_queue`, 워커 결과 status FAILED). 규칙에 따라 커밋·push를 보류했고, 위 정리 결과는 로컬 작업 트리에만 있다. 로컬 Qwen 워커 상태 확인 후 verify가 통과하면 다음 동기화에서 커밋한다.

## 2026-10-14 시간별 동기화
- 77ST 제출 영상 교체·문서 v9 재구성 결과와 `outputs/77st_ld_20261012/`(UE 프로젝트 소스·증거, 빌드 산출물은 .gitignore 제외), 학습 evidence.json(10/06~10/13), `outputs/ebook_aice/`를 저장소에 반영했다. 이번 동기화에서 UE 재빌드·검증은 하지 않았고, 기존 보류 결정은 변경하지 않았다.

## 2026-10-14 AICE 정리 하위 페이지 3종 생성 (Notion)
- Notion 'AICE 정리'(3f5ae940…) 아래에 초급·중급·고급 하위 페이지를 만들었다(각 S01~S50, 슬라이드 50장 분량, 교재 문장은 옮기지 않고 재구성).
- 출처: Part 1은 기존 Notion 정리 페이지, Part 2~4는 `E:\공부\AICE` 스크린샷 3종(2차 완료·문제·용어집)을 직접 읽어 정리. Part 1 스크린샷(폴더 1~9)은 재확인하지 않았다.
- 교재 해설 불일치(5회 LightGBM learning_rate, 5회 14번 손실함수 등)는 고급 S47에 정리. 상용 교재 기반이라 판매·공개 시에는 별도 재작성 필요.

## 2026-10-14 77ST 제출 영상 교체
- 제출용 `안성찬_레벨디자인_블록아웃.mp4`를 새 녹화(oCam `녹화_2026_10_14_00_12_40_845.mp4`, 53초, 1032x856, 클리어 화면까지)로 교체. 오디오 트랙(trak)을 moov에서 제거(재인코딩 없음, 영상 스트림 무손실). 이전 영상은 `[77ST...]/안성찬_레벨디자인_블록아웃_이전본_20261013.mp4`로 보존. 이 PC엔 ffmpeg·H.264 인코더가 없어 mp4 박스를 직접 편집함.

## 2026-10-14 UE5 레벨 디자인 포트폴리오 PPTX (범용, 회사명 없음)
- `outputs/ue5_portfolio_20261014/안성찬_UE5_레벨디자인_포트폴리오.pptx` 12쪽: 개요, CASE 1 발전시설(3~5), CASE 2 제로 개조소 L자 맵(6~10), 순찰형 몬스터 명세(11), 원칙(12). 빌드 `build_portfolio.mjs`, 이미지 `img/`(CASE 1 이미지는 노션에서 내려받음). 개인 제작·학습 표기, 77ST·NC 명칭 없음. PDF·영상은 미생성.

## 2026-10-14 77ST 제출 문서 v9 (새 영상·L_ZeroIntel 맵 기준 전면 재구성)
- 새 영상이 4문양 허브 맵이 아닌 L자 분기 맵(L_ZeroIntel: 정보 2장→보스 문 개방→재정비 1회→보스, 일반 적 15+보스 1)이라 덱을 10쪽 v9로 재작성. 빌드 `outputs/77st_ld_20261012/presentation/build_deck_v9.mjs`(기존 최종·영수증 파일이 있으면 덮어쓰기 거부하므로 삭제 후 실행), 프레임 `evidence/v9_play_frames/`. 제출용 pptx·pdf 교체, 이전본은 `[77ST...]/안성찬_레벨디자인_문서_이전본_20261013.*`와 `presentation/…_v8_이전본.pptx`.
- 미검증: 영상 속 플레이어 입력이 사람 직접 조작인지(문서에 "직접 플레이"로 표기), 보상 배율·적 수 등 수치는 명세 기준 임시 밸런스.

## 2026-10-13 23:00 저장소 동기화: 77ST 분기형 맵 진행

- 완료(문서): `specs/tasks/TASK-77ST-TUNING-MAP.md`에 위에서 내려다보는 L자 맵, 두 정보 획득 후 분기하는 `L_ZeroIntel` 흐름, 보스 진입·보상 상태, 몬스터와 소품 배치 및 검증 범위를 기록했다. 작업별 UE 증거는 `outputs/77st_ld_20261012/evidence/`와 `docs/obsidian-updates/WORK_EVENT_LOG.md`의 22:09~22:45 KST 이벤트에 있다. 이번 시간별 동기화에서 UE 빌드·이동 스모크를 재실행하지 않았으며 사람의 연속 플레이 검증으로 확대 해석하지 않는다.
- 완료(현재 저장소 검증): `git pull --ff-only`는 이미 최신이었다. `scripts/harness_check.ps1` 종료 0(필수 산출물·정책 링크 10건), 이어 `scripts/verify.ps1` 종료 0(제품 게이트, JS 32건, 수식 132건, Python 293+18+1건)을 확인했다. 이번 실행 결과는 이벤트 로그 23:13·23:15 KST VERIFIED에 기록했다.
- 진행 중·업로드 제외: `outputs/77st_ld_20261012/`의 UE 프로젝트·대용량 캡처·영상·개인 제출 자료, 새 `outputs/ebook_aice/`의 검토 전 산출물, `.codex-finalizer/`, 원시 학습 `evidence.json` 6건과 임시 렌더는 로컬에 보존하고 Git에 추가하지 않는다. 물리 입력·연속 수동 완주·외부 플레이테스트는 아직 미검증이다.
- 다음 행동: 안전한 상태 문서·77ST 명세·이벤트 로그를 실제 Obsidian 날짜별 노트와 대조하고 명시적으로 stage한다. 제출용 자료 공개 여부와 새 전자책 산출물의 범위는 별도 검토한다.

## 2026-10-13 20:00 저장소 동기화: 77ST 한국어 허브 안내

- 완료(문서): `specs/tasks/TASK-77ST-TUNING-MAP.md`에 작업대 빈 지도 수집 → 출입 콘솔 활성화 → 방 선택 안내, 목표 표식 색상·완료 처리, 한국어 런타임 글꼴, `-TuningGuidePreview`의 세 화면 캡처 범위를 기록했다. 해당 UE 작업의 빌드·렌더·런타임 스모크 통과는 `docs/obsidian-updates/WORK_EVENT_LOG.md`의 19:49~19:52 KST 기록과 `outputs/77st_ld_20261012/evidence/korean_guide_smoke.log`에 근거한다. 이번 시간별 동기화에서 UE 명령은 재실행하지 않았다.
- 완료(현재 저장소 검증): `git pull --ff-only`는 이미 최신이었다. 이어 `scripts/harness_check.ps1` 종료 0(필수 산출물·정책 링크 10건), `scripts/verify.ps1` 종료 0(제품 게이트, JS 32건, 수식 132건, Python 293+18+1건)을 확인했다. 이번 실행의 결과는 이벤트 로그 20:07·20:09 KST VERIFIED에 기록했다.
- 진행 중·업로드 제외: UE 프로젝트·캡처·영상·개인 제출 문서가 섞인 `outputs/77st_ld_20261012/`, 에이버튼·NC·Rush8 지원 자료, `.codex-finalizer/`와 원시 학습 `evidence.json` 6건은 기존 사유대로 보존하며 Git에 추가하지 않는다. 사람의 물리 입력과 연속 수동 완주·외부 플레이테스트는 여전히 검증되지 않았다.
- 다음 행동: 상태 문서·77ST 명세·이벤트 로그만 실제 Obsidian 날짜별 노트 및 이벤트 파일과 대조한 뒤 명시적으로 stage한다. 개인 제출 자료 공개 여부는 별도 검토 후 판단한다.

## 2026-10-13 17:00 저장소 동기화: 77ST 진행 기록

- 완료(문서): `specs/tasks/TASK-77ST-TUNING-MAP.md`에 Zero Chop Shop 시각 보강, 자동 시연 영상의 검증 범위, 중앙 허브와 방 해금·이동 스모크 결과가 추가됐다. UE 맵과 영상은 `outputs/77st_ld_20261012/`에 보존한다. 이 시간별 점검은 UE 검증 명령을 재실행하지 않았으며, 세부 결과는 `docs/obsidian-updates/WORK_EVENT_LOG.md`의 14:49~16:40 KST 이벤트와 `outputs/77st_ld_20261012/evidence/`를 근거로 구분한다.
- 완료(현재 저장소 검증): pull은 이미 최신이었고, `scripts/harness_check.ps1` 종료 0(필수 산출물·정책 링크 10건), 이어 `scripts/verify.ps1` 종료 0(제품 게이트, JS 32건, 수식 132건, Python 293+18+1건)을 확인했다. 결과는 동일 이벤트 로그의 17:02·17:04 KST VERIFIED에 기록했다.
- 진행 중·업로드 제외: `outputs/77st_ld_20261012/`의 UE 프로젝트·캡처·동영상·개인 제출용 문서와 `.codex-finalizer/`는 대용량 빌드/임시 산출물 및 사적 자료가 섞여 있어 Git에 추가하지 않는다. `outputs/abutton_ea_20261013/`, NC·Rush8 포트폴리오 관련 변경도 사적 연락처·회사 원본 검토 전 보류한다. 학습 `evidence.json` 6건은 원시 관찰 기록이라 제외한다. 자동 삭제는 없다.
- 다음 행동: 안전한 `PROJECT_STATUS.md`, `specs/tasks/TASK-77ST-TUNING-MAP.md`, 이벤트 로그만 실제 Obsidian 일별 노트·이벤트 파일과 대조한 뒤 명시적으로 stage한다. 물리 입력·연속 수동 완주·외부 플레이테스트 및 개인 지원 서류 검토는 별개로 남는다.

## 2026-10-13 에이버튼 Project EA 레벨 디자이너 지원 준비

- 공고: careers.abutton.com, 정규직(수습 3개월), 경력 5년 이상, UE 블록아웃·탐험/난이도 설계, 다크 판타지 하드코어 액션. 이력서·자소서·포트폴리오 모두 필수, 마감일 미확인.
- 완료(`outputs/abutton_ea_20261013/`): 이력서·경력기술서 `안성찬_이력서_경력기술서_에이버튼.docx/pdf`(4쪽, 77ST 빌드 스크립트 기반 `build_resume_abutton.py`), 자기소개서 `안성찬_자기소개서_에이버튼.docx/pdf`(2쪽, `build_cover.py`), 포트폴리오 `안성찬_포트폴리오_에이버튼.pdf`(19쪽 16MB: 표지+슈퍼캣 보강본 Unity 플레이어블 7쪽+77ST v7 UE 던전 11쪽, 푸터 교체, `build_portfolio.py`, 입력은 `r_sc/`의 렌더 PDF).
- 미완: 자소서 `[직접 작성]` 2곳(즐겨 한 하드코어 액션 타이틀), 이력서 대응표의 같은 항목, 증명사진, Jira KAN 카드(createJiraIssue 403 "app not installed"로 실패, 미등록). 제출은 성찬님이 직접 한다.
- 정직성 표기: UE는 개인 프로젝트, 블루프린트 없음, 수치는 [제안], 연속 수동 완주·외부 플레이테스트 없음.
- 2026-10-13 이미지 보강: 경력기술서 5쪽(UE 이미지, 귀무자 영상 프레임 4장 `Videos/클립_*.mp4`의 27.2·27.5·28.1·62.0초에서 추출, 5번 전투 분석 섹션 신설), 노션 COMBAT에 4컷 합성 이미지 추가, 포트폴리오 PDF 22쪽(PART 3 전투 분석 3쪽 추가). OneDrive `2026_10/[에이버튼]…`에 `_이미지추가.docx/pdf`와 포트폴리오 PDF 저장(원본 docx는 Word가 열려 있어 덮어쓰지 못함).
- 노션 재배치(2026-10-13): 면접관용으로 ①실무 레벨디자인(CASE 1–3) ②UE5·하드코어 액션(CASE 4 발전시설, CASE 5 한 런 던전, SPEC, COMBAT) ③콘텐츠·시스템(CASE 6 Bob's, CASE 7 Dough, 제안서·분석·시스템) ④AI·도구 순으로 재구성, 상단에 "처음 보신다면"·"한눈에 보기" 표 추가. 이전 CASE 5·6은 6·7로 번호 변경. 백업 사본 3f8ae940-8624-8139-be79-e5e64df47050.
- 공개 포트폴리오 노션(3e7ae940…)에 (당시 번호 CASE 7, 현 CASE 5) "UE5 한 런 던전"(제로 개조소, 개인 프로젝트로 표기·77ST 명칭 제외, 이미지 3장 `notion_img/`)을 추가하고 상단 CASE 범위·도구 표·COMBAT 안내 문구·"퀴스트" 오타를 갱신했다(2026-10-13).

## 2026-10-13 15:00 시간별 동기화: 77ST 맵 배치 슬라이드 v6

<!-- current:HOURLY-1500 -->
- 완료(근거: WORK_EVENT_LOG 14:04~14:07): `outputs/77st_ld_20261012/presentation/`에 맵 동선·몬스터/힌트 배치·최종룸 해금 조건 슬라이드 3장을 추가한 16쪽 v6 제안서(`…제로개조소_레벨디자인제안_77ST_v6.pptx`)가 저장됐다. 패키지·레이아웃·import 검사 통과, `harness_check.ps1`·`verify.ps1` 종료 0으로 기록됐다. 이번 시간에 재실행하지는 않았다.
- 보류(변경 없음): 77ST UE 프로젝트·캡처·제안서 원본(약 5.8GB, 50MB 초과 파일 포함)과 `.codex-finalizer/`는 기존 결정대로 로컬 보존, Git 제외. 제출·물리 입력 검증은 사용자 검토 대기.
- 반영 대상: NC 포트폴리오 문서(docx/pdf/pptx 수정본)·빌드 스크립트, Rush8 포트폴리오 폴더, 학습 evidence.json 6건, 이벤트 로그.
<!-- /current:HOURLY-1500 -->

## 2026-10-13 21:00 77ST 과제 제출본(과제 요구사항 기준 재구성)
- 과제 요구서(다운로드 docx) 기준: 문서 5~10쪽 PDF + UE5 블록아웃 플레이 영상, 파일명 `[지원자명]_레벨디자인_문서.pdf` / `_블록아웃`. 이전 v6·v7(16·20쪽)은 분량 초과·영상 누락으로 대체됨.
- 제출용 폴더(OneDrive `입사 지원/2026_10/[77ST...]/제출용/`): `안성찬_레벨디자인_문서.pdf`(10쪽)·`.pptx`, `안성찬_레벨디자인_블록아웃.mp4`(사용자 직접 녹화 94초, 클리어까지, H.264, 약 50MB). 원본 오디오에 게임과 무관한 한국어 음성(요리·식사 내레이션으로 들림, 48~94초)이 섞여 있어 제출용 사본은 오디오 트랙을 제거(영상 스트림 무손실 복사, 원본은 oCam 폴더에 보존). 빌드 `outputs/77st_ld_20261012/presentation/build_deck_v8.mjs`+`v8_body.mjs`, 프레임 `evidence/v8_play_frames/`.
- UE 재검증(최신 소스, 504 액터): Editor 빌드 성공, 맵 재로드 PASS, 상태·입력·이동·게이트 스모크 PASS(`evidence/v8_*.log`). `Foundry` 게임 타깃은 링커 `mt.exe` 누락(LNK1158)으로 빌드 실패하나 제출은 에디터 `-game`이라 영향 없음. 게이트 스모크 로그의 `TUNING_RUN_FAILED`는 이동 중 플레이어 사망 중간 로그이며 최종은 `TUNING_GATE_MOVE_PASS`.
- 21:12 맵 제작 규칙 문서와 대조해 문서 용어 정렬: 입고 검사실·부품 보관실·개조 작업실·성능 시험실, 방 해금 단말. 회복은 클리어한 일반 방에서만(허브·최종 방 불가)으로 정정.
- 미확인: 업로드 용량 제한, 정확한 마감일(요구서에 공란, 공고는 10/31). 실제 제출은 사용자 몫.

## 2026-10-13 77ST 과제 v7 + UE 재검증
- 제출 후보 `안성찬_제로개조소_레벨디자인제안_77ST_v7.pptx`(20쪽)+pdf를 OneDrive `입사 지원/2026_10/[77ST...]`에 저장. v6 대비: 15쪽 문구("사용자 확인"→"직접 플레이 확인")·현재 한계 항목 하단 이동, 표지에 환경 콘셉트 이미지 표기, 신규 4쪽(8 페이싱, 9 반복 플레이 목표 설계 24×16=384배치, 17 모듈러 키트, 18 이터레이션 기록). 빌드 `outputs/77st_ld_20261012/presentation/build_deck_v7.mjs`(기존 최종·영수증 파일이 있으면 덮어쓰기 거부하므로 삭제 후 실행).
- UE: HUD 개발용 표기 `ILLEGAL TUNING RUN`→`ZERO CHOP SHOP`(`TuningHUD.cpp`), Editor·Game Development 빌드 성공, 독립 맵 재로드 PASS(166 액터), `-TuningSmokeTest`·`-TuningInputSmoke`·`-TuningMoveSmoke` 모두 PASS(distance=256.2). 로그 `evidence/v7_*.log`, 새 캡처 `evidence/frames_20261013_142300`·`142157`(14→16쪽).
- 함정: Git Bash는 `/Game/...` 인자를 `C:/Program Files/Git/Game/...`로 바꾼다(`MSYS_NO_PATHCONV=1` 필요). 패키지 `Foundry.exe`는 쿠킹 콘텐츠가 없어 실행 불가, 캡처는 `UnrealEditor.exe -game`으로.
- 미완: 연속 수동 완주 영상, 외부 플레이테스트 지표, 방 배치 런타임 재배치는 미구현. 실제 제출은 사용자 몫.

## 2026-10-13 저장소 동기화: 77ST 튜닝 맵과 D36 차단 보고

- 완료(실제 근거): `specs/tasks/TASK-77ST-TUNING-MAP.md`에 별도 `/Game/TuningShop/Maps/L_TuningRun` 맵과 런타임·입력·내비게이션 검증 범위가 기록됐다. UE 5.7 Development 빌드, 독립 맵 재로딩, 런타임 상태 스모크와 F/E 입력 스모크가 통과했다. 이동 스모크는 `TUNING_MOVE_SMOKE_PASS distance=256.2`를 기록했다. 근거는 `outputs/77st_ld_20261012/evidence/`의 각 로그이며, 이번 시간별 점검에서 해당 UE 명령을 재실행하지는 않았다.
- 진행 중·차단: 실제 보이는 창에서 물리 키보드 F/E/R 입력, 마우스 클릭 이동, 한 번도 끊기지 않은 사용자 조작 플레이는 아직 확인되지 않았다. 저장소 검증 통과를 이 게임 플레이 검증 완료로 해석하지 않는다.
- D36 학습 상태: `learning/90-day-data-engineering-extreme-qa/reports/2026-10-13/report.md`와 `state.json`에 G2_HOLD·D36 차단 및 보고서 전달 영수증이 기록됐다. Notion 재조회와 발송 상태는 해당 작업 기록으로 확인했으며 D36 기능 개발·기능 테스트는 미실행이다. 2026-10-16 원본 증거 대조와 사람의 재개 판단 전까지 후속 구현을 재개하지 않는다.
- 업로드 범위: 77ST 작업 명세, D36 보고서·상태, 안전한 상태·이벤트 문서만 Git 반영 후보로 둔다. `outputs/77st_ld_20261012/`의 지원 서류·제안서·UE 프로젝트·캡처·증거 원본, `.codex-finalizer/`의 임시 검토 파일, NC·Rush8 지원 폴더, 학습 `evidence.json` 6건과 임시 렌더는 개인·회사 자료 검토 또는 생성물·원자료 제외 사유로 로컬 보존한다. 삭제 사항은 없다.
- 저장소 필수 검증(2026-10-13 12:56 KST, D36 보고서 저장 후 재실행): `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` 종료 0(필수 산출물·정책 링크 10건), 이어 `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` 종료 0(Python 293+18+1건, JS 32건, 수식 132건, 제품 게이트 통과). UE 물리 입력·실제 플레이 검증은 이 검증의 대상이 아니다.
- 다음 행동: 실제 Obsidian 보관함 반영과 재읽기 검증 후 안전한 문서만 명시적으로 stage한다. 제출 여부와 물리 입력 검증은 사용자 검토가 필요하다.

## 2026-10-12 77ST. Games(NC) 신규프로젝트 레벨 디자이너 지원 준비(당시 상태)

- 공고: careers.ncsoft.com/apply/view/100756, 경력 3년 이상, 마감 2026-10-31, 과제 "던전 레벨 디자인 제안" 필수·포트폴리오 선택, 서류 → 1차 → 2차+NC TEST. Jira KAN-76 등록.
- 완료(`outputs/77st_ld_20261012/`): 과제 제안서 `안성찬_던전레벨디자인제안_77ST.pptx`+pdf 13쪽(공명 주조소, 8룸 구조·페이싱·20m 전투룸 시야·분기·16변형 모듈 키트·UE5 배치 계획·테스트 지표, 빌드 `build_assignment.py`), 이력서·경력기술서 `안성찬_이력서_경력기술서_77ST.docx`+pdf 4쪽(스마일게이트 지원본 기반, 빌드 `build_resume.py`). LibreOffice 렌더로 확인.
- UE5 보강(같은 날): 과제 R2 전투룸(20m)·R3 분기룸을 UE 5.7 그레이박스로 구성 `outputs/77st_ld_20261012/Foundry/`(맵 `/Game/Foundry/Maps/L_FoundryRooms`, 액터 65개, 기본 도형만). 생성 `build_ue_blockout.py`(UnrealEditor-Cmd -run=pythonscript -NullRHI), 실제 에디터 캡처 `capture_ue.py`→`ue_shots/` 5장, 증거 `evidence/ue_build.json`·`ue_capture.json`. 덱은 12쪽(7·8쪽 신규 UE 화면). 함정: unreal.Rotator 인자는 (roll, pitch, yaw), UE는 왼손 좌표계라 X 반전, 캡처는 틱마다 한 장씩(같은 틱에 export하면 검게 나옴), UE 글꼴에 한글 없어 라벨은 영문.
- 쿼터뷰 플레이(같은 날): UE 탑다운 템플릿(`Templates/TP_TopDownBP`)의 캐릭터·컨트롤러·게임 모드를 `Foundry/Content/TopDown`에 복사(블루프린트는 엔진 제공본), 마네킹은 Ash City 프로젝트 `Content/Characters`에서 복사(127MB, `Foundry/.gitignore`로 제외·재생성 필요). `setup_quarter_view.py`가 스프링암을 피치 -55·요 45·암 1800으로 조정하고 PlayerStart(0,-300)·내비 볼륨·게임 모드를 맵에 저장(멱등). 단독 실행(-game)으로 BP_TopDownGameMode 적용·폰 스폰 경고 없음 확인, 쿼터뷰 캡처 `ue_shots/Quarter_R2·R3.png`. 클릭 이동 자체는 직접 눌러 보지 않음. 덱 13쪽(9쪽 쿼터뷰). 함정: git bash에서 `/Game/...` 인자는 경로로 변환돼 깨짐(맵 인자 생략), 단독 실행은 머티리얼 컴파일 중 회색 격자로 보임.
- 정직성 표기: 수치는 전부 [제안] 시작값. UE5는 그레이박스 지오메트리·마커 위치까지이고 문 개폐·스폰·이동·충돌·블루프린트 동작과 플레이 검증은 없음. UE5 블루프린트 실무 없음, 실무 엔진 Unity, UE5.7 개인 블록아웃(Relay Outpost·Ash City·과제 룸, AI 도구 보조)으로만 서술. 이력서 끝에 공고 요건 대응표(갭 명시).
- 미확인: 과제 제출 형식·분량(지원 페이지에서 확인 필요), 렌더는 LibreOffice(Word 확인 전), 이력서 증명사진·실명 서류 여부.
- Git 반영 보류: `outputs/77st_ld_20261012/`의 이력서·과제·UE5 산출물은 개인 경력·실명 및 회사 원본 포함 여부를 검토하기 전까지 로컬에 보존하고 자동 업로드에서 제외한다. 생성 파일 최종 수정은 2026-10-12 18:13 KST로 확인했으며 실제 제출과 공개 적합성 검증은 미실시다.
- 저장소 검증(2026-10-12 19시 KST): ``powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1`` 종료 0(필수 산출물·정책 링크 10건), 이어 ``powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1`` 종료 0(Python 293+18+1건, JS 32건, 수식 132건, 제품 게이트 통과). 이는 77ST 문서의 개인정보·회사 자료 공개 적합성이나 UE 플레이 검증을 뜻하지 않는다.
- 다음 행동: 성찬님 검토, 과제 형식 확인 후 조정, 지원 여부 최종 판단. 제출은 성찬님이 직접 한다.

## 2026-10-12 NC·Rush8 지원 산출물 Git 반영 범위

- 완료(상태 기록): NC 포트폴리오 수정본과 Rush8 10쪽 포트폴리오가 각각 `outputs/nc_portfolio_20261012/`, `outputs/rush8_portfolio_20261012/`에 생성되었다. `PROJECT_STATUS.md`의 두 지원 준비 절과 실제 파일 존재·수정 시각을 확인했다. Rush8 지원 자료는 공식 직무 내용 확인과 사용자 검토가 남았다.
- 진행 중·업로드 보류: 두 폴더의 원본·수정 PPTX/PDF/DOCX, 소스·렌더 이미지에는 개인 경력 내용, 이름 또는 연락처·회사 원본이 포함될 가능성이 있다. `portfolio_anonymized.pptx`는 앞선 구조·식별자 검사 통과 기록이 있으나 비공개 회사 자료 포함 여부까지 확인된 것은 아니다. 개인정보와 원본 사용 범위를 검토하기 전 이 폴더의 신규·수정 파일은 Git 업로드에서 제외하고 로컬에 보존한다.
- 그 밖의 제외: `learning/90-day-data-engineering-extreme-qa/reports/*/evidence.json`은 조회 원자료·세부 근거, `tmp_assignment_page_*.png`는 임시 렌더이므로 계속 제외한다. 삭제 사항은 없다.
- 검증 완료: 현재 파일에서 `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` 종료 0(필수 산출물·정책 링크 10건), 이어 `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` 종료 0(Python 293+18+1건, JS 32건, 수식 132건 및 제품 게이트 통과)을 실제 확인했다. 이 저장소 검증은 포트폴리오의 개인정보·회사 자료 공개 적합성을 보증하지 않는다.
- 다음 행동: 실제 Obsidian 보관함에 상태와 검증 근거를 반영·재조회한 뒤 안전한 상태·이벤트 문서만 명시적으로 stage한다. NC·Rush8 지원 산출물은 개인·회사 자료 검토가 완료된 안전한 파일만 다음 주기에 재평가한다.
## 2026-10-12 러쉬에잇 에버플래닛 Junior MMORPG 게임 기획자 지원 준비

- 공고: gamejob GI_No=285667, 러쉬에잇㈜, 경력 2~5년, 제출서류 이력서·포트폴리오·경력기술서(자소서 없음), 회사 홈페이지 지원, 채용시 마감. 담당업무·자격요건 항목이 공고에 비어 있다. 에버플래닛은 개발 중인 신규 클래식 MMORPG이며 세부 시스템은 공개 정보로 확인하지 못했다.
- 완료: NC 덱 슬라이드를 재구성한 10쪽 `outputs/rush8_portfolio_20261012/안성찬_포트폴리오_Rush8.pptx`(+PDF, 빌드 `create_portfolio_rush8.cjs`, 실행 시 NODE_PATH=C:/AleFrontier/node_modules 필요). LibreOffice 렌더로 1·2·8·9·10쪽 육안 확인, 나머지는 NC 덱과 동일 슬라이드. 10쪽은 [제안]이며 게임 정보 확인 전이다.
- 2026-10-13 완료: 슈퍼캣 수정본 docx 2종을 복사·문구 교체해 `outputs/rush8_portfolio_20261012/안성찬_이력서_Rush8.docx`(2쪽)·`안성찬_경력기술서_Rush8.docx`(8쪽)+PDF 생성(빌드 `build_docs_rush8.py`, 인자: 슈퍼캣 이력서·경력기술서 경로·출력 폴더). 변경: 제목 "게임 기획자", 개인 제작 프로젝트 3건(Bob's·Dough to Journey·UE5.7 블록아웃, 행사명은 Bob's 제출작만 표기), 연락처·학력은 77ST 이력서 값, 경력기술서 8장을 "에버플래닛 기획 기여 영역"으로 교체. LibreOffice 렌더 확인(이력서 전쪽·경력기술서 마지막 쪽), 증명사진 칸은 [추후 삽입] 그대로.
- 다음 행동: 공식 채용 페이지에서 직무 내용 확인 후 필요 시 보강, 제출은 성찬님이 직접 한다.

## 2026-10-12 NC Horizon Steel Frontiers 콘텐츠 디자이너 지원 준비

- 공고: careers.ncsoft.com jopenId=101271, 경력 2년 이상, 포트폴리오·이력서 필수(자소서 없음), 전형은 서류 → 1차 면접 → 2차 면접+NC TEST. 첫 지원이며 마감일은 공고 페이지에서 확인하지 못했다.
- 완료: Outant 덱을 재구성한 NC용 포트폴리오 15쪽(외부 리뷰 반영: 3쪽 실무 사례 추가, 근거 쪽수·구현 정의 수정, 7쪽 복귀 경로 [제안], 8쪽 스팟 문구를 설계 의도로, 13쪽 원인을 추정으로, 5·15쪽 플레이 링크) `outputs/nc_portfolio_20261012/안성찬_포트폴리오_NC.pptx`(+PDF, 빌드 `create_portfolio_nc.cjs`)를 만들었다. 새 2쪽은 Bob's Steak House 탐험·수집 루프(5쪽)와 퀘스트 데이터·성장 곡선(8쪽)이다. LibreOffice 렌더로 전 쪽 육안 확인했고, 스킬 검증기(validate.py)는 경로 오류로 실행하지 못했다.
- 이미지: 사용자 승인 후 Notion 포트폴리오 페이지에서 4장(c_bob_service, c_pf_overview, combat_footage_timeline, c_dough_battle)을 `outputs/nc_portfolio_20261012/notion_images/`로 내려받아 6쪽(Bob 영업 화면)·13쪽(영상 프레임 4컷)·14쪽(발전시설 전경)에 사용했다. 서쪽 이미지는 WestGate로 대체했다. 비주얼 스크립트(블루프린트) 근거는 아직 없고, 서사 문장·[제안] 항목은 확정 전이다.
- 다음 행동: 성찬님 검토 후 NC용 이력서·경력기술서 작성, 접수 마감 확인, Notion DB의 엔씨 행 체크박스 갱신. 제출은 성찬님이 직접 한다.

## 2026-10-12 14:16 매시간 동기화 (충돌 정리)

- 완료: WORK_EVENT_LOG.md·PROJECT_STATUS.md의 미해결 병합 충돌 마커를 양쪽 내용 모두 보존하는 방식으로 정리하고 origin/main에 최신화했다. 신규 파일(Git_portfolio 주간 자동화 폴더 2개, docs/blog-game-kr, docs/diagrams, scripts/npu_local_llm.py, scripts/ollama_portfolio_role.py, TASK-NPU-COMPAT, orders_sample.xlsx)을 포함한다.
- 검증: harness_check.ps1 종료 0, verify.ps1 종료 0. 저장소 검증이며 기능 시나리오 실행 결과는 아니다.
- 참고: git stash에 이전 autostash 2건과 laptop-hourly-e2e-log-preservation 1건이 남아 있다(삭제하지 않음).

## 2026-10-12 DE·QA D35 회고와 계획 문서 갱신

- 완료(기록): `learning/90-day-data-engineering-extreme-qa/01-project-plan.md`, `02-technical-analysis.md`, `03-implementation-plan.md`에 D35 회고와 선행 조건 경계를 추가했다. `reports/2026-10-12/report.md`와 `state.json`에 일일 회고 및 재개 상태가 저장되었다. 문서 세 곳의 D35 절 재조회는 기록상 종료 0이며, 이 주기의 기능 테스트가 아니다.
- 진행 중·차단: `state.json`의 상태는 `needs_follow_up`, 개발 상태는 `G2_HOLD`다. 기능 테스트는 미실행이다. D05/D06과 G2 보류를 유지하고 2026-10-16 원본 근거 비교와 사람의 재개 판단 전까지 후속 학습·운영 작업을 재개하지 않는다.
- 업로드 제외: `reports/2026-10-12/evidence.json`과 이전 날짜의 `evidence.json` 4건은 조회 원자료·세부 근거를 포함하므로 Git·Obsidian에 복제하지 않는다. `tmp_assignment_page_1.png`, `tmp_assignment_page_2.png`는 임시 렌더이므로 제외한다.
- 검증 완료: 현재 파일에서 `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` 종료 0(필수 산출물·정책 링크 10건), 이어 `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` 종료 0(Python 293+18+1건, JS 32건, 수식 132건 및 제품 게이트 통과)을 실제 확인했다. D35 학습 기능 테스트는 실행하지 않았다.
- 다음 행동: 실제 Obsidian 보관함의 날짜별 기록과 이벤트 내용을 재조회한 뒤 안전한 D35 계획 문서 3개·보고서·상태·이벤트 기록만 명시적으로 stage하여 현재 upstream에 반영한다.
## 2026-10-11 DE·QA D34 일일 보고서 동기화

- 완료(기록): `learning/90-day-data-engineering-extreme-qa/reports/2026-10-11/report.md`와 `state.json`에 D34 점검 결과와 재개 상태가 저장되었다. 상태는 `blocked`이며 기능 테스트 실행 0건, 계획만 된 시나리오 4건이다. 보고서의 Notion 저장·재조회와 이메일 발송 영수증은 학습 작업 기록의 주장으로 구분하고, 이 Git 주기의 기능 검증 완료로 해석하지 않는다.
- 진행 중·차단: D05/D06 및 D28 G2 보류가 유지된다. 2026-10-16의 근거 비교와 사람의 재개 판단 전까지 학습·운영 작업을 재개하지 않는다.
- 업로드 제외: 같은 날짜의 `evidence.json`은 조회 원자료·세부 근거를 포함하므로 Git/Obsidian에 복제하지 않는다. 이전 날짜의 `evidence.json` 3건과 `tmp_assignment_page_1.png`, `tmp_assignment_page_2.png`도 각각 원자료·임시 렌더이므로 제외한다.
- 검증 완료: 현재 파일에서 `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` 종료 0(필수 산출물·정책 링크 10건), 이어 `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` 종료 0(Python 293+18+1건, JS 32건, 수식 132건 및 제품 게이트 통과)을 실제 확인했다. 이는 D34 학습 기능 테스트의 실행을 뜻하지 않는다.
- 다음 행동: Obsidian 보관함의 날짜별 기록과 이벤트 내용을 재조회하고, 안전한 D34 보고서·상태·이벤트 기록만 명시적으로 stage하여 현재 upstream에 반영한다.
## 2026-10-10 빅데이터의 이해와 활용 중간과제

- 완료(산출물 기준): `projects/bigdata-understanding-2026/assignment_draft.md`에 1번 오류 정정과 2번 빅카인즈 분석을 작성하고, `build_assignment_pdf.py`로 3쪽 제출용 PDF `output/pdf/bigdata_understanding_2026_midterm.pdf`를 만들었다. PDF를 독립 재조회해 3쪽·추출 텍스트 2,880자를 확인했다.
- 진행 중: 과제 제출은 사용자가 직접 한다. 키워드 트렌드 원본 다운로드 이미지는 미확인되어 월별 수치를 재시각화했으며, 관계도 원본 이미지는 PDF에 포함했다. 생성 스크립트의 개인 PC 다운로드 경로 의존성은 그대로 두었다.
- 검증 완료: PDF 3쪽·추출 텍스트 2,880자를 독립 확인했다. 이번 Git 반영 전에 harness_check.ps1 종료 0(10개 필수 산출물·정책 연결) 후 PC_QWEN_MODEL=qwen3:8b 환경의 verify.ps1 종료 0(Python 293+18+1, JS 32, 수식 132)을 실제 확인했다. 이전 샌드박스의 Git clone 오류·verify 종료 1 기록은 소급 변경하지 않는다.
- 업로드 제외: `tmp_assignment_page_1.png`, `tmp_assignment_page_2.png`는 임시 렌더이므로 Git에서 제외한다. `learning/90-day-data-engineering-extreme-qa/reports/2026-10-06/`, `2026-10-09/`, `2026-10-10/`의 evidence.json은 원시 조회·재확인 근거를 포함하므로 계속 제외한다. 삭제 사항은 없다.
- 다음 행동: 필수 검증과 Obsidian 재확인 후 안전한 산출물만 명시적으로 stage하여 기존 원격에 반영한다. 근거는 위 작업 폴더, PDF, `specs/tasks/TASK-2026-10-10-BIGDATA-ASSIGNMENT.md`, `docs/obsidian-updates/WORK_EVENT_LOG.md`다.

## 2026-10-10 가락도매시장 배추 가격 분석 과제 (문항 2–4)

- 완료: 기존 실제 API 수집 CSV 2,644행을 JSON 레코드로 재직렬화한 뒤 pandas DataFrame(2,644행·24컬럼)으로 변환했다. 조사일에서 연도·계절을 추출하고 연도·계절별 관측 수와 평균 가격을 확인했다. 실제 데이터 기반 선그래프·막대그래프 각 1개, 약 500자 해석을 생성했다.
- 검증: 분석 실행 종료 0(`ANALYSIS_COMPLETE rows=2644 plots=2`), PNG 2개 육안 확인, harness_check.ps1 종료 0, verify.ps1 종료 0(Python 293+18+1, JS 32, 수식 132). 생성 JSON은 수집 CSV에서 재구성했으며 원본 HTTP 응답은 아니다.
- 진행 중·다음 행동: 사용자가 코드와 실행 결과, 그래프 2개를 과제 제출 양식에 캡처·첨부한다. 인증키 403 재시도는 이 분석에 필요 없다.
- 근거: `projects/garak-cabbage-prices/analyze.py`, `analyze.ps1`, `ASSIGNMENT_2_TO_4.md`, `analysis_output/`, `specs/tasks/TASK-2026-10-10-GARAK-CABBAGE-ANALYSIS.md`.

## 2026-10-10 가락도매시장 배추 가격 API 수집 과제

- 완료: 첨부 과제의 URL 형식대로 상품 등급 `04`, 서울 `1101`, 페이지 크기 200을 코드에 추가하고 실제 API를 재호출했다. 2015년 봄배추 66건으로 과제 예시와 일치하며, 2015~2024년 40개 연도·품종 조합 총 2,644행을 새 CSV에서 독립 확인했다. 모든 행의 필터 코드·가격 값이 유효하고 이전 CSV의 등급 `04` 부분집합과 일치한다.
- 이전 실행 보존: 필터 추가 전 CSV 5,288행은 2015년 봄배추에 등급 `04` 66건과 `05` 66건을 함께 포함했다. 원본 해시를 확인하고 `.local-backup/garak_cabbage_2015_2024_all_grades.csv`로 옮겨 보존했으며 제출 결과로 사용하지 않는다.
- 검증: 수정된 코드의 로컬 테스트 5건, `harness_check.ps1` 종료 0, `verify.ps1` 종료 0(Python 293+18+1, JS 32, 수식 132). 이전 코드의 첫 샌드박스 verify 종료 1(기존 임시 Git clone 오류 5건)과 권한 범위 재실행 종료 0 기록도 유지한다. 수정 코드의 실제 API 재호출은 사용자 실행 출력(2015년 봄 66건, 전체 2,644행)과 저장 CSV로 확인했다. 이후 별도 VS Code 재시도에서는 HTTP 403이 발생했으며, 앞선 성공을 소급 취소하거나 이 오류를 성공으로 표시하지 않는다.
- 진행 중·다음 행동: 과제 제출용 실제 터미널 캡처 이미지는 아직 확보하지 못했다. 수정 코드의 `API_CALL_SUCCESS year=2015 variety=봄 rows=66 resultCode=0`과 `COLLECTION_COMPLETE ... rows=2644`가 보이고 인증키가 없는 화면을 캡처한다.
- 근거: `projects/garak-cabbage-prices/collect.py`, `test_collect.py`, `garak_cabbage_2015_2024.csv`, `.local-backup/garak_cabbage_2015_2024_all_grades.csv`, `specs/tasks/TASK-2026-10-10-GARAK-CABBAGE-API.md`, `docs/obsidian-updates/WORK_EVENT_LOG.md`.

## 2026-10-10 시간별 동기화 (D33 보고서 반영)

- 완료(기록 기준): D33 일일 보고서와 차단 상태를 기록한 `learning/90-day-data-engineering-extreme-qa/reports/2026-10-10/report.md`, `state.json`이 새로 저장되었다. 보고서와 WORK_EVENT_LOG에는 Notion 저장·재조회와 Gmail SENT 영수증이 기록되어 있다. 이번 동기화에서는 외부 발송을 재시도하지 않았다.
- 진행 중·차단: CLI·검증기·저장소·발행기 연동은 미구현이며 계획한 기능 시나리오 4개는 미실행이다. D05/D06 보류와 D28 G2_HOLD를 유지한다. 보고서 작성 및 외부 전송 기록을 기능 완료로 해석하지 않는다.
- 필수 검증 완료: harness_check.ps1 종료 0(필수 산출물·정책 연결 10개) 후 PC_QWEN_MODEL=qwen3:8b 환경에서 verify.ps1 종료 0(JS 32, 수식 132, Python 293+18+1 통과)을 확인했다. deprecation 경고 1개는 테스트 실패가 아니다. 이 결과는 저장소 검증이며 D33 기능 시나리오 4개의 실행 근거는 아니다.
- 업로드 검토: 위 report.md와 state.json, 이 상태 문서 및 안전한 이벤트 로그를 검토한다. 10/06·10/09·10/10의 evidence.json은 원시 조회·재확인 근거를 담으므로 Git 및 Obsidian 업로드에서 제외한다.
- 다음 행동: 실제 Obsidian 일일 노트·이벤트 로그를 재확인한 뒤 안전한 변경 파일만 명시적으로 stage하고 현재 upstream에만 업로드한다. 학습 기능 작업은 재개하지 않으며 10/16에 근거를 다시 비교한다.
- 근거: git status/diff, `learning/90-day-data-engineering-extreme-qa/reports/2026-10-10/report.md`, `state.json`, `docs/obsidian-updates/WORK_EVENT_LOG.md`.
## 2026-10-09 15:00 매시간 동기화 (D32 차단 보고)

- 완료 기록: 10/09 D32 보고서와 재개 상태 파일이 저장됐다. 보고서에는 Notion 저장·재조회와 승인된 본인 대상 Gmail 발송 영수증이 기록돼 있다. 이번 Git 동기화는 외부 서비스를 독립 재조회하거나 메시지를 다시 보내지 않았다.
- 진행 중·차단: state.json의 최종 상태는 blocked다. D05·D06 보류와 D28 G2_HOLD가 유지돼 Reader·Validator·Repository·Publisher 구현 및 계획된 기능 시나리오 4건은 미실행이다. 보고서 전달을 기능 검증 완료로 취급하지 않는다.
- 검증: 이번 동기화에서 harness_check.ps1 종료 0(필수 산출물·정책 링크 10건)과 PC_QWEN_MODEL=qwen3:8b 환경의 verify.ps1 종료 0(JS 32·수식 132·Python 293+18+1)을 실제 확인했다. deprecation warning 1건은 테스트 실패가 아니다. 이는 저장소 공통 검증이며 D32 기능 시나리오 4건의 실행 증거가 아니다.
- 업로드 범위: 보고서 report.md와 상태 state.json만 검토 후 포함한다. 같은 폴더의 evidence.json은 조회·수신 확인 원문을 포함하므로 Git과 Obsidian 복사 대상에서 제외한다. 10/06의 동일한 원시 증거 파일도 제외 상태를 유지한다.
- 다음 행동: 기존 보류를 유지하고 10/16에 정본 선행 증거와 일정 매핑을 대조한 뒤 재개 범위를 결정한다. 이미 기록된 메일은 재발송하지 않는다.
- 근거: learning/90-day-data-engineering-extreme-qa/reports/2026-10-09/report.md, state.json, docs/obsidian-updates/WORK_EVENT_LOG.md의 14:02~14:04 KST 사건 기록, git status/diff.
## 2026-10-11 블로그스팟 한국어 게임 연재 1~2주차(1~10편) 원고

- 완료: 노션 "W1–W2 원고" 하위에 1~10편 페이지를 만들고, 프로젝트 블로그 작성 규칙(AGENTS.md, phi-worker/blog_generator_app의 tone_guide.py·rule_checks.py: 해요체, 서론→개념→실습 1개→FAQ 3개→결론, Q&A 제외 1,500자 이상, 구독 문구, 영문 태그 3개, 메타 150자 이내)에 맞춰 다시 작성했다. rule_checks.py 7항목은 10편 모두 통과(이는 구조·분량 검사이며 사실성·품질 합격 보증이 아니다).
- 정정: 첫 작성본(합니다체, 개념·FAQ 없음)은 규칙을 확인하지 않고 쓴 것이라 폐기했고, 로컬 `docs/blog-game-kr/W1-W2_원고.md`는 그 폐기본이다. 현재 본문은 같은 폴더의 `W1-1편`~`W2-10편_본문_규칙반영.md`(메타 설명·라벨·해시태그는 노션 페이지 상단 박스에만 있음).
- 미완료: Blogger 게시 전. 일정표의 "주 마지막 편 결과물" 기준과 규칙의 "실습 1개" 형식을 맞추는 방식, 3주차 이후 작성, 사람의 최종 읽기 검수가 남아 있다.

## 2026-10-06 12:10 매시간 정리 (D29 차단 보고)

- 완료: 학습 실행의 D29 보고서 learning/90-day-data-engineering-extreme-qa/reports/2026-10-06/report.md와 상태 파일 state.json이 저장됐다. 두 파일은 한 시간 이상 변경 없이 안정적이며, 보고서에 Notion 저장·재조회와 승인된 본인 대상 Gmail 발송 영수증이 기록돼 있다. 이번 Git 정리는 외부 발송을 다시 수행하지 않았다.
- 진행 중: Reader·Validator·Repository·Publisher의 신규 구현과 기능 테스트는 진행되지 않았다. 계획된 기능 시나리오 4건은 모두 미실행이다.
- 저장소 검증: 이번 Git 반영 전 harness_check.ps1 종료 0(필수 항목 10건), PC_QWEN_MODEL=qwen3:8b의 verify.ps1 종료 0(JS 32·수식 132·Python 293+18+1). 이는 저장소 검증이며 D29 기능 시나리오 실행 결과가 아니다.
- 차단: state.json의 최종 상태는 blocked다. D05/D06 보류, D28 G2_HOLD, 활성 DEQA 일정 행 부재가 유지된다. 10/16은 증거 대조 예정일이며 자동 재개일이 아니다.
- 다음 행동: 기존 보류를 유지하고 10/16에 정본 선행 증거를 대조한 뒤 재개 범위를 판단한다. 메일 재발송은 하지 않는다.
- 근거: 위 report.md, state.json, docs/obsidian-updates/WORK_EVENT_LOG.md의 11:08~11:11 KST 이벤트. Notion·Gmail 영수증은 해당 작업의 기록에 근거하며 이번 주기에 서비스를 독립 재조회하지 않았다.
- 업로드 제외: 같은 폴더의 evidence.json은 원시 조회·readback 증거를 포함하므로 Git/Obsidian 복사 대상에서 보류한다. 보고서·상태 파일과 폴더 구조만 검토 후 포함한다.

## 2026-10-06 02:41 매시간 동기화 점검

- 완료: 승인된 origin/main에서 커밋 3cceff45를 fast-forward pull했다. 노트북 매시간 실행 점검 기록과 작업 명세(specs/tasks/TASK-laptop-hourly-e2e-20261006.md)를 반영했다.
- 진행 중: 로컬 01:38·01:40 검증 이벤트와 원격의 01:34~01:38 이벤트가 WORK_EVENT_LOG.md의 같은 끝부분에 추가돼 충돌했다. 로컬 백업 SHA256 2AE1E58413B7DA7AAF1CEB783F57E1F74B13D42CB670F8E51DFF5DEA7BD044AD 및 stash a9de1f382c70d3a44b56d42931e15628a15f66c1을 유지하고 양쪽 기록을 보존해 충돌 마커를 제거했다.
- 검증 완료: harness_check.ps1 종료 0(필수 산출물·정책 링크 10건), PC_QWEN_MODEL=qwen3:8b 환경의 verify.ps1 종료 0(JS 32·수식 132·Python 293+18+1). 1건의 deprecation warning이 있으나 테스트 실패는 없다. 기존 01:28 커밋의 당시 verify 미실행 기록은 소급 변경하지 않는다.
- Obsidian 반영 완료: 활성 보관함의 날짜별 WORK_EVENT_LOG.md에 누락된 안전한 이벤트 23개를 추가하고 저장소의 금일 고유 이벤트가 모두 존재함을 재읽어 확인했다. 최신 PROJECT_STATUS 섹션도 날짜별 노트에 복사하고 read-back에 성공했다.
- 진행 중·다음 행동: 이 실행에서 수정된 PROJECT_STATUS.md와 WORK_EVENT_LOG.md만 명시적으로 stage하고 일반 push 후 원격 SHA를 확인한다. 업로드 영수증은 push 후 이벤트 로그에 남기며 자동화 기록만으로 반복 커밋하지 않는다.
- 근거: git status/diff, docs/obsidian-updates/WORK_EVENT_LOG.md, 위 작업 명세, .test-tmp/hourly-pull-backup-20261006-0237/WORK_EVENT_LOG.md.

## 2026-10-06 노트북 매시간 자동 업로드 실행 점검

- 수정: 활성 1시간 자동화의 오래된 대상 브랜치를 main으로 교정하고 origin URL 및 origin/main 확인 조건을 추가했다. 개인 로컬 설정은 제외한다.
- 실행 근거: 기존 브랜치 조건 FAIL, 수정 후 PASS. git pull --ff-only origin main 성공. 로그 복원 충돌은 양쪽 추가 기록을 보존해 해결했으며 백업과 stash는 유지한다.
- 검증: harness_check.ps1 종료 0, verify.ps1 종료 0(JS 32·수식 132·Python 293+18+1). Obsidian 사전 기록과 커밋·푸시의 성공 영수증은 아래 작업 이벤트 로그에서 확인한다. 이 문서 작성 시점에는 푸시 대기 상태다.
- 근거: specs/tasks/TASK-laptop-hourly-e2e-20261006.md 및 docs/obsidian-updates/WORK_EVENT_LOG.md. 이번 수동 실행 결과와 다음 예약 실행 성공 여부는 구분한다.


## 2026-10-06 01:35 자동 동기화 (규칙 시험 실행)

- 매시간 규칙에 검증(harness_check·verify)·Obsidian 기록 단계를 추가하고 수동 시험 실행했다. 두 검증 모두 종료 0, `log_obsidian_event.ps1`이 로그와 OneDrive Vault 일일 폴더에 VERIFIED·MODIFIED를 기록했다. WORK_EVENT_LOG 충돌 마커는 양쪽 보존으로 정리.

## 2026-10-06 01:12 자동 동기화 (로그 병합)

- 변경: `docs/obsidian-updates/WORK_EVENT_LOG.md`에 10/03 D26 업로드 기록·10/05 D28 G2 회고 이벤트 항목이 병합됐다. autostash 충돌 마커는 양쪽 내용을 모두 보존하는 방식으로 제거했다. 다른 파일 변경 없음.

## 2026-10-06 01:30 자동 동기화 (D26 증거·D28 회고·Ash City 서사/Outant 포트폴리오)

- 진행: D26 차단 보고의 Notion readback 증거(`learning/90-day-data-engineering-extreme-qa/reports/2026-10-03/evidence.json`)와 업로드 로그를 반영했다. D28 G2 회고(`reports/2026-10-05/report.md`, `state.json`)가 생성됐고 판정은 **G2_HOLD**(적재·집계 보류, 기능 테스트 미실행, 메일은 발송 완료이므로 재발송 금지). 90일 계획 3문서(`01-project-plan`·`02-technical-analysis`·`03-implementation-plan`)에 D28 회고 절이 추가됐다.
- 신규 문서: `docs/ashcity-narrative-sample.md`(세계관·서사 샘플 초안, 성찬님 확인 전), `docs/ashcity-rules-summary.md`, `docs/mistil-gray-prototype-spec.md`(수치는 시작값). `outputs/outant_portfolio_20261005/create_portfolio.cjs`는 Outant 포트폴리오 덱 생성 스크립트다.
- 보류 조건 유지: D05/D06 보류와 10/16 증거 검토는 해제하지 않았다. 다음 행동: 정본 일정 정리, Outant·Gray 서류는 성찬님 검토 후 직접 제출.
- 규칙 변경(2026-10-06): `scripts/log_obsidian_event.ps1`가 WORK_EVENT_LOG 기록을 repo 로그와 Obsidian `AleFrontier/자동 커밋 기록/날짜/WORK_EVENT_LOG.md`에 동시에 남기고, `scripts/mirror_status_to_obsidian.ps1`가 커밋 전 PROJECT_STATUS 섹션을 같은 폴더에 복사·원문 대조한다(실패 시 커밋·푸시 중단). 근거: `AGENTS.md`, 두 스크립트.
- 근거: `docs/obsidian-updates/WORK_EVENT_LOG.md`(옵시디언 이벤트 기록), `git log`. 이 동기화는 외부 서비스를 재조회하거나 발송하지 않았다.

## 2026-10-06 01:02 자동 동기화 (충돌 정리)

- 해결: `WORK_EVENT_LOG.md`·`PROJECT_STATUS.md`의 autostash 충돌 마커를 제거하고 양쪽 내용을 모두 보존했다. origin/main 27커밋을 반영했다.
- 추가 변경: 예산 트래커 B-3 재계산 경계 기록·검증 스크립트, 10/3 마감 업무 보고서, Unity 카메라/종횡비 실습 씬·프리팹, 블로그 초안·썸네일, 데이터 엔지니어링 시리즈 문서.

## NX3GAMES 지원 준비 (2026-10-05)

- 공고 2건: 로드나인 글로벌 기획(gamejob GI_No=285399, 경력 3년↑, 상시채용, 홈페이지 지원, 이력서·경력기술서·자소서·포트폴리오), **Project Outant 컨텐츠 기획**(nx3games.career.greetinghr.com/ko/o/183327, UE5 PC/콘솔 멀티플레이 ARPG, 경력 3년↑, 내러티브·성장 컨텐츠·세계관 스크립트). 성찬님 결정: **Outant에 집중**.
- 산출: 로드나인용 합본 `OneDrive/바탕 화면/입사 지원/2026_09/[NX3GAMES] 로드나인 글로벌 기획/안성찬_이력서_경력기술서_자기소개서_NX3GAMES.docx`+pdf(4쪽, Word 렌더 확인은 1쪽만 이미지). Outant용은 미작성.
- Outant 근거(공개 Notion 포트폴리오 3e7ae940…640b7): UE5 개인 레벨(CASE 4), UE5 몬스터 행동 명세, 귀무자 보스 분석→잔향 설계(액션), Dough to Journey 성장·보상. 약점: 내러티브·세계관 스크립트 근거 없음, UE 실무 아님(개인 제작, Codex 자동화 포함 → 역할 표기 필수).
- 10/05 갱신: Outant 포트폴리오 핵심 근거는 **Ash City**(`outputs/openworld_lowpoly_20260928/`, UE 5.7 오픈월드 블록아웃, 설계 `territory_proposal/DESIGN.md`)로 변경. 세계관(성찬님 확정): 극도로 발전한 기술+환경 파괴된 세계, 서쪽 생체·유전공학 vs 동쪽 로봇·사이버네틱스, **중앙(부촌 폐허)은 무소속이며 두 세력이 차지하려 대립**. **중앙 획득 규칙(성찬님 확정): 상대편 거점 10곳을 먼저 모두 점령하면 중앙이 아군 지역이 된다.** 고속도로(상대 외곽 거점 조건)는 중간 단계. 추가 확정(10/05): ①싱글은 AI와 플레이어가 서로 거점을 뺏고 뺏김 ②중앙 확보 시 고속도로 전체도 그 진영 차지, 빼앗긴 진영은 타 지역 접근성 매우 저하 ③9번째 거점 후 10번째 거점은 상대 보스 처치가 조건 ④온라인은 1:3·1:4 등 인원 불균형 허용, 소수 쪽을 다소 강하게 보정. 추가 확정(10/05 후속): 플레이는 액션 어드벤처, **승리 규칙은 문명식 — AI도 승리를 위해 지속적으로 전쟁·발전**. 게임 생성 시 **양쪽 진영에 각 40개 스팟 중 10개가 거점으로 랜덤 생성**(10번째 거점·보스 위치 고정 안 함). 온라인은 PvE(상대 AI)와 PvP 모두. 중앙·고속도로를 잃은 진영은 **탈것·트램 완전 박탈, 고속도로 진입 시 다수 적군이 공격**. 확정(10/05 최종): **승리 규칙 = 상대 거점을 모두 빼앗고 마지막으로 상대 기지까지 점령. AI가 플레이어 거점을 모두 빼앗고 기지까지 점령하면 AI 승리(=패배).** 거점이 아닌 나머지 30스팟은 랜덤 배치용 예비 장소이며 거점이 안 되면 같은 크기·다른 형태의 일반 건물을 배치. 고속도로 진입은 가능하나 자살 구간. 확정(10/05 마지막): 기지 점령은 다수 군대 처치 → 중간 보스 → 최종 보스, 거점 10곳 점령 후 진행. 규칙 정리본 `docs/ashcity-rules-summary.md`(확정/제안 구분, 성찬님 확인 대기). 서사 방향 선택(10/05): 마지막 청정 지대 안 + 공동 기원 반전(최종 보스) + 소행성 충돌·잔향 연결. 서사 초안 `docs/ashcity-narrative-sample.md`(문장은 Claude 작성, 확정 전). 미정(제안 있음):  상대 거점 위치 정보 공개 방식(정찰), 현재 맵 고정 20 랜드마크의 40스팟 체계 전환, 외곽 거점·고속도로 조건의 랜덤 대응, 소수 보정 방식. 진영별 성장·능력 차이, 서사 스크립트는 미작성. 지오메트리·UE Python은 AI, 규칙·세계관은 성찬님으로 표기.
- **Outant 포트폴리오 초안 완성(10/05)**: `OneDrive/바탕 화면/입사 지원/2026_09/[NX3GAMES] Project Outant 컨텐츠 기획/안성찬_포트폴리오_Outant.pptx`+`.pdf` 12장(다크 테마, 슬라이드마다 구현/설계/AI 보조 칩). 구성: 표지, 읽는 법·공고 대응표, Ash City 개요, 두 진영, 승리 규칙, 40스팟→10거점, AI·온라인, 레벨 구현·검증, 서사·보스, 귀무자→잔향 액션 설계, UE5 구현·행동 명세, 거상M·Dough to Journey. 빌드 스크립트 `outputs/outant_portfolio_20261005/create_portfolio.cjs`(pptxgenjs, NODE_PATH는 `.build_krafton_portfolio_20260929/node_modules`). 검증: validate.py 통과, PowerPoint 렌더 12장 육안 확인. 한계: 서사 문장·보스 이름·대사·[제안] 표시 항목은 성찬님 확정 전, 귀무자 분석 슬라이드는 Notion 기록 기반(원 영상 미확인), 이미지는 UE 캡처 재사용.
- 10/05 수정: 포트폴리오에서 회사·게임 실명(거상M 등) 제거 → "모바일 MMORPG 실무 (Unity)". 덱 XML 전체에 거상·KATKIT·귀무자 문자열 0건 확인. 단 이력서·경력기술서·자소서 합본에는 별도 결정 필요(포트폴리오는 비식별, 서류는 경력 사실상 회사명 필요).
- 10/05 Outant 서류 합본 완성(성찬님 결정: 서류는 실명): 같은 폴더 `안성찬_이력서_경력기술서_자기소개서_Outant.docx`+`.pdf`(4쪽: 이력서 1·경력기술서 2·자소서 1, Word 렌더 확인). 개인 제작(Ash City·액션 설계 명세·D2J)은 "실무 경력 아님·AI 보조" 명시. 자소서의 액션 이력은 원신·명조 관찰 + 보스 전투 분석만 사용(플레이 시간·작품 추가 정보는 미반영). 참고: Word 내보내기는 OneDrive 경로에서 멈춰 임시 경로에서 PDF 변환 후 복사함.
- 남은 일: 포트폴리오 성찬님 검토, Outant용 이력서·경력기술서·자소서 합본(자소서에 액션 RPG 플레이 이력 필요), 제출은 성찬님이 직접.
- 대기: 성찬님의 액션 RPG 플레이 이력, 직접 쓴 세계관·내러티브 샘플 유무. 제출은 성찬님이 직접.

## 미스틸게임즈 [Gray] 게임 기획자 지원 준비 (2026-10-05)

- 공고: gamejob GI_No=285464(게임잡은 "경력 무관"이나 이는 공고 전체 기준), 실제 채용 페이지 mistilgames.ninehire.site/job_posting/OQJNXA7u는 **경력 5년 이상**, 마감 10/31, 홈페이지 지원. 하는 일: 퍼즐 레벨 기획, 캐릭터 전투·액션, 시스템·밸런스, 기획서 관리. UE 경험 우대.
- 필수 제출: 입사지원서(회사 docx 양식, 미다운로드), 포트폴리오, **UE Blueprint·Unity 등으로 본인이 직접 기획·구현한 플레이/프로토타입 영상**. 경력기술서는 대상자.
- 결정(성찬님, 10/05): Bob's Steak House 소재로 **숲 구역, 탑뷰 2D, UE5(블루프린트)** 프로토타입을 만든다. 덫 중심 + 구르기는 Claude 제안 기본값이며 성찬님 확정 전. 사양서 초안: `docs/mistil-gray-prototype-spec.md`(수치는 전부 시작값).
- 주의: 규칙·수치 결정은 성찬님, 구현 보조는 AI임을 포트폴리오에 명시. 허위 기재 금지. 웹 게임 그림은 그대로 쓰지 않고 단순 형태로 재제작.
- 미착수: UE 프로젝트 생성(UE 5.7 설치 확인됨), 입사지원서 다운로드, 실제 제출. 서류 통과 가능성은 보통 이하로 판단(액션·퍼즐 근거 부족, 영상이 승부처).

## 2026-10-03 D26 DE·QA 차단 보고 동기화

- 완료 기록: D26 보고서와 로컬 상태 파일이 생성되었다. 보고서에는 Notion 수신 확인과 Gmail SENT 영수증이 기록되어 있지만, 이번 Git 동기화는 외부 서비스를 다시 조회하거나 메일을 재발송하지 않았다. 근거: `learning/90-day-data-engineering-extreme-qa/reports/2026-10-03/report.md`, `state.json`, `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- 진행 중·차단: 선행 D05·D06 DB/집계 경로와 활성 일정 매핑 근거가 없어 조인 검증 4건은 미실행이다. 보고서 제출을 기능 검증 완료로 취급하지 않는다.
- 업로드 범위: 보고서와 상태 파일만 검토 대상으로 삼고, 외부 도구 응답 원문인 `evidence.json`은 제외한다. 이전 `bc2b17ab` 커밋에 build/source 산출물과 과거 evidence 원문이 포함된 문제는 별도 적합성 검토 대상으로 유지한다. 삭제나 이력 변경은 자동 수행하지 않는다.
- 검증: 이 동기화에서 `scripts/harness_check.ps1` 종료 0, `scripts/verify.ps1` 종료 0(JS 32·수식 132·Python 293+18+1)을 실제 확인했다. 이는 저장소 공통 검증이며 D26 조인 실험 4건의 실행 증거가 아니다. 근거: `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- 다음 행동: 승인된 학습 재개 조건과 DB·집계 경로, 활성 일정 근거가 확인될 때까지 기능 작업을 보류한다. Git 공통 검증 결과는 이 실행의 이벤트 로그에 실제 종료 코드로 기록한다.

## 2026-10-02 D25 DE·QA 보고서 동기화

- 완료 기록: D25 보고서와 재개 상태 파일이 저장되었다. 저장된 상태에는 Notion 본문 재조회와 본인 대상 메일 전달 영수증이 있지만, 이번 Git 동기화는 외부 서비스를 다시 조회하거나 메일을 재발송하지 않았다. 근거: `learning/90-day-data-engineering-extreme-qa/reports/2026-10-02/report.md`, `state.json`, `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- 진행 중·차단: 예정된 조인 중복·참조 누락으로 인한 행 수·금액 왜곡 실험은 선행 DB/집계 경로와 활성 일정 연결의 근거 부족으로 미실행 4건이다. 보고서 최종 판정은 차단이며 기능 완료나 테스트 통과로 처리하지 않는다.
- 제외: 같은 폴더의 `evidence.json`은 외부 도구 조회·본문 재조회 원문을 담아 Git 업로드에서 보류한다. 기존 검토 보류 포트폴리오·빌드 파일과 로컬 전용 디나미스원 덱도 보존만 한다. 삭제 전파 없음.
- 다음 행동: 원래 학습 작업에서 활성 일정 매핑과 선행 DB·취소·집계 계약을 확인한다. 자동 동기화는 학습을 재개하지 않고, 현재 저장소의 필수 harness_check·verify가 모두 통과할 때만 검토한 보고서·상태·진행 기록을 업로드한다.
- 이번 동기화 검증: `git pull --ff-only` 성공, `scripts/harness_check.ps1` 종료 0, `scripts/verify.ps1` 종료 0(JS 32·수식 132·Python 293+18+1). 이는 저장소 공통 검증이며 D25 조인 실험이 실행됐다는 뜻은 아니다. 근거: `.test-tmp/hourly-sync-20260928/verify-1002-2318.log`.
## 디나미스원 시스템/컨텐츠 기획자 포트폴리오 검토본 (2026-10-01)

- 양식 개정: 사용자 제공 에피드게임즈 포트폴리오의 본문 시각 규칙을 적용한 로컬 PPTX/PDF 9장 `outputs/dynamisone_portfolio_20261001/안성찬_포트폴리오_디나미스원_에피드양식.*` 제작. 1번 표지는 이미지 배경 대신 독립적인 좌측 제목·우측 사례 목차로 구성. 원본 에피드게임즈 파일과 기존 검토본은 보존. 해당 파일의 사례 문구·이미지·Dough to Journey는 전재하지 않음. 최종 개정 검증은 작업 이벤트 참조.
- 공고: GameJob GI_No=284934. 담당업무는 게임 내 메타 시스템·데이터 구조 설계 및 콘텐츠 UI/UX 설계. 채용 시 마감으로 표시됨(조회 시점 2026-10-01).
- 산출: `outputs/dynamisone_portfolio_20261001/안성찬_포트폴리오_디나미스원_검토본.pptx`와 동명 PDF, 9장. 사용자는 로컬 PPTX·PDF만 사용하기로 선택했고 외부 업로드·지원 제출은 하지 않음.
- 구성: 직접 작성한 거상M 필드 HUD 개선 3안의 동작 규칙(기획안), 확인된 거상M 스폰 JSON·엑셀→XML·Unity 씬/프리팹 참여 범위, 합성 데이터 기반 캐릭터 육성 UI·데이터 명세 개인 제안. 원본 사내 BM·로드맵·비공개 수치 미수록.
- 검증: PPTX 9장·PDF 9쪽, 기여·제안 표시와 제외 내용 검사, PDF 전장 렌더 확인. `scripts/harness_check.ps1` 종료 0. 첫 `scripts/verify.ps1`은 임시 Git clone fixture 5건 오류(288 통과)로 실패했고, 동일 명령을 샌드박스 밖에서 재실행해 종료 0(Python 293+18+1, JS 32, 수식 132). 기록 갱신 후 최종 검증은 별도 이벤트 참조.
- 한계: HUD의 실제 구현·출시 여부 미확인. 제출 전 본인 기여와 공개 가능 범위를 최종 확인해야 함. 작업 명세: `specs/tasks/TASK-dynamisone-portfolio-20261001.md`.
- 자동 동기화 파일 확인: `에피드양식.pdf`는 현재 폴더에 있고 문서가 가리키는 `에피드양식.pptx`는 없다. 대신 `안성찬_포트폴리오_4.pptx`가 있으며 동일 개정판인지 이번 자동화는 확인하지 않았다. 사용자가 PPTX·PDF를 로컬에서만 사용하기로 한 결정을 존중해 검토본·제작 스크립트·이전 판본은 Git 업로드에서 제외하고 보존한다. 이번 주기는 외부 원본·기여 사실·렌더 내용을 새로 검증하지 않았다.
- 2026-10-01 사용자 결정(에피드양식 덱 검수 후): ①Dough to Journey 사용 안 함 ②빅파이어 dataspec 사용 안 함 ③**실무 자료는 회사·게임 명칭(거상M 등) 없이 재해석한 가상 데이터로 교체**. 덱 반영: 증거 경계 장(7) 삭제 후 합성·육성 쟁점 구조 장으로 교체, 2번 장에 모바일 MMORPG 기획 5년 명시, 면책 문구 축약, 덱 내 "거상"·"아스트라" 문자열 0건 확인. 미결: 수집형 RPG·서브컬처 플레이 작품(자소서·게임 이해도 장), HUD 실제 캡처 사용 여부, 7번 가상 수치(12슬롯 등) 원작 유사성 확인. 제출 전. Notion 기록(비공개): https://app.notion.com/p/3ecae9408624819b80dbef82f7434a9b

## 플린트 [신규 프로젝트 전투 시스템 기획자] 지원 준비 (2026-10-01)

- 공고: gamejob GI_No=285236, 경력 5년 이상(전투 기획 또는 준하는 경력), 채용 시 마감, 홈페이지 지원. 제출은 포트폴리오(PDF/URL)만 필수. 경력 요건 미충족 가능성이 있어 서류 통과는 낮게 봄.
- 산출(지원 폴더 `OneDrive/바탕 화면/입사 지원/2026_09/[플린트] 신규 프로젝트 전투 시스템 기획자/`): `안성찬_포트폴리오_플린트.pptx` 12장 + `pdf/` 동일 PDF. PowerPoint 렌더로 12장 확인, 예시 수치는 스크립트 assert로 검증.
- 자료 원본: `E:\포트폴리오\E`, `E (2)`(거상M 실무 자료). 원본 값은 쓰지 않고 계수·예시를 재가공함.
- 작성자 구분(성찬님 확인): 직접 작성 = 원작 스킬 404개 분류(2021), 전투 사망 규칙(2024). 참여(검토·테이블 입력·구현 확인) = 거상M 스탯·전투 공식 기획서(2023). 공식 문서를 본인 작업으로 표기하지 않음(공고에 허위 기재 시 합격 취소 조항).
- 추가 산출(같은 폴더): `안성찬_이력서_자기소개서_플린트.docx/pdf`(3쪽), `안성찬_이력서_경력기술서_플린트.docx/pdf`(4쪽, 공개 노션 3e7ae940…640b7 기준 + 전투 업무 확인 내용). 경력기술서의 "개인 제작" 항목은 실무 경력이 아님을 명시. 이후 성찬님 요청으로 통합본을 3쪽으로 재구성: 이력서(1쪽)는 실제 경력·학력·교육·도구·연락처만, 전투 관련 내용과 개인 제작은 경력기술서에 간략히 이동. 노션 내용(Dough to Journey 결함 6건·클리어율, 보스 분석→몬스터 설계, 몬스터 행동 명세)은 링크가 아니라 본문으로 분석·반영했고, 포트폴리오 PPTX도 15장으로 확장(11~13쪽 신규).
- 지원 완료(2026-10-01, 성찬님 직접 제출). Jira 카드 KAN-75 생성 후 완료 처리. 결과 대기.
- 자동 동기화 근거 범위: 위 지원 제출·Jira 처리는 저장된 진행 문서의 기록이다. 이번 주기는 외부 채용 사이트·Jira 영수증이나 OneDrive 문서를 직접 열어 검증하지 않았고, C:\AleFrontier 밖의 원본을 수집하지 않았다. 아래 `(이전 메모)`는 제출 이전 상태의 이력이다. 다음 행동은 채용 결과 확인이며 자동화는 지원 작업을 재개하지 않는다.
- (이전 메모) 11번 슬라이드 하단 "설계 이유" 문구는 작성자(Claude)의 해석이므로 성찬님 확인 필요. 수집형 RPG 플레이 경험 슬라이드는 게임 정보 대기. 최종 검토 후 성찬님이 직접 제출. 제출 전 상태이며 실제 제출 기록 아님.

## 2026-10-01 자동 동기화: 채용 재확인·AshCity Marble 가져오기 준비

- 완료 기록: 저장된 정규직 채용 후보 재확인 HTML에는 공개 공고 9건(게임 7·데이터 2), 별도 확인 1건, 경력 조건 제외 2건이 정리되어 있다. 이는 작업 시점의 조사 기록이며 이번 동기화가 공고를 새로 조회하거나 지원서를 제출한 것은 아니다. 근거: `outputs/job-hunt-fulltime-recheck-20261001.html` 및 `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- 진행 중: AshCity에 Marble 메쉬·Gaussian splat 가져오기 절차 문서와 Incoming 보관 폴더만 추가되었다. 사용자 제공 Marble export, 호환 splat 렌더러, 실제 UE 가져오기·배치 검증은 아직 없다. 근거: `outputs/openworld_lowpoly_20260928/AshCity/MARBLE_IMPORT.md`, `outputs/openworld_lowpoly_20260928/AshCity/Content/Marble/Incoming/.gitkeep`.
- 검증: Marble 작업의 13:54 필수 verify는 임시 Git clone fixture 5건 오류로 종료 1(288 passed, 5 errors), 집중 재실행도 실패했다. 이번 동기화에서 현재 파일 기준 harness_check 종료 0, verify 종료 0(JS 32·수식 132·Python 293+18+1)으로 통과했다. 과거 실패 기록은 보존하며 원인 자체는 미확정이다. 근거: `.test-tmp/hourly-sync-20260928/verify-1001-1429.log`.
- 제외: 지난 업로드 영수증만으로 빈 커밋을 만들지 않는다. 외부 도구 응답 원문인 D24 evidence.json과 기존 포트폴리오 이전 판본·원본·빌드 중간 파일은 로컬 보존한다. 삭제 전파 없음.
- 다음 행동: 필수 검증이 모두 통과한 경우에만 검토한 HTML·가져오기 안내·빈 폴더 표식·상태·이벤트 기록을 명시적으로 stage하고 origin/main에 일반 push한 뒤 원격 SHA를 확인한다. 실패가 지속되면 업로드를 보류하고 차단 근거를 유지한다.
## 2026-10-01 자동 동기화: D24 차단 보고·채용 공고 탐색

- 완료 기록: D24 학습 보고서와 상태 기록은 일정 행·선행 DB/취소 계약 근거 부족으로 기능 테스트 4건 미실행, 최종 차단이다. 저장된 상태에는 본인 대상 보고 전달과 Notion 기록 영수증이 있으나 이번 동기화가 외부 전달을 재실행하거나 기능을 검증한 것은 아니다.
- 신규 산출물: 데이터 분석가 신입·인턴 공고 HTML 1개, 게임 기획자 공고 HTML 1개. 두 HTML의 정적 검사 결과는 작업 이벤트에 기록되어 있으나 공고의 현재 모집 여부를 이번 동기화에서 재조회하지 않았다.
- 진행 중·차단: D24 집계 구현과 선행 입력 계약 확인은 원래 작업에 남긴다. 채용 공고는 지원 후보이며 실제 지원·제출 상태가 아니다. 12:21 저장소 verify 실패(임시 Git clone fixture 5건)는 해당 작업의 기록이고 이번 주기의 결과로 대체하지 않는다.
- 제외: learning D24 evidence.json은 외부 도구 응답 원문 전체를 담아 Git 업로드 대상에서 보류한다. 기존 포트폴리오 최종·원본·빌드 복사본과 임시 검증 스크립트는 개인정보·원본·중간 산출물 검토 또는 임시 파일 사유로 로컬 보존한다. 삭제는 전파하지 않는다.
- 이번 동기화 검증: pull --ff-only 성공, harness_check 종료 0, verify 종료 0(JS 32, 수식 132, Python 293+18+1). 이는 저장소 공통 검증이며 D24 집계 기능 완료나 공고 최신성 검증을 뜻하지 않는다. 근거: .test-tmp/hourly-sync-20260928/verify-1001-1229.log 및 WORK_EVENT_LOG.md.
- 다음 행동: 검토된 보고서·상태·HTML·상태 문서·이벤트 기록만 명시적으로 stage하여 origin/main에 일반 업로드하고 원격 SHA를 확인한다. D24 선행 계약 및 일정 매핑은 원래 학습 작업에서 해결한다. 근거: learning/90-day-data-engineering-extreme-qa/reports/2026-10-01/, outputs/job-hunt-skill-data-jobs-20261001.html, outputs/job-hunt-game-planner-20261001.html, docs/obsidian-updates/WORK_EVENT_LOG.md.

## 최신 확인: D23 보고서·지원 기록 (2026-09-30)

- 완료 기록: D23 보고서·상태·전송 영수증 4개 파일 확인. 저장된 receipt의 Notion ID와 Gmail ID가 최종 상태와 일치. 독립 산술 1건 통과, 통합 4건 미실행으로 D23은 차단 상태이며 학습을 재개하지 않음.
- 지원 진행: 기존 문서·이벤트에 플래티어 사용자 직접 제출 기록이 추가됨. 외부 Git_portfolio 산출물은 수집하거나 제출 사실을 외부에서 재검증하지 않음.
- 검증 변화: 2026-09-30 10:16 필수 verify 재실행 종료 0(Python 293+18+1). 아래 23:31 Qwen 실패와 10:13 미해결 표기는 당시 이력이며, 실패 원인 자체는 미확정. 현재 주기의 검증 결과는 이벤트 로그에 별도 기록.
- 다음 행동: D23 선행 입력·DB·취소 계약과 정본 일정은 원래 작업에서 판단. 이번 자동화는 기록만 동기화.
- 근거: `learning/90-day-data-engineering-extreme-qa/reports/2026-09-30/`, `.test-tmp/hourly-sync-20260928/verify-0930-1014.log`, `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- 제외: 이전 판본·원본 복사본·빌드 중간 파일 221개와 ignored inspection.log는 로컬 보존. 외부 폴더·개인 연락처·고객 원본은 업로드하지 않음.

## 9월 30일 마감 업무 정리 (2026-09-30)

- 완료: 예산·지출 트래커 구매자 지원 초안과 내부 v1.0.0 백업, 마감 업무 실행 기록을 저장. 백업 manifest 12개 항목의 SHA-256이 실제 파일과 일치함을 확인.
- 검증: 예산 트래커 workbook 검사와 백업 manifest 12개 해시 확인은 통과. 직전 주기에는 실제 Qwen 워커 스모크 테스트 실패로 업로드를 보류했으나, 10/01 재실행에서 로컬 Qwen 직접 응답 3.2초, harness_check 종료 0, 필수 verify 종료 0(Python 293+18+1, JS 32, 수식 132)으로 통과. 간헐 실패 원인은 미확정이며 직전 실패 기록은 보존.
- 진행 중·차단: 구매자 지원 문안은 사람 검토 전 초안이며 판매 게시 전. 일정표의 미완료·외부 계정·결제 관련 판단은 실행 기록에 남김.
- 다음 행동: 검토된 신규 산출물·상태·이벤트 기록을 현재 origin/main에 일반 업로드하고 원격 SHA를 확인한다. 구매자 문안은 사람 검토 전 초안이며 판매 게시하지 않는다. Qwen 간헐 실패는 다음 검증에서도 주시한다. 근거: `products/02-budget-tracker/BUYER_SUPPORT_DRAFT.md`, `products/02-budget-tracker/backups/2026-09-30-v1.0.0/`, `reports/2026-09-30-due-work/EXECUTION_RECORD.md`, `.test-tmp/hourly-sync-20260928/qwen-smoke-0930-2323.log`, `.test-tmp/hourly-sync-20260928/verify-1001-0024.log`, `docs/obsidian-updates/WORK_EVENT_LOG.md`.

## 에코마케팅 데이터 엔지니어(DE) 신입 지원 준비 (2026-09-30)

- **제출 완료 (2026-09-30, 성찬님 직접 제출).** 이력서·포트폴리오 PDF, 특기(AI 활용 개발·데이터 정합성 검증), 경력 담당업무, 교육 주요내용, 공통 에세이(업무 중 생긴 데이터 의문 → 재직 중 통계·데이터과학 복수 전공 → AI 실험 → 884행 유실 사례, 844자) 입력. 다음: 1차 서류 결과 메일 대기(6주 내 3회 검토).

- 공고: career.echomarketing.co.kr/ko/o/235716, 마감 10/19(화면 표기 08:59/17:59/본문 23:59 혼재 → 10/19 17:59 KST 이전 제출 기준). 6주 동안 3회 서류 검토·조기 마감 가능하므로 1차 검토 전 제출 권장. 이력서 필수, 포트폴리오 선택, 제출 후 수정 불가. 신입 전형이지만 "1년 이상 유관 경력 또는 이에 준하는 경험", 4년제 졸업(예정) 요건.
- 포트폴리오 보강: `Git_portfolio/data-portfolio/projects/commerce-analytics-engineering-lab`에 광고비(Meta·Google·Naver) 합성 seed 3개, 7일 last-click 귀속, `mart_channel_daily_performance`(ROAS·CPA·CTR), 재집계·귀속·대사·grain·ROAS 테스트 추가. dbt build PASS 97/97(seed 10, 모델 22, 테스트 65), 멱등성 검사 마트 6개 해시 일치. README 갱신. AleFrontier main 커밋 5dda357b 반영.
- 이력서: `OneDrive/바탕 화면/입사 지원/2026_09/[에코마케팅] 데이터 엔지니어(DE) 신입/안성찬_이력서_에코마케팅.docx` + `pdf/` (2쪽, Word 렌더 확인). 생성 스크립트는 세션 scratchpad에만 있음.
- PySpark 보강(성찬님 승인): Temurin JDK 17.0.20.1 winget 설치, lab venv에 pyspark 3.5.9. `spark/channel_performance.py`가 원천 seed부터 마트를 재구현해 dbt 결과와 13행 전부 일치(종료 0). 귀속 기간 30일 변형 시 종료 1로 불일치 검출 확인. Delta 테이블 쓰기·Databricks 실행은 미수행. 이력서에 PySpark 교차 검증 1줄 추가, PDF 재생성(2쪽).
- 학력: 방송대 2027.02 졸업 예정(성찬님 확인) → "졸업(예정)" 요건 충족, 이력서·PDF 반영.
- 공개 저장소: `RaphaelAhn/data-portfolio`에 커머스 랩 최신본 반영(커밋 4559503, RaphaelAhn 토큰으로 push, gh 활성 계정은 alefrontierwork-commits 유지). 공개본 단독으로 dbt 97/97·멱등성·PySpark 13행 일치 재확인. 이전 공개본에 없던 로컬 개선(dbt 호출 수정, 벤치마크·기획·가이드 문서)도 함께 반영됨.
- 노션 DE 포트폴리오(3e7ae94086248028b937d772fd746b1c): 프로젝트 ④ 마케팅 성과 데이터 마트 섹션 추가, 상단 소개(4개)·요약 카드·비교표·연결 문단 갱신.
- 포트폴리오: `pdf/안성찬_포트폴리오_에코마케팅.pdf` 8쪽(A4, HTML→Edge 인쇄, 링크아/몽구스 템플릿 재사용). 표지 회사명 명시, 마케팅 마트 3쪽 중심 + 이벤트·품질·공시 각 1쪽 + 공고 업무 대응표. 원본 HTML·이력서 생성 스크립트는 지원 폴더 `src/`에 보관. 렌더 8쪽 전부 확인.
- 이력서 재작성: 노션 기준 4개 프로젝트(마케팅 마트·이벤트·의료 품질·공시 검색) 반영, GitHub·노션 링크 삽입(PDF 링크 동작 확인), 2쪽. 제출 전 노션 페이지가 외부 공개 상태인지 성찬님 확인 필요.

## 시간별 자동 동기화 (2026-09-30 10:13)

- 현재 판정: 23:31 주기에 보류됐던 진행 기록(PROJECT_STATUS.md, WORK_EVENT_LOG.md)을 커밋·푸시함. 지난 1시간 안의 새 작업 파일은 없음(추적 외 파일 최신 수정 2026-09-29 20:39).
- 보류 조건: 추적 외 빌드 중간 산출물·이전 판본(ash_city/bigfire build·final, krafton 빌드 폴더와 개인정보제외 pptx 2종 등 134개)은 기존 결정대로 로컬 보존, 업로드 제외. Qwen 스모크 테스트 실패(verify 종료 1)는 이번 주기에 재검증하지 않았으므로 미해결로 유지.
- 다음 행동: 다음 작업 세션에서 `.test-tmp/hourly-sync-20260928/verify-2331.log` 원인 확인. 크래프톤·에피드게임즈 지원은 성찬님 검토 후 직접 제출.

## 자동 동기화 검증 차단 (2026-09-29 23:31 주기)

- 완료: 승인된 origin/main에 pull --ff-only 성공, harness_check 종료 0. 제품 JS·수식 검사 통과.
- 차단: verify 종료 1. 실제 Qwen 스모크 테스트 `test_real_qwen_worker_writes_one_final_result_to_an_isolated_queue`에서 COMPLETED 대신 FAILED 반환(1 failed, 292 passed). 후속 Studio 검사는 미실행. 원인은 아직 확정하지 않음.
- 보존: 지원 준비 문서와 기존 파일을 유지했으며 이번 주기에는 stage·commit·push하지 않음. 앞선 주기의 성공을 이번 검증 통과로 대체하지 않음.
- 다음 행동: 다음 주기에 현재 테스트 환경과 실패 근거를 확인하고 필수 검증 재실행. 지속 실패 시 원인 해결 필요. 근거: `.test-tmp/hourly-sync-20260928/verify-2331.log`, `docs/obsidian-updates/WORK_EVENT_LOG.md`.

> 자동 동기화 근거 범위: 아래 지원 준비 변경은 저장된 진행 문서의 제작 기록을 보존한 것입니다. 이번 주기는 외부 OneDrive 산출물의 렌더·수치 검증이나 지원서 제출을 수행하지 않았습니다. 기존 업로드 제외 파일 221개는 이전 판본·원본 복사본·빌드 중간 산출물로 계속 로컬 보존합니다.

## 크래프톤 [BATTLEGROUNDS] 유료화 기획자 지원 준비 (2026-09-29)

- 공고: gamejob GI_No=285234, 경력 무관, 홈페이지 지원. 전형에 과제가 포함됨. 제출 서류는 입사지원서(자유 양식)·자기소개서·경력기술서·포트폴리오(필수).
- 결정: 기존 `outputs/krafton_portfolio_20260929/..._v2.pptx`는 레벨·퀘스트 사례 비중이 커서 재구성함. 근거는 Dough to Journey의 보상 설계와 가설→측정→수정 사례, 성찬님의 PUBG 490시간 플레이 경험(은신처 무기 스킨, 에스파 콜라보 스킨 상점 과금 중 얻은 재료로 제작소에서 닝닝 스프레이 제작, 고죠 사토루 스킨은 획득 못 함)으로 잡음. 공고 예제 중 "유료 재화 프로모션의 효과·카니발리제이션 검증"에 대한 가상 설계 답안을 포함함.
- 산출(`OneDrive/바탕 화면/입사 지원/2026_09/[크래프톤 BATTLEGROUNDS] 유료화 기획자/`): 포트폴리오 7장과 제안 과제 3장을 별도 파일로 분리(개인정보 없음, 발표자 노트 비움), 이력서·경력기술서 docx(트릭컬본 기준), 자기소개서 txt, pdf 3종. 덱 validate 통과, PowerPoint 렌더 검수 완료.
- 이력서를 유료화 직무용으로 새로 작성(2쪽, docx-js 생성)하고 커버레터 1쪽을 추가함. 기존 트릭컬 기반 이력서는 덮어씀.
- PUBG 히스토리 반영: 2017 얼리 액세스부터 플레이, 초기 포인트 사용·스팀 장터 판매 → 데스턴 출시 후 복귀·에스파 콜라보 과금, 초창기 티밍 경험을 이력서·커버레터·자소서·포트폴리오 6장·노션 출발점에 반영함. 맵·무기·건물 파괴 이력은 날짜가 불확실해서 `면접준비_PUBG_서비스히스토리.md`에만 둠.
- 크래프톤 합본 `pdf/안성찬_이력서_자기소개서.pdf`(이력서 2쪽 + 자기소개서 2쪽)를 추가함. pdf 폴더 파일명은 성찬님이 바꾼 이름(안성찬_이력서.pdf 등)을 따름.
- 노션 CASE 6에 "코어 루프와 규칙별로 의도한 판단"(접힘), CASE 3에 콘텐츠 연결 규칙(배틀맵 선택·포털) 한 줄을 추가함.
- 남은 일: 성찬님 검토 후 크래프톤 채용 홈페이지에서 직접 제출.
- 공개 노션 포트폴리오(3e7ae94086248150bb3bd92c5f2640b7)의 ② 콘텐츠·시스템에 "ANALYSIS · 수집 구조 관찰"과 "PROPOSAL · 유료화 분석 설계" 두 섹션을 추가함. 게임명·사명은 모두 가림.
- 수치 통일 완료: 에피드·크래프톤 PPT와 자소서의 전략별 클리어율을 노션 CASE 6과 같은 2026-09-26 재측정값(전략마다 240판: 76/62/60/57/6%)으로 바꿈. 수정 과정 당시 값(61/50, 64/47, 98/75)은 전후 비교용으로 유지함.

## PUBG 유료화 기획자 지원 원고·PPTX (2026-09-29)

- 완료: 원고의 미확인 던전·스폰 수치를 제거하고 개인정보 제외 PPTX v2 10장을 저장. 실무 경험과 가설 과제의 구분을 유지.
- 검증 근거: 최종 PPTX SHA256 `6bfb90a25722ddd937d31478870b780387db5959b9472bb1ab21e9702241e171`가 제작 validation-v2.json과 일치. 패키지·레이아웃 finding 0, import 통과 기록 확인. 이번 동기화에서 XML·노트·관계의 이름/연락처 패턴 미검출, 첨부 객체 0, 공개 공고 외 사적 URL 없음 확인. 새 렌더나 경력 원본 재검증은 수행하지 않음.
- 진행 중: 제출 전 경력 근거·이미지 권한·최종 내용 대조는 남아 있음. 제작 이벤트의 7장 미리보기 확인을 전체 슬라이드의 네이티브 PowerPoint 실행 검증으로 확대하지 않음.
- 차단: Canva 재인증은 여전히 필요하지만 로컬 편집 가능한 PPTX v2는 생성됨.
- 다음 행동: 원래 제작 작업에서 최종 검토 및 필요한 Canva 연결 복구. 자동화는 제작 작업을 재개하지 않음.
- 근거 경로: `outputs/krafton_premium_economy_portfolio_draft_20260929.md`, `outputs/krafton_portfolio_20260929/PUBG_유료화_기획자_지원_포트폴리오_개인정보제외_v2.pptx`, `outputs/.build_krafton_portfolio_20260929/validation-v2.json`, `docs/obsidian-updates/WORK_EVENT_LOG.md`.
- 업로드 제외: 기존 보류 원본/중간 렌더 186개, 새 build 중간 파일 34개, 이전 PPTX 1개는 로컬 보존. 최신 v2와 원고 및 상태·이벤트 기록만 업로드 대상으로 검토.

## 에피드게임즈 [트릭컬 파티마] 시스템 및 콘텐츠 기획자 지원 준비 (2026-09-29)

- 공고: gamejob GI_No=285082, 홈페이지 지원, 채용 시 마감. 필수 제출은 자기소개서와 포트폴리오. 신작 턴제 RPG 개발 단계이고 엔진 조건이 없어 지원 기준 필터를 통과함.
- 결정: 트릭컬 플레이 경험은 서류에서 강조하지 않음(면접에서 대응). 시스템 근거는 Dough to Journey의 시뮬레이션 기반 규칙 수정 사례, 콘텐츠 근거는 거상M 퀘스트·배틀맵 선택 규칙으로 잡음.
- 산출(지원 폴더 `OneDrive/바탕 화면/입사 지원/2026_09/[에피드게임즈 트릭컬 파티마] 시스템 및 콘텐츠 기획자/`): 자기소개서 txt(원신·명조 문단 포함), 이력서·경력기술서 docx(OmniCraft본 기준 문구 교체), 포트폴리오 pptx 12장(표지 신규 + Dough to Journey 시스템 사례 4장 + 거상M/Unity 사례 5장 + 마무리), pdf 폴더에 3종 PDF. 덱 validate 통과, PowerPoint 렌더 검수 완료.
- 지원 양식 확인(greetinghr 공고 224492, 입력·제출은 하지 않음): "이력서 및 자기소개서" 파일 1개 필수, 포트폴리오 필수, 포트폴리오 추가 3칸(파일 또는 URL). 필수 사전질문 4개: 트릭컬 리바이브 교주 레벨·전투력, 최근 3년 서브컬처 오프라인 행사 횟수, 오타쿠 레벨(0~10)과 이유(1000자), 직전 연봉.
- 합본 `pdf/안성찬_이력서_자기소개서_에피드게임즈.pdf`(4쪽)와 자기소개서 docx·pdf를 추가함.
- 남은 일: 사전질문 답변(성찬님 정보 필요), 최종 검토 후 성찬님이 직접 제출. 같은 회사에 [트릭컬 파티마] 전투 및 밸런스 기획자 공고(224495)도 열려 있음.

## 학습 로드맵 개편 기록 (2026-09-29)

- 기록된 변경: 14:56 KST 이벤트에 초급자 우선 4주·14회 학습 순서를 기존 SQL 초안 앞에 추가하고 일정 제목·연간 개요를 갱신한 내용이 있음. 52주 학습 순서 및 5~8주 SQL 반복·응용 연결을 기록했으며 기존 초안과 AI 주제 계획 보존으로 명시됨.
- 근거: `docs/obsidian-updates/WORK_EVENT_LOG.md`의 Beginner-first DE roadmap revision 항목 및 연결된 Notion 페이지 3e9ae9408624819cbec5dcd065942954, 3c1ae940862482f9b7dd019f43346456, 3e9ae940862481508262eb30acbf302c.
- 검증 범위: 이번 자동화는 저장된 이벤트를 대조했으며 외부 Notion 본문 재조회나 학습 실행을 수행하지 않음. 수정 기록을 학습 완료·기능 검증 완료로 해석하지 않음. D22 차단 및 기존 보류 항목은 유지.
- 다음 행동: 원래 학습 작업에서 적용 계획·정본과 선행 조건을 확인. 자동화는 진행 기록만 동기화하며 기존 제외 산출물 186개는 보존.


## 2026-09-29 D22 보고서 동기화

- 확인한 산출물: `learning/90-day-data-engineering-extreme-qa/reports/2026-09-29/report.md`, `state-initial.json`. 취소 계약 선행 구현 부족에 대한 차단 보고서와 재개 상태 기록이며 기능 완료가 아님.
- 전달 완료·기능 차단: 초기 report_pending/mail pending 이후, 최종 `state.json`과 `receipt-r1.json`에서 blocked_reported/mail sent 및 Gmail 영수증 `1a0eb801859f4a6d`(2026-09-29 13:50:35 KST)를 확인. 이는 로컬 저장된 전달 근거 확인이며 이번 동기화에서 재발송하거나 외부 상태를 재조회하지 않음. 기능 테스트 6개는 여전히 미실행.
- 동기화 검증: pull 성공, harness_check 및 verify 종료 0(Python 293+18+1, JS 32, 수식 132). 이는 저장소 공통 검증이며 D22 취소 기능 검증이 아님. 검토 기간 보고서·상태 파일 SHA 동일.
- 다음 행동: 선행 계약·DB 검증 근거 확인 및 계획/정본 환경 결정은 원래 작업에서 진행. 이번 자동화는 학습 작업을 재개하거나 메일을 발송하지 않음. 기존 포트폴리오 원본·임시 파일 186개 제외 유지. 근거: `.test-tmp/hourly-sync-20260928/verify-1322.log`. 전달 상태 갱신 후 이번 주기 필수 harness/verify도 종료 0(`verify-1422.log`, Python 293+18+1, JS 32, 수식 132).


## 자동 동기화 최신 확인 (2026-09-29 01:16 주기)

- 완료 근거: pull 성공, 필수 harness_check/verify 각각 종료 0. 저장소 Python 293+18+1건, 제품 JS 32건·수식 132건 통과. clinical-quality-pipeline 전용 pytest 48건 통과. 검토 기간 파일 목록·SHA 변동 없음.
- 업로드 대상: GX 감사, Embulk 수집/비교, 입력 완전성 검사·SQL 엔진·회귀 테스트, Airflow/Digdag 실행 정의, 합성 데이터 집계 증거 및 상태/이벤트 기록 총 26개 파일. 실데이터·DB·가상환경은 포함하지 않음.
- 증거 범위: 기존 evidence JSON의 Docker/GX·Embulk 비교·엔진 벤치마크 집계 확인. 이번 주기에서는 필수 검사와 로컬 pytest만 실행했으며 Docker/Airflow/Digdag를 새로 실행한 것은 아님. 의료 운영 검증·정식 OMOP 적합성·지원자 독립 구현 실적으로 확대하지 않음.
- 제외: 이전에 검토 보류한 포트폴리오 원본/이전 판본/임시 렌더는 이번에도 업로드하지 않음. 삭제 전파 없음. 앞선 편집 중 보류는 이번 안정성 확인으로 해소.
- 다음 행동: 일반 commit/push 후 원격 SHA 대조. 실제 성공 영수증은 이벤트 로그에 기록. 근거: .test-tmp/hourly-sync-20260928/verify-0116.log 및 clinical-0116.log.

## 오늘까지 업무 대조·검증 (2026-10-03)

- Notion 미완료 30건(오늘까지)을 대조. 블로그 2건 제외, A-3 참조 유지. 27개 페이지에 결과·막힘·보류를 기록하고 재조회했다. 10/2 회고·10월 우선순위 업무 1건만 완료 처리했다.
- B-3 재검증: LibreOffice 재계산·경계값 53/53, 원본 대조 PASS, 파서 9/9. harness_check 및 verify 종료 0(Python 312, JS 32, 수식 132). 최신 Google Sheets 실검증과 판매 자산 보류는 남아 있다.
- 사용자 확인: N1 지갑·테스트넷, N2 과금 차단, G 참가 조건을 아직 제대로 확인하지 않음. 대회 구현·실행 완료로 처리하지 않았다.
- 공식 갱신: G 일반 개발자·기업 참가 허용 규정 확인. N2 2B 심사 기준 공개 확인. 세부 Getting Started Guide 웹 조회는 404이며 모델 적합성·세부 제출 형식은 미확인.
- 전체 결과·출처·30건 목록: [업무 기록](reports/2026-10-03-due-work/REPORT.md). 기존 이벤트 로그 Git 충돌과 다른 작업 변경은 보존. 전체 업무는 선행 조건 때문에 미완료다.

## 블로그 전체 일정 개편 (2026-09-30)

- 2026-11-04 사용자 변경: 블로그스팟 영문 채널의 주제를 데이터 엔지니어링 번역에서 게임 분석·기획으로 완전히 전환하고 **한국어로** 작성한다. 한글 Unity·Unreal 구현 채널은 별개로 유지한다. 기존 1년 계획은 정해져 있으며 아래 9/30 채널 구성은 당시 결정 기록이다. 1년 이후 방향은 [블로그 운영 원칙](docs/blog-channel-operating-model.md)에, 채널별 52주 기획안은 [2년 차 주간 로드맵](docs/blog-year2-weekly-roadmap.md)에 정리했다. 실제 시작일·발행량과 추가 WordPress 개설은 미정이며 Notion에는 반영하지 않았다.
- 사용자 결정: 모든 블로그를 2026-10-05(월)~2027-10-04(월) 한 일정으로 재편. 월~금만 채널당 하루 1편, 주말 미발행. 매주 소규모 프로젝트 1개 완료, 쉬운 것→어려운 것 순서.
- 채널 5개: 네이버(업무·제작 도구 주간 시리즈), 티스토리(AI), 블로그스팟 한글_1(데이터 엔지니어링), 블로그스팟 영어(한글_1 번역), 블로그스팟 한글_2(보안·클라우드·서버).
- 기준 문서: Notion 통합 일정 DB의 [전체 블로그 관리](https://app.notion.com/p/3ebae9408624810db8dfe8c63acd828b). 52주 프로젝트표 포함. 기존 채널별 로드맵(9/14·9/28 시작)은 참고 자료이며 아직 수정·보관 처리하지 않음.
- 같은 날 추가 결정: 블로그스팟 한글 Unity·Unreal 채널 포함(6개 채널, 연 1,566편). 기존 주차 순서 유지, 발행된 D001~D004 다음(D005 프리팹)부터 이어감.
- W1~W2 원고 60편(6채널 × 10편) 병합·작성 완료: Notion `전체 블로그 관리 > W1~W2 원고 · 2026-10-05 ~ 10-16`. 전부 초안·실습 전(기대 결과만 표기, 실행 결과 칸 비워 둠). 티스토리 AI는 9/28~29 발행분(AI-D002-2~D005-2)을, 데이터 엔지니어링 한글은 9/28 발행 글을 반복하지 않도록 이어서 구성.
- 블로그 관련 DB 항목 12개(채널별 로드맵 7개, '블로그 글 작성' 발행 기록, 콘텐츠 로드맵 Q1~Q4 체크포인트)를 `전체 블로그 관리` 하위 페이지로 이동(DB에서 빠져 캘린더 미표시). `전체 블로그 관리` 자체는 DB에 남기고, 사용자 요청으로 '통합 캘린더'에 2026-10-05(월)부터 표시(숨김 필터 해제).
- 발견: '블로그 글 작성' 기록상 영문 DE-D001-A·D002-A도 이미 발행됨. 새 영문 W1(초심자 순서)과의 연결 방식 결정 필요.
- 미결정: 워드프레스 포함 여부, 블로그스팟 주소 구성, 공휴일(10/9 한글날) 발행 여부. 다음 행동: 각 원고 실습 후 실제 결과 기입, W3~W4 병합(10/12 전).

## 최신 자동 동기화 점검 (2026-09-28 22:14 주기)

- 완료 근거: pull 성공(원격 최신), harness_check 종료 0, verify 종료 0. Python 293+18+1건, JS 32건, 수식 132건. 검토 기간 업로드 후보 해시 변화 없음.
- 최신 작업: Ash City 동부 비대칭 수정, 142묶음·35,427 인스턴스, 기본 경로 5,783+산업 접근 1,699=7,482 검사. 실제 UE 스크린샷·보행 표본 근거는 reference_rebuild에 보존. 전체 월드 완주·전투·성능 전수 검증은 아님.
- 산출물: 조감도·UE 재구성 PPT 16장 및 빅파이어게임즈 지원용 PPT 14장. 최종본 해시가 각 validation JSON과 일치하고 PPT XML 연락처 패턴·첨부 파일 검사에서 발견 없음. 기존 시각 검수 기록은 제작 작업의 근거이며 이번 동기화에서 새로 렌더하지 않음.
- 업로드 범위: 맵·백업·제작 소스·실제 스크린샷·최종 PPT 2종·검증 기록·진행 문서 총 81개 파일. 이전 판본/source 복사본/중간 렌더 등 186개 파일은 원본·개인정보 추가 검토 또는 임시 산출물 사유로 보존만 함. ignored 캐시·로그·배포 ZIP 제외. 삭제 없음.
- 다음 행동: 일반 commit/push 후 원격 SHA 확인, 업로드 영수증은 이벤트 로그에 남기고 다음 변경 주기에 포함. 검증 근거: `.test-tmp/hourly-sync-20260928/verify-2214.log`, 검토 목록: `.test-tmp/hourly-sync-20260928/review-2214.json`.


## Ash City 제공 조감도 기준 재구성 (2026-09-28 최신)

- 사용자 제공 6개 콘셉트 조감도를 기준으로 연속 주거지, 중앙 폐허, 양쪽 산업, 남북 고속도로 고리, 좁아지는 해안과 남부 분화구 표식을 저폴리곤 공간 블록아웃에 반영. 현재 L_AshCity는 142묶음·35,427 인스턴스. 원본 수준의 세부 외형·유기적인 도로/지형·완성 아트는 아님.
- 이전 맵 보존: `outputs/openworld_lowpoly_20260928/backups/pre_reference_20260928_203959`. 새 실제 UE 화면 8장과 원본 비교: `outputs/openworld_lowpoly_20260928/reference_rebuild/comparison.html`.
- 저장 맵 경로 5,783건 및 산업 접근로 1,699건 차단/바닥 누락 0, 변경 해안 242건, 실제 PIE 보행 13개 표본 통과. 각 보행 8초이며 전체 월드 완주·전투 검증은 아님. 점령·재탈환·온라인·탈것·트램은 설계 단계 유지.
- 최종 PPT 16장: `outputs/ash_city_portfolio_20260928/final/안성찬_AshCity_조감도와UE재구성_포트폴리오.pptx`. 제공 콘셉트 6장, 지역별 설명, 실제 UE 조감도 6장과 보행 증거 포함. PPT 구조 검사 finding 0, 16장 렌더 육안 확인.
- `scripts/harness_check.ps1` PASS. `scripts/verify.ps1`은 sandbox git clone fixture 오류 후 승인된 외부 실행에서 PASS: Python 293+18+1건, JS 32건, 수식 132건. 근거 `reference_rebuild/harness.log`, `reference_rebuild/verify_escalated.log`. 아래 이전 맵 수치와 실패 기록은 과거 상태.

## 매시간 Git 동기화 (2026-09-28)

- 완료: `git pull --ff-only` 성공, 현재 원격과 동기화. 이전 로컬 문서 충돌은 양쪽 추가 기록을 보존해 통합했고 백업·stash는 유지.
- 검증 차단 해소: 원본 상품을 수정하지 않고 오래된 ignored 배포 ZIP을 백업 후 기존 패키징 스크립트로 재생성. 설치된 Ollama를 기동하고 문서화된 `PC_QWEN_MODEL=qwen3:8b` 설정으로 검증.
- 최신 검증: `scripts/harness_check.ps1` 종료 0, `scripts/verify.ps1` 종료 0. 제품 JS 32건, 수식 비교 132건, Python 293+18+1건 통과. 아래 각 작업의 과거 ZIP 실패 기록은 당시 결과이며 최신 전체 검증은 통과. 맵별 미구현 기능·검증 범위는 그대로 유지.
- 업로드 대상: 안정된 맵 4개 폴더와 작업 명세 신규 416개 파일, 진행 문서·이벤트 로그. 명시적 파일 목록으로 stage. 업로드 성공은 push 종료와 원격 SHA 대조 후 이벤트 로그 영수증으로 확인.
- 제외·보류: `outputs/ash_city_portfolio_20260928/` 95개 파일은 PowerPoint 문서가 열려 있고 원본 복사본·사적 연락처 검토가 필요하여 이번 업로드에서 보류. 캐시·임시 파일·ignored ZIP은 제외. 삭제 사항 없음.
- 다음 행동: 매시간 pull → 상태 정리·검증 → commit → push 자동 실행. 포트폴리오는 편집 안정성·연락처/회사 원본 포함 여부를 확인한 뒤 안전한 산출물만 업로드. 검증 증거: `.test-tmp/hourly-sync-20260928/verify-qwen.log`, `docs/obsidian-updates/WORK_EVENT_LOG.md`.

## Ash City 영역 점령 공간 반영·포트폴리오 (2026-09-28)

- 최신: L_AshCity에 서/동 비대칭 거점 각 10개, 양쪽 산업 접근로, 중앙 시작점, 식별 태그와 검토 조명을 저장. 현재 173묶음·55,920 인스턴스. 이전 맵은 `outputs/openworld_lowpoly_20260928/backups/pre_territory_20260928_193757` 보존.
- 재로드 검사 5,783건 + 신규 접근로 1,578건: 막힘/바닥 누락 0. 외곽 468건, 거점 20개 위치, 실제 PIE 13개 표본(각 8초) 통과. 전체 경로 완주·전투 재미·성능 전수 검증은 아님. 실제 UE 카메라 렌더 7장과 보행 화면 저장. 근거와 범위: `outputs/openworld_lowpoly_20260928/territory_proposal/IMPLEMENTATION.md`.
- 기존 포트폴리오의 Ash City 부분을 지도·양쪽 산업·점령 규칙·실제 검증 5장으로 보강, 총 18장 PPTX와 PDF 제작. `outputs/ash_city_portfolio_20260928/final/안성찬_포트폴리오_AshCity_검수본.pptx` 및 같은 이름 PDF. 설계 본인 / 생성·구현 보조 AI 명시. 실시간 점령·재탈환·온라인·탈것·트램·100시간 콘텐츠는 설계 단계.
- `scripts/harness_check.ps1` PASS. `scripts/verify.ps1`은 기존 제품 ZIP 내부 workbook 불일치로 FAIL(선행 JS 32건 PASS). 맵·문서 결과와 별개로 저장소 전체 완료 판정 보류. 기존 제품 배포물은 수정하지 않음.

### 이전 설계안 검토 기록 (엔진 반영 전)

- 사용자 확정: 중앙 튜토리얼 완료 후 진영 선택, 완료 전 안전 보장. 서/동 대규모 랜드마크 각 10곳 비대칭 분포, 남북 황무지에는 없음. 싱글 실제 플레이 중/온라인 해당 게임 1명 이상 접속 중에만 적 재탈환 진행. 상대 외곽 대규모 거점 전부 획득 시 고속도로 소유, 조건 거점 하나 상실 시 고속도로 전체 중립.
- 검토용 산출물: `outputs/openworld_lowpoly_20260928/territory_proposal/review.html`, `DESIGN.md`, `territory_plan.json`. 기존 지도 비교, 20개 좌표, 양쪽 산업 지대 정면/우회/증원 동선도. 산업 5+북쪽 빈민가 3+남쪽 전이 2곳씩, 외곽 조건 관문 3곳씩은 Codex 제안이며 미확정.
- 설계 검사 `verify_design.py` 34/34 PASS, `scripts/harness_check.ps1` PASS. `scripts/verify.ps1`은 JS 32건 통과 후 기존 제품 ZIP의 data_cleaning_toolkit.xlsx 불일치로 FAIL. 전체 완료 판정 보류. 로그는 같은 territory_proposal 폴더.
- 당시 UE 맵/layout.json/포트폴리오 변경 없음. 이후 공간 구현·물리 표본 검증은 위 최신 기록 참조. 지역 전체 경로는 약 3.7km 정면/6.8~7.1km 우회. 탈것 속도·트램 정책·협동 튜토리얼 보호 범위는 미정.

## 연결형 오픈월드 로우폴리 초안 (2026-09-28)

- `outputs/openworld_lowpoly_20260928/AshCity/AshCity.uproject`, UE 5.7 `/Game/AshCity/Maps/L_AshCity`: 외곽 6구역과 중앙 부촌 폐허를 12×12km 단일 상주 맵으로 구성. 8자 고속도로 약 31.48km, 중앙 교차 높이 차 16m, 외곽 옹벽·절벽·수로, 기본 TPS 캐릭터(캡슐 2m, 속도 5m/s). 네이티브 HISM 63묶음·67,734 인스턴스.
- 최종 맵 재열기·경로 검사 통과: 5,783 캡슐 sweep(45cm step 여유), 바닥 누락/차단 0, 외곽 ray 468건 차단. 실제 PIE 보행 11지점(7지역+4도로 단차), 각각 8초·약 36~38m, 지면 유지 및 동일 월드 확인. 전체 40분 보행 완주·성능 전수 검사는 아님. 근거: 해당 폴더 `evidence/collision_reload.json`, `evidence/runtime_walk.json`.
- 실제 Unreal 화면 9장 저장. 생성 이미지의 배치 관계를 참고한 기하 블록아웃이며, 완성 아트·임무·전투·실내·World Partition 스트리밍은 미구현. 한 맵을 모두 상주시켜 지역별 맵 전환은 없음.
- 중간 검증 API 문제 3회 후 저장소 규칙에 따라 사용자 확인을 받았고, 사용자가 수정 후 계속 진행을 승인함. 맵 전용 검증은 이후 통과. 저장소 전체 검증은 기존 제품 ZIP/워크북 불일치로 최종 완료 판정 보류. 기존 다른 프로토타입은 보존.

## 신더시티 지원용 로우폴리곤 맵 초안 (2026-09-28)

- 쿼터뷰 시야 수정: 파손 도심의 중앙 건물 6개를 완전히 무너진 높이 1.9m 이하 잔해로 교체해 중앙 광장·양옆 도로 노출. 기존 파일 경로 유지, 이전 Blender 원본은 `Backups/` 보존. 현재 3,704 메시·48,048 삼각형. Blender 수정·Unreal 메시 재반영/충돌 확인·주 동선 39건/차단 215건 재검사 통과. 근거: `outputs/ruined_city_20260928/evidence/central_collapse.json`. 실제 캐릭터 이동 검증 전, 전체 검증의 기존 상품 ZIP 오류는 남아 있음.

- 최신 요청 반영: `outputs/ruined_city_20260928/`에 파손된 도심 버전 제작. 16개 빌딩의 외벽·층 바닥 파손, 일부 상층 붕괴, 도로 끝·뒷골목·외곽을 막는 43개 붕괴 잔해 묶음 추가. 남쪽 진입→중앙 장치→서쪽 출구 경로 보존. 59,004 삼각형·FBX 8묶음·렌더 3장·UE 5.7 맵 생성. Blender 기하 검사에서 통행 경로 광선 39건·차단 광선 215건 통과, 별도 Unreal 재열기·재질·BlockAll/complex-as-simple 충돌 설정 확인 통과. 실제 캐릭터 이동·점프·등반 검증 전. 근거: 해당 폴더 `evidence/routes.json`, `evidence/unreal_reload.json`. 기존 ZIP 불일치로 저장소 전체 검증은 미완료.

- 추가 요청 반영: 협곡 버전을 보존하고 `outputs/city_lowpoly_20260928/`에 도심 빌딩숲 버전 제작. 16개 빌딩·124×144m, 중앙 릴레이 광장·교차로·차량·화단·방호벽·서쪽 출구 구성. Blender 원본·FBX 6묶음·UE 5.7 맵·렌더 3장 생성. 별도 Unreal 재열기에서 6묶음·재질 할당·크기 확인 통과(`evidence/unreal_reload.json`). 전투·이벤트 로직과 실제 이동 검증은 미구현/미실행이며 기존 상품 ZIP 오류로 전체 저장소 검증은 여전히 차단.

- 사용자 요청으로 신규 거점 방어 환경을 `outputs/outpost_lowpoly_20260928/`에 제작. 남쪽 협곡 → 중앙 릴레이 → 서쪽 출구, 북쪽·동쪽 증원 접근로 구성. 회사 원본 에셋은 사용하지 않음.
- Blender 원본(173 메시·4,460 삼각형), FBX 7묶음, 렌더 3장과 UE 5.7 프로젝트 생성. Unreal 메시 가져오기·76×98m 크기·맵 저장 후 7묶음 재열기 확인 통과. 근거: 해당 폴더 `evidence/blender_build.json`, `evidence/unreal_build.json`.
- 현재 범위는 환경 모델·배치. 플레이어·전투·이벤트·게이트 동작 미구현, 실제 이동·플레이 검증 및 Unreal 화면 검수 미실행. 다음 행동: 배치 검토 후 플레이 가능한 프로토타입 범위 결정.
- `scripts/harness_check.ps1` 통과. `scripts/verify.ps1`은 기존 상품 ZIP 내부 `data_cleaning_toolkit.xlsx` 불일치로 실패(선행 JS 32건 통과). 전체 검증 완료가 아니며 이번 작업은 커밋·push하지 않음.

기준일: 2026-09-18. 과거 진행 전문은 [보존 이력](PROJECT_HISTORY_2026-09-18.md)에 있다. 이 문서는 현재 판정·보류 조건·다음 행동의 원본이다.

## B-2 상품 검수

- 현재 판정: TK-001~005 완료 / TK-006·007 및 게시 승인 보류.
- 보류 조건: 2026-10-15 이후 재개. 그 전 자동 재개 없음.
- 다음 행동: Google Sheets 수동 확인과 안내서 채택 결정을 마친 뒤 게시 승인 검토.
- 2026-09-18 재확인: Notion 페이지 재검토 요청이 있었으나 보류 결정 유지로 판단, 착수하지 않음. Notion B-2 페이지 하단에 같은 보류 사유·재개 조건 메모 추가함(로컬과 Notion 일치).
- 2026-09-18 추가: "프로젝트 AleFrontier" 일정 항목의 세부 작업(Gumroad 영문 상품명·설명 비공개 초안)도 B-2 상품 판매 자산이므로 동일하게 10/15 이후로 보류 결정(사용자 확인). 판매 자산 준비보다 상품 가치 검증이 우선이라는 기존 원칙과도 일치.
- 2026-09-28 추가: Jira [KAN-5](https://raphaelahn777.atlassian.net/browse/KAN-5)(세부 작업 "구매 후 자동 안내문 초안 작성")도 판매 자산이므로 같은 이유로 10/15 이후로 보류(사용자 결정). Jira 댓글로 보류 사유·재개 조건을 기록했고 상태는 "할 일"로 둠. 기존 영문 초안 2문장은 [MARKETPLACE_LAUNCH_PACK.md](products/01-data-cleaning-toolkit/MARKETPLACE_LAUNCH_PACK.md)의 "Buyer receipt / delivery note"에 있음. 재개할 때 대상 상품(01·02)과 언어를 먼저 정한다.
- 근거: [products/01-data-cleaning-toolkit/ISSUES_AND_IMPROVEMENTS.md](products/01-data-cleaning-toolkit/ISSUES_AND_IMPROVEMENTS.md)

<!-- /current:B2 -->

<!-- current:B3 -->
## B-3 Budget & Expense Tracker 검수 (Jira [KAN-4](https://raphaelahn777.atlassian.net/browse/KAN-4))

- 현재 판정: **수식·집계·경계값·대시보드·합성 샘플·안내서 검수 완료**(2026-09-28). 판매 자산은 보류.
- 2026-09-28: LibreOffice 재계산 검증 `products/02-budget-tracker/recalc_boundary_check.py`를 새로 만들었다. 수식 셀 2,161개가 재계산값과 일치했고, Python 독립 계산과도 12개월·KPI·카테고리 표가 모두 일치했다. 경계값 14케이스에서 결함 4건을 찾았다: 빈 시트 1900년 표시, 유형·카테고리 불일치 미검출, 수입 0일 때 Income Left 0%, 예산 0일 때 Used 0%. 사용자 결정으로 생성기를 고쳐 워크북을 재생성했다(새 SHA `1D8EA571…83C3`). 검증 4종 모두 통과(재계산·경계값 53/53, 포트폴리오 `prepublish.ps1` 통과). 합성 샘플 결과(5,475 / 3,223 / 41.1%)는 그대로다.
- 보류: 판매 자산(납품 ZIP, LISTING, 이미지, FAQ, 지원 범위, 네 가지 오퍼)은 **10/15 이후**로 보류(사용자 결정, B-2·KAN-5와 같은 기준).
- 다음 행동: ① 새 워크북으로 Google Sheets 실검증 다시 하기(9/23 검증은 이전 파일 기준). ② 10/15 이후 판매 자산 검수 때 이번 결과를 FAQ·지원 범위에 반영.
- 근거: [B3_RECALC_BOUNDARY_RECORD.md](products/02-budget-tracker/B3_RECALC_BOUNDARY_RECORD.md)

<!-- /current:B3 -->

<!-- current:D05D06 -->
## DE·QA D05·D06

- 현재 판정: 완료 근거 미확인. 기존 Notion 완료 체크는 유지하며 검증된 완료로 해석하지 않음.
- 보류 조건: 2026-10-16 대조 일정 유지. 10/15 이전 재개 없음.
- 다음 행동: 다른 PC·체크아웃의 증거 대조 후 완료 체크 변경 또는 구현 여부를 사람이 결정.
- 근거: [reports/2026-09-18-status-sync/README.md](reports/2026-09-18-status-sync/README.md)

<!-- /current:D05D06 -->

<!-- current:D08 -->
## DE·QA D08 및 전체 운영

- 현재 판정: D08 날짜·윤년 범위 완료 / 2026-09-18 재검증 통과 / 전체 운영 PAUSED.
- 보류 조건: U01·U02는 2026-10-15 이후, 재개 점검은 2026-10-16. D08 완료는 운영 재개 승인이 아님.
- 다음 행동: 전용 테스트 13건 및 표준 검증 전체 통과 로그를 근거로 보존. U01·U02 결정 전 자동 실행을 재개하지 않음.
- 근거: [learning/90-day-data-engineering-extreme-qa/evidence/day-08.md](learning/90-day-data-engineering-extreme-qa/evidence/day-08.md)

<!-- /current:D08 -->

<!-- current:WANTED -->
## Wanted

- 현재 판정: **제출 완료**(2026-09-17 제출, 2026-09-18 사용자 확인). 마감 9/19 23:59 전 처리됨.
- 남은 것: 접수 영수증·제출 URL 등 증빙 파일은 아직 첨부하지 않음. 판정 자체는 사용자 확인으로 확정하되, 증빙은 확보되는 대로 근거에 연결한다.
- 다음 행동: 9/15자 "프로젝트 A — Wanted 제출 전 예외 상태·데모 동선 점검"은 제출이 끝나 선행 점검으로서의 의미가 사라졌으므로 사후 확인 항목으로만 남긴다. 결과 발표 일정이 나오면 별도 기록한다.
- 이력: 2026-09-18 이전 판정은 "접수 증빙 미확인, 제출 완료 확정 보류"였으며, 같은 날 사용자 확인으로 해소했다.
- 근거: [specs/tasks/TASK-EVIDENCEFIT-VERCEL.md](specs/tasks/TASK-EVIDENCEFIT-VERCEL.md)

<!-- /current:WANTED -->

<!-- current:BLOG -->
## 블로그 작성·검수와 발행

- 현재 판정: 원고 작성·검수 기록과 실제 발행 상태를 분리. 이번에 대조한 원고의 실제 발행 근거는 미확인.
- 보류 조건: 게시 URL과 발행 확인 근거가 없으면 발행 완료 확정 보류. 원고 페이지의 완료 체크는 발행 증빙이 아님.
- 다음 행동: 원고별 작성 상태·검수 상태·발행 상태·게시 URL·확인일을 기록. 기존 발행 일정과 원고 본문은 보존.
- 2026-09-18 추가: 블로그 검수 시 메타 설명·키워드 목록 포함을 사용자 요청으로 AGENTS.md에 상시 규칙화([specs/tasks/TASK-blog-review-metadata-20260918.md](specs/tasks/TASK-blog-review-metadata-20260918.md)). Data Cleaning Toolkit 1편 검수 초안([docs/wordpress-posts/day1-data-cleaning-review-and-scope.md](docs/wordpress-posts/day1-data-cleaning-review-and-scope.md)) 작성 완료, 게시 미승인 상태.
- 2026-09-23 사용자 결정: Notion 통합 일정의 2026-09-17 항목 "프로젝트 AleFrontier"(세부 작업: 티스토리 노션 또는 피그마 글 초안)의 내용은 티스토리에 올리지 않기로 함. 작성·발행 없이 Notion `완료` 체크로 종료했다. 완료 체크는 발행 증빙이 아니라 취소 종료 표시다. 해당 Notion 페이지의 처리 기록(같은 날 다른 세션 작성)에는 티스토리에 이 초안과 다른 내용을 올릴 예정이라고 되어 있으며 관련 Jira는 [KAN-47](https://raphaelahn777.atlassian.net/browse/KAN-47).
- 2026-09-27 추가: 블로그스팟 한글 D003-1(Unity GameObject·컴포넌트) Notion 원고 재검수 후 수정 반영(①②③ 클릭 표기, 스크립트 생성 경로 [Create] → [Scripting] → [MonoBehaviour Script], 개념 H2 제목, 해시태그). rule_checks 100점. Unity 실제 실행·캡처는 미확인 상태로 남아 있으며 발행 전 확인 필요.
- 2026-09-27 추가: 블로그스팟 한글 D003-2(Unity 컴포넌트 조합과 상속) Notion 원고 검수 후 수정 반영(①②③ 클릭 표기, STEP 5 공감 문장, Scripts 폴더·스크립트 생성 경로와 파일명=클래스명 안내, Play 모드 종료 시 자동 복원 설명, Unity 6.3 LTS 기준·6000.3 문서 링크, 메타 설명/라벨 필드명 통일, 라벨 UnityEditor→CSharp, 영어 위주 해시태그, Blogger HTML 동기화). rule_checks 100점(Q&A 제외 5,803자), 재fetch로 저장 확인. Unity 실제 실행·캡처는 미확인, 발행 전 확인 필요.
- 2026-09-29 추가: 티스토리 AI-D005-2(모델 크기와 품질·속도·비용) Notion 원고를 검수 후 수정 반영. 내부 메모를 본문에서 분리해 구분선 아래 게시 설정·편집 메모로 이동. 파라미터·품질 하한 용어 풀이와 비유 추가, 실습 ④ '자주 하는 실수' 형식, Q&A 예시 보강, 태그 10개, 메타 설명 수정. rule_checks 통과(경고 2건은 연도·UI 경로로 이 글엔 해당 없음), 재fetch로 저장 확인. 로컬 `docs/tistory-ai-annual-20260920/manuscripts/AI-D005-2.md`는 이전 판본이라 Notion과 불일치. 발행 전 AI-D005-1 발행 URL을 '앞 글'에 링크해야 함. 미발행.
- 2026-10-04 추가: 네이버 NV-W01-2(Excel Power Query 프로파일링) Notion 원고를 검수 후 전면 개정. 초안은 rule_checks 71점(글자 수 1,450자 미달, 구어체 규칙 위반 등)이었고, 중심을 "상위 1,000행 vs 전체"로 좁히고 이상값 개념 추가, 실습을 1,200행 합성 CSV(오류는 1,001행 이후에만)로 교체, 구어체로 수정해 rule_checks 100점. 표의 수치는 Python 계산 기대값이며 Excel 실습·메뉴 경로(\[보기\] 탭, \[데이터 변환\], 상태 표시줄 문구)는 미확인, 게시 전 확인 필요. 미발행.
- 근거: [docs/blog-publication-status.md](docs/blog-publication-status.md)

<!-- /current:BLOG -->

<!-- current:JOBAPPS -->
## 채용 지원 일괄 준비 (2026-09-26 사용자 결정)

- 현재 판정: Jira "지원 목록" 24건은 **모두 미지원**(사용자 확인). 레벨 디자이너는 그동안 서류 통과 0건, 데이터 엔지니어는 합격 0건. 넥토리얼은 탈락([KAN-63](https://raphaelahn777.atlassian.net/browse/KAN-63)).
- 결정: 회사별로 맞춰 준비해 지원한다. KAN-21(병역특례 전용)은 제외. 전투·밸런스·PM 공고(KAN-23·24·29·30)도 포함해 **전부 지원**. 해커톤 일정은 **그대로 유지**(병행).
- 추가: 스마일게이트 [LOST ARK Mobile] 컨텐츠 레벨기획(필드·던전 LD 3년 이상, 9/30 마감)을 [KAN-64](https://raphaelahn777.atlassian.net/browse/KAN-64)로 등록. 경력과 가장 잘 맞는 공고.
- 순서: 1차 9/30 마감(KAN-64·23·16) → 2차 다음 10/2 → 3차 게임 기획 10/3~9 → 4차 DE 10/10~19(데이터스랩 10/18, 에코마케팅 10/19 마감).
- 원문 미확인: KAN-24 슈퍼보이드, 26 빌리네어, 27 에픽세븐, 31 파이드픽셀즈.
- 2026-09-26 추가 결정: **데이터 엔지니어 지원에 먼저 집중.** 게임 기획 쪽은 기존 서류 분석과 재해석 자료 방향을 [KAN-64](https://raphaelahn777.atlassian.net/browse/KAN-64) 댓글에 참고 사항으로 남기고 보류. 게임명은 출시 전이라 보안상 경력기술서에 쓰지 않음(기재 여부는 사용자 확인 대기).
- 2026-09-28 추가: 오픈소스 `MadsLorentzen/ai-job-search`(MIT, Claude Code 기반 지원 워크플로)를 `C:\Git_portfolio\ai-job-search-kr`(브랜치 `kr-main`, 비공개 저장소 [RaphaelAhn/ai-job-search-kr](https://github.com/RaphaelAhn/ai-job-search-kr)에 push, 원본은 `upstream` 원격)에 받아 한국 채용용으로 수정. 한국 지원 규칙 `10-korean-applications.md`(문항형 자소서·원티드형·경력기술서), 글자 수 측정 `tools/count_chars_kr.py`, 프로필(01-candidate-profile.md·CLAUDE.md)을 기존 증거맵·requirements-map으로 채움. 학교·졸업 시기·연락처 등은 `[확인 필요]`로 남김. 지원 자료 저장은 기존 job-applications 폴더 규칙을 따른다. 다음 행동: `[확인 필요]` 항목 채운 뒤 다음(Daum) 공고로 원티드형 소개글·적합도 평가 실행.
- 근거: `C:\Git_portfolio\job-applications\TRACKER.md` (비공개 저장소, 미커밋)
- 2026-09-26 PC 세션 추가 결정: **게임 기획 서류 작업 재개**, KAN-64(스마일게이트 LOST ARK Mobile, 9/30 마감)부터. 게임명 **거상M** 표기 확정. 기준 원본은 면접까지 간 **슈퍼캣 지원본**(`OneDrive\바탕 화면\입사 지원\2026_08\[슈퍼캣  Project OQ]...`) — KAN-64 댓글의 "포트폴리오가 탈락 원인" 분석은 Downloads 버전 기준이라 그대로 적용하지 않는다. 작성 규칙은 `입사 지원\차기 지원 문서 작성 규칙.md`(캡션 고지는 유지, 본문 한계 고지는 1회). 산출물 폴더 `입사 지원\2026_09\[스마일게이트 LOST ARK Mobile] 컨텐츠 레벨기획\`: 경력기술서·이력서·포트폴리오(12장) 1차본 완료(2026-09-26). 포트폴리오: 표지 교체, 중복 11~13 삭제, 거상M 실무 2장 추가(04 LEVEL DOCUMENT, 05 RESOURCE PLAN — 원천 `E:\포트폴리오\기획 문서\[00] 거상M 기획서\...\Type116_샤오링의후원`, 2024.08.26 안성찬 최초 작성). 샤오링의 후원 = "돌산 던전" = 포트폴리오 재해석 원본 맵. 거상M 문서 중 안성찬 작업 목록은 `입사 지원\콘텐츠 정리\거상M_안성찬_작업목록.md`. 남은 것: 증명사진 처리, 9/30 제출(사용자 직접).
- 2026-09-27: **KAN-64 스마일게이트 LOST ARK Mobile 지원 완료**(사용자 직접 제출). Jira 상태 `완료`, 제목에 "지원 완료(9/27), 결과 대기" 표기.
- 2026-09-27 KAN-8(다음 데이터 플랫폼 엔지니어) 재개: 이 PC에는 Docker·WSL이 없어 **KAN-40 서버 배포는 지원 후로 미룸**(사용자 결정). `C:\Git_portfolio`에 delivery-event-pipeline·job-applications를 새로 clone해 pytest 114·ruff 통과를 확인. README에 "결과 수치" 표 추가(커밋 `60d200f`), requirements-map을 9/27 상태로 갱신(커밋 `636bc92`), 둘 다 push 완료(CI 통과). 요약 PDF(A4 2장)도 job-applications에 push(`8c5a338`). **면접관 제출용** 프로젝트 소개 Notion: https://app.notion.com/p/3e7ae94086248028b937d772fd746b1c (내부 정보·Jira·지원 현황 금지, 웹 공개 설정은 사용자 확인 필요). 원티드 이력서는 완전 신입(경력 칸 비움)으로 작성.
- 2026-09-27: **KAN-8 다음(Daum) 데이터 플랫폼 엔지니어 지원 완료**(사용자 직접 제출, 목표 10/2보다 앞당김). 태그 `apply/daum-2026-09-27`(delivery-event-pipeline `4d632c7`) push, `job-applications/.../submitted.md`에 제출 기록, Jira KAN-8·KAN-42 `완료`(KAN-8 제목에 "지원 완료(9/27), 결과 대기"). 지원 후 할 일: KAN-40 서버 배포, KAN-41 Grafana (면접 전 "지원 후 개선"으로 활용). 남은 제출물: 이력서(resume-daum), solved.ac 링크, GitHub 프로필 정리, 태그 `apply/daum-...`, 원티드 제출. 지원서 게임플레이 정보: 제우스: 오만의 신(RPG, 라이트, AI모드 월 9,900원 구독·아티산/오라클 제작·경제 직업 분리 육성), 귀무자: 웨이 오브 더 소드(어드벤처, 미들, 일섬·저스트 액션 분석). 자기소개 976자(슈퍼캣 지원본 기반 + 로스트아크 모바일 지원 동기) 사본: 산출물 폴더 `자기소개_제출본.txt`.

- 2026-09-27: **윌로그 Data Engineer(인턴 3개월·정규직 전환형)** 공고 접수. `C:\Git_portfolio\job-applications/2026-10-willog-data-engineer\`에 posting.md·requirements-map.md 작성(미커밋). 자격요건(Python·SQL·DW·Airflow·dbt)은 delivery-event-pipeline으로 전부 충족, 우대 중 Kafka·Docker·AI 도구 충족 / BigQuery·AWS·GCP·K8s 없음. 도메인 차이(센서 시계열)는 콜드체인 센서 시나리오 추가로 보강 가능. Jira 미등록.
- 2026-09-27 윌로그 1~3 진행: ① 공고 https://willog.career.greetinghr.com/ko/o/237091 **상시채용** 확인(별도 Junior 정규직 공고 /ko/o/233153 존재, 지원 여부 미정). ② delivery-event-pipeline에 **콜드체인 센서 시나리오** 추가(파일 배치, Kafka·ClickHouse 미연결): 500화물 70,251건에서 15분 연속 이탈 precision·recall 1.0, spike 오탐 0, 공백 보고 recall 1.0. ③ **BigQuery 적재 코드**(날짜 파티션 WRITE_TRUNCATE + 요약 뷰), 가짜 클라이언트 테스트만 통과 — 실제 GCP 적재는 사용자 로그인 필요. pytest 128·ruff 통과, delivery-event-pipeline `72c7093`·job-applications `5e057dc` push 완료(CI 통과). 쉬운 설명: Notion https://app.notion.com/p/3e8ae9408624815ab59fd596d0b159c7
- 2026-09-27 면접관 제출용 Notion(https://app.notion.com/p/3e7ae94086248028b937d772fd746b1c)에 콜드체인 센서·BigQuery 작업을 "4. 확장: 콜드체인 온도 센서 데이터"로 추가(테스트 128개, 한계·다음 단계 포함). 제출용이라 회사명(윌로그)·지원 현황은 넣지 않음.
- 2026-09-28: **옴니크래프트랩스(KRAFTON 계열) 콘텐츠 기획자(5년 이상, UE5 현대 오컬트 액션 RPG, 상시채용, Greenhouse)** 서류 세트 완성, **2026-09-28 지원 완료**(사용자 직접 제출, 결과 대기). 포트폴리오 링크 칸에는 공개 노션 포트폴리오(https://app.notion.com/p/3e7ae94086248150bb3bd92c5f2640b7, 비로그인 접속 확인)를 그대로 첨부. 자기소개서는 보강본(공백 포함 1,818자: 상업 거점 사례, 외주 원고 협업, 서낭당 탐험 퀘스트 예시 추가)으로 제출. 산출물 `입사 지원\2026_09\[OmniCraft Labs] 콘텐츠 기획자\pdf\`: 이력서+경력기술서 합본(10p), 자기소개서(공백 포함 약 1,300자), 포트폴리오(14p). 공고에 "미출시작·비공개 작업물 제출 불가"가 있어 스마일게이트본에서 거상M 실무 문서 슬라이드 2장(LEVEL DOCUMENT·RESOURCE PLAN), 원본 맵 이미지(샤오링의 후원 표기 포함), 경력기술서의 Blender 도시 목업·FBX 던전 블록아웃·2D 게임 화면 이미지를 제거. 퀘스트 구조·검증·대사 음성 협업 슬라이드 3장과 UE5 가레벨 1장을 추가. 사용자 확인 사실: 창작 집필 경험 없음(기재 안 함), 최근 플레이 귀무자: Way of the Sword·프라그마타, 거상M 대사·시나리오는 퀘스트 담당이 작성·녹음 참여 → 사운드팀 가공 → 안성찬이 게임 내 사운드 적용.
- 2026-09-27: **윌로그 [인턴] Data Engineer 지원 완료**(사용자 직접 제출, 상시채용 공고 /ko/o/237091). 태그 `apply/willog-2026-09-27`(delivery-event-pipeline `72c7093`) push, `job-applications/2026-10-willog-data-engineer/submitted.md` 작성(커밋 `c0fa175`, 제출물 구성은 사용자 확인 전이라 비워 둠). Jira [KAN-11](https://raphaelahn777.atlassian.net/browse/KAN-11) "윌로그 | Data Engineer | 전환형 인턴" 사용자가 `완료`로 이동(확인함). 남은 선택: Junior 정규직 공고(/ko/o/233153) 추가 지원 여부, BigQuery 실제 적재.
- 2026-09-28: **빅파이어게임즈(NC 자회사) 콘텐츠 디자이너 — 신더시티**(UE5 오픈월드 TPS, 경력 3년↑, 마감 11/30, 홈페이지 지원, 공고 https://www.gamejob.co.kr/Recruit/GI_READ/View?GI_No=285066) 준비 시작. UE5는 우대라 엔진 필터 통과. 결정: 공개 영상 분석은 **쓰지 않음**. 포트폴리오 지원용 2장(돌산 던전→TPS 거점 재해석 + 이벤트 테이블/JSON 명세)으로 슈터 이해도를 보여 준다. 사용자 확인 사실: 최근 슈터 플레이 = **배틀필드 6**, 거상M 이벤트는 **스크립트로 구현**. 초안 `입사 지원\2026_09\[빅파이어게임즈 신더시티] 콘텐츠 디자이너\초안_지원용페이지_지원동기.md`. 남은 확인: 스크립트 언어·툴 이름, BF6 주 모드·플레이 시간. Jira 미등록. 같은 날 `E:\포트폴리오\E (2)` 거상M 저장소 커밋(ahnseongchan, 2024-03~2026-03)으로 실무 근거 확인: 맵별 스폰 JSON(몬스터·포탈·전투·날씨, 174개 중 21개 작성·수정), 엑셀→XML 테이블(MAP·PORTAL 최다, QUEST·SPAWN·NPC·TALK), Unity 씬·프리팹 작업, C# 스크립트는 테이블 enum 추가 수준. 사용자 확인(9/28): "스크립트"는 JSON·테이블 작업을 뜻함, 별도 스크립트 툴 없음 → 서류에 "스크립트 구현" 표기 금지, "스폰 JSON·테이블 데이터로 이벤트·진행 흐름 구성"으로 쓴다. 남은 확인: BF6 주 모드·플레이 시간.
- 2026-09-28 빅파이어게임즈: 포트폴리오 지원용 이미지 3장 완성(`...\[빅파이어게임즈 신더시티] 콘텐츠 디자이너\img\`): topview_outpost(돌산 던전→TPS 거점 탑뷰), flow_outpost(이벤트 흐름·Phase 전이), dataspec_outpost(이벤트 테이블 8행·EV_140 JSON·스폰/오브젝트·검증 항목). 원본 맵·실데이터 미사용, "개인 설계 제안" 고지 포함. 사용자 확인: BF6 캠페인 전부 클리어 + 멀티 포함 약 60시간(서류에는 시간 수치 미기재, 규칙 1). 지원동기 초안 `지원동기_초안.txt`(공백 포함 572자), 표지 `img/cover_bigfire.png` 완성. 남은 것: 이력서·경력기술서(옴니크래프트본 기반), pptx 조립, 홈페이지 지원서 문항·글자 수 확인.
- 2026-09-28 빅파이어게임즈 포트폴리오 1차본(13장) `안성찬_포트폴리오_빅파이어게임즈.pptx`: 사용자 요청으로 **새 UE5 맵 Ruined Downtown(`outputs/ruined_city_20260928`, L_RuinedRelay)** 중심 재구성. 구성: 표지 / WHO I AM(전투·스폰 문구로 수정) / 레벨 개요 / 탑뷰 설계 오버레이(실제 탑뷰 렌더 위) / 이벤트 흐름 / 데이터 명세 / 제작·검증(경로 레이 39/39, 차단 215/215, 재로드 8/8 — evidence 파일에서 재확인) / 거상M 데이터 운영 / 옴니크래프트본 재사용 4장(퀘스트 구조·검증·협업·UE5 가레벨) / 마무리. ID는 맵에 맞춰 RELAY_01·SP_A(북)·SP_B(동)·SP_B_ALT(남동)·EXIT_GATE로 통일. 이미지는 Blender 렌더라 캡션에 명시(엔진 실시간 화면 아님). 편집 소스 `src/`. 남은 것: 실제 UE 에디터 스크린샷 교체 여부, 맵 제작 방식(스크립트 생성) 서술 사용자 확인, PDF 변환, 이력서·경력기술서.
- 2026-09-28 빅파이어게임즈 포트폴리오 2차본(14장) + PDF: 사용자 제작 오픈월드 맵 **Ash City**(`outputs/openworld_lowpoly_20260928/AshCity`, L_AshCity, 12×12km·7구역·8자 고속도로, 보행 11/11)를 3번 슬라이드로 추가. 월드 지도는 layout.json으로 직접 렌더한 평면도, 캐릭터 화면만 실제 UE 캡처(에디터 조감 캡처 9장은 너무 어둡고 추상적이라 미사용). 릴레이 거점은 중앙 부촌 폐허 광장 "배치안"이며 Ruined Relay는 별도 프로젝트(월드 편입 전)로 캡션 명시. 남은 것: 맵 제작 방식 서술 사용자 확인, 이력서·경력기술서.
- 2026-09-28 Ash City 다듬기: 사용자 답변 — 맵은 "설계는 본인, 생성은 AI(Claude 스크립트)". **월드 콘셉트(사용자): 동·서 두 세력이 팽팽히 대치, 중앙은 중립 지대.** 원칙: 규모·전력은 대칭, 정체성은 비대칭(서=물류·철도·컨테이너·크레인 / 동=에너지·정유 탱크·불꽃 굴뚝, 빈민가 서=미로형·급수탑 / 동=수로변·통신탑), 중립 경계 x=±1500m에 양측 검문소·감시탑, 중앙 폐허에 첨탑 랜드마크와 릴레이 거점(0,-900). 수정안은 `outputs/openworld_lowpoly_20260928/layout_v2.py`→`layout_v2.json`(원본 layout.json·UE 맵 미변경), 평면도 `Previews/layout_v3_factions.png`. 엔진 반영은 사용자 승인 대기. 미정: 고속도로·남북 황무지의 소유(중립/분할).
- 2026-09-28 Ash City v2 **UE 반영·검증 통과**: 사용자 결정 — 고속도로는 무소유이자 양측 최대 쟁탈 동맥(남북·동서 고속 이동), 남북 황무지는 밀려난 군소 세력(은근히), 세력 기술은 서=생체·유전공학 / 동=로봇·사이버네틱스(랜드마크 위주). 반영: 생체 첨탑·배양 돔·유전자 거목 / 거대 로봇 팔·드론 격납고·휴면 전투 기계, 톨게이트 쟁탈 잔해, 캠프 고철 울타리, 머티리얼 BioGreen·BioGlow·CyberCyan 생성. 88묶음·57,190 인스턴스. 첫 검증 막힘 7건(캠프 울타리·중앙 지상 고속도로 잔해·릴레이 표식) 수정 후 재검증: 캡슐 sweep 5,783 차단 0·바닥 누락 0·외곽 468 PASS, PIE 보행 11/11 PASS. v1 백업 `backups/v1_1830/`. 지도 `Previews/layout_v4_factions_tech.png`. 다음: 랜드마크 눈높이 밝은 캡처 → 포트폴리오 3번 슬라이드 교체.
- 2026-09-28 저녁: 다른 세션이 AI 콘셉트 조감도 6장 기준으로 L_AshCity를 재구성(20:53, 142묶음·20개 랜드마크 좌표, 백업 `backups/pre_reference_20260928_203959/`) → 오후 v2 세력 랜드마크 배치는 덮어쓰였으나 W01 생체 첨탑·E01 거대 로봇 팔 등 위치는 territory_sites로 계승. 그 세션의 16장 덱(`outputs/ash_city_portfolio_20260928/final/..조감도와UE재구성..pptx`) 검토 결과: AI 조감도를 "사용자 제공"으로 표기, 덱 절반이 AI 이미지, 한계 고지 과다, 회사명 없음, 37MB → 제출 부적합 판정.
- **Ash City 게임 설계 원본(사용자 확정 13항목, 2026-09-28)**: ①전투로 거점 획득→진영 확장 ②싱글 중심+협동 PvE(온라인 별도 게임) ③명성별 탈것 4단계(호버 보드→공중 부양 보드→공중 부양 바이크→자율 주행 차), 8자 고속도로엔 고속 트램 ④먼저 완성할 구간: 양쪽 산업 지대 ⑤약 100시간 후 상대 진영 보스 반복 공략 ⑥기본 능력 은신·사격·근접·마법 ⑦정면 돌파=정규 세력 최강 / 우회=군소 세력(약함) ⑧적은 경계선 수비, 소·중·대규모 거점 탈취에 따라 병력 이동 ⑨고속도로=반드시 가져야 할 위험한 운송로, 상대 외곽 대규모 거점 모두 탈취 시 우리 소유 ⑩랜드마크=점령 대상, 점령 시 안전 이동 구역 ⑪황무지=군소 세력 영역, 휴게소 역할 ⑫랜드마크 양측 10곳씩 20곳, 비대칭 ⑬점령 미션 완료 시 랜드마크 탈취. (중앙=튜토리얼 후 진영 선택 시작 지역)
- 2026-09-28 빅파이어 포트폴리오 **3차본(16장) + PDF(1.4MB)** 교체, 이전 14장본은 `이전본/`: 표지 / WHO / 게임 설계 루프(13항목) / 월드 콘셉트(AI 이미지 1장만, "AI 생성·지시와 선별: 안성찬" 명시) / 20개 랜드마크 영역 지도(관문 6곳=고속도로 조건) / UE 구현·범위(구현 vs 설계 단계 한 곳에 모음, 7,361 경로·13/13 보행) / 릴레이 = "점령 미션 하나의 상세 설계" 5장 / 거상M 4장 / 마무리(다음: 양쪽 산업 지대). 남은 과제: 산업 지대 랜드마크가 좌우 대응 위치에 가까워 비대칭 규칙(⑫)과 어긋남 — 사용자 판단 필요.
- 2026-09-28 산업 지대 랜드마크 **비대칭 조정(사용자 요청)**: 서쪽 둥지형 유지, 동쪽을 생산 라인형으로 재배치 — E01 거대 로봇 팔 (4150,950)→(4400,1700), E02 (4950,300)→(5200,-900), E03 (4700,-650)→(3700,-300), E04 (4350,-1650)→(5000,-2000), E05 관문 (2100,650)→(2300,-900). 거점 구조물 묶음 이동, 동쪽 경로 11개·거점 도로 재생성, 새 자리·통로의 낮은 구조물 125개 정리(`territory_proposal/asymmetric_east.py`, 기록 `asymmetric_east.json`). 좌우 반전 최근접 간격 최소 335m. UE 반영 후 재검증 PASS: 전 구역 sweep 5,783·해안 242·거점 통로 1,699 막힘 0, PIE 보행 13/13, 캡처 7장. 백업 `backups/pre_asym_*`. 포트폴리오 5번 문구·지도, 6번 수치(7,482) 갱신 후 PDF 재출력.
- 2026-09-28 다른 세션의 14장 수정본(`outputs/bigfire_revision_20260928/final/..최종수정본.pptx`, 편집 가능한 표·도형) 보강 → **16장 보강본 + PDF(1.0MB)** 같은 폴더 `..보강본.pptx/pdf`(원본 미변경, 스크립트 `build/reinforce.py`): ①11장 "문·장치·상자를 같은 데이터 구조로"(RELAY_01·EXIT_GATE·SUPPLY_CRATE 상태·조건·이벤트, 보급 상자는 설계 제안) 추가 ②13장 거상M 스폰 JSON·엑셀→XML·Unity 씬 데이터 운영 복원 ③5장 개략도 번호 줄바꿈 수정·범례 이동·동쪽 01~05를 비대칭 조정 후 좌표로 이동(서쪽 거점으로 축척 역산, 오차 0) ④장마다 반복되던 한계 고지를 짧은 출처 표기로 축약(구현 범위는 02·12장) ⑤2장 표·16장 카드 문구 갱신.
- 2026-09-28 22:02 공고(gamejob 285066) 기준 최종 점검: 업무 6개 중 4개·필수 4개 중 3개·우대 4개 모두 슬라이드로 대응. 7장 줄바꿈 마침표 수정 후 보강본 pptx/pdf 덮어씀. 남은 공백: ①내러티브 연출(업무) ②Jira/Confluence(업무, 사용 사실 사용자 확인 필요) ③슈터 플레이 경험(필수, 포트폴리오엔 없음 — 지원서·자기소개에 BF6로 대응) ④보급 상자 설계 제안 사용자 확인.
- 2026-09-28 **제출본** `outputs/bigfire_revision_20260928/final/안성찬_빅파이어게임즈_콘텐츠디자이너_제출본.pptx/.pdf`(16장, PDF 1.1MB, 스크립트 `build/cover_narrative.py`): 사용자 요청으로 ①9장에 내러티브 연출 추가(상태별 연출 한 줄: 진입 무전, 경보 정지·광장 조명, 릴레이 기동음, 30% 북쪽 사이렌·무전/70% 동쪽 조명·무전, 신호 송출·게이트 조명 시선 유도. "예고 대사=방향 정보" 원칙, 대사는 설계 예시) ②1장 표지 전면 재구성(왼쪽: 회사·직무, "빼앗고 지키는 전투를 공간과 데이터로 설계합니다", 안성찬·거상M 5년, 지원 이유 1줄, 태그 스폰·웨이브/상호작용 오브젝트/이벤트·데이터 · 오른쪽: Ruined Relay 대로 시점 렌더, Blender 렌더 표기). 남은 확인: Jira/Confluence 사용 여부, 보급 상자 유지 여부, 표지 "5년" 표기(2021.03~2026.03 기준).
- 2026-09-28: **에비드넷 데이터 엔지니어(원티드 https://www.wanted.co.kr/wd/359557, 상시채용) 지원 준비**. 공고·대조표 `C:\Git_portfolio\job-applications\2026-10-evidnet-data-engineer\`(미커밋). 사용자 결정: SQLD 없음, clinical-quality-pipeline은 "AI와 함께 만든 후속 개선 실험"으로 표기(delivery-event-pipeline 중심), 공백(Embulk·Great Expectations) 모두 보완. GX 완료: `portfolio/clinical-quality-pipeline/gx_check.py` 적재 후 16항목 감사, pytest 39 통과, `evidence/demo.json` 갱신. 같은 날 사용자가 Docker Desktop(WSL2) 설치 → compose tests 39 통과·demo 실행 로그 `evidence/docker-*.log`. Embulk 0.11.5 컨테이너 수집 + `embulk_compare.py`: 직접 입력과 스냅샷 해시 동일(10,008행). 첫 실행에서 병렬 출력 태스크 덮어쓰기로 884행만 남은 유실을 비교가 잡아 `min_output_tasks: 1`로 해결(면접 사례). 남은 것: 커밋 여부 결정, 원티드 소개글·이력서.
  - 같은 날 보강 1~6(사용자 요청): ①원천 건수 control 파일(`hospital_X.rows`, 불일치 시 `SOURCE_ROW_COUNT_MISMATCH`) ②Airflow 3.1.0 실제 실행(`airflow/verify.sh`, 3태스크+GX) ③Digdag 0.10.5+Embulk 워크플로(`digdag/`, 실패 알림·재전송 재실행) ⑤SQL 벡터화 엔진(기본값, Python 엔진은 기준·폴백) — 100만 행 53.1→22.0초, 결과 동일, 스냅샷 해시 정의를 SQL 계산으로 변경(이전 해시와 비교 불가) ⑥`docs/DOMAIN.md`(OMOP 5.4 매핑 격차·가명정보 조문). pytest 48, 모든 evidence 재생성. ④공개 저장소: 사용자 결정 "비공개로 만들고 CI 확인 후 공개". `C:\Git_portfolio\clinical-quality-pipeline`(회사명·로컬 경로 제거, PORTFOLIO.md·AleFrontier 검증 로그 제외, README·VALIDATION·DESIGN 공개본으로 재작성, CI 2작업: pytest + Linux Docker 통합[compose·Embulk 비교·Airflow·Digdag]) 커밋 `f338b2f`. 비공개 저장소 RaphaelAhn/clinical-quality-pipeline 생성됨(비어 있음). 사용자가 RaphaelAhn 토큰에 workflow 권한 추가(현재 gh 활성 계정 RaphaelAhn) → push, CI 1차 실패(Linux에서 Embulk `--user` uid에 passwd 항목이 없어 Java user.home 오류) → `-Duser.home=/tmp`로 수정, 2026-09-29 CI 전 단계 통과(pytest 48 + Linux Docker 통합: compose·Embulk 비교·Airflow·Digdag). 사용자 결정: DOMAIN.md 법령 표에서 "요지(해석)" 칸을 빼고 조문 번호·제목·프로젝트 사실만 남김 → 2026-09-29 **공개 전환 완료** https://github.com/RaphaelAhn/clinical-quality-pipeline (비로그인 접속 200 확인, 최종 커밋 `2d0294c` CI 전 단계 통과). LICENSE 없음(모든 권리 보유). gh 활성 계정은 alefrontierwork-commits로 되돌림(RaphaelAhn 토큰에는 workflow 권한 추가됨). 다음: 설명 연습(핵심 5가지 예상 질문) → 원티드 소개글·이력서.
  - 2026-09-29 원티드 첨부용 포트폴리오: 사용자 요청으로 노션 페이지 + PDF 제작. PDF `C:\Git_portfolio\job-applications\2026-10-evidnet-data-engineer\portfolio\안성찬_데이터엔지니어_포트폴리오.pdf`(A4 6쪽, 1.4MB, 원본 portfolio.html → Edge 헤드리스 변환, GitHub 링크 클릭 가능, 회사명 없음). 노션 비공개 초안 https://app.notion.com/p/3e9ae940862481eda4c7e8c67e66f1aa (위치 미지정 → 아래 통합 후 중복본, 삭제 여부 사용자 확인 대기). 사용자 요청으로 기존 면접관용 노션 "데이터 엔지니어(포트폴리오)"(3e7ae…b1c)를 **한 페이지 통합본**으로 재구성(인쇄·PDF에서 하위 페이지를 볼 수 없으므로): 한눈에 보기(프로젝트 카드 2열·비교 표·두 프로젝트의 연결) → 목차 → 프로젝트 ① 전체(①-1~6) → 프로젝트 ② 전체(9/27 본문 그대로, ②-1~7) → 일하는 방식. mermaid는 인쇄용 텍스트 흐름으로 교체, 원문 오타 "틄"→"튄" 수정. 잠시 만들었던 하위 페이지 2개는 통합 과정에서 휴지통으로 이동. 수치 재계산으로 README "읽기·검증·토큰 40→2.6초"를 "약 37→약 3초"로 정정(`918ef05` push). 앞으로 clinical의 정본은 Git_portfolio 쪽.
- 2026-09-30: **몽구스에이아이 Data Infra Engineer(원티드 https://www.wanted.co.kr/wd/378372, 신입 가능, 마감 9/30 당일)** 지원용 포트폴리오 제작. `C:\Git_portfolio\job-applications6-10-mongooseai-data-infra\portfolio\`(portfolio.html + PDF A4 8쪽, 미커밋). 에비드넷본을 재구성: ① Event & Sensor(Kafka→ClickHouse, 센서 시계열 70,251건 쪽 신설)를 앞으로, ② clinical(의료 기준 절은 삭제), 마지막 쪽에 업무 연결표와 "아직 다루지 않은 것"(Java 개발·TB·K8s·시계열 DB). 게임 기획 경력 문구(표지·8쪽)는 성찬님 요청으로 삭제. 최종 PDF는 `OneDrive/바탕 화면/입사 지원/2026_09/[몽구스에이아이] Data Infra Engineer/안성찬_포트폴리오.pdf`로 이동(원본 HTML은 Git_portfolio에 유지). 제출은 성찬님 직접, 미제출.
- 2026-09-30: **플래티어 [AI CX사업부문] 데이터 엔지니어(원티드 https://www.wanted.co.kr/wd/362890, 신입~3년 미만, 상시채용) 지원 결정**(사용자). 필수는 경력 3년 미만뿐, 우대는 정보처리기사, 기술 스택 명시 없음. 공고·대조표 `C:\Git_portfolio\job-applications\2026-10-platier-data-engineer\`(미커밋). 전략: 에비드넷 이력서·포트폴리오 재사용 + Commerce Lab 이커머스 마트를 앞세움. 정보처리기사 미보유(사용자 확인). 원티드 이력서 문안 `resume-wanted.md` 작성(검색 로그 파이프라인 1순위, KATKIT 경력 기재). KATKIT 경력 기재 확정(사용자). **2026-09-30 지원 완료**(사용자 직접 제출), `submitted.md` 작성, 서류 결과 대기. 노션 포트폴리오는 보강 없이 제출(Commerce Lab 카드 추가는 선택 사항으로 남김).
- 2026-09-30: **링크알파(LinqAlpha) Data Engineer(Data Platform)(원티드 https://www.wanted.co.kr/wd/375853, 경력 1~5년, 상시채용)** 공백 보완 프로젝트 먼저 구축 결정(사용자, 공고 대조 결과 비정형·OpenSearch/RAG·금융 데이터가 비어 있었음). 신규 `C:\Git_portfolio\filing-search-pipeline\`(GitHub **비공개** https://github.com/RaphaelAhn/filing-search-pipeline, 커밋 f03a362, CI 통과, 작성자 noreply. 이력서·포트폴리오는 원티드에서 직접 제출하기로 해 비공개 선택(사용자). push는 GH_TOKEN으로 RaphaelAhn 토큰만 사용, gh 활성 계정 alefrontierwork-commits는 유지): SEC EDGAR 8개사 실적 8-K 보도자료 60건(비정형)+XBRL 분기 매출 900건(정형) → SQLite·OpenSearch 2.19 BM25+kNN 하이브리드. 품질 검사 5종 전부 pass(정형↔비정형 매출 대사 45 일치/0 불일치/15건은 회계 4분기라 대응값 없음). 검색 평가 24문항 하이브리드 Recall@5 0.875→1.0(중복 제거→title 필드→회사명 필터), MRR 0.72(시점 구분이 다음 과제). pytest 17 통과, ruff 통과. SEC User-Agent 연락처는 사용자 결정으로 이메일만 로컬 `.env`에 둠(커밋 제외 확인). Docker Desktop 기동 실패 원인: 9/28 비정상 종료로 남은 소켓 파일(`%LOCALAPPDATA%\Docker\run`, `%LOCALAPPDATA%\docker-secrets-engine`) → 폴더를 `*.stale-20260930*`로 옮기고 재기동해 해결. 공고·대조표 `C:\Git_portfolio\job-applications\2026-10-linqalpha-data-engineer\`. 원티드 이력서 문안 `resume-wanted.md` 작성 완료(filing-search 1순위, 비공개라 링크 대신 본문 서술, "Claude Code와 함께 구축" 명시). 노션 데이터 엔지니어 포트폴리오(3e7ae94086248028b937d772fd746b1c)에 프로젝트 ③(filing-search) 추가 완료(사용자 승인): 소개 3개로, 한눈에 보기 카드·비교표 ③열, 연결 문단, 상세 ③-1~5. 기존 ①②는 그대로. 이 페이지는 에비드넷·플래티어·몽구스 지원서에도 링크돼 있어 함께 보임. 링크알파 전용 포트폴리오 PDF 제작 완료(A4 8쪽, 회사명 없음, 개인 연락처 없음): 원본 `C:\Git_portfolio\job-applications\2026-10-linqalpha-data-engineer\portfolio\portfolio.html`, 최종 `OneDrive/바탕 화면/입사 지원/2026_09/[링크알파] Data Engineer/안성찬_포트폴리오.pdf`. 몽구스본 재구성: ① filing-search 3쪽(개요·품질 대사·검색 평가) → ② 이벤트 1쪽 → ③ clinical 2쪽 → 공고 업무 대조표. 센서·성능·오케스트레이션 쪽은 뺌. 렌더는 `.claude/launch.json`의 `linqalpha-portfolio` 정적 서버 + Edge 헤드리스 print-to-pdf(로컬 파일 직접 변환과 dump-dom은 이 환경에서 출력 없음). 남은 일: Code Test 대비. 제출은 성찬님 직접.
- 2026-09-30: **애자일소다 RAG/Data Engineer(금융 도메인)(원티드 https://www.wanted.co.kr/wd/374884, 신입 이상, 상시채용, NH농협은행 전담 AI 조직)** 지원 예정(사용자). 전형: 서류→사전과제→직무→컬쳐. 필수: Python 파이프라인, VectorDB(Pinecone/Milvus/Qdrant/PGVector), RAG·임베딩 이해, SQL. 우대: Reranker·Hybrid Search, 증분 적재·재처리·실패 복구, 금융 지식 데이터. 대응 자산: filing-search-pipeline(청킹·bge 임베딩·OpenSearch 하이브리드·Recall@5 평가, 링크알파용). 공백: 명시된 VectorDB 미사용(OpenSearch kNN만), Reranker 없음, 증분·실패 복구 미구현, 한국어 금융 문서 없음. **보완 1안 진행(사용자 결정)**: filing-search-pipeline 커밋 c81f7f2(비공개 저장소 push). ① PostgreSQL17+pgvector 0.8.1(docker 127.0.0.1:5433, 로컬 PG가 5432 점유) `pgstore.py`: tsvector+HNSW, RRF 하이브리드. ② 증분 적재·재처리·실패 복구: `ingest_state`(원본 sha256·done/failed·attempts·error), 공시 단위 트랜잭션, 바뀐 청크만 재임베딩(실데이터: NFLX 1건 수정 시 43청크 중 1 임베딩·42 재사용, 0.2초; 무변경 재실행 1.3초; 전체 60건 1분48초). ③ Reranker(ms-marco-MiniLM-L-6, fastembed): MRR 0.72→0.785(OS, 대신 Recall 1문항 하락), pgvector 1.000/0.795. PG 전문검색(ts_rank_cd, IDF 없음) Recall 0.625로 BM25보다 약함, 가중치 조정은 과적합이라 미채택. 한계로 기록: 평가가 공시 단위(대표 청크가 답 문단이 아닐 수 있음). pytest 로컬 23 통과+1 skip, CI(pgvector 서비스 컨테이너) 24 통과, ruff 통과. **보강 2단계(사용자 요청: 1~4순위 모두)**: 신규 `C:\Git_portfolio\bank-regulation-rag\`(커밋 865bfff, GitHub **비공개** https://github.com/RaphaelAhn/bank-regulation-rag, 사용자 승인으로 생성·push, RaphaelAhn 토큰 사용. CI ParadeDB 서비스 컨테이너 포함 12 통과, law-watch 수동 실행 통과(변경 없음)). 법령 9개(예금자보호법·금소법·은행법·전자금융거래법 법률/시행령, 금융실명법) 현행+직전 18버전을 law.go.kr 웹 본문 요청으로 수집(키 불필요, robots 허용) + 합성 지침 4개(내부 3·공개 1, 합성 명시). ParadeDB 0.25.11-pg18(127.0.0.1:5435): pg_search 한국어 Lindera BM25 + pgvector, RLS(rag_reader, app.role), multilingual-e5-large 임베딩, jina 다국어 reranker(CC BY-NC). 청크 3,937(구조 2,391/고정 1,546), 첫 적재 21분·임베딩 2,417·재사용 1,520. 청크 단위 평가 34문항(근거 문구 기준): 구조+하이브리드 R@5 0.912/MRR 0.767 vs 고정 0.794/0.647, 재순위 R@5 0.941/MRR 0.746(엇갈림). 시점 필터 끄면 10/34 폐지 버전 1위(9건 동일 본문, t02 기획재정부→재정경제부 내용 다름). RLS 켬 누출 0/끔 12. 배치 재실행: 적재 22 모두 건너뜀, 평가 동일 재현, batch_runs 기록. 주간 law-watch Actions(check, sources.lock.json). 청크 한도는 e5 512토큰 초과 확인 후 구조 800자/고정 700자로 축소. pytest 11+1skip, ruff 통과. **지원 서류 작성 완료(2026-09-30)**: `C:\Git_portfolio\job-applications\2026-10-agilesoda-rag-engineer\`(posting·requirements-map·resume-wanted.md, 미커밋). 포트폴리오 A4 8쪽(① bank-regulation-rag 4쪽 → ② filing-search 1쪽 → ③ event pipeline 1쪽 → 공고 대응표), 원본 `portfolio/portfolio.html`, 최종 `OneDrive/바탕 화면/입사 지원/2026_09/[애자일소다] RAG Data Engineer/안성찬_포트폴리오.pdf`. 렌더: `.claude/launch.json`의 `agilesoda-portfolio` 정적 서버 + PowerShell Start-Process -Wait로 Edge headless print-to-pdf(별도 user-data-dir 필요, bash 직접 실행은 파일 미생성). 수치 정정: 512토큰 초과는 '청크 16%'가 아니라 먼저 적재된 603개 중 85개(14%), 재적재 후 전체 14/3,937(12개 부칙) 남음 → README 한계에 기록. 다음: 성찬님 검토 후 원티드 직접 제출. 노션 DE 포트폴리오(3e7ae94086248028b937d772fd746b1c) 갱신 완료(사용자 승인, 2026-09-30 21:06 KST): ①~④ 순서 유지, ⑤ 은행 규정 RAG 섹션·카드·비교표 열 추가, ③에 pgvector·재순위·증분 적재 보강(테스트 24개), 소개 '프로젝트 5개'·연결 문단 갱신. 에비드넷·플래티어·몽구스·링크알파 지원서에도 같은 페이지가 연결돼 함께 보임.
- 2026-09-30: **슈퍼보이드 [Project DNA] 전투 기획자**(UE5 AAA 오픈월드 PC·콘솔 액션 MMORPG, 포스트 아포칼립스·초능력, 경력 5년↑, 채용 시 마감, **게임잡 온라인 이력서** 지원, 공고 https://www.gamejob.co.kr/Recruit/GI_READ/View?GI_No=285184) 지원 예정(사용자). 제출: 이력서·경력 및 자기소개서·포트폴리오. 전형: 서류→통합 면접(실무+임원), 서류 탈락 무연락. 업무: 몬스터 전투 AI·패턴 기획, UE5 Montage/Notify 데이터 제작, 애니·VFX 협업 전투 연출, 초능력 액션 메커니즘. 자격: 스텔라 블레이드·소울라이크·몬헌·워프레임 등 액션 게임 깊은 플레이, 영상/이미지로 표현, 초능력 소재 관심. 우대: 플레이 분석 자료, 루트모션·IK·랙돌·모션 매칭, UE5 Montage/Notify 경험. 필터: UE5는 우대라 엔진 필터 통과, KATKIT 2021.03~2026.03으로 5년 충족. 공백: 전투 기획 직무 경력 없음(레벨·콘텐츠), 액션 게임 플레이 이력·Montage/Notify 경험 사용자 확인 필요. **전투 보충 포트폴리오 1차본(2026-09-30)**: 분석 게임 엘든 링(사용자 선택), 보스는 흉조 멀기트로 정함 → 같은 날 **분석 대상 변경 예정**: 성찬님이 가장 최근 플레이한 귀무자 Way of the Sword '사사키 간류'(참고 영상 youtube uAhrK8laiJY, 본인 녹화 아님)를 성찬님 설명 기반으로 재작성하기로 함(모그 교체안은 폐기). **02~04장 간류로 재작성 완료(성찬님 설명만 근거)**: 첫 보스·총 3회 등장, 오른손 한손 도검 크게 휘두름, 2페이즈 얼굴 흑빛, 근접 중 일정 패턴으로 막기 불가 점프 공격(모션·이펙트 변화, 약한 범위), 막기로 3회 당함 → 점프=회피·근접=막기, 단검 연타→R 강공·게이지로 무기 전환. 규칙 4개(대응별 신호 분리·공격별 정답 하나·잘 싸우면 선택지 증가·겉모습으로 페이즈 전환). spec.py에 막기 불가 예고 ≥18f 규칙 추가(P2·P4·P6), 검사 통과. 표지·05~08장 멀기트 언급 제거, 08장 표에 '막기' 열 추가. pptx·pdf 덮어씀. **성찬님 직접 플레이 영상 반영(3차본, 9장)**: `C:/Users/ahnse/Videos/클립_1,790,779,774,706.mp4`(110초, PC 1080p60)를 OpenCV로 프레임 분석. 확인 사실: 점프 공격 27.2s 보스 몸에 Space 키 아이콘 → 27.5s 도약 → 28.1s 타격(아이콘→타격 약 0.9초, 0.1초 단위), 이 클립에서도 막기 중 피격 후 넘어짐. 0:54 튜토리얼 '강적 상대 시 붕괴일섬'(경직 시 R, WASD로 부위 선택, 붉은색=체력·보라색=혼). 1:26 코등이싸움 '휠 또는 R 연타'. 1:00~1:03 2페이즈 컷신·체력바 붉게. 0:42~0:44 금빛 다른 무기로 1065 피해. 새 03장 '직접 플레이 영상'(스틸 4장 `src/img/`, 점프 공격 타임라인) 추가, 04장 표·아쉬운 점('시간은 충분, 아이콘이 작음 → 크기·위치를 키울 것')·05장 규칙1 수정. 사용자 확인(10/01): 붕괴일섬은 적 공격을 막았을 때 발동(막기 성공 → R). 03·04·05장 문구 반영, 핵심 관찰을 '막기→붕괴일섬 보상이 막기 습관을 만들고, 막기 불가 점프 공격이 그 습관을 처벌'로 교체. 추가 확인: 붕괴일섬은 막기 성공 또는 연타 뒤에 발동('~였던 것 같다' 수준 기억) → 02·03·04·05장을 '막기 성공·연타 뒤 R 붕괴일섬'으로 통일, '단검 연타 → R 강공' 표현 제거. Space=회피 키 사용자 확인 → 03·04장 '회피(Space) 키 아이콘'으로 표기, '게임은 정답 키(회피)를 직접 띄웠다' 추가. **결정(10/01, 사용자): 레벨 포트폴리오와 합치지 않고 전투 기획 포트폴리오 한 부로 제출.** 실무 근거는 Unity 던전 몬스터 AI·인카운터만 채택(거상M 스폰 JSON·Dough to Journey는 제외). 13장 구성: 01 표지(PART 1~4) / 02 소개(READ·SPEC·PLAY) / 03~06 간류 / 07~08 잔향 / 09~10 데이터 명세 / 11 Unity 조우 M01~M05(슈퍼캣 보강본 이미지 `src/img/oq/`) / 12 Unity 몬스터 AI(IDLE→DETECT→CHASE→RETURN, 감지·활동 반경 분리) / 13 공고 대응표. 전체 렌더 확인. **공개 게임 기획 노션(3e7ae94086248150bb3bd92c5f2640b7) 반영(10/01, 사용자 요청)**: ② 콘텐츠·시스템의 'SPEC · 몬스터 행동 명세' 뒤에 'COMBAT · 전투 분석 → 몬스터 설계' 섹션 추가(요약 콜아웃·수치 3칸·슬라이드 04/09 이미지 2장·토글 3개: 간류 분석/규칙 4개와 잔향/몽타주 데이터와 검사). 상단 ② 목차 콜아웃에 '전투 분석→몬스터 설계' 추가. 여러 회사 공용 페이지라 슈퍼보이드 표지·공고 대응표·PDF는 올리지 않음. 다시 읽어 반영 확인. 다음: 이력서·경력 및 자기소개서 작성, 게임잡 온라인 이력서로 직접 제출. `입사 지원/2026_09/[슈퍼보이드 Project DNA] 전투 기획자/안성찬_전투기획_포트폴리오_슈퍼보이드.pptx`+pdf 8장(①표지 ②~④멀기트 분석→설계 규칙 4개 ⑤~⑥자작 변이체 '잔향' 콘셉트·되받아치기·전투 AI ⑦Montage/Notify 타임라인 ⑧DT 테이블·검증·애니/VFX 협업). 원본 `src/spec.py`(패턴 6개·판정 8개, 예고 ≥12f·후딜 ≥15f 자가 검사 통과)·`build_deck.py`, PowerPoint 렌더 `src/render/`. 멀기트 내용은 일반 공략 수준 서술이라 성찬님 본인 플레이 기억으로 검수 필요(2페이즈 무기 구성·'처음 막혔던 이유' 4칸). 다음: 기존 슈퍼캣 레벨 포트폴리오와 합칠지 결정, 이력서·경력 및 자기소개서 작성, 게임잡 온라인 이력서로 직접 제출.
- 2026-10-03 00:10 자동 동기화: 미커밋 산출물 정리 반영 — `outputs/ash_city_portfolio_20260928/`(build 이미지·pptx, final 9건), `outputs/bigfire_revision_20260928/`(build·final 6건), `outputs/krafton_portfolio_20260929/`(PUBG 유료화 기획자 포트폴리오 개인정보제외본), `outputs/dynamisone_portfolio_20261001/`, D25 blocked 증거 `learning/.../reports/2026-10-01/evidence.json`. 파일 존재 기준 기록이며 지원 여부·보류 결정은 변경 없음.
<!-- /current:JOBAPPS -->

<!-- current:MCKINSEY -->
## 맥킨지 QuantumBlack Data Engineer I — 지원 중단

- 현재 판정: **지원 중단**(2026-09-27 사용자 결정). 영어 필수 조건(영어·한국어 모두 말하기·쓰기 유창) 미충족. 사용자 확인: 영어는 "아예 안 되는 수준".
- 처리: KAN-55 점검 완료. KAN-56~62는 Jira에 "완료" 상태로 바꾸고 각 이슈 댓글에 취소를 기록했다(워크플로에 취소 상태가 없어 KAN-63 관례를 따름). KAN-10에 중단 댓글을 남겼다. Notion 통합 일정 "맥킨지 지원 · D01~D17" 17건은 제목 앞에 `[취소]`를 붙이고 완료 체크했다. 완료 표시는 취소 종료이며, 제출 증빙이 아니다.
- 다음 행동: 비게 된 9/30~10/16을 국내 DE 공고 준비(데이터스랩 10/18·에코마케팅 10/19 마감)로 채운다. 대상 공고와 날짜별 계획은 사용자와 정해 Notion에 새로 등록한다. RAG·BigQuery 보강(`delivery-event-pipeline`)은 필요할 때 국내 공고 작업으로 다시 등록한다.
- 근거: [자격 대조](job-applications/mckinsey/requirements-map.md), [KAN-55](https://raphaelahn777.atlassian.net/browse/KAN-55) 댓글
- 이력: 2026-09-23 공고 분석과 9/30~10/16 준비 일정 수립 → 2026-09-27 KAN-55를 앞당겨 착수, 영어 미충족으로 중단.

<!-- /current:MCKINSEY -->

## Obsidian 원본

현재 상태는 이 파일, 상세 근거는 프로젝트의 작업별 문서를 직접 읽는다. C:\AleFrontier를 AleFrontier Vault로 등록하고 기존 Vault 진입 노트에 원본 링크를 연결했다. 기존 Vault 110개 Markdown은 원문·해시를 보존해 로컬 이력으로 병합했다. [대조 결과](reports/2026-09-18-status-sync/VAULT_RECONCILIATION.md) · [연결 재조회 영수증](reports/2026-09-18-status-sync/OBSIDIAN_RECEIPT.json).

## 그 밖의 활성 작업과 보류 결정

아래 일정은 이번 수정 전 기록을 보존한 것이며 외부 마감을 새로 조사한 결과가 아니다. 상세 판단은 [기존 이력](PROJECT_HISTORY_2026-09-18.md)과 각 작업 명세를 따른다.

| 작업 | 현재 상태·다음 행동 | 유지할 일정·경계 |
|---|---|---|
| N1 Monad Metropolis | 트랙(04 신뢰·정체성·AI 인프라)·문제 정의·ERC-8004 SDK 매핑 설계 완료(2026-09-18). 지갑·테스트넷·Pinata 준비는 사람 몫, 준비 확인 후 스모크 테스트(에이전트 등록+피드백 1건) 착수. 알람 9/22 09:00(`n1-monad-testnet-signup-reminder`) | 마감 10/13. 메인넷 배포·실제 MON 매수는 범위 밖 |
| N2 Hack Apertus | **정본 코드 확정(2026-09-18): N2.** 기존 A-3 중복 관리 해소 — Notion A-3 항목 5개(9/16·10/2·10/8·10/9·10/15)는 참조용으로만 남기고 갱신하지 않음. 모델 접근 방식(HF Inference Providers publicai 경로) 확정, 스모크 테스트 스크립트(`scripts/apertus_smoke_test.py`) 작성 완료. `HF_TOKEN` 발급(사람) 전까지 실행 검증 불가. **후속 일정 확정(2026-09-18 사용자 승인)**: 1차 알람 9/23 09:00(`n2-hackapertus-hftoken-reminder-0923`, 토큰 발급 — World Bank 신청과 같은 날 묶음), 9/24~25 스모크 테스트·1차 실험, 2차 알람 9/30 09:00(`n2-hackapertus-hftoken-reminder`)은 **참가 유지·포기 결정 게이트**로 역할 변경. 근거: [competitions/hack-apertus-2026/DECISION_RECORD.md](competitions/hack-apertus-2026/DECISION_RECORD.md) **2026-09-18 일정 재편성(MapleStory 포기 반영)**: 비게 된 9/29·10/5·10/6·10/7을 N2로 전환. 10/3(넥토리얼 시험)·10/4(World Bank)는 완전히 비우고, 그 자리 작업을 9/29와 10/5~10/7로 분산. 10/13(N1 마감)은 부하 최소화, **제출 권장일 10/15**. 전제: 9/23 토큰 발급·9/24~25 스모크 테스트 통과 | 공식 제작 시작 10/1, 마감 10/16 12:00 CEST(한국시간 10/16 19:00). 재편성 후에도 N3 스프린트(10/2~15)와는 계속 겹침 |
| N3 Amazon Developer | 무료 환경·D01 완료, 계정 준비 후 스킬 구조·시뮬레이터. **2026-09-18 일정 보류·압축**: 제작 D02~D14(10/3~10/15) 13일이 넥토리얼 시험·World Bank·N2 제작·N1 마감과 전부 겹쳐 **전면 보류**하고 N2 제출(10/16) 이후로 이동. N3만 외부 마감이 없는 자체 일정이라 양보. **14일 → 5일로 압축**(성공 기준 5개 항목, 계정 생성·AWS·배포 모두 범위 밖). 압축은 10/17~10/22 구간(하루 8건 수준)에 들어가기 위한 전제다. 알람 10/2 09:00(`n3-amazon-developer-signup-reminder`)은 계정 준비용이라 유지. 근거: [competitions/amazon-developer-n3-schedule-2026-09-18.md](competitions/amazon-developer-n3-schedule-2026-09-18.md) | **재개 확정: 10/17~10/22** (2026-09-18 사용자 결정, 10/18 일요일은 휴무). **새 자체 마감 10/22.** 기존 10/15 마감은 폐기. Notion 제작 D02~D14 13개 항목 날짜 이동 완료 |
| N4 Nebius × NVIDIA | 카드·예산 게이트 차단. 승인된 압축 일정 유지. 알람 10/22 09:00(`n4-nebius-card-registration-reminder`) | 10/23~27 제작, 마감 10/30 10:00 PT |
| N5 NASA Space Apps | 트랙 확정(Harmonization of MODIS and VIIRS Hot Spots, 2026-09-18). 문제 정의(대상 사용자·성공 지표·범위 밖)는 미작성 — 데이터 전체 공개(10/28) 이후 작성 예정. Notion D01(10/25)과 실제 데이터 공개일(10/28) 불일치 확인, 조정은 사람 결정 대기. 알람 10/27 09:00(`n5-nasa-spaceapps-dataset-reminder`) | 데이터 공개 및 D01 10/28, 행사 11/14~15 |
| World Bank Small AI Hackathon | 비용 게이트 통과(Hack-Nation 무료, 카드 등록 없음). **사용자 결정: 다음 주(9/21~26) 신청 예정**(2026-09-18). 신청 전 연령 18~35세 충족 여부 확인 필요. 알람 9/23 09:00(`worldbank-smallai-application-reminder`). 근거: [competitions/worldbank-small-ai-hackathon-2026/DECISION_RECORD.md](competitions/worldbank-small-ai-hackathon-2026/DECISION_RECORD.md) | 신청 마감 9/26(토), 해커톤 10/3~10/4(온라인). 실제 신청은 사람 몫. 10/3은 넥토리얼 시험과 충돌 |
| 넥토리얼 AI활용 | **탈락 확정(2026-09-26 사용자 확인).** 남은 준비 일정 D02·D04·D05·D06은 중단. 10/3 시험 일정 소멸 → World Bank 해커톤(10/3~4)과의 충돌 해소 | Notion 통합 일정의 넥토리얼 항목은 2026-09-20 일괄 삭제로 이미 휴지통 상태(재확인 2026-09-26). Jira [KAN-63](https://raphaelahn777.atlassian.net/browse/KAN-63) 생성·완료 처리, 10/3을 전제로 한 Notion 페이지 4곳(World Bank 2·N2·N3 D02)에 해소 메모 추가. Google 캘린더 쪽 일정은 사람 몫 |
| A-4 MapleStory Worlds 콘테스트 | **참가 포기 확정(2026-09-18 사용자 결정).** 비게 된 9/29·10/5·10/6·10/7은 N2 제작으로 전환했다(위 N2 항목 참고). 초안만 나왔고 실 제작 착수 전인 상태에서 마감(10/7 11:00 KST)까지 19일, 그중 실질 가용 기간은 9/19~9/30의 12일뿐이었다. 원형·설계 자산은 보존한다. 근거: [competitions/maplestory-worlds-2026/DECISION_RECORD.md](competitions/maplestory-worlds-2026/DECISION_RECORD.md) | 신규 작업 없음. Notion 항목에 제외 기록 반영. **Google 캘린더 일정·알림은 사람이 직접 삭제해야 함** |
| A-5 AI Solution Makers | **일정 제외 확정(2026-09-18 사용자 결정).** 공식 URL·마감일·참가 자격·제출물 요구사항 전부 끝내 확인되지 않아 `BLOCKED` 해제 조건을 충족하지 못했다. 지원서 초안은 재사용 가능하므로 문서는 보존. 근거: [competitions/ai-solution-makers-2026/APPLICATION_PACKAGE.md](competitions/ai-solution-makers-2026/APPLICATION_PACKAGE.md) | 신규 작업 없음. 되돌릴 조건은 사람이 공식 공고 URL을 제공하는 경우 |
| A-1 OpenCV / A-2 Wanted | A-1은 등록 마감으로 참가 제외 확정(A 일정 항목들의 운영 원칙에 명시). 산출물은 OpenProof 계열로 재사용됨. A-2는 9/17 제출 완료이며, **잔여 일정 4건(9/17·9/18·9/19×2)은 2026-09-18 사용자 결정으로 일정에서 제외**했다 — 제출로 이미 소화된 항목이라 실제 할 일이 아니었다 | 둘 다 신규 작업 없음. Wanted 접수 증빙 확인은 위 Wanted 항목의 조건을 그대로 따른다 |
| DE·QA D09~D12 | 미착수, 전체 PAUSED 유지 | D13~D90은 개별 대조 전. 10/15 미완수 목록 점검 |
| SustainableFinance (= A-6) | **참가 포기 확정(2026-09-27 사용자 결정).** 결정 전까지 KAN-3 부트캠프 자료 정리를 끝냈다([BOOTCAMP_PREP.md](competitions/sustainable-finance-live-2026/BOOTCAMP_PREP.md)). 작성한 자료는 보존한다. Notion에서 다른 대회와 섞인 항목 4개는 SustainableFinance 부분만 지웠다. 근거: [competitions/sustainable-finance-live-2026/DECISION_RECORD.md](competitions/sustainable-finance-live-2026/DECISION_RECORD.md) | 새 작업 없음. **사람 몫: Notion 전용 항목 24개와 Jira KAN-2 삭제, Google 캘린더 A·A-6 일정 삭제** |
| OpenProof·제품 02~04 | 제작·검수 기록 보존. 외부 게시 완료로 확대하지 않음 | 작업별 검증·승인 기준 적용 |
| 블로그·콘텐츠 운영 | 채널별 기존 캘린더·주 1프로젝트 원칙 유지 | 원고 제작과 발행을 각각 기록 |
| 사업 운영 | 11월 제품형 Gig 판매 테스트, 12월 B2B 아웃바운드 | 외부 게시·가격 확정은 별도 승인 |

### D-2 예산·지출 제품 포트폴리오 (2026-09-23 판정)

- 사용자 결정: B-2와 동일하게 판매 전 가치 검증을 우선한다. 기능 정확성·데이터 무결성·재계산 가능성을 먼저 입증하고 판매용 리스팅·홍보는 진행하지 않는다.
- 완료 범위: 합성 거래와 계산 정의, 대시보드 스크린샷, 새 환경 재계산 증거를 비공개 포트폴리오용으로 정리했다. Jira [KAN-50](https://raphaelahn777.atlassian.net/browse/KAN-50)은 남은 Apps Script 실행 검증과 게시 판단을 반영해 2026-09-23 미완료로 되돌렸다.
- 2026-09-23 결과: [D-2 검증 기록](specs/tasks/TASK-2026-PROJECT-D-2-PORTFOLIO.md)과 [제한된 포트폴리오 예시](portfolio/budget-expense-evidence/README.md)를 작성했다. 워크북과 예시 데이터 대조, 새 환경 재계산, 상대 링크, 저장소 표준 검증이 통과했다.
- 2026-09-23 품질 수정: 대시보드의 `Savings Rate`를 실제 계산 의미인 `Income Left`로 고치고 상품 설명·포트폴리오 화면을 맞췄다. 저축 이체는 지출에 포함되므로 전체 저축률 주장에는 사용하지 않는다.
- 2026-09-23 후속 검증: [출시 준비 기록](docs/d2-budget-tracker-release-readiness.md)에 Google Sheets 변환, 실시간 재계산·복원, 공개 후보 사전검사·새 환경 실행 결과를 남겼다. Apps Script 실제 실행과 외부 게시 승인은 남아 있다.
- 외부 게시·홍보: 별도 사람 승인 후 진행한다. 기존 판매용 워크북과 Apps Script는 공개 포트폴리오에 포함하지 않는다.
- 2026-09-23 저장소 반영: 위 문서 3개와 `products/02-budget-tracker/` 변경(`Income Left` 수정, `verify_portfolio_source.py`)을 커밋·push했다(`e9b60ee`, `282374c`). push 직전 `verify_portfolio_source.py`와 `recalculate.py --check` 재실행 모두 PASS. 저장소가 비공개라 출시 준비 기록의 비공개 Google Sheets·Apps Script 주소는 그대로 두었으며, 저장소를 공개로 바꾸기 전에는 제거해야 한다.

## 보류 사유 미기록 항목 (2026-09-18 전체 일정 점검)

Notion 통합 일정 전체를 대조해, 미완료 상태이면서 로컬·Notion 어느 쪽에도 보류 사유가 남아 있지 않은 항목을 모았다. 아래는 "사유가 없다"는 사실의 기록이며, 각 항목의 처리 방향은 사람이 정한다.

| 항목 | 상태 | 확인 필요한 것 |
|---|---|---|
| 프로젝트 D-2 (예산·지출 제품 포트폴리오, 9/18) | 9/18 점검 당시 개별 판정 없음. 9/23 사용자 결정으로 위 D-2 판정에 해소 기록 | B-2와 같은 판매 전 가치 검증 원칙 적용 |
| 노션 비교글 4편 (7/29~8/12) | 예정일이 한 달 이상 지났는데 미완료·사유 없음 | 진행할지, 일정에서 제외할지 |
| 채널별 로드맵 Day 1~4 (9/14~9/17, 4개 채널) | 미완료·사유 없음. 위 블로그 항목은 "발행 증빙"만 다루고 이 미완료 원고들은 다루지 않음 | 원고 작성 자체가 밀린 것인지, 의도적 보류인지 |
| SQL Day 3~6 (9/16~9/19) | 일정에 있으나 이 문서에 항목 자체가 없음 | 현재 진행 중인 학습인지 확인 |
| [네이버] Jira 글 업데이트 (9/17) | 미완료·사유 없음 | 진행할지, 일정에서 제외할지 |

## A 코드 체계 점검 (2026-09-18)

사용자 요청으로 Notion "프로젝트 A" 계열 39건 전체를 대조했다. 전문은
[reports/2026-09-18-a-series-audit/README.md](reports/2026-09-18-a-series-audit/README.md).

A 체계는 구식 코드가 아니다. 6개 중 **A-4·A-5·A-6은 A 코드에만 기록이 있고** N1~N5에
대응 항목이 없다. A를 통째로 폐기하면 그 셋의 기록이 사라진다.

| 구분 | 코드 |
|---|---|
| 끝났거나 참가하지 않음 | A-1 OpenCV(등록 마감으로 제외 확정), A-2 Wanted(9/17 제출 완료) |
| N 체계로 이관 완료 | A-3 Hack Apertus → N2 |
| A에만 있고 진행 중 | **A-4 MapleStory(마감 10/7 11:00 KST)**, A-6 SustainableFinance |
| 실체 미확인 | A-5 AI Solution Makers |

`프로젝트 A`(18건)는 개별 대회가 아니라 날짜별 운영 래퍼이며, 세부 작업이 MapleStory·
SustainableFinance·Hack Apertus에 분산돼 있다. 미완료 12건(9/21~10/22).

### 점검 결과 처리 (2026-09-18 사용자 결정, 전부 결정 완료)

1. **A-4 MapleStory — 참가 포기.** 초안만 있고 실 제작 착수 전이라 19일 내 완주 불가로 판단. 원형·설계 자산은 보존.
2. **A-5 AI Solution Makers — 일정 제외.** 실체가 끝내 확인되지 않음.
3. **A-2 Wanted 잔여 4건 — 일정 제외.** 9/17 제출로 이미 소화된 항목.
4. **N 코드 부여 안 함.** 메이플 참가 포기로 A-4는 불필요해졌고, A-6 SustainableFinance는 이미 이름으로 관리 중이라 코드만 늘어난다.
5. **남은 사람 몫:** A 계열은 Google 캘린더 동기화 일정이라 Notion 본문에 제외를 적어도 캘린더 일정·알림은 남는다. 아래 날짜의 캘린더 항목을 직접 지워야 한다 — 9/26(A-4·A-5), 9/29·10/5·10/6·10/7(메이플), 9/19(원티드).

이로써 A 체계에서 진행 중인 항목은 **A-6 SustainableFinance 하나만** 남는다. 나머지는 종료·포기·제외·N2 이관으로 모두 정리됐다.

**2026-09-27 추가:** A-6도 참가를 포기해, 진행 중인 A 항목은 이제 없다.

## 일정 총량 경고 (2026-09-18)

N3 충돌을 정리하며 10/17~11/13의 28일을 대조한 결과, **하루 미완료 항목이 4건 미만인 날이
사흘뿐**이었다. 하루 9~16건인 날이 이어진다.

| 구간 | 하루 평균 | 주요 점유 |
|---|---|---|
| 10/17~10/22 | 8건 | SustainableFinance 해커톤, Galuxium Nexus V2 |
| 10/23~10/27 | 12건 | N4 Nebius 제작 |
| 10/28~11/10 | 9건 | N5 NASA 제작 |
| 11/11~11/13 | 4건 | 대회 제작 없음 (N5 행사 11/14~15) |

이건 일정 재배치로 풀 수 있는 문제가 아니라 **계획 총량이 감당 가능한 양을 넘는지**의
문제다. 감축 후보를 정리했다 — 전문은
[reports/2026-09-18-schedule-load/README.md](reports/2026-09-18-schedule-load/README.md).
**아직 아무것도 변경하지 않았다. 무엇을 뺄지는 사람이 정한다.**

| 후보 | 건수 | 결정 |
|---|---|---|
| 1. 프로젝트 C계열 판매 채널 리스팅 (크몽·Gumroad·오투잡 각 13개) | 36 | **제외 확정(2026-09-18).** B-2의 "판매 자산 준비보다 가치 검증 우선" 원칙을 같은 성격의 리스팅 39개에도 일관되게 적용 |
| 2. DE·QA D40~D67 | 28 | **제외 확정(2026-09-18).** 전체 PAUSED·D09~D12 미착수인데 10/17부터 D40이 시작하는 실행 불가능한 배치. 학습 중단이 아니라 **10/16 재개 점검 후 D09부터 재작성**. **그 자리는 블로그스팟 영문 52주 로드맵 W5~W9로 대체**(아래 참고) |
| 3. 학습·블로그 B변형 | 24 | 이번 결정에서 제외하지 않음. 채널 전략 판단 필요 |
| 4. 프로젝트 G · Galuxium Nexus V2 | 11 (전체 28) | 이번 결정에서 제외하지 않음. **정체 미확인** — 이 문서에 항목이 없는데 9/30 개발 1일차 시작 예정. 메이플과 같은 유형의 누락이라 감축보다 확인이 먼저 |

**1·2 제외로 64건이 줄어 254건 → 190건이 됐고, 이어서 DE·QA 자리를 블로그스팟 영문
로드맵 56건으로 대체해 246건(하루 8.8)이 됐다.** 결정 기록:
[reports/2026-09-18-schedule-load/DECISION.md](reports/2026-09-18-schedule-load/DECISION.md)

### DE·QA 자리 대체 — 블로그스팟 영문 52주 로드맵 (2026-09-18 사용자 결정)

기준 문서 [docs/annual-content-roadmap.md](docs/annual-content-roadmap.md). 10/17~11/13
구간에 **W5 Day6 ~ W9 Day5**를 배치했다 — W5 SQL 코호트 리텐션, W6 Pandas EDA, W7 Plotly
대시보드, W8 Streamlit 자동 정제 리포트, W9 A/B 테스트 통계 검정.

단위는 **하루 2건**(1편 오전 진행 상황 + 2편 오후 심화 노트)으로, 로드맵의 "하루 2편"
원칙을 일정에 1:1 반영했다. **Notion 항목 56건 생성 완료**(`콘텐츠 축` = 블로그 스팟(영문)
- 데이터 엔지니어).

**총량은 감축이 아니라 교체다.** DE·QA 28건을 빼고 56건을 넣어 순증 28건이며, 사용자가
이를 알고 선택했다. 실행 불가능한 배치를 실제로 굴러가는 트랙으로 바꾸는 것이 목적이고,
순수 감축분은 C계열 36건이다.

**전제:** W5가 10/17에 D6 단계이려면 W1~W4가 그 전에 끝나야 한다. 2026-09-18 기준 W1은
Day3 수준이었고 사용자가 작성 중임을 확인했다. **W1~W4가 밀리면 이 56건의 주차 배정을
다시 맞춰야 한다.**

**2026-09-19 추가:** W1~W4(9/14~10/11) 56건과 W5 Day1~Day5(10/12~10/16) 10건을 Notion에
생성했다. 52주 트랙의 Notion 항목은 현재 **122건**이며, **2026-09-14~11-13의 61일이
빠짐없이 하루 2건으로 채워졌다.**

**W9 Day6~7은 N5 NASA 행사(11/14~15)를 피해 11/16~17로 이동**했다(사용자 결정, 로드맵
원칙 4 적용 — 순서 유지·완료 시점만 늦춤). **W9 실질 마감 11/15 → 11/17.** 이로써 Notion
항목은 **126건**, 9/14~11/17 구간이 채워졌다.

**2026-09-21 확인 — Notion 항목 126건 전부 삭제됨, 복원하지 않음(사용자 결정).** 2026-09-20
20:55~20:56 KST에 일괄 휴지통 이동됐다(항목 ID 직접 fetch 시 `deleted`, DB 조회 0건). 같은
시각대(20:46)에 90일 DE·QA 일일 일정도 삭제됐다. 이 PC의 Claude·Codex 세션 기록에는 삭제
호출이 없어 삭제 경로는 미상이다. 사용자가 되살릴 필요 없다고 답했으므로 **현재 이 트랙의
Notion 일일 항목은 0건이며, 일정 기준은 `docs/annual-content-roadmap.md` 로컬 문서뿐이다.**
Notion에 다시 만들지는 사람이 정한다.

**미해결:** 로드맵상 W10은 11/16 시작(마감 11/22)이라 그대로 두면 11/16~17이 하루 4편이
된다. W10 일정 생성 시 이틀을 밀지 겹칠지 사람이 정한다. W10 이후는 미생성이며, 로드맵상
각 주 스펙은 시작 전주에 확정하는 구조다.

**진도:** 원고는 W1 Day2·Day3 4편만 있다(9/17 작성). 일정상 W1은 Day6이다. 발행 완료는
게시 URL 확인 후에만 체크한다.

- C계열 되돌릴 조건: 가치 검증 후 판매 착수 결정 시 재개. 그때는 세 채널 동시 등록 대신 한 채널에서 반응을 확인하고 복제하는 순서를 검토한다. 이미 만들어진 리스팅 자료는 보존한다.
- DE·QA 재작성 조건: 10/16 재개 점검에서 U01·U02 결정 후 D09부터 순서대로 다시 배치. 같은 문제가 D68(11/14) 이후에도 이어지므로 그때 뒤쪽 전체를 함께 정리한다.
- **남은 사람 몫:** 64건 모두 Google 캘린더 동기화 일정이라 캘린더 쪽 일정·알림은 그대로다. C계열은 10/26~11/7(일요일 제외 매일 3건), DE·QA는 10/17~11/13(매일 1건)을 직접 지워야 한다.

## 해소된 항목

- **프로젝트 A-3 (Hack Apertus) 중복 관리** — 2026-09-18 사용자 결정으로 **정본을 N2로 확정**해 해소. A 코드 체계에는 이미 끝났거나 참가하지 않은 대회가 섞여 있어, 진행 중인 대회는 N1~N5로 통합 관리한다. Notion A-3 항목 5개에 이관 안내 반영, 로컬 결정 기록 제목도 `(A-3)` → `(N2)`로 변경. 근거: [competitions/hack-apertus-2026/DECISION_RECORD.md](competitions/hack-apertus-2026/DECISION_RECORD.md)
- 남은 것: A-3 항목은 Google 캘린더 동기화 일정이라 캘린더 쪽 제목은 그대로다. 정리 여부는 사람이 정한다.

## 다음 점검

1. 접수·발행은 영수증 또는 게시 URL을 확인할 때만 현재 판정을 바꾼다.
2. **9/26까지 World Bank 해커톤 참가 여부를 결정한다**(연령 요건. 10/3 넥토리얼 충돌은 2026-09-26 탈락으로 해소). 신청은 무료·의무 참가 조항이 없어 "신청 후 추후 불참"도 가능.
3. 10/15 이후 B-2, 10/16 D05·D06 대조 및 U01·U02 재개 결정을 진행한다.
4. 변경은 원본 수정 → 사건 기록 → 검증 → 현황 갱신 → Notion 반영·재조회 → Git 보존 순서로 한다.

## PC 세션 기록 (2026-09-19, 2026-09-26 노트북 동기화 때 병합 — 위 판정과 중복·충돌 여부 확인 필요)

### 미완 일정 전수 점검 — N1·World Bank 완료 처리, 나머지 72건은 판단 보류 (2026-09-19)

N2·N4에 이어 통합 일정 DB 전체에서 "완료=NO && 날짜 <= 2026-09-19" 조건으로 조회한 결과
**76건**이 미완으로 남아 있었다. 근거 없이 일괄 체크하면 9/18에 한 번 있었던 "잘못된 YES"를
대량 재생산하므로, 이 세션 맥락에서 근거를 직접 확인할 수 있는 해커톤 "시작" 항목만 처리했다.

### 완료 처리한 2건

**Project N1 — Monad Metropolis · 프로젝트 시작 (9/16) → 완료 YES**
완료 기준("트랙·문제 정의와 테스트넷 환경을 바로 시작한다") 산출물이 모두 나왔다 — 비용 게이트
통과(참가 무료, 파우셋 0.5 MON 무료, 메인넷 배포 불필요), Track 04 확정, 문제 정의 확정
(증거 JSON → ERC-8004 Identity + Reputation Registry), agent0 SDK의 Monad 테스트넷
(chainId 10143) 지원 확인 + `Evidence` → `giveFeedback()` 매핑 설계 완료.
**새 업무를 만들지 않은 이유**: 트랙·문제 확정은 9/22 제작 D01로도 관리되며 그쪽은 이미
완료 YES 상태였고, 남은 사람 액션(해커톤 가입, EVM 지갑·테스트넷 연결·파우셋 수령, Pinata JWT)은
9/23 제작 D02(무료 개발 환경)에 자리가 있다.

**World Bank Small AI Hackathon — 준비 시작 (9/19) → 완료 YES + 9/23 신규 업무 생성**
비용 게이트 통과(Hack-Nation, 참가비 없음, 수상 시 여행비 주최 측 부담), 자격 게이트 조사 완료,
일정 전수 확인, 10/3 넥토리얼 역량평가와의 충돌 발견·기록, 사용자 결정(9/21~26 신청) 완료.
**새 업무 생성**: N1과 달리 실제 신청을 담을 페이지가 DB에 없어 신설했다 —
"World Bank Small AI Hackathon · 참가 신청 (마감 9/26)"(9/23, 유형 `해커톤 준비`).
연령 18~35세 확인이 신청 전 선행 조건이며, 미충족이면 참가 자체가 불가능하다.
9/23에 N2 HF_TOKEN 업무와 같은 날이라 양쪽 페이지에 상호 링크를 걸어 묶어 처리하도록 했다.

### 판단 보류 — 나머지 72건

블로그 발행(SQL Day 3~6, 노션/Jira 업데이트 글, 블로그스팟EN W1 D2~D6), 90일 DE·QA D09~D12,
넥토리얼 AI활용 D02·D04~D08, 데이터포트폴리오 3종, 로드맵 Day 1~4, "종일" 프로젝트 항목 등.
이것들은 **실제 수행 여부를 세션에서 확인할 수 없다** — 발행됐는지, 문제를 풀었는지는 사람만 안다.
일괄 체크는 하지 않고 사용자 판단을 받기로 했다.

### 함께 발견한 것

`[중복 - 삭제 예정] NASA Space Apps Challenge 2026 — 준비 시작`(10/31)이 제목에 삭제 예정으로
표시된 채 남아 있다. 정리 대상.

### Project N4 — Nebius × NVIDIA — 9/16 비용 게이트 업무 완료 처리 (2026-09-19)

같은 세션에서 N4 "프로젝트 시작"(9/16, 오늘 목표: 비용 게이트) 페이지도 완료 처리했다.

N2와 달리 **새 업무를 만들지 않았다** — 남은 실행 항목(실제 카드 등록, 최소 모델 호출)이
이미 10-23 D01·D02 페이지에 배정돼 있고, 두 페이지 본문도 09/18 카드 등록 결정에 맞게
수정된 상태이기 때문이다. 새로 만들면 중복 추적이 된다.

**완료 근거**: 비용 게이트의 산출물(= 게이트의 답)이 전부 나왔다.
- Nebius 가입에 카드 등록 필수, 등록 즉시 \$25 실제 청구 — 결제 차단 상태 조사 완료.
- 카드 없이 우회할 경로 없음(NVIDIA 모델을 무료로 써도 "Nebius 인프라에서 실행" 요건 때문에
  대체 불가) — 근거와 선택지 3가지는
  `competitions/nebius-nvidia-hackathon-2026/DECISION_RECORD.md`.
- 사람 결정 완료(09/18): "소액 감수하고 카드 등록", 등록 시점 2026-10-23 이전.
- 14일 제작 일정을 등록~마감 사이 5일 + 버퍼 3일로 압축 확정, D01~D14 반영 완료.

**완료 기준 정정**: 원문은 "무료 한도 내 최소 모델 호출을 준비한다"였으나 무료 한도 경로 자체가
없음이 확인됐다. 전제가 무효화됐으므로 "게이트의 답이 확정된 것"을 완료 기준으로 삼았다.
같은 정정 문구를 Notion 페이지에도 남겼다.

**남은 리스크**: Day2~5(10/24~27)가 하루 3항목이라 여유가 거의 없다. 지연되면 버퍼 3일
(10/28~29 + 30일 오전)부터 소진된다. 제출 마감 2026-10-30 10:00 PT.

### Project N2 — Hack Apertus — 9/16 시작 업무 완료 처리 + 9/23 토큰 업무 분리 (2026-09-19)

Notion "Project N2 — Hack Apertus · 프로젝트 시작"(9/16) 페이지의 완료 처리 가능 여부를
점검했다. 원래 완료 기준("공개 데이터·라이선스·평가 환경을 준비한다") 기준으로는 체크리스트
8개 중 4개가 미완이었고, 미완 4개가 전부 `HF_TOKEN` 하나에 막혀 있었다 — 토큰 발급은
Hugging Face 로그인이 필요해 사람이 직접 해야 하는 작업이라 세션에서 진행이 불가능하다.

**사용자 결정**: 토큰에 의존하는 항목을 별도 업무로 떼어내고, 이 페이지는 사전 연구 범위까지로
완료 기준을 좁혀 완료 처리한다.

- **9/16 페이지 → 완료 YES.** 완료 기준에 범위 조정 문구를 덧붙이고, 체크리스트의 미완 4개
  자리에는 새 페이지 링크를 남겨 추적이 끊기지 않게 했다. 9/18 "완료 상태 정정"(YES→NO) 절은
  "완료 상태 이력"으로 바꿔 9/18 정정 → 9/19 완료의 경위를 함께 남겼다.
- **9/23 신규 페이지 생성** — "Project N2 — Hack Apertus · HF_TOKEN 발급 + 스모크 테스트"
  (통합 일정 DB, 날짜 2026-09-23, 유형 `해커톤 · N2 · 준비`, 완료 NO).
  이관 항목: HF 계정 생성 + Read 토큰 발급(사람), `HF_TOKEN` 환경변수 설정,
  `scripts/apertus_smoke_test.py` 실행 검증, 합성 샘플 1차 실험(9/24~25),
  대회 심사 기준 공개 여부 확인. 알람 ID 두 개(`n2-hackapertus-hftoken-reminder-0923`,
  `n2-hackapertus-hftoken-reminder`)와 "9/30 게이트에서 토큰 없으면 10/1~10/16 제작 일정
  미실행" 조건도 함께 기록했다.

**변하지 않은 것**: 9/30 결정 게이트, 10/1 공식 제작 착수, 10/15 제출 권장일, 10/16 12:00 CEST
마감 일정은 그대로다. 완료 처리는 페이지 범위 정리이지 준비가 끝났다는 뜻이 아니다.
로컬 원본은 `competitions/hack-apertus-2026/DECISION_RECORD.md`.

**미해결(이전과 동일)**: 같은 대회가 A-3 코드로도 관리되고 있고, 어느 쪽을 정본으로 둘지는
아직 정해지지 않았다.

### Project N3 — Amazon Developer 해커톤 — 무료 환경 검증 완료 (2026-09-17)

[동기화 절차](docs/status-sync-contract.md) · [작업 이벤트](docs/obsidian-updates/WORK_EVENT_LOG.md) · [이번 대조 근거](reports/2026-09-18-status-sync/README.md)

> 2026-09-23 저장소 동기화: 로컬에 쌓여 있던 변경(이전 세션 커밋 14개 포함)을 모두 커밋해 `origin/main`에 push했다(`e3d6596`까지). 이 시점 작업 폴더의 미커밋 변경은 0개였다.

<!-- current:B2 -->

### 21:14 자동 동기화 보류

- pull 성공, 필수 harness/verify 모두 종료 0(Python 293+18+1, JS 32, 수식 132).
- 업로드 직전 해시 재확인에서 `L_AshCity.umap` 및 `evidence/update.json`이 검토 중 다시 변경됨. 다른 작업의 진행 중 변경으로 판단하여 이번 commit·push 보류. 다음 주기에 안정성 및 최신 파일 검증부터 확인.
- 검토 목록: `.test-tmp/hourly-sync-20260928/review-2114.json`. 검증 로그: `.test-tmp/hourly-sync-20260928/verify-2114.log`. 명시적 staging 목록은 안정성 실패로 생성되지 않았고 staging/commit/push도 수행되지 않음.

### 23:15 자동 동기화 점검

- pull 성공(원격 최신), harness_check 및 verify 종료 0. clinical-quality-pipeline pytest 39건 통과. 검증 로그: `.test-tmp/hourly-sync-20260928/verify-2315.log`, `clinical-2315.log`.
- 진행 중: GX 적재 후 감사 변경 외에 검사 도중 Embulk 설정·Docker 증거·비교 스크립트가 추가/변경됨. `embulk/hospital_A.yml`, `embulk/hospital_B.yml` 해시 변경 및 `embulk_compare.py` 신규 생성을 확인.
- 이번 commit·push는 보류. 테스트 통과는 실행 시점의 결과이며 계속 수정 중인 최종 변경 전체의 완료 선언이 아님. 다음 주기에 파일 안정성·최신 검증을 재확인. 기존 포트폴리오 원본/임시 산출물 제외 유지.

## 컨트롤나인 [시스템 기획] 지원 준비 (2026-10-05)
- 공고: ctrl9.career.greetinghr.com/ko/o/231553, 마감 10/31 23:59, 시스템 기획 경력 3년↑(우대 5년). 핵심 업무는 성장·재화·보상·상점 설계.
- 적합도: 낮음~중간 아래. 성찬님 확인: 재화·보상·성장 수치 테이블 실무 경험 없음, 라이브·운영 개선 경험 없음. 결정: **Dough to Journey 제외**, 가상 데이터 사례를 새로 만들어 지원하는 방향(2번) 선택.
- 산출(`OneDrive/바탕 화면/입사 지원/2026_10/[컨트롤나인] 시스템 기획/`): 포트폴리오 `안성찬_포트폴리오_컨트롤나인.pptx` 9장 + `pdf/` PDF. 디나미스원 에피드양식 덱 재사용 + 신규 3·4장(성장 비용식·하루 수급·도달 일수 시뮬레이션·상점 보정, 전부 개인 제작 가상 모델·AI 보조 표기). 수치 근거 `src/econ.py`(Lv50 82일, 재료 드랍 −33% 시 114일→상점 104일). 빌드 `src/build_ctrl9.py`.
- 서류 합본 완성: `안성찬_이력서_경력기술서_자기소개서_컨트롤나인.docx`+`pdf/…pdf`(4쪽: 이력서 1·경력기술서 2·자소서 1, Word 렌더 확인). 시스템 트랙 버전, 에피드본 기반에서 Dough to Journey 제거. 사망 규칙·스킬 404 분류는 직접, 전투 공식은 참여로 표기. 성장·재화·보상·라이브는 실무 경력 아님을 경력기술서 5번에 1회 명시. 생성 `src/build_docs.py`. 제출은 성찬님이 직접(공고 마감 10/31, 포트폴리오 7번 가상 수치의 원작 유사성은 성찬님 확인 필요).

### 자동 동기화 점검 (2026-11-07)

- 변경은 `docs/obsidian-updates/WORK_EVENT_LOG.md`(직전 주기 VERIFIED/UPLOADED 기록 24줄)뿐. harness_check·verify 종료 0 (Python 294+18+1 통과).

### 자동 동기화 점검 (2026-11-07 21:30)

- Unity 연습 프로젝트(`Practice_Blog/Unity_Unreal_Practice/Unity_Practice/Assets`)에서 `Prefab/` 폴더가 `Prefabs/`로 이름 변경됨(Pedestal.prefab 이동, .meta 포함). Materials(M_Floor, M_Item) 신규 추가.

### 자동 동기화 점검 (2026-11-08 00:08)

- Unity 연습 프로젝트: 신규 씬 `Showroom_Final.unity`(+.meta) 추가, 기존 `CompositionLab.unity`에 오브젝트 약 114줄 추가(쇼룸 구성 작업). 그 외 변경은 `WORK_EVENT_LOG.md`의 직전 UPLOADED 기록뿐.

### 자동 동기화 점검 (2026-11-08 01:12)

- 변경은 `docs/obsidian-updates/WORK_EVENT_LOG.md`의 직전 주기 UPLOADED 기록(4줄)뿐. 그 외 신규 작업 변경 없음.

### 자동 동기화 점검 (2026-11-08 16:13)

- 변경은 `docs/obsidian-updates/WORK_EVENT_LOG.md`뿐(15:42 Automation 24 사업기회 리서치의 VERIFY_FAILED/MODIFIED 기록 15줄: Kill Switch 상태 10초 내 미응답으로 리서치 중단). 그 외 신규 작업 변경 없음.

### 자동 동기화 점검 (2026-11-08 17:21)

- 변경은 `docs/obsidian-updates/WORK_EVENT_LOG.md`의 직전 주기(16:40 커밋) UPLOADED 기록(4줄)뿐. 그 외 신규 작업 변경 없음.

### 자동 동기화 점검 (2026-11-08 21:09)

- 변경은 `docs/obsidian-updates/WORK_EVENT_LOG.md`뿐(19:46 Automation 24 사업기회 리서치의 VERIFY_FAILED/MODIFIED 기록 8줄: Kill Switch 상태 10초 내 미응답으로 리서치 중단). 그 외 신규 작업 변경 없음.

### 자동 동기화 점검 (2026-11-08 23:12)

- 변경은 `docs/obsidian-updates/WORK_EVENT_LOG.md`의 직전 주기(21:36 커밋) UPLOADED 기록(4줄)뿐. 그 외 신규 작업 변경 없음.

### 자동 동기화 점검 (2026-11-09 11:15)

- 변경은 `docs/obsidian-updates/WORK_EVENT_LOG.md`뿐(23:39 직전 주기 UPLOADED, 23:51 Automation 24 리서치 VERIFY_FAILED/MODIFIED, 11-09 11:01~11:04 weekly-data-portfolio 기록: harness 통과·verify.ps1 Python 단계 60초 정체로 중단 기록 및 Notion 날짜 페이지 생성). 그 외 신규 작업 변경 없음.
