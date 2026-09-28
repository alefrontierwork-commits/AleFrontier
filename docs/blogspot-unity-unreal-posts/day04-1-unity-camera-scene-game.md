# [Unity] 카메라 설정하기: Game 화면을 Scene 시점에 맞추는 법 (2026)

**게시 설정 · 본문에 붙여넣지 않음**

- 원고 ID: D004-1
- 메타 설명 / Meta description: Unity Scene과 Game 화면이 다른 이유를 알아보고 Align With View로 Main Camera 위치와 방향을 맞춰요. 큐브가 안 보일 때 확인할 설정도 정리했어요.
- 라벨 / Labels: Unity, UnityEditor, GameDevelopment, UnityCamera
- 슬러그: unity-camera-align-scene-game-view

---

## 서론: Unity Scene과 Game 화면을 맞추는 방법

Scene에서는 큐브가 잘 보이는데 Game 탭을 누르면 엉뚱한 곳이 나오나요? **Scene은 편집용 시점이고 Game은 게임 카메라의 출력이라서, Main Camera의 위치와 방향을 별도로 맞춰야 해요.** Scene에서 구도를 잡은 뒤 카메라를 그 시점에 정렬하면 출발점을 빠르게 만들 수 있어요.

카메라(Camera)는 Unity 씬의 3D 대상을 화면으로 보여주는 컴포넌트예요. 이번에는 큐브 하나를 촬영하면서 숫자 배치와 시점 정렬을 같은 실습 안에서 비교해요. 카메라가 움직였는지부터 확인하면 시야각을 무작정 바꾸는 시행착오를 줄일 수 있어요.

2026년 기준으로 Unity 6 계열 중 6000.0 문서를 참고해요. Universal 3D(URP) 템플릿의 기본 씬과 일반 Perspective 카메라를 사용하고, 카메라 추적 스크립트는 붙이지 않아요. 아래 확인 결과는 실습에서 기대할 동작이에요.

## 개념 설명: 편집 시점과 게임 카메라 설정 비교

촬영 위치, 바라보는 방향, 화면에 담기는 범위를 따로 조절해야 원하는 구도가 만들어져요.

### 1. Scene 시점 — 작업용 눈

오브젝트를 편집하려면 게임 화면 밖에서도 씬을 살펴볼 수 있어야 해요. Scene 뷰는 작업자가 자유롭게 움직이는 편집용 눈이에요. 영화 촬영장에서 감독이 걸어 다니는 시선과 실제 촬영 카메라가 다른 것과 비슷해요.

가운데 [Scene] 탭에서 보는 구도는 Main Camera의 Transform과 별개예요. Scene을 돌렸는데 Game 화면이 그대로인 것은 정상일 수 있어요.

### 2. Camera Transform — 촬영 위치와 방향

큐브가 카메라 앞에 있는지 판단하려면 위치와 회전을 먼저 알아야 해요. Transform은 카메라를 어디에 두고 어느 방향으로 향하게 할지 결정해요. 손에 든 카메라를 이동하고 돌리는 과정에 해당해요.

왼쪽 [Hierarchy] → [Main Camera]를 선택한 뒤 오른쪽 [Inspector] → [Transform]에서 바꿀 수 있어요. 회전이 0인 카메라는 자신의 앞쪽인 +Z 방향을 보므로 이번 예제에서는 Z=-5에 두고 원점의 큐브를 촬영해요.

### 3. 시야각 — 화면에 담을 각도

같은 위치에서도 화면에 얼마나 넓게 담을지 정하려면 시야각을 알아야 해요. Field of View는 카메라가 받아들이는 각도예요. 창문을 넓히면 더 많은 풍경이 들어오는 상황을 떠올리면 쉬워요.

오른쪽 [Inspector] → [Camera]에서 Perspective 투영과 Field of View 값을 확인해요. 시야각을 넓히면 대상이 더 작게 보일 수 있으므로 거리와 시야각을 동시에 바꾸지 않는 편이 비교하기 좋아요.

### 4. 표시 범위 — 촬영 대상과 거리 제한

카메라 앞에 있는데도 안 보일 때는 촬영 허용 범위를 살펴봐야 해요. Culling Mask는 어떤 레이어를 그릴지 정하는 선택 목록이에요. Clipping Planes는 카메라 가까운 쪽과 먼 쪽의 그리기 경계를 정해요.

출입 명단과 관람 구역이 따로 있는 전시장처럼 두 조건을 모두 만족해야 해요. 오른쪽 [Inspector] → [Camera] → [Rendering]에서 Culling Mask를, [Camera] → [Projection]에서 Near·Far Clipping Planes를 확인할 수 있어요.

