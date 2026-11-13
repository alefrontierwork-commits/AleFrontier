# Claude에 전달할 검토 프롬프트

다음 합성 요구사항을 테스트 가능한 체크리스트로 바꿔 주세요. JSON 배열만 반환하고 각 항목에 `requirement_id`, `test`, `expected`를 넣으세요. 요구사항을 추가하거나 누락하지 마세요. 예상 결과는 관찰 가능한 문장으로 쓰세요.

- R1: 빈 제목은 저장하지 않는다.
- R2: 같은 작업 ID는 중복 저장하지 않는다.

결과를 `sample.json`의 `checklist`에 넣고 `python checklist.py sample.json`으로 구조를 검사합니다. 이 검사는 Claude 답변의 정확성을 보증하지 않으므로 사람이 테스트 타당성을 따로 확인합니다.
