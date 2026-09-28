# Dough to Journey — Unity 재제작

Unity 2022.3.62f2 / Windows 64비트. 원본 기록과 최신 TypeScript 코어를 기준으로 만든 **네이티브 Unity 플레이어블 버전**입니다. 웹뷰나 브라우저 래퍼를 사용하지 않습니다.

## 실행

- 게임: `Unity/Builds/Windows/DoughToJourney.exe` 실행. 같은 폴더의 `DoughToJourney_Data`, `UnityPlayer.dll`, `MonoBleedingEdge` 등이 함께 있어야 합니다.
- 편집: Unity Hub에서 `Unity` 폴더를 추가하고 2022.3.62f2로 엽니다. `Assets/Scenes/DoughJourney.unity`를 열어 Play를 누릅니다.
- 화면: 1440×900 기준으로 비율을 유지하며 크기를 조정합니다. 마우스 클릭과 키보드로 조작합니다. 한국어 글꼴은 Windows의 맑은 고딕을 사용합니다.

## 구현 범위

- 타이틀, 시작 메뉴, 재플레이 스토리 스킵, 짧은 프롤로그, 이름 입력.
- 1회 숙성 6종, 균등 분할 4종과 슬롯 4~7칸, 장력 멈추기, 8회 좌우 손 성형, 주방 대사.
- 10라운드, 중간보스와 마지막 소스 보스, 95종 재료와 비복원 추첨.
- 공격·방어·반죽물·토핑 맛으로 여는 11종 기술. 속도에 따른 선공, 회피·치명타·약점·방어·기절·둔화·지속피해·공격 약화·흡수.
- 명령 10초 제한, 일반 100초/중간보스·보스 150초 제한. 명령 시간 초과는 행동 포기이며 자동 공격이 아닙니다.
- 라운드 승리 후 신선도 35% 회복, 재료 1개 선택/지나치기, 두 보상 일정 중 하나와 3장 중 1장 선택.
- 8라운드 진입 시 굽기, 주·부 맛과 충돌 페널티, 최종 보스 소스 추가, 절차적 피자 이름.
- 주 맛 × 부 맛 25칸 도감. 중복 제작 횟수와 최고 완성도 저장, 다음 실행에서 재로딩.
- 도우·재료 캐릭터는 Unity에서 도형으로 그립니다. 버튼 효과음은 합성합니다.

## 조작

| 화면 | 조작 |
| --- | --- |
| 시작·대사·준비 과정 | 버튼 클릭 또는 Enter/Space |
| 둥글리기 | 시작 후 62~91 구간에서 멈춤. 92 이상 찢어짐 |
| 성형 | 왼손 ← / 오른손 →, 또는 손 버튼 클릭 |
| 전투 | 1 공격 / 2 방어 / 3 기술 목록 / 4 반죽물. 대상은 클릭 |
| 재료 선택 | 1·2 올리기 / Esc 또는 0 지나치기 |
| 보상 | 1·2·3 선택 |
| 결과·도감·도움말 | Enter 또는 Esc로 타이틀 |

## 원본과 차이

원본: `https://github.com/RaphaelAhn/dough-dungeon`, 기준 커밋 `8bcb5bd672e6d6edcd8117aa71358d7e7cb7182c`. 원본 복사본은 `source-web/`에 보존했습니다. `Dough_to_Journey_통합_기록.md`, 상세 기획, 게임 소개 및 `src/core/`를 확인했습니다.

규칙의 기준은 최신 실행 코드입니다. 문서에 있는 ‘고기·소스 2칸’과 달리 원본 코드는 토핑당 슬롯 한 칸이고, 무게 2는 신축성 페널티입니다. 실제 10라운드 적 수는 총 16종입니다. 성형의 장력별 성공 횟수 기준은 주석과 반대인 부분이 있지만 이번 이식에서는 실행 함수를 그대로 유지했습니다.

**완전한 시청각 복제는 아닙니다.** 원본 CSS/SVG 아트, 긴 프롤로그·화덕 애니메이션, 17종 효과음과 BGM은 그대로 이식하지 않았습니다. Unity용 도형 캐릭터·한국어 UI·짧은 대사·진행 바와 버튼 효과음으로 재구성했습니다. 브라우저 도감 자동 이전, 모바일/콘솔 빌드, 게임패드, 런 중간 저장은 구현하지 않았습니다. 전투는 한 턴을 계산한 뒤 결과를 표시하며 원본의 단계별 타격 연출과 다릅니다. 핵심 규칙과 진행 흐름을 먼저 옮긴 버전입니다.

## 저장

정상 플레이 도감은 Unity `Application.persistentDataPath/codex.json`에 저장됩니다. Windows 기본 경로는 `%USERPROFILE%/AppData/LocalLow/AleFrontier/Dough to Journey/`입니다. 임시 파일을 작성한 뒤 교체하고 이전 파일을 `.bak`으로 보존합니다. 읽기에 실패한 기존 저장은 덮어쓰지 않으며 화면에 오류를 표시합니다. 게임 도중의 런은 저장하지 않습니다.

자동 검증은 `--smoke` 인자를 사용하며 정상 도감과 다른 `Builds/Windows/Smoke/codex-test.json`을 사용합니다. 이 인자 없이 실행하면 자동 조작 없이 타이틀에서 시작합니다.

## 구조와 재현

- `Assets/Scripts/GameRules.cs`: 준비·성장·재료·보상·피자 규칙.
- `Assets/Scripts/Combat.cs`: 순서·피해·기술·상태이상·타이머.
- `Assets/Scripts/DoughGame.cs`: 화면, 입력, 진행, 도형 렌더, 자동 플레이 검증.
- `Assets/Scripts/CodexStore.cs`: 로컬 도감 저장.
- `Assets/Resources/GameData.json`: 원본에서 추출한 데이터.
- `Assets/Resources/ParityFixtures.json`: 원본 TypeScript가 만든 고정 난수 검증 입력·기댓값 72건.
- `Assets/Editor/BuildAutomation.cs`: 원본 대조 검사와 Windows 빌드.
- `export-source.cjs`: 원본 데이터를 다시 추출하는 개발 도구. 이 PC의 기존 TypeScript 설치 경로를 사용하며 Unity 실행에는 필요하지 않습니다.

재빌드 명령(설치 경로에 맞춰 사용):

```powershell
& 'C:/Program Files/Unity/Hub/Editor/2022.3.62f2/Editor/Unity.exe' -batchmode -nographics -projectPath 'C:/AleFrontier/outputs/dough_to_journey_unity/Unity' -executeMethod BuildAutomation.Build -logFile 'C:/AleFrontier/outputs/dough_to_journey_unity/rebuild.log'
```

검증 근거와 최종 상태는 `VERIFICATION.md`에 기록합니다. 공개 업로드·Git 커밋·배포는 수행하지 않았습니다.
