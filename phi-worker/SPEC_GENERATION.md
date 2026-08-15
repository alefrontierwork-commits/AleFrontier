# PC 기술 명세 변환

`spec_generator.py`는 노트북에서 확정된 비민감 요구사항을 받아 Qwen이 기술 명세 **초안**으로 바꾸는 기능이다. 코드 작성, 외부 도구 연결, 배포는 하지 않는다.

```powershell
Set-Location C:\AleFrontier\phi-worker
python spec_generator.py .\data\technical-requirement.example.json --output .\reports\technical-spec-draft.json
```

검수 의견 반영 다음 버전:

```powershell
python spec_generator.py .\data\technical-requirement.example.json `
  --claude-review .\reports\validated-claude-review.json `
  --codex-review .\reports\codex-review.json `
  --output .\reports\technical-spec-draft-v2.json
```

출력은 항상 `HUMAN_SPEC_APPROVAL_REQUIRED` 상태다. Claude는 업무·위험 관점에서, Codex는 구현·보안·테스트 관점에서 의견을 남기고, 사람이 최종 명세를 승인한 뒤에만 실제 구현을 시작한다.
