# TASK-2026-CLAUDE-CODEX-QUALITY: Claude-first, Codex-second quality gate

## Goal

Apply the user's review order to product-pilot quality: Claude checks the evidence packet first, then an independent Codex reviewer reproduces local checks and makes the final quality decision.

## Scope

- Add local, fail-closed packet export and result-import steps for the existing product-pilot evidence.
- Preserve the existing quality gate and require exact build/verify evidence hashes.
- Do not send any packet, configure a Claude gateway, claim quality, alter the Kill Switch, or deliver externally.

## Inputs and evidence

- `PILOT-20260909-PRODUCT01` build and verify evidence.
- `phi-worker/orchestration.py` quality contract.

## Acceptance criteria

- [x] Codex second-review packet cannot be created before a recorded Claude PASS review.
- [x] Codex second-review result requires exact hashes, no unresolved findings, and recorded successful reproduction commands.
- [x] Harness passes.
- [ ] Full repository verification final summary is recorded.

## Risk and authority

- Risk level: MEDIUM.
- External action required: YES for sending the exported packet to Claude; human action or separate authorization is required.
- Sensitive-data handling: packets are sanitized and only include local evidence selected by the contract.

## Completion record

- Files changed: `phi-worker/two_stage_quality_review.py`, `phi-worker/test_two_stage_quality_review.py`, and this task specification.
- Verification command and result: focused `test_two_stage_quality_review.py` plus `test_orchestration.py` passed, 32 passed in 1.58s. `scripts/harness_check.ps1` passed. Standard full verification was started repeatedly, but its tool transcript ended at 58% without a final pytest summary; it is not recorded as a pass.
- Evidence produced: `.orchestration/evidence/PILOT-20260909-PRODUCT01/a5264984b8274732adb2c2e565f1fe38/quality-review/PILOT-20260909-PRODUCT01-claude-first-packet.json`.
- Remaining risks: an imported review records its stated provenance but cannot prove the identity of a third-party reviewer; the final quality claim remains blocked until both real reviews are available.
- Confidence: MEDIUM.

## 2026-09-09 Claude first-review result

- Claude reviewed the canonical local packet in a separate Claude chat and returned `FIX`; it did not pass the quality gate.
- Valid concerns to resolve with local evidence: include a product-deliverable digest, portable environment metadata, descriptions of each verification command's assertion, and a source-revision/provenance reference.
- The initial, abbreviated paste was not recorded as a review result because it omitted packet fields. The canonical-packet result is saved beside the packet as `claude-first-result.json`.
- Codex second review, quality completion, external delivery, scheduling, and the R&D pilot are blocked until the first review is remediated and returns `PASS`.
