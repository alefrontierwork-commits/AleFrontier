# TASK-2026-MAPLESTORY-WORLDS-D10-PROTOTYPE: 원버튼 자동 디펜스 원형

## Goal

브라우저에서 실행 가능한 MapleStory Worlds 콘셉트 원형을 제공한다. 자동 방어를 관전하다가 단일 개입 버튼으로 위기를 대응하고, 처치 보상과 웨이브 보상 선택을 확인할 수 있어야 한다.

## Scope

- In scope: 로컬 HTML/JavaScript 원형, 자동 전투, 단일 개입 버튼, 정령 조각, 5웨이브 보상 선택, 정적 검증.
- Out of scope: MapleStory Worlds 업로드, 네트워크·계정·결제 연결, 실제 협동 네트워크, 영구 저장, 외부 자산 사용.

## Inputs and evidence

- Relevant files or source documents: `Git_portfolio/maplestory-worlds-core-loop/CORE_LOOP.md`, Notion D10 page.
- Required schemas, tests, or source evidence: Node.js syntax check, `scripts/harness_check.ps1`, `scripts/verify.ps1`.

## Acceptance criteria

- [ ] 브라우저에서 자동 방어, 단일 개입 버튼, 정령 조각 획득이 보인다.
- [ ] 5웨이브 보상 선택 규칙이 구현되어 있다.
- [x] `scripts/harness_check.ps1` passes.
- [x] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: LOW.
- External action required: NO for prototype build; Notion result update is separately authorized by the user.
- Sensitive-data handling: No credentials, customer data, or external assets.

## Forbidden

- Do not bypass tests or validation.
- Do not access credentials or SECRET data.
- Do not change unrelated behavior.

## Completion record

- Files changed: `Git_portfolio/maplestory-worlds-core-loop/index.html`, `Git_portfolio/maplestory-worlds-core-loop/style.css`, `Git_portfolio/maplestory-worlds-core-loop/game.js`, this task file.
- Verification command and result: `node --check Git_portfolio/maplestory-worlds-core-loop/game.js` passed; `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1` passed; `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1` passed: 179 passed, 1 skipped in 32.18s.
- Evidence produced: local browser prototype source with automatic defense, one intervention button, spirit-shard rewards, and fifth-wave reward-choice code.
- Remaining risks: browser visual/manual play verification is pending because the browser policy blocked the local `file://` URL. This task is not complete until a user can open the local `index.html` and exercise the interaction.
- Confidence: MEDIUM for static implementation and automated checks; LOW for unexecuted visual play behavior.
