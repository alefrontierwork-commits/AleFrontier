# Unity GameObject와 컴포넌트 기초 — Cube 박스 하나 만들어보기

Unity에서 박스 하나를 만들었는데 Inspector에 여러 항목이 나타나서 당황하셨나요? **GameObject는 게임 속 대상을 담는 기본 단위이고, 컴포넌트(Component)는 그 대상의 기능을 맡는 부품**이에요. 박스 하나도 위치, 겉모습, 충돌 영역을 담당하는 여러 컴포넌트로 구성돼요.

Unity·Unreal 1년 로드맵의 첫 주는 Unity 입문 과정이에요. Day 2에서 창의 역할을 익혔다면, Day 3/A에서는 그 창을 이용해 Cube 하나를 만들고 속성을 바꿔볼 차례예요. 완성한 박스는 이후 카메라 설정과 프리팹 학습에서도 이어서 사용할 수 있어요.

메뉴는 영문 UI, 설명은 Unity 6.0 공식 문서를 기준으로 작성했어요. 2026년 9월 19일에 문서를 확인했으며, 설치된 에디터 버전과 레이아웃에 따라 화면 배치는 다를 수 있어요. 아래 실습은 따라 할 수 있도록 작성한 절차이며, 이번 원고 작성 과정에서 Unity 에디터를 직접 실행한 결과는 아니에요.

## GameObject와 컴포넌트의 차이 이해하기

박스 하나를 구성하는 다섯 가지 역할을 구분하면 Inspector의 긴 목록이 훨씬 읽기 쉬워져요.

### 1. GameObject — 기능을 붙일 대상

