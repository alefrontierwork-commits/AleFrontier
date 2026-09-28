# Dough to Journey Unity port

## Goal
Rebuild the recorded browser game as a native playable Unity game, preserving latest source rules.

## Scope
- Source: RaphaelAhn/dough-dungeon at 8bcb5bd672e6d6edcd8117aa71358d7e7cb7182c, retained in outputs/dough_to_journey_unity/source-web.
- New isolated Unity 2022.3.62f2 project and Windows player; no original project changes or publishing.
- C# rules, Korean native UI, preparation minigames, ten-round battle, ingredients, rewards, baking, persistent codex.
- Presentation recreated using native drawing and synthesized audio; not CSS/SVG pixel parity.

## Acceptance
- [x] Source-derived rules/data and C# deterministic parity checks (72 fixtures; 4487 assertions).
- [x] Unity compilation and Windows build pass.
- [x] Player smoke test and screenshots from native runtime.
- [ ] Harness and repository verification outcomes recorded.

## Important source discrepancies
- Actual code uses one slot per topping, including meat; weight reduces speed.
- Actual encounter counts total 16 ingredients, despite prose claiming 14.
- Preserve executable stretchFromHits thresholds even though the comment describes the opposite direction for poor tension.

## Status
Playable native Unity implementation and Windows build produced. Overall repository verification incomplete: harness passed, verify.ps1 stopped on the pre-existing stale Data Cleaning Toolkit workbook in delivery ZIP after 32 JavaScript checks passed.

## Delivery evidence
- outputs/dough_to_journey_unity/README.md and VERIFICATION.md describe controls, implementation, deliberate presentation differences and evidence.
- Core rules preserve source data; Unity UI and art are newly drawn procedural shapes. Original BGM, full animation and CSS/SVG rendering are not copied.
- Runtime smoke passes preparation, 10-round completion, recruitment/reward, baking and codex reload. Hidden-window capture initially failed; visible-window rerun produces real screenshots.
- Original Unreal and web projects remain untouched; no publication or commit performed.
