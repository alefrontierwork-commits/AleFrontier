# 실험실 다른 PC 이전 안내

현재 상태: 로컬 준비 단계. 비공개 GitHub 저장소와 Google Drive 폴더는 아직 연결·업로드 확인되지 않았다. 이 문서는 동기화가 이미 동작한다는 증거가 아니다.

## 동기화할 내용

- 코드, 합성 입력, 실험 방법·기대 결과·검증 기록, 의존성 목록과 버전, Unity의 Assets·Packages·ProjectSettings, Unreal의 프로젝트 파일·Config·Content·Source.
- 원본 자산·대용량 데이터·빌드 결과는 민감정보와 라이선스를 확인한 후 Google Drive의 별도 폴더에서 관리하고, 파일명·버전·해시와 저장 위치를 코드 저장소에 기록한다.
- `.venv`, Unity Library·Temp·Logs·UserSettings, Unreal Intermediate·Saved·DerivedDataCache·Binaries 및 기기별 캐시는 복사하지 않고 대상 PC에서 재생성한다. 인증정보·개인키·고객 원본 데이터는 올리지 않는다.

## Windows PC에서 최소 실험 재현

Python 3.12를 설치하고 `lab` 폴더에서 `py -3.12 -m venv .venv`를 실행한다. 이어서 `.venv\Scripts\python.exe data-cleaning-smoke\smoke.py`를 실행하면 `rows=4, missing_customer=1, duplicate_order_id=1, missing_order_id=1`과 PASS가 출력되어야 한다. 다른 운영체제에서는 Python 실행 경로가 다르며 별도 확인이 필요하다.

Unity 실험은 6000.3.24f1, Unreal 실험은 5.8.4에서 확인했다. 다른 PC에 엔진과 GPU 드라이버를 설치한 뒤 프로젝트를 열어야 한다. 플랫폼과 GPU 차이로 동일한 동작이나 성능이 보장되는 것은 아니다. 현재 화면 확인은 Unity에서만 수행했고 Unreal의 GPU 초기화와 종료는 빈 프로젝트의 명령 모드에서 확인했다.

## 연결 전 점검

기존 저장소에는 미해결 Git 충돌이 있다. 이를 자동으로 해결하거나 전체 작업물을 일괄 업로드하지 않는다. 현재 GitHub 연결 계정은 `RaphaelAhn`이며 기존 `alefrontierwork-commits/AleFrontier` 저장소에 대한 연결 도구의 접근은 확인되지 않았다. 실제 비공개 저장소와 Drive 폴더, 동기화 주기 및 충돌 처리 방식은 확인 후 정한다. 백업과 동기화는 별개이므로 이력과 복원 테스트를 준비한다.
