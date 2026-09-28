# Ash City — 연결형 로우폴리 월드 초안

## 현재 상태

UE 5.7 프로젝트와 단일 맵을 저장했고, 별도 재열기·충돌 검사·11개 지점 실제 캐릭터 보행이 통과했습니다. 로우폴리 연결 구조 초안이며, 저장소 전체 검증은 기존 제품 ZIP 불일치로 막혀 있어 전체 작업의 최종 완료 판정은 보류입니다.

- 프로젝트: `AshCity/AshCity.uproject`
- 맵: `/Game/AshCity/Maps/L_AshCity`
- 한 월드에 북쪽 황무지, 북서쪽 빈민가, 서쪽 산업 지대, 남쪽 황무지, 동쪽 산업 지대, 북동쪽 빈민가, 중앙 부촌 폐허를 배치했습니다.
- 12,000 × 12,000 m 플레이 필드, 기준 보행 속도 500 cm/s, 캐릭터 충돌 캡슐 높이 200 cm입니다.
- 약 31.48 km 길이의 8자 순환 고속도로와 지역별 접근로, 동서·남북 도로가 있습니다. 중심 교차부는 약 16 m의 고저차를 두었습니다.
- 67,734개 기본 도형 인스턴스를 63개 HISM 묶음으로 구성했습니다. 개별 인스턴스는 언리얼 Details의 Instances에서 편집하거나 생성 소스에서 변경할 수 있습니다.
- 중앙은 골조·파손 층판·광장 흔적, 외곽은 작은 주택·덧댄 지붕·골목, 산업 지대는 창고·하역장으로 표현했습니다.
- 경계에는 연속된 높은 옹벽과 절벽 외형, 외부 수로, 댐·산맥·발전소·폐기물 시설을 배치했습니다. 외곽 ray 468건에서 차단을 확인했습니다. 모든 점프·등반 가능성의 전수 검사는 아닙니다.

## 로딩 방식

이번 저폴리 블록아웃은 지역별 맵 전환 없이 하나의 persistent level 전체가 상주합니다. 지역 전환용 OpenLevel·로딩 화면·이동 게이트는 없습니다. World Partition 스트리밍은 아직 적용하지 않았습니다. 콘텐츠가 증가한 제작 단계의 메모리·프레임 최적화와 무중단 스트리밍 성능을 검증한 상태는 아닙니다.

## 열기와 조작

1. UE 5.7에서 `AshCity/AshCity.uproject`를 엽니다.
2. 맵이 자동으로 열리지 않으면 `/Game/AshCity/Maps/L_AshCity`를 엽니다.
3. World Outliner의 `ReviewCameras`에 전체·각 구역·중앙 조감도 카메라가 있습니다.
4. Play는 Epic 기본 Third Person Blueprint를 사용합니다. 기본 입력은 WASD, 마우스 시점, Space 점프입니다. 캐릭터 이동 API로 실행한 실제 보행 11개 지점이 통과했습니다. 키보드·마우스 수동 입력 전수 검사는 별도입니다.
5. 스폰 위치는 서쪽 산업 지대 접근로입니다. 실물 비율의 12km 필드이므로 멀리 이동하려면 에디터 카메라를 쓰거나 플레이 시간을 충분히 잡아야 합니다.

자동 검사는 종료됐습니다. 일반 언리얼 편집 창에서는 자유롭게 편집·플레이할 수 있습니다.

## 검증 기록

최종 맵 검증:
- `evidence/collision_reload.json`: PASS. 63 HISM 묶음과 67,734 인스턴스 재열기, 7구역, 단일 레벨, 5,783 경로 캡슐 sweep, 바닥 누락 0, 차단 0, 외곽 ray 468건 통과. Sweep에는 설정된 45cm step-up 여유를 반영합니다.
- `evidence/runtime_walk.json`: PASS. 7구역과 4개 단차 교차점에서 각 8초 동안 약 36~38m 이동, 11/11 지면 유지, 같은 PIE 월드 유지. 테스트 시작점 간에는 위치를 옮겼으므로 40분 연속 보행 완주나 31.48km 전체 고속도로의 실시간 성능 검증은 아닙니다.
- `Previews/`: 실제 Unreal 화면 9장(전체, 7구역, 플레이어). 대표 조감도와 플레이어 화면을 시각적으로 확인했습니다. 원본 생성 이미지와 동일한 아트 품질을 뜻하지 않습니다.
- 생성·갱신 실행 로그: `build.log`, `update.log`, 최종 에디터 검사 로그: `editor-final.log`.

