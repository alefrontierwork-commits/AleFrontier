# 기술 명세 검수 흐름

## 1. Claude 검수 패킷 만들기

```powershell
Set-Location C:\AleFrontier\phi-worker
python review_packet.py prepare --spec .\reports\technical-spec-draft.json --output .\reports\claude-review-packet.json
```

`claude-review-packet.json`의 `claude_review_template`만 Claude에게 전달해 채운다. 고객명·연락처·원문 문서·계정·비밀키·계약·내부 주소는 넣지 않는다.

## 2. Claude 의견 검증

`data\claude-review.example.json`을 복사해 `data\claude-review.json`으로 만들고, 예시 문장을 Claude의 실제 의견으로 교체한다. 고객명·연락처·원문 문서·계정·비밀키·계약·내부 주소는 넣지 않는다. 완성 후 실행한다.

```powershell
python review_packet.py validate-claude --review .\data\claude-review.json --output .\reports\validated-claude-review.json
```

검증된 Claude 의견이 준비되면 Codex가 구현 가능성·보안·테스트·롤백 관점에서 다음 검수를 진행한다.
