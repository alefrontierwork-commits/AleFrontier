# Claude용 로봇 안전 체크리스트 프롬프트

다음은 실물 로봇이 아닌 가상 2륜 이동 로봇의 합성 요구사항입니다. 각 요구사항에 대해 재현할 수 있는 입력과 관찰 가능한 예상 결과를 JSON 배열로 작성해 주세요. `requirement_id`, `input`, `expected` 필드를 사용하고 R1~R4를 빠짐없이 한 번씩 포함해 주세요. 문서에 없는 안전 성능을 보장한다고 쓰지 마세요.

- R1: 바퀴 속도 절댓값은 1.0 m/s 이하.
- R2: 0.5초보다 오래된 명령은 정지.
- R3: 비상정지는 명시적 해제 전까지 유지.
- R4: 전방 장애물이 0.4 m보다 가까우면 정지.

응답을 `requirements.json`의 `checklist`에 넣고 `python claude/checklist.py claude/requirements.json`으로 구조를 확인하세요. 이 로컬 검사는 Claude의 실제 답변을 검증했다는 뜻이 아닙니다.
