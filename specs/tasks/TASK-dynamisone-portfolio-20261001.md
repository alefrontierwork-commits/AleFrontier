# TASK: 디나미스원 시스템·콘텐츠 기획 포트폴리오

## Goal

디나미스원 시스템/컨텐츠 기획자 공고에 맞춘 9장 포트폴리오 초안을 만든다.

## Scope

- In scope: HUD 기획안, 확인된 거상M 데이터 작업 범위, 합성 데이터 기반 개인 육성 시스템 제안.
- Out of scope: 지원서 제출, 원본 사내 회의자료·로드맵·상용 데이터 공개.

## Inputs and evidence

- GameJob GI_No=284934의 직무·자격요건.
- `E:\포트폴리오\기획 문서\거상M_필드 HUD 개선_1안3.pptx`의 작성자·문서 내용.
- `PROJECT_STATUS.md`에 기록된 거상M JSON·테이블·Unity 작업 범위.

## Acceptance criteria

- [x] 9장 편집 가능한 PPTX와 PDF를 만든다.
- [x] 직접 작성·참여·개인 제안을 구분한다.
- [x] 사내 BM·로드맵 원본과 비공개 수치를 싣지 않는다.
- [x] 슬라이드 구조·문구·렌더를 검사한다.
- [x] `scripts/harness_check.ps1` 다음 `scripts/verify.ps1`을 실행한다.

## Risk and authority

- Risk level: MEDIUM
- External action required: NO. 사용자가 로컬 PPTX·PDF만 사용하도록 선택함.
- Sensitive-data handling: 원본은 로컬에서만 읽고 공개용 슬라이드는 비식별 재구성한다.

## Completion record

- Files changed: `build.py`, 9장 PPTX/PDF, 이 작업 명세, 이벤트 로그.
- Verification command and result: `scripts/harness_check.ps1` 종료 0. 첫 `scripts/verify.ps1`은 임시 Git clone 5건 오류(288 통과)로 종료 1; 동일 명령을 샌드박스 밖에서 재실행해 종료 0(Python 293+18+1, JS 32, 수식 132).
- Evidence produced: PPTX 9장·PDF 9쪽 검사, 작성 범위·제안 표시 검사, 전체 PDF 렌더 시각 확인.
- Remaining risks: HUD는 기획안이며 실제 구현·출시 여부 미확인. 지원 제출 전 본인 기여·공개 가능 범위 최종 확인 필요.
- Confidence: MEDIUM

## 양식 적용 개정 (2026-10-01)

- 사용자 제공 `안성찬_포트폴리오_에피드게임즈.pptx`의 본문 시각 규칙(짙은 배경, Malgun Gothic, 민트·주황 강조, 상단 섹션명·하단 표기, 가로 행·원형 흐름)을 참고했다.
- 1번 표지는 원본의 이미지 배경·대형 문구 구성을 사용하지 않고, 좌측 제목과 우측 세 사례 목차로 새로 구성했다.
- 새 산출: `outputs/dynamisone_portfolio_20261001/안성찬_포트폴리오_디나미스원_에피드양식.pptx`와 동명 PDF. 원본 에피드게임즈 파일과 이전 디나미스원 검토본은 수정하지 않았다.
- 실무 사례와 개인 제안의 사실 범위는 이전 검토본을 유지했다. 에피드게임즈 파일의 사례 문구·이미지·Dough to Journey 내용은 옮기지 않았다.
- 개정판 검증: PPTX 9장·PDF 9쪽, 편집 가능한 텍스트 요소, 독립 표지, 작성 범위 표시와 제외 내용 검사 통과. PDF 전장 렌더를 확인했다. 저장소 필수 검증 결과는 작업 이벤트 로그 참조.

## 2026-10-01 자동 동기화 파일 확인

- 현재 로컬에는 안성찬_포트폴리오_디나미스원_에피드양식.pdf와 안성찬_포트폴리오_4.pptx가 있다. 위에 기록된 안성찬_포트폴리오_디나미스원_에피드양식.pptx 경로에는 현재 파일이 없다. 두 현재 파일의 내용 일치나 최종본 여부는 이번 동기화에서 검증하지 않았다.
- 사용자의 로컬 PPTX·PDF 사용 결정을 따라 포트폴리오 본문과 제작 스크립트는 Git 업로드에서 보류한다. 작업 명세와 비민감 진행 기록만 동기화 대상으로 검토한다.