## 실제 연습: 큐브 한 개를 Main Camera에 담기

기준 구도를 만든 뒤 카메라를 반대로 돌려 빈 화면을 재현하고, 위치·방향을 복구해 원인을 확인해요.

### STEP 1. 촬영할 큐브 준비

기본 3D 씬에서 상단 [GameObject] → [3D Object] → [Cube]를 선택해요. 왼쪽 [Hierarchy]에서 이름을 CameraTarget으로 바꾸세요. 오른쪽 [Inspector] → [Transform]에서 Position과 Rotation은 모두 0, Scale은 모두 1로 둬요.

상단 [File] → [Save As]로 Assets/Scenes/CameraLab.unity에 저장해요. 기존 작업 씬에 여러 카메라가 있다면 새 기본 씬에서 시작하는 편이 어떤 카메라의 출력인지 구분하기 쉬워요. 기본 조명은 그대로 두고 표시 기능과 구도에 집중해요.

### STEP 2. 숫자로 기준 구도 만들기

왼쪽 [Hierarchy] → [Main Camera]를 선택해요. 오른쪽 [Inspector] → [Transform]에서 Position을 (0, 0, -5), Rotation을 (0, 0, 0)으로 입력하세요. [Camera]의 Projection은 [Perspective], Field of View는 60으로 시작해요.

Physical Camera가 켜져 있다면 이번 실습에서는 꺼요. FOV Axis 항목이 보이면 [Vertical]로 맞춰 비교 조건을 고정해요. 렌더 파이프라인에 따라 항목이 접힌 위치는 다를 수 있으므로 [Camera] 내부의 투영 설정을 펼쳐 살펴봐요.

### STEP 3. Scene과 Game의 차이 관찰

가운데 [Game] 탭을 열고 상단 비율 선택 목록(기본값 [Free Aspect])에서 [16:9 Aspect]를 선택해요. 기준 상태에서는 큐브가 화면 중앙에 보여야 해요. 큐브가 보이지 않으면 CameraTarget의 [Mesh Renderer]와 Main Camera의 [Camera] 활성 체크부터 확인하세요.

다시 가운데 [Scene] 탭으로 이동해 편집 시점만 바꿔봐요. Game으로 돌아왔을 때 촬영 구도가 그대로인지 확인하세요. Main Camera의 Transform을 바꾸지 않았다면 Scene 시점 변경은 게임 카메라 이동이 아니에요.

### STEP 4. 잘못된 방향을 재현하고 복구

Main Camera를 선택한 상태에서 오른쪽 [Transform] → [Rotation]의 Y를 180으로 바꿔요. 카메라가 반대쪽을 보므로 Game 화면에서 원점의 큐브가 사라지는 것을 기대해요. Scene에서는 큐브가 그대로 남아 있어도 이상한 일이 아니에요.

원인은 큐브의 소실이 아니라 카메라 방향이에요. Y를 다시 0으로 바꾼 뒤 [Game]에서 큐브가 돌아오는지 확인해요. 이때 Scale이나 Mesh Renderer를 함께 바꾸지 않아야 방향 하나가 원인이었음을 설명할 수 있어요.

### STEP 5. Scene 구도를 카메라에 정렬

가운데 [Scene]에서 CameraTarget이 보이도록 원하는 편집 시점을 잡아요. 그다음 아래 순서로 카메라를 정렬하세요.

① 왼쪽 [Hierarchy] → [Main Camera] 클릭 → ② 오른쪽 [Inspector] 상단에서 이름이 Main Camera인지 확인 → ③ 상단 메뉴 [GameObject] → [Align With View] 선택

선택 대상이 큐브이면 큐브를 옮기게 되므로 ②의 이름 확인을 건너뛰지 마세요.

가운데 [Game] 탭에서 결과를 확인해요. 카메라의 위치와 방향은 Scene 시점에 맞춰지지만 창의 비율이나 투영 조건이 다르면 가장자리까지 같지는 않을 수 있어요. 완전히 같은 캡처를 기대하기보다 원하는 대상이 구도 안에 들어왔는지 먼저 판단해요.

### STEP 6. 구도 확인과 저장

Main Camera의 Position X만 조금 바꾸고 Game에서 큐브의 위치가 달라지는지 봐요. 다음으로 원래 X 값으로 돌려놓고 결과가 복원되는지 확인해요. 이렇게 하면 현재 Game 화면이 이 카메라의 위치에 반응하는지도 확인할 수 있어요.

