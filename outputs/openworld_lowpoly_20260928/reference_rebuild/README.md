# Ash City 조감도 기준 저폴리곤 재구성

사용자 제공 콘셉트 6장의 공간 관계를 실제 UE 5.7 L_AshCity에 옮긴 블록아웃입니다. `comparison.html`에서 원본과 새 엔진 화면을 확인합니다. 실제 화면은 `engine_views/`의 8개 PNG입니다.

## 반영 범위

분리된 주거지 덩어리를 연속 저층 시가지로 변경하고, 중앙 고층 폐허·양쪽 창고·남북 황무지의 관계를 재구성했습니다. 남북 끝으로 좁아지는 해안, 절벽 경계, 분화구 형태의 수면 표식과 8자 고속도로를 반영했습니다. 20개 거점의 좌표와 식별 정보를 유지합니다.

아직 건물과 지형은 단순 기하이며 도로 격자, 평평한 지면, 원본과 다른 밀도·비율이 남아 있습니다. 분화구는 실제 지형을 파낸 구멍이 아니라 테두리와 수면으로 표현했습니다. 카메라가 원본과 정확히 일치하지 않습니다. 완성 아트나 1:1 재현으로 해석하지 않습니다.

## 실제 검증

- `../evidence/collision_reload.json`: PASS, 142묶음·35,556인스턴스, 5,783 경로 sweep, 차단/바닥 누락 0, 변경 해안 242 ray.
- `territory_collision.json`, `engine_review.json`: PASS, 20거점, 산업 접근 1,578 sweep, 차단/바닥 누락 0, 실제 카메라 렌더 7장.
- `runtime_walk.json`: PASS, 실제 PIE 13개 표본(각 8초). 기존 scope 문자열의 11개 설명보다 samples 배열의 실제 13개 결과를 기준으로 합니다. 별도 Walking.png 포함 총 8장입니다.
- `harness.log`: harness_check PASS.
- `verify_escalated.log`: verify PASS, Python 293+18+1, JS 32, 수식 132. 초기 sandbox fixture 오류는 `verify.log`에 보존했습니다.

전체 맵 도보 완주·전투·온라인 동기화·성능 전수 검사는 수행하지 않았습니다. 점령과 재탈환, 탈것 및 트램은 미구현입니다.

## 파일과 복구

- 프로젝트: `../AshCity/AshCity.uproject`, 맵 `/Game/AshCity/Maps/L_AshCity`.
- 이전 맵/manifest: `../backups/pre_reference_20260928_203959/`.
- `rebuild.py` → `refine.py`는 이번 마이그레이션 기록입니다. 멱등성이 보장되지 않아 현재 layout에 반복 실행하지 않습니다.
- 변경된 해안 검사에는 `verify_coast.py`를 사용합니다. 예전 `../verify_unreal.py`의 사각 경계 검사는 현재 해안에 맞지 않습니다.
- `apply_review.py`는 저장·새 해안 검사·카메라 촬영·PIE 보행을 연결합니다. 캡처 로그는 `editor_refined.log`입니다.
- 최종 PPT: `../../ash_city_portfolio_20260928/final/안성찬_AshCity_조감도와UE재구성_포트폴리오.pptx`(16장). 제공 콘셉트와 실제 UE 화면을 구분했습니다.