중간 진단 이력:

- 네이티브 HISM 컴포넌트 저장·재열기 소규모 probe: 통과.
- `build_unreal.py`: Unreal 실행 종료 0, 맵 저장, 57묶음·57,080 인스턴스 생성. `evidence/build.json`.
- 충돌 검증 시도 1: Python commandlet 환경의 경계 ray에서 충돌 미검출. 실제 에디터 환경에서 재검사하도록 전환.
- 에디터 검증 시도 2: C++ 명칭 `EditorPythonScriptingLibrary`가 Python에 노출되지 않아 시작 중단. 설치 헤더의 ScriptName인 `EditorPythonScripting`으로 수정.
- 에디터 검증 시도 3: 실제 에디터에서 ray hit는 반환됐지만 `GameplayStatics.break_hit_result`가 Python에서 노출되지 않아 해석 중단. `HitResult.to_tuple()`로 수정 준비. 화면 캡처 callback 재진입 방지 추가.
- `docs/security.md`의 세 차례 실패 후 사람 검토 규칙에 따라 사용자에게 확인했고, "수정 후 검증 계속 진행" 승인을 받아 재개했습니다.
- 재개 후 실제 에디터에서 5,783개 경로 sweep 중 4개가 낮은 도로 단차에 걸렸습니다. 바닥 누락 0, 외곽 ray 468건 통과, 교차부 높이 16.2/0.2 m 확인. 수평 sweep이 캐릭터의 45cm step-up을 반영하지 않아 보조 sweep의 여유 높이를 수정하고, 단차 교차점 4개를 실제 PIE 보행 테스트에 추가했습니다. 최종 실행 결과는 `evidence/collision_reload.json`, `evidence/runtime_walk.json`을 확인합니다.
- 내부 골목·산업 지대 연결도로·하역장·남쪽 빈민가 전이 구역 추가 저장: Unreal 종료 0, `evidence/update.json`.
- `scripts/harness_check.ps1`: 통과, 10 required artifacts.
- `scripts/verify.ps1`: 실패. 선행 JS 32건 통과 후 기존 제품 배포 ZIP의 `data_cleaning_toolkit.xlsx`가 작업 파일과 달라 중단. 이번 맵과 무관한 제품 파일은 변경하지 않았습니다.

## 재현 소스

- `setup_project.py`: 독립 프로젝트와 로컬 설치 Epic 템플릿 준비. 기존 파일을 덮어쓰지 않습니다.
- `layout.py` / `layout.json`: 결정적 미터 단위 배치와 재질·경로·카메라.
- `build_unreal.py`: Unreal 네이티브 HISM과 재질, 맵, 조명, 캐릭터 설정 생성. 기존 맵 덮어쓰기 거부.
- `verify_unreal.py`: 저장 맵 재열기, 바닥 ray, 2m 캡슐 경로 sweep, 외곽 차단 검사. 실제 에디터 물리 환경에서 실행할 것.
- `editor_review.py`: 에디터 충돌 검사와 전체·7구역 엔진 조감도 캡처 후 런타임 검사. 최종 실행 통과.
- `runtime_walk.py`: 7구역과 4개 단차 교차점에서 각각 8초간 5m/s 실제 PIE 이동 검사. 테스트 시작 위치 지정에는 teleport를 사용하며 전체 월드 보행 완주와 구분합니다.
- `update_world.py`: 생성된 묶음만 최신 manifest로 갱신하고 초기 스폰·검수용 조명을 보강합니다. 현재 최종 상태는 build 후 update를 실행한 결과입니다.

## 범위와 한계

생성 이미지의 분위기와 구역 관계를 참고한 기하 블록아웃입니다. 이미지에서 실제 3D 모델을 추출한 것은 아닙니다. 12km 실물 규모 때문에 전체 조감도에서 집과 도로가 이미지보다 작게 보입니다. 임무·전투·AI·이벤트·실내 탐색·파괴 시뮬레이션은 구현하지 않았습니다. `Previews/`의 PNG는 생성 AI 이미지가 아닌 실제 Unreal 에디터 캡처입니다.

캐릭터·입력·애니메이션은 로컬 설치 Epic Third Person 템플릿에서 복사했습니다. 해당 에셋에는 Epic의 적용 라이선스가 따릅니다. 환경 배치는 본 작업에서 생성한 원본입니다.
