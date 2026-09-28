# Ash City 구현·검증 인계

2026-09-28. 사용자 승인으로 기존 맵을 수정했다. 이번 결과는 플레이 가능한 공간 블록아웃이며 완성 게임 또는 완성 아트가 아니다.

## 저장된 결과

- 프로젝트: `../AshCity/AshCity.uproject`, 맵 `/Game/AshCity/Maps/L_AshCity`.
- 수정 전 백업: `../backups/pre_territory_20260928_193757`.
- 현재 173개 HISM 그룹 / 55,920개 인스턴스. 서/동 각 10개 SITE 태그 액터, 산업 지대 정면·우회 접근로, 중앙 PlayerStart [0, -950, 1.5]m, 밝기 확인용 조명.
- 거점별 좌표·규칙은 `territory_plan.json` / `DESIGN.md` 참조. 외곽 조건 관문 3곳씩은 구체화 제안이며 최종 게임 시스템 조건으로 확정하지 않았다.
- 튜토리얼 보호, 진영 선택, 점령·재탈환, 접속 인원 조건, 고속도로 소유권은 설계만 기록했다. 전투 AI·마법·탈것·트램·온라인 동기화·100시간 콘텐츠는 미구현.

## 실제 실행 근거

|검사|결과|파일|
|---|---|---|
|저장 맵 재로드, 기존 경로 캡슐 검사|5,783건 PASS / 막힘·바닥 누락 0|`../evidence/collision_reload.json`|
|외곽 차단|468건 PASS|동일 파일|
|신규 접근로, 20개 거점 좌표|1,578건 PASS / 막힘·바닥 누락 0|`territory_collision.json`|
|실제 PIE 캐릭터 보행|13/13 PASS, 각 8초, 33m 초과 이동·접지 유지|`runtime_walk.json`|
|실제 UE 카메라 렌더|7장 저장|`engine_review.json`, `engine_views/`|

`runtime_walk.json`의 구형 scope 설명은 기존 11개 표본만 설명하지만 samples에는 양쪽 관문 2개를 더한 13개가 기록되어 있다. 보행은 표본 검사이며 모든 골목·거점·전체 경로 완주를 검증하지 않았다. 캡슐 검사는 45cm 단차 여유를 사용한다. 화면은 생성 이미지가 아닌 UE SceneCapture2D와 PIE 캡처다.

## 수정과 재실행 주의

생성 후 주요 도로의 신규 덮개 7개와 신규 경로의 낮은 구조물 12개를 제거하고, 시작점의 릴레이 충돌을 피하도록 조정했다. `final_review.py`로 맵 저장·재로드·렌더·PIE 검증을 수행했고 `editor_final.log`에 기록했다. 해당 스크립트는 맵 조명과 시작점을 저장하므로 읽기 전용 검사가 아니다.

`prepare_unreal.py`는 이전 배치를 기반으로 한 최초 변환용이다. 현재 layout에 다시 적용하지 않는다. `implementation_manifest.json`의 최초 생성 수보다 collision_reload의 최종 저장 수가 현재 상태를 나타낸다. `verify_design.py`의 원본 불변 검사는 승인 전 제안용으로, 승인 후 맵 변경 상태에는 적용하지 않는다.

## 포트폴리오와 검증 제한

`../../ash_city_portfolio_20260928/final/`의 검수본 PPTX/PDF가 전달 대상이다. 기존 14장 중 Ash City 1장을 5장으로 보강해 총 18장이다. 기존 입사지원 원본은 보존했다. 설계자 결정과 AI 생성·구현 보조, 실행 결과와 장기 설계를 구분했다.

`scripts/harness_check.ps1` PASS. `scripts/verify.ps1`은 기존 데이터 클렌징 상품 delivery ZIP의 data_cleaning_toolkit.xlsx가 최신 워크북과 달라 FAIL. 이 작업에서 제품 배포물을 변경하지 않았으며 저장소 전체 완료 판정은 보류한다. 로그: `../../ash_city_portfolio_20260928/build/harness.log`, `repository_verify.log`.
