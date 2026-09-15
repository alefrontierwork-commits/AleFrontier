# NexonPortfolio — Unity 2D 시스템 학습 프로젝트

Unity와 C#으로 이동, 아이템 습득, 인벤토리 표시, 몬스터 스폰과 근접 공격을 연결한 미니 프로젝트입니다. 단순한 도형으로 게임 규칙을 표현하며, 레벨 기획에서 다루던 배치와 전투 조건을 코드의 데이터·이벤트 흐름으로 이해하는 데 초점을 두었습니다.

## 사용 기술

- Unity **2022.3.62f2**, C#
- Unity 2D Physics: Rigidbody2D, Collider2D, Trigger, OverlapCircleAll
- TextMeshPro 3.0.7, 기존 Input Manager
- Dictionary, 코루틴, 상속과 메서드 재정의

## 실행 방법

1. Unity Hub에서 Unity 2022.3.62f2를 설치합니다.
2. `Assets`, `Packages`, `ProjectSettings`가 들어 있는 이 폴더를 프로젝트로 추가합니다.
3. 패키지 복원과 스크립트 컴파일이 끝나면 `Assets/Scenes/Main.unity`를 엽니다.
4. Play를 눌러 Game 뷰에 포커스를 둡니다.

| 조작 | 동작 |
|---|---|
| WASD / 방향키 | 플레이어 이동 |
| 아이템과 접촉 | 아이템 습득 및 인벤토리 수량 표시 |
| Space | 반경 1.5 내 몬스터 한 마리 공격 |
| I | 현재 인벤토리를 Console에 출력 |

## 구현 기능

- **이동:** 프레임 시간에 비례한 이동, X -8~8 / Y -4.5~4.5 범위 제한.
- **습득:** Player 태그를 가진 객체가 아이템 Trigger에 진입하면 인벤토리에 추가하고 아이템을 제거.
- **인벤토리:** `Dictionary<string, int>`로 동일 이름의 수량을 누적하고 TMP 텍스트에 표시. 빈 이름은 무시.
- **스폰:** 코루틴으로 설정된 간격마다 지정 범위 안에 몬스터 프리팹 생성. 기본 간격 3초, 범위 X ±6 / Y ±3.
- **전투:** `Entity`의 HP 처리와 사망 동작을 `Player`·`Monster`가 상속. 플레이어 공격력 20, 씬에서 연결한 몬스터 프리팹 HP 30. 몬스터 Trigger 진입 시 플레이어에 접촉 피해 적용.

## 구조

| 파일 | 역할 |
|---|---|
| `Assets/Scripts/PlayerController.cs` | 입력, 이동, 이동 경계 |
| `Assets/Scripts/Item.cs` | Trigger 기반 습득 |
| `Assets/Scripts/Inventory.cs` | 아이템별 수량 저장 |
| `Assets/Scripts/InventoryUI.cs` | 인벤토리 텍스트 갱신 |
| `Assets/Scripts/MonsterSpawner.cs` | 시간·위치 규칙에 따른 생성 |
| `Assets/Scripts/Entity.cs` | 공통 HP와 사망 처리 |
| `Assets/Scripts/Player.cs`, `Monster.cs` | 공격, 접촉 피해, 사망 처리 확장 |

나머지 `*Test`·`*Practice` 스크립트는 개별 개념 학습용입니다.

## 검증 및 현재 제한

2026-09-05 검증 복사본에서 Unity Play Mode 검사 **11개 통과, 0개 실패**를 확인했습니다. 실행 기록은 `Verification/results.txt`입니다. 검증 도구는 `Assets/Editor/PortfolioVerification.cs`이며, Unity의 `-executeMethod PortfolioVerification.Run`으로 실행합니다. 자동 테스트의 공격 호출은 리플렉션을 이용하므로 실제 키보드 조작 검증을 대신하지 않습니다.

### 자동 시연

![Unity 자동 시연](Media/automated-demo.gif)

Unity Play Mode에서 렌더링한 12초·720×405 자동 시연입니다. 이동 경로와 공격은 검증용 스크립트로 재현했으며 직접 키보드로 플레이한 녹화가 아닙니다. 원본 캡처 120프레임을 GIF로 변환했고, 반복 프레임은 재생 시간을 유지하며 압축했습니다. `Assets/Editor/PortfolioDemo.cs`의 `PortfolioDemo.Run`으로 캡처를 재현할 수 있습니다.

![아이템 습득 후 인벤토리 화면](Media/screenshot.png)

### 최종 점검에서 수정한 사항

- 프리팹을 연결하면 중단되던 스폰 조건을 수정했습니다(`!= null` → `== null`).
- Main 씬에서 비활성화되어 있던 MonsterSpawner 컴포넌트를 활성화했습니다.
- 런타임 이동 스크립트의 불필요한 `UnityEditorInternal` 참조를 제거했습니다.

키보드 입력을 통한 전체 플레이, 별도 Player 빌드, GitHub 업로드는 아직 검증·완료하지 않았습니다.

이 프로젝트는 학습용 프로토타입입니다. 저장·불러오기, 몬스터 추적 AI, 공격 애니메이션, 재시작 UI, 인벤토리 슬롯 제한은 구현 범위에 포함되지 않습니다. 대각선 이동 벡터는 정규화하지 않으며 몬스터 생성 수에 상한이 없어 장시간 실행 시 객체가 계속 늘어납니다.

## 학습 관점

- 스폰 간격·위치 범위를 필드로 분리해 배치 규칙이 실행 시 어떻게 적용되는지 확인합니다.
- 아이템 습득 이벤트가 데이터 변경과 UI 출력으로 이어지는 흐름을 구성합니다.
- 공통 HP 처리와 객체별 사망 동작을 나누어 상속·재정의를 적용합니다.
- 프리팹 연결 조건처럼 짧은 분기 하나도 실제 씬 실행에서 검증해야 함을 점검합니다.