게임 속 물건을 다루려면 먼저 무엇을 선택하고 있는지 알아야 해요. GameObject는 캐릭터, 카메라, 조명처럼 씬에 배치하는 대상의 기본 단위예요. 여러 부품을 장착하는 몸체라고 생각하면 이해하기 쉬워요. GameObject 자체의 이름과 실제로 수행하는 기능은 별개라서, 이름을 Camera로 바꾼다고 카메라가 되지는 않아요. 보통 왼쪽 [Hierarchy]에서 대상을 선택하면 오른쪽 [Inspector]에서 붙어 있는 컴포넌트를 확인할 수 있어요. [Unity 공식 설명](https://docs.unity3d.com/6000.0/Documentation/Manual/GameObjects.html)

### 2. Transform — 위치·회전·크기 배율

박스를 원하는 자리에 놓으려면 Transform을 알아야 해요. 오른쪽 [Inspector] → [Transform]에는 [Position], [Rotation], [Scale]이 있어요. 각각 위치, 회전, 크기 배율을 뜻하며 X·Y·Z 세 축의 값으로 표현해요. Scale이 (1, 1, 1)이면 원래 크기이고, X만 2로 바꾸면 해당 축 방향으로 두 배 길어져요. 부모 오브젝트가 있다면 Inspector의 값은 부모 기준이므로, 이번에는 부모가 없는 박스를 사용해요. [Transform 공식 문서](https://docs.unity3d.com/6000.0/Documentation/Manual/class-Transform.html)

### 3. Mesh Filter — 어떤 모양을 사용할지

위치만 지정한다고 화면에 박스가 그려지는 것은 아니에요. Mesh Filter는 메시(Mesh), 즉 점과 면으로 구성된 3D 형태 데이터를 참조하는 컴포넌트예요. 박스를 만드는 데 사용할 입체 도면을 지정하는 역할에 가까워요. 기본 Cube를 선택하면 오른쪽 Inspector의 Mesh Filter 항목에서 Cube 메시를 확인할 수 있어요. 이 항목은 형태 데이터를 제공하고, 실제 표면을 그리는 일은 Mesh Renderer가 맡아요. [메시 컴포넌트 설명](https://docs.unity3d.com/6000.0/Documentation/Manual/class-MeshRenderer.html)

### 4. Mesh Renderer — 표면을 화면에 그리기

모양 데이터가 있어도 그것을 그리는 기능이 꺼져 있으면 표면이 보이지 않아요. Mesh Renderer는 Mesh Filter가 제공하는 메시를 화면에 그리는 컴포넌트예요. 재질(Material)은 표면의 색과 질감을 표현하는 데 사용하는 설정이며, Renderer에서 참조해요. 오른쪽 [Inspector] → [Mesh Renderer] 제목 왼쪽의 활성화 체크박스로 그리기 기능을 켜거나 끌 수 있어요. 이를 꺼도 GameObject가 삭제되는 것은 아니며, 선택 윤곽선이나 편집용 보조 표시는 남아 보일 수 있어요. [Mesh Renderer 공식 문서](https://docs.unity3d.com/6000.0/Documentation/Manual/class-MeshRenderer.html)

### 5. Box Collider — 충돌을 판단할 상자 영역

눈에 보이는 표면과 충돌을 판단하는 영역은 구분해야 해요. Box Collider는 상자 형태의 충돌 영역을 정의하는 컴포넌트예요. 물건의 겉모습과 별도로, 어디까지를 물건의 경계로 취급할지 정하는 셈이에요. 기본 Cube에는 Box Collider가 붙어 있으며 오른쪽 [Inspector] → [Box Collider]에서 확인할 수 있어요. 이것만으로 중력에 따라 떨어지는 움직임까지 생기지는 않으며, 이번 실습에서는 충돌 영역의 존재만 확인해요. [Box Collider 공식 문서](https://docs.unity3d.com/6000.0/Documentation/Manual/class-BoxCollider.html)

## 실습 — Cube 하나 만들고 보이지 않는 문제 해결하기

하나의 박스를 만든 뒤 Mesh Renderer를 꺼서 “목록에는 있는데 표면이 안 보이는 상황”을 재현하고 복구해볼게요.

준비물은 이전 편에서 만든 3D 프로젝트예요. 결과물은 이름이 LearningBox인 Cube 하나가 추가된 씬이며, C# 코드는 필요하지 않아요. 기본 레이아웃을 기준으로 위치를 안내하니 창을 옮겨뒀다면 탭 이름을 찾아주세요.

### STEP 1. 편집할 씬 준비하기

① Unity Hub의 [Projects]에서 기존 프로젝트를 열어요.  
② 에디터 가운데 [Scene] 탭을 선택해요.  
③ 상단 가운데 삼각형 모양의 [Play] 버튼을 확인하고, 실행 중이라면 다시 눌러 플레이 모드를 종료해요.

이번 작업은 편집 모드에서 진행해요. 씬이 여러 개 열려 있다면 이번에 사용할 씬 하나를 정해서 진행해주세요.

### STEP 2. Cube 만들고 이름 붙이기

① 상단 메뉴 → [GameObject] → [3D Object] → [Cube]를 선택해요.  
② 왼쪽 [Hierarchy]에서 새 Cube를 선택해요.  
③ 오른쪽 [Inspector] 맨 위 이름 입력란을 LearningBox로 바꾸고 Enter를 눌러요.

Hierarchy에서 LearningBox가 다른 오브젝트 아래에 들여쓰기되어 있다면, 해당 항목을 드래그해 같은 씬의 최상위 위치로 옮겨주세요. 기존 오브젝트의 자식으로 두면 다음 단계의 위치와 크기가 부모의 영향을 받을 수 있어요. Cube 생성 경로는 [기본 도형 공식 문서](https://docs.unity3d.com/6000.0/Documentation/Manual/PrimitiveObjects.html)에서도 확인할 수 있어요.

### STEP 3. Transform 값을 정하고 박스 찾기

① LearningBox를 선택한 상태에서 오른쪽 [Inspector] → [Transform]을 펼쳐요.  
② [Position]은 X=0, Y=0, Z=0으로, [Rotation]도 X=0, Y=0, Z=0으로 입력해요.  
③ [Scale]은 X=2, Y=1, Z=1로 입력해요.  
④ 마우스 포인터를 가운데 [Scene] 창 위로 옮기고 F 키를 눌러 선택한 박스에 시점을 맞춰요.

기본 Cube를 X축으로 늘린 직육면체가 기대 결과예요. F 키는 오브젝트를 원점으로 이동시키는 기능이 아니라 Scene의 관찰 시점을 맞추는 기능이에요. 다른 물체가 가리고 있다면 Scene의 시점을 조정해 확인해주세요. [Scene 시점 조작 공식 문서](https://docs.unity3d.com/6000.0/Documentation/Manual/SceneViewNavigation.html)

### STEP 4. 박스에 붙은 컴포넌트 확인하기

① 왼쪽 [Hierarchy] → [LearningBox]를 선택해요.  
② 오른쪽 Inspector에서 Transform, Mesh Filter, Mesh Renderer, Box Collider를 찾아요.  
③ 접힌 항목은 제목 왼쪽의 펼침 화살표를 눌러 내용을 확인해요.

여기서 할 일은 컴포넌트를 새로 추가하는 것이 아니라, 기본 Cube에 이미 붙어 있는 기능을 읽어보는 거예요. Mesh Filter에는 형태가, Mesh Renderer에는 재질을 포함한 표시 설정이 있다는 점을 비교해보세요. “박스 한 개 = 컴포넌트 한 개”가 아니라는 사실을 직접 확인하는 단계예요.

### STEP 5. 표면이 사라지는 상황 재현하기

① 오른쪽 [Inspector] → [Mesh Renderer] 제목 왼쪽 체크박스를 해제해요.  
② 가운데 [Scene] 창에서 박스의 표면이 사라지는지 확인해요.  
③ 왼쪽 [Hierarchy]에는 LearningBox가 그대로 남아 있는지 확인해요.

Inspector 맨 위 오브젝트 이름 옆의 체크박스와 혼동하지 마세요. 이번에는 GameObject 전체가 아니라 Mesh Renderer만 끄는 거예요. 선택 윤곽선이나 콜라이더 선이 남아 보이더라도, 그것은 박스 표면이 계속 렌더링된다는 뜻은 아니에요.

### STEP 6. 원인을 확인하고 복구하기

① 왼쪽 [Hierarchy] → [LearningBox]를 다시 선택해요.  
② 오른쪽 [Inspector] → [Mesh Renderer] 제목 왼쪽 체크박스를 다시 켜요.  
③ 가운데 [Scene] 창에서 표면이 돌아오는지 확인해요.

이 상황의 원인은 삭제나 위치 변경이 아니라 그리기 기능의 비활성화예요. 위치와 Scale을 건드리지 않고 표면만 돌아온다면 원인과 해결이 연결된 거예요. 실제로 비슷한 문제가 생겼을 때도 새 Cube부터 만들기보다 기존 오브젝트의 상태를 먼저 확인해보세요.

### STEP 7. 씬 저장하고 결과 점검하기

① 상단 메뉴 → [File] → [Save As]를 선택해요.  
② 프로젝트의 Assets 폴더 안에 Day03_GameObject.unity라는 이름으로 저장해요. 기존 동명 파일이 있다면 덮어쓰지 않고 다른 이름을 사용해요.  
③ 하단 [Project] 창에서 저장한 씬 파일을 확인해요.

최종 확인 기준은 LearningBox의 Position과 Rotation이 모두 0, Scale이 (2, 1, 1)이며 Mesh Renderer가 켜져 있는 거예요. 이후 변경 사항은 상단 [File] → [Save]로 저장할 수 있어요. [Save Project]만으로 씬 변경을 저장했다고 생각하지 않도록 구분해주세요. [저장 공식 문서](https://docs.unity3d.com/6000.0/Documentation/Manual/Saving.html)

이 실습의 확인 범위는 **씬 편집, 표시 기능 켜기·끄기, 씬 저장**이에요. Game View에서의 카메라 구도, 충돌 동작, 중력, 빌드 실행은 별도 확인 대상이에요.

## Q&A

본문에서 헷갈리기 쉬운 세 가지를 정리해볼게요.

### Q1. GameObject를 만들면 모두 화면에 보이나요?

그렇지는 않아요.  
GameObject는 기능을 담는 대상이고, 모두가 눈에 보이는 표면을 가진 것은 아니에요.  
상단 [GameObject] → [Create Empty]로 만든 빈 오브젝트는 기본 Cube와 구성이 달라요.  
표면을 표시하려면 메시와 렌더러처럼 그 목적에 맞는 컴포넌트가 필요해요.  
오른쪽 Inspector에서 어떤 컴포넌트가 붙어 있는지 먼저 확인하면 “이름은 있는데 안 보이는 이유”를 구분하기 쉬워져요.

### Q2. Box Collider가 있는데 왜 박스가 떨어지지 않나요?

Box Collider는 충돌 영역을 정의하며, 중력에 따른 움직임을 담당하지는 않아요.  
그런 물리 움직임에는 Rigidbody라는 별도의 컴포넌트를 사용해요.  
추가 위치는 오브젝트 선택 후 오른쪽 [Inspector] → [Add Component]에서 Rigidbody를 검색하는 방식이에요.  
다만 이번 실습에는 Rigidbody를 추가하지 않아도 돼요.  
낙하와 충돌은 바닥, 물리 설정, 플레이 모드까지 함께 확인해야 하므로 지금의 표시 기능 실습과 구분해서 배우면 좋아요. [컴포넌트와 Rigidbody 공식 설명](https://docs.unity3d.com/6000.0/Documentation/Manual/UsingComponents.html)

### Q3. Scene에서는 보이는데 Game에서는 왜 안 보이나요?

Scene View의 관찰 시점과 게임 카메라의 시점이 다르기 때문일 수 있어요.  
F 키로 박스를 크게 보이게 했다고 게임 카메라까지 같은 위치로 움직이지는 않아요.  
왼쪽 Hierarchy에서 사용할 카메라를 선택하고 오른쪽 Inspector의 Transform과 Camera 설정을 확인해보세요.  
박스가 카메라 앞에 있는지, 촬영 범위에 들어오는지부터 살펴보면 좋아요.  
카메라의 위치와 화면 비율을 맞추는 과정은 로드맵의 Day 4/A에서 이어서 다룰 예정이에요.

## 정리 — 이름보다 컴포넌트의 역할을 읽어보세요

박스 하나를 만들었다면, 이제 그 안의 역할을 나눠서 설명해보면 좋아요.

- GameObject는 대상을 담는 단위이고, 컴포넌트는 기능을 맡아요.
- Transform은 배치를, Mesh Filter와 Mesh Renderer는 형태 데이터와 표면 표시를 담당해요.
- 보이지 않는다고 삭제된 것은 아니에요. Hierarchy에 남아 있는지와 Mesh Renderer 상태를 함께 확인해보세요.

이어서 Day 3/B에서는 “컴포넌트를 왜 여러 개 붙이는 식으로 설계했을까”를 다룰 예정이에요. 실습에서 막힌 부분이 있다면 Unity 버전과 어느 단계인지 댓글로 남겨주세요. 구독하고 최신 정보 받아보세요.

---

## 게시 설정 — 본문과 구분해 사용

**메타 설명 / Meta description**  
Unity GameObject와 컴포넌트의 차이를 Cube 실습으로 익혀요. Transform, Mesh Renderer, Box Collider의 역할과 박스가 보이지 않을 때 확인할 설정을 정리했어요.

**라벨 / Labels**  
Unity, GameDevelopment, UnityBasics

**핵심 키워드**  
Unity GameObject 컴포넌트

**보조 키워드**  
유니티 게임 오브젝트, Unity Cube 만들기, Transform, Mesh Renderer, Box Collider

**URL 슬러그**  
unity-gameobject-components-cube-basics

---

## 편집 메모 — 공개 본문에 포함하지 않음

- 시리즈: Unity·Unreal 1년 로드맵 W1, Day 3/A. 원래 일정은 2026-09-16이며 작성·자료 확인일은 2026-09-19.
- 난이도: 초보. 실습 1개, 핵심 개념 5개, 질문 3개로 구성.
- 로드맵 원문: https://app.notion.com/p/3ddae94086248149a911ea8be08e3fa0
- 이전 Day 2/A 원고: https://app.notion.com/p/3deae94086248027ba38cb3c7fa07fe0
- 확인한 범위: 기존 로드맵·이전 원고 확인, Unity 공식 문서 대조, 로컬 작성 규칙 검사.
- 미확인 범위: Unity 에디터 실제 조작, 실습 씬 생성·저장, 플레이·충돌·빌드 검증. 본문의 기대 결과를 실행 결과로 표현하지 않음.
- 발행 전에는 실제 사용 버전과 템플릿을 기록하고, LearningBox Inspector 및 Mesh Renderer 켜기·끄기 전후 화면을 직접 확인할 것.
- 이 문서는 원고이며 Blogger 공개 발행을 의미하지 않음.