빈 화면이 계속되면 CameraTarget의 레이어가 [Camera] → [Rendering] → [Culling Mask]에 포함되는지 살펴봐요. Near와 Far 사이에 대상이 있는지도 확인하세요. 문제를 해결한 뒤 상단 [File] → [Save]로 씬을 저장하면 구도와 배치가 함께 남아요.

## FAQ: Unity 카메라 구도가 다를 때 확인할 설정

정렬 대상, 화면 비율, 실행 중 덮어쓰기를 구분하면 같은 구도가 유지되지 않는 이유를 찾을 수 있어요.

### Q1. Align With View를 눌렀는데 큐브가 움직였어요

이 명령은 선택한 오브젝트를 Scene 시점에 맞춰요.  
왼쪽 [Hierarchy]에서 큐브를 선택했다면 카메라 대신 큐브가 움직일 수 있어요.  
① 상단 메뉴 [Edit] → [Undo] 클릭으로 직전 동작을 되돌려요.  
② 왼쪽 [Hierarchy] → [Main Camera]를 클릭하고 오른쪽 [Inspector] 상단의 이름을 확인해요.  
③ 상단 메뉴 [GameObject] → [Align With View]를 다시 선택해요.  
가운데 [Game]에서 큐브가 제자리에 있고 촬영 구도만 달라졌는지 확인하면 돼요.

### Q2. 정렬해도 Scene과 Game의 가장자리가 조금 달라요

Scene 창과 Game 출력의 가로세로 비율이 다르면 담기는 범위가 달라질 수 있어요.  
가운데 [Game] 탭 상단의 비율을 목표 기기와 맞는 값으로 고정해요.  
오른쪽 [Camera]에서 Projection과 Field of View도 확인하세요.  
창문 모양이 바뀌면 같은 위치에서도 옆 풍경이 다르게 잘리는 것과 비슷해요.  
최종 구도는 실제 플레이어가 볼 Game 화면을 기준으로 판단해요.

### Q3. 상단 가운데 [Play] 버튼(▶)을 누르면 카메라가 다시 다른 곳으로 가요

실행 중 카메라를 이동시키는 스크립트나 애니메이션이 있을 수 있어요.  
왼쪽 [Hierarchy] → [Main Camera]를 선택하고 오른쪽 [Inspector]의 추가 컴포넌트를 확인해요.  
[Play] 버튼(▶)을 누르기 전후의 Transform 값이 달라지는지 비교하면 변경 여부를 좁힐 수 있어요.  
기본 씬의 스크립트 없는 카메라에서도 같은 현상이 있는지 확인하면 프로젝트 설정과 코드를 분리하기 쉬워요.  
추적 기능이 필요하다면 편집 위치를 계속 덮어쓰기보다 그 기능의 시작 위치와 목표 설정을 조절해야 해요.

## 결론: 카메라의 위치부터 맞추고 범위를 조절해요

Scene과 Game이 다르면 카메라 Transform을 먼저 확인하고 촬영 범위를 그다음에 조절해요.

- Scene은 편집용 시점이고 Game은 게임 카메라 출력이에요.
- [Align With View]는 선택한 카메라를 Scene 구도로 옮겨요.
- 화면 비율과 FOV가 다르면 가장자리까지 같지는 않을 수 있어요.

숫자로 기준 구도를 만들 수 있다면 이미 원인을 하나씩 비교할 준비가 된 거예요. [Scene·Game 창의 역할](https://ochosblogg.blogspot.com/2026/09/unity-scenegamehierarchyinspector.html)을 확인한 뒤 다음에는 가로·세로 비율에서 같은 구도가 어떻게 달라지는지 살펴보세요.

### 공식 참고 자료

- [Unity Camera 속성](https://docs.unity3d.com/kr/6000.0/Manual/urp/camera-component-reference.html)
- [Unity Scene 뷰 내비게이션](https://docs.unity3d.com/6000.0/Documentation/Manual/SceneViewNavigation.html)

구독하고 최신 정보 받아보세요.

Tag: Unity, Camera, SceneView

어느 단계에서 큐브가 보이지 않았나요? 카메라 위치와 화면 비율을 댓글로 남겨주세요.

---

**편집 메모 · 본문에 붙여넣지 않음**

- 원고 기준: Unity 6 (6000.0), URP 기본 3D 씬.
- Unity 에디터에서의 실제 실행과 화면 캡처는 아직 확인하지 않았습니다. 본문의 결과 표현은 예상 동작입니다.
- 원고 출처: [W1 원고 · 에디터와 프로젝트](https://app.notion.com/p/3e2ae94086248186ab72c54844916602).
