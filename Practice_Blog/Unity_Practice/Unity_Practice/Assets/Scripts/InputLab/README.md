# InputLab — Unity Input System 전환 오류 실습

블로그스팟 글 "Unity Input System 전환 후 키 입력이 안 될 때: Active Input Handling 확인법"의 실습 파일입니다.

## 구성

| 파일 | 역할 |
| --- | --- |
| `InputModeReporter.cs` | Play 시작 시 `[InputLab] Active Input Handling = ...`을 Console에 출력 |
| `OldInputMover.cs` | 오류 재현용. 기존 `Input.GetAxisRaw`로 WASD·방향키 이동 |
| `NewInputMover.cs` | 해결 B-1. `Keyboard.current`로 키보드를 직접 읽어 이동 |
| `ActionInputMover.cs` | 해결 B-2. 코드로 만든 Input Action으로 이동. `Enable Action On Start`를 끄면 "오류 없이 반응 없음" 재현 |
| `Editor/InputLabSceneBuilder.cs` | 상단 메뉴 [Tools] → [InputLab] → [Build InputLab Scene]으로 장면 재생성 |
| `Assets/Scenes/InputLab.unity` | Floor + Player 큐브 장면. 시작 상태는 OldInputMover만 켜져 있음 |
| `Assets/Tests/InputLab/InputLabPlayModeTests.cs` | 글의 주장을 확인하는 Play Mode 테스트 6개 |

모든 이동 스크립트는 속도 3(초당 3 유닛), WASD와 방향키를 지원하고, 첫 입력을 받으면 `[InputLab] ... 입력 수신 (x, z)` 로그를 한 번 남깁니다.

## 실습 순서

1. `Assets/Scenes/InputLab.unity`를 열고 [Play] → WASD를 누른다. Active Input Handling이 `Input System Package (New)`면 Console에 `InvalidOperationException`이 반복된다.
2. 해결 A: [Edit] → [Project Settings] → [Player] → [Other Settings] → [Active Input Handling]을 `Both`로 바꾸고 에디터를 다시 시작한다.
3. 해결 B: Player의 OldInputMover 체크를 끄고 NewInputMover 또는 ActionInputMover 체크를 켠다.

## 테스트 실행

에디터: 상단 메뉴 [Window] → [General] → [Test Runner] → [PlayMode] 탭 → `AleFrontier.InputLab.Tests` 실행.

배치 모드:

```
Unity.exe -batchmode -nographics -projectPath <Unity_Practice 경로> -runTests -testPlatform PlayMode -assemblyNames AleFrontier.InputLab.Tests -testResults results.xml
```

가상 키보드 입력에 Input System의 `InputTestFixture`를 쓰므로 `Packages/manifest.json`에 `"testables": ["com.unity.inputsystem"]`가 필요합니다.
`OldInputMover` 테스트는 설정에 따라 다르게 컴파일됩니다. New 전용이면 예외 발생을, 기존 방식이 켜져 있으면(Both/Old) 예외 없음을 확인합니다.
