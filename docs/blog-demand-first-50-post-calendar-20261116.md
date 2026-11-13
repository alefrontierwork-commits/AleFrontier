# 전담 블로그 평일 50편 주제표

기간: 2026-11-16~11-27의 평일 10일. 티스토리(Anthropic·Claude)와 블로그스팟 4곳(Unity·NVIDIA·AWS·Unreal)은 각각 매주 평일 5편, 2주 50편을 작성한다. 2026-11-12 사용자 추가 결정으로 네이버도 같은 날짜에 매일 1편씩 10편을 작성해 **전체 원고 계획은 60편**이다. 네이버는 주당 플랫폼 프로젝트 하나씩 [별도 주제표](naver-template-weekly-plan-20261112.md)에 따라 Figma 5편, Office 365 5편으로 배치한다. WordPress 운영은 유지한다. 원고 초안과 실제 발행 실적은 구분한다.

기존 결정인 **채널당 주 1개 프로젝트**를 유지해 프로젝트는 주 5개, 2주 10개로 잡는다. 한 프로젝트에서 독립적인 검색 질문 5개와 재현 산출물 5개를 만든다. 각 글은 앞 글을 읽지 않아도 문제와 해결법을 이해할 수 있게 작성하고, 동일한 본문을 5개로 나누지 않는다. 수요와 수익은 아직 측정되지 않았으므로 제목은 검증 전 후보로 둔다.

## 1주차: 환경 설정과 첫 오류

| 날짜 | 티스토리 · Claude | 블로그스팟 1 · Unity | 블로그스팟 2 · NVIDIA | 블로그스팟 3 · AWS | 블로그스팟 4 · Unreal |
| --- | --- | --- | --- | --- | --- |
| 11/16 월 | Claude Code Windows 설치 후 실행 확인 | Unity Input System 전환 뒤 기존 입력 오류 | `nvidia-smi` 명령이 안 될 때 확인할 항목 | AWS 무료 사용 현황을 확인하는 위치 | Blueprint `Accessed None` 오류의 원인 찾기 |
| 11/17 화 | `claude` 명령을 찾지 못할 때 PATH 확인 | Input Action을 눌러도 반응하지 않을 때 | PyTorch의 CUDA 사용 가능 여부가 `False`일 때 | AWS 비용 알림을 설정하기 전 확인할 항목 | Blueprint 변수에 참조가 비어 있을 때 |
| 11/18 수 | Claude Code 로그인·인증이 반복될 때 | PlayerInput 이벤트가 호출되지 않을 때 | PyTorch가 CPU 전용 설치인지 확인하기 | 중지한 EC2에 남은 비용 항목 확인 | 생성한 Actor 참조를 못 찾을 때 |
| 11/19 목 | Claude Code 업데이트가 실패했을 때 | UI 버튼이 새 Input System에서 반응하지 않을 때 | NVIDIA 드라이버와 PyTorch CUDA 빌드 정보 대조 | 사용하지 않는 EBS 볼륨 찾기 | Widget의 `Accessed None` 재현과 수정 |
| 11/20 금 | `claude doctor` 결과로 설치 문제 분류 | 에디터에서는 되지만 빌드에서 입력이 안 될 때 | CUDA Toolkit과 PyTorch 런타임의 역할 구분 | S3 보관 객체·요청 비용 확인 절차 | `Is Valid`를 써야 하는 위치와 한계 |

주간 프로젝트 산출물: Claude는 Windows 설치 진단 도구와 실패 사례, Unity는 입력 설정 비교 장면, NVIDIA는 읽기 전용 GPU 환경 진단기, AWS는 계정 변경 없는 비용 확인표, Unreal은 유효하지 않은 참조를 재현하는 Blueprint 예제. 각 글은 프로젝트의 서로 다른 실패 입력·수정·검증 결과를 사용한다.

## 2주차: 운영 중 발생하는 오류

