# 로보틱스 중심 전담 블로그 2주 운영안

> 2026-11-12 수익 우선 재평가: 이 계획과 프로젝트·원고는 기술 학습 초안으로 보관한다. 월 300만 원 반복 수익 목표의 실제 게시 후보는 [수요 우선 2주 주제표](blog-demand-first-two-week-plan-20261116.md)를 따른다. 검색량·조회 근거가 확보되기 전까지 새 주제도 확정 발행 목록은 아니다.

기간: 2026-11-16~2026-11-29 · 기준 기체: 실물 없는 가상 2륜 차동구동 이동 로봇 · 초기 추가 지출: 0원

## 공통 실습 시나리오

작은 로봇이 직선으로 이동하다 장애물을 만나면 멈춘다. 로봇 명령에는 좌우 바퀴 속도, 명령 시각, 비상정지 상태를 담는다. 위치 추정과 장애물 거리는 합성 입력에서 시작하고, 실제 센서·모터·ROS 2 네트워크·NVIDIA 시뮬레이터의 결과와 구분한다. 다섯 블로그가 한 시나리오의 서로 다른 책임을 맡는다.

| 채널 | 1주차 게시 후보·프로젝트 | 2주차 게시 후보·프로젝트 | 검증 범위 |
| --- | --- | --- | --- |
| 티스토리 · Anthropic | 11/16: 로봇 명령의 속도 제한·시간 초과·비상정지 요구사항을 Claude용 테스트 체크리스트로 만들고 로컬 검증 | 11/23: 비상정지 코드 검토 제안을 고장 주입 테스트로 평가 | 합성 요구사항·로컬 테스트. Claude 실제 응답은 별도 확인 |
| 블로그스팟 1 · Unity | 11/17: 2륜 차동구동 로봇의 좌우 바퀴 속도와 회전 2D 시뮬레이션 | 11/24: 주행거리 추정과 비상정지 후 재시작 차단 | Unity 에디터 코드·장면, 수치 검사. 물리 장치 없음 |
| 블로그스팟 2 · NVIDIA | 11/18: Isaac Sim 실행 전 PC의 GPU·VRAM·RAM·드라이버 적합성 진단 | 11/25: Isaac Sim ROS 2 브리지용 합성 `cmd_vel`·`odom` 메시지 계약 검사 | 로컬 장비·합성 메시지. Isaac Sim/ROS 2 실연동은 장비 확인 후 |
| 블로그스팟 3 · AWS | 11/19: 로봇 텔레메트리의 JSON 형식 검증과 오프라인 저장 | 11/26: 통신 복구 시 중복 없이 전송하는 로컬 재생 큐 | 로컬 파일·합성 데이터. AWS IoT Greengrass 배포 없음 |
| 블로그스팟 4 · Unreal | 11/20: 로봇 전방 장애물을 Line Trace로 감지하는 C++ 액터 | 11/27: 감지 결과를 비상정지 상태와 UMG 표시로 연결 | UE 5.8 컴파일 우선. Blueprint·플레이·패키지는 별도 검증 |

네이버와 워드프레스의 기존 운영은 이번 재구성에서 바꾸지 않는다. 게시일은 후보이며 검증을 마치지 못하면 미발행으로 둔다.

## 시작 순서

1. 모든 채널이 같은 로봇 명령 JSON과 합성 장애물 사례를 사용한다. 바퀴 속도 단위, 타임스탬프, 좌표계는 각 글에서 명시한다.
2. 먼저 순수 Python 수치·형식 검사를 통과한다. Unity·Unreal에서 장면을 만들고 같은 사례를 확인한다.
3. NVIDIA PC 사양을 확인하기 전 Isaac Sim 설치를 전제로 하지 않는다. 공식 요구사항상 GPU·VRAM 제약이 크므로 준비도 진단을 먼저 게시한다.
4. AWS·Anthropic 글은 해당 제품에 연결하는 설계와 로컬 검증을 구분한다. 실제 서비스 결과를 얻기 전에는 서비스 동작으로 표현하지 않는다.
5. 11/29에는 주행·정지·장애물·텔레메트리의 동일 사례가 다섯 채널에서 모순 없이 설명되는지 대조한다.

## 공식 자료

- [ROS 2 공식 문서](https://docs.ros.org/en/jazzy/Tutorials.html)
- [NVIDIA Isaac Sim 요구사항](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/requirements.html)
- [NVIDIA Isaac Sim ROS 2 연결](https://docs.isaacsim.omniverse.nvidia.com/latest/installation/install_ros.html)
- [Unity ROS TCP Connector](https://github.com/Unity-Technologies/ROS-TCP-Connector)
- [Unreal Line Trace](https://dev.epicgames.com/documentation/unreal-engine/using-a-single-line-trace-raycast-by-channel-in-unreal-engine)
- [AWS IoT Greengrass V2](https://docs.aws.amazon.com/greengrass/v2/developerguide/)
