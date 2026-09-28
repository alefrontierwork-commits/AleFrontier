# Unity 이식 검증 기록

검증일: 2026-09-27 (한국 시간). 원본 커밋 `8bcb5bd672e6d6edcd8117aa71358d7e7cb7182c`.

## 확인한 결과

| 항목 | 결과 | 근거 |
| --- | --- | --- |
| 원본 데이터 추출 | PASS: 재료 95종, 기술 11종 | GameData.json, export-source.cjs |
| TypeScript ↔ C# 결과 비교 | PASS: 72사례, 추가 경계 검사 포함 4,487 assertion | verification/core-tests.json |
| Unity C# 컴파일 | PASS | unity-delivery.log |
| Windows x64 빌드 | PASS, 오류 0 | verification/build.json |
| 네이티브 자동 플레이 | PASS: 준비 과정, 전투, 재료, 보상, 화덕, 결과, 도감 | Unity/Builds/Windows/Smoke/smoke.json |
| 시각 확인 | 실제 플레이어의 한국어 UI, 캐릭터, 재료·보상·결과 화면 확인 | Unity/Builds/Windows/Smoke/*.png |
| 저장 | 별도 테스트 도감 재로딩, 중복 제작 횟수 갱신 확인 | codex-test.json, codex-unit-test.json |
| 저장소 harness | PASS: 필수 항목 10개 | scripts/harness_check.ps1 실행 결과 |
| 저장소 전체 검증 | FAIL: 기존 별도 상품 배포 ZIP의 오래된 엑셀 파일 | repository-verification.txt |

## 대조 검사 방법

원본 TypeScript 코어를 변환해 같은 LCG 난수로 기댓값을 생성했다. 준비 능력치, 토핑 상한·무게, 굽기·충돌, 보상 카드·적 추첨을 비교한다. 각 사례의 5개 명령(방어·공격·기술·반죽물·행동 포기)에 대해 체력·마나·포션·턴·종료 상태·상태이상 지속 시간과 pending을 비교한다. 11종 기술과 6종 숙성, 크기 4종, 성형 4종이 사례에 포함된다. 별도로 슬롯 제한, 명령/라운드 시간 초과 구분, 재료 16종 비중복, 도감 저장을 검사한다.

이 결과는 고정된 사례에 대한 동등성 근거다. 모든 가능한 난수와 모든 입력 조합에 대한 형식적 동등성 증명은 아니다.

## 런타임 확인 방법과 한계

Windows 실행 파일에 `--smoke`를 전달했다. 실제 플레이어 내의 진행·명령 함수를 자동으로 호출하며, 준비 미니게임의 시간 진행과 8회 성형을 거쳐 전투·결과 화면까지 실행한다. 정상 사용자의 도감은 건드리지 않는다. 이는 사람이 마우스·키보드로 플레이한 사용성 검사를 대신하지 않는다. 밸런스 통계가 아니라 기능 연동 확인이다.

첫 숨김 창 실행은 게임 진행 검증에는 통과했지만 캡처가 검은 화면이었다. 이후 보이는 창에서 다시 실행하여 실제 렌더를 확보했다. 재료 선택 화면의 텍스트/버튼 겹침을 발견해 고쳤으며, 화면 캡처는 최종 빌드로 갱신한다. 초기 검은 캡처를 성공 증거로 사용하지 않는다.

## 저장소 검증 실패

`scripts/harness_check.ps1` 다음 `scripts/verify.ps1`을 실행했다. JavaScript 검사 32개는 통과했으나 기존 Data Cleaning Toolkit의 배포 ZIP에 `data_cleaning_toolkit.xlsx`의 오래된 사본이 들어 있어 중단됐다. Unity 빌드·전투 검사와는 별개의 기존 오류이며, 이번 작업에서 해당 상품 파일을 변경하지 않았다. 따라서 **Unity 기능 검증은 통과했지만 저장소 전체 검증 완료로 표시하지 않는다.**