| 날짜 | 티스토리 · Claude | 블로그스팟 1 · Unity | 블로그스팟 2 · NVIDIA | 블로그스팟 3 · AWS | 블로그스팟 4 · Unreal |
| --- | --- | --- | --- | --- | --- |
| 11/23 월 | Claude Code MCP 서버를 등록했는데 안 보일 때 | Unity `NullReferenceException`에서 오류 줄 찾기 | `CUDA out of memory` 메시지 읽는 법 | EC2 SSH 접속 시간이 초과될 때 | Unreal 패키징 실패에서 첫 실제 오류 찾기 |
| 11/24 화 | MCP 설정 파일 위치·범위를 혼동했을 때 | Inspector 필드가 비어 있을 때 | GPU allocated와 reserved 메모리 비교 | EC2 보안 그룹의 SSH 허용 범위 확인 | Windows 빌드 도구·SDK 오류 구분 |
| 11/25 수 | MCP 서버 프로세스가 시작되지 않을 때 | `GetComponent`가 null을 반환할 때 | 배치 크기를 줄여 OOM을 비교하기 | EC2 개인키 권한 오류와 서버 거부 구분 | 플러그인 때문에 패키징이 실패할 때 |
| 11/26 목 | MCP 서버는 실행됐지만 도구가 안 보일 때 | 씬 전환 뒤 참조가 사라질 때 | `empty_cache()`가 OOM을 해결하지 못하는 이유 | EC2 사용자 이름·공인 IP가 틀릴 때 | 누락된 맵·에셋으로 패키징이 실패할 때 |
| 11/27 금 | MCP 연결 오류를 로그와 상태 명령으로 분류 | 파괴된 오브젝트 접근 오류 재현·수정 | 추론 중 불필요한 메모리 할당 줄이기 | SSH 접속 오류별 확인 순서 정리 | Development 빌드와 Shipping 빌드 오류 비교 |

주간 프로젝트 산출물: Claude는 비용 없는 로컬 MCP 진단 예제, Unity는 참조 오류 5종 재현 장면, NVIDIA는 메모리 관찰 실험(실제 NVIDIA GPU 확인 전에는 설계·합성 단계로 표시), AWS는 자원 생성 없는 SSH 오류 분류표, Unreal은 패키징 실패 로그와 수정 사례. 독자에게 제공할 파일은 재현 가능한 원본·실패 입력·성공 확인 방법을 포함한다.

## 발행 전 수요·품질 게이트

1. 검색 의도: 제목 하나에 오류 또는 해결 작업 하나만 둔다. 검색 결과 상위 문서와 공식 자료에서 같은 문제가 실제로 다뤄지는지 확인한다. 공개 문서 존재를 높은 검색량의 증거로 쓰지 않는다.
2. 수요 측정: Search Console·블로그 통계가 없으면 미확인으로 표시한다. Google Trends 값은 상대 관심도다. 28일과 90일 노출·클릭·조회가 생기면 낮은 주제를 교체한다.
3. 독립성: 같은 프로젝트 5편이어도 각 글의 오류 재현, 입력, 수정법, 검증 로그가 달라야 한다. 내용 중복 글은 게시하지 않는다.
4. 비용: Claude 유료 호출과 AWS 과금형 자원 생성 없이 시작한다. 계정·키·고객 데이터는 글에 넣지 않는다. Windows·Unity·Unreal·PyTorch 최신 절차는 게시 직전 공식 문서로 다시 확인한다.
5. 검증: 작성된 원고와 실행한 프로젝트 결과를 구분한다. Unity·Unreal 에디터 빌드만으로 실제 플레이 성공을 주장하지 않는다. NVIDIA GPU가 없는 PC의 합성 사례는 GPU 실측으로 표기하지 않는다.
6. 수익: 월별 광고 수익, 상품 판매, 기타 전환을 채널별로 기록해 전체 블로그 합산 **매월 300만 원**과 비교한다. 조회수와 수익을 혼동하지 않는다.

## 근거와 한계

- [Anthropic 설치·인증 문제 해결](https://support.claude.com/ko/articles/14552646-claude-code-%EC%84%A4%EC%B9%98-%EB%B0%8F-%EC%9D%B8%EC%A6%9D-%EB%AC%B8%EC%A0%9C-%ED%95%B4%EA%B2%B0), [Claude Code 문제 해결](https://code.claude.com/docs/en/troubleshooting): 실제 지원 항목을 보여 주지만 검색량은 제공하지 않는다.
- [Unity Input Action](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.4/api/UnityEngine.InputSystem.InputAction.html), [Unity NullReferenceException](https://docs.unity3d.com/kr/2018.3/Manual/NullReferenceException.html): 오류 재현과 문서 검증 출발점이다.
- [PyTorch 설치](https://pytorch.org/get-started/locally/), [PyTorch CUDA 메모리](https://docs.pytorch.org/docs/main/notes/cuda.html): CUDA 사용 가능 확인과 메모리 지표의 공식 정의다.
- [AWS 무료 사용 추적](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/tracking-free-tier-usage.html), [EC2 접속 문제](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/TroubleshootingInstancesConnecting.html): 계정 상태와 접속 오류의 공식 확인 경로다.
- [Unreal Is Valid](https://dev.epicgames.com/documentation/en-us/unreal-engine/BlueprintAPI/Utilities/IsValid), [Unreal 패키징](https://dev.epicgames.com/documentation/unreal-engine/packaging-your-project): 블루프린트 참조와 빌드 로그 확인의 공식 출발점이다.
