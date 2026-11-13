# 로보틱스 입문 2주 프로젝트 패키지

기간: 2026-11-16~2026-11-29. 실물 로봇 없이 가상 2륜 차동구동 로봇 하나를 다섯 전담 블로그에서 서로 다른 관점으로 다룬다. 추가 지출 0원으로 시작하며, 게시물은 모두 초안이다.

| 주 | 채널 | 프로젝트 산출물 | 원고 |
| --- | --- | --- | --- |
| 1 | Anthropic·Claude | `claude/requirements.json`, `checklist.py`, `PROMPT.md` | `drafts/01-claude-robot-safety.md` |
| 1 | Unity | `unity/` 차동구동 장면·수치 검사 | `drafts/02-unity-differential-drive.md` |
| 1 | NVIDIA | `nvidia/isaac_readiness.py` 장비 진단 | `drafts/03-nvidia-isaac-readiness.md` |
| 1 | AWS | `aws/telemetry.py` 로컬 JSON 저장 | `drafts/04-aws-telemetry.md` |
| 1 | Unreal | `unreal/` Line Trace 센서 | `drafts/05-unreal-obstacle-trace.md` |
| 2 | Anthropic·Claude | `claude/fault_review.py` 고장 주입 평가 | `drafts/06-claude-fault-review.md` |
| 2 | Unity | `unity/` 주행거리·정지 유지 | `drafts/07-unity-odometry-safety.md` |
| 2 | NVIDIA | `nvidia/ros_contract.py`, `ros_messages.json` | `drafts/08-nvidia-ros-contract.md` |
| 2 | AWS | `aws/replay_queue.py` 중복 제거·충돌 탐지 | `drafts/09-aws-replay-queue.md` |
| 2 | Unreal | `unreal/` 정지 컨트롤러 | `drafts/10-unreal-emergency-stop.md` |

## 재현 및 검증

저장소 루트에서 `python -m unittest discover -s projects/robotics-blog-20261116 -p test_robotics.py -v`와 `python projects/robotics-blog-20261116/validate_drafts.py`를 실행한다. Unity는 `unity/README.md`, Unreal은 `unreal/README.md`의 에디터 확인 절차를 따른다. Python 검사 7건, Unity 에디터 배치 검사, Unreal Editor C++ 빌드는 로컬에서 통과했다. 실제 Play Mode, UMG 연결, Claude 응답, AWS 배포, ROS 2·Isaac Sim 실행, 실물 로봇은 검증하지 않았다.

기존 범용 초안은 `projects/blog-20261116/`에 보존했다. 이번 시리즈의 게시 기준은 이 폴더와 `docs/blog-robotics-two-week-plan-20261116.md`이다.
