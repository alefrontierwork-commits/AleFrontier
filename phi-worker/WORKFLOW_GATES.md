# Qwen 우선 단계별 검수 게이트

모든 단계는 아래 순서를 따른다.

```text
Qwen 초안·자체 수정 → 기술 검수 → Qwen v2 → 품질 검수 → 사람 승인
```

| 단계 | 기술 검수 | Qwen v2 후 품질 검수 |
|---|---|---|
| 요구사항·설계·개발·테스트·운영 | Codex | Claude |
| 납품 | Opus 5 (문서·제한사항) | GPT-5.6 Sol (스모크·보안·인수인계) |

이 정책은 Opus 5 또는 GPT-5.6 Sol 접근 권한을 자동으로 부여하지 않는다. 해당 모델을 사용할 수 없으면 사람 승인을 받아 Claude/Codex로 대체하고, 그 사실을 패킷 증빙에 기록한다.

## 단계 패킷 생성

```powershell
Set-Location C:\AleFrontier\phi-worker
python workflow_gates.py create development --output .\reports\development-workflow-gate.json
```

각 `gates` 항목에는 검수 후 `status: COMPLETE`와 비식별 증빙 경로 또는 검수 보고서 식별자를 사람이 기록한다. 순서를 건너뛴 패킷은 다음 단계 준비 상태가 될 수 없다.
