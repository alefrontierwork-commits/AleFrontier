# TASK: Ash City territory and industrial district proposal

## Goal
Record user-confirmed conquest rules and produce a reviewable 20-landmark layout with attack/defense routes for both industrial districts.

## Scope
- In scope: local design document, coordinate manifest, map comparison, district route diagrams, executable design checks.
- Out of scope: Unreal map mutation, gameplay implementation, portfolio slide replacement, external publication.

## Inputs and evidence
- User decisions in this chat, current layout.json, layout_v2.py and existing Unreal evidence.
- Existing test evidence covers sampled traversal only; does not prove conquest gameplay.

## Acceptance criteria
- [x] Ten asymmetric major landmarks per faction, none in proposed north/south wasteland bounds.
- [x] Two industrial routes per faction with faction/minor-faction encounter distinction and defense links.
- [x] Confirmed rules separated from proposed coordinates, gate membership and mission details.
- [x] Design checks and scripts/harness_check.ps1 pass.
- [ ] scripts/verify.ps1 passes.

## Risk and authority
- Risk level: LOW
- External action required: NO
- No customer data or credentials.

## Forbidden
- Do not present design checks as Unreal gameplay tests.
- Do not overwrite current map, existing screenshots or source layout.

## Completion record
- Files changed: outputs/openworld_lowpoly_20260928/territory_proposal/{build_proposal.py,verify_design.py,territory_plan.json,DESIGN.md,review.html,territory_map.png,west_industry.png,east_industry.png,design_check.json,harness_check.log,repository_verify.log}; this task; PROJECT_STATUS.md; event log.
- Verification: python outputs/openworld_lowpoly_20260928/territory_proposal/verify_design.py PASS 34/34 (design-only model).
- Verification: powershell -ExecutionPolicy Bypass -File scripts/harness_check.ps1 PASS, 10 required artifacts.
- Verification: powershell -ExecutionPolicy Bypass -File scripts/verify.ps1 FAIL after 32 JS tests passed: delivery ZIP contains a stale copy of data_cleaning_toolkit.xlsx. Existing unrelated product release mismatch; not repaired by this map proposal. Full completion remains blocked.
- Visual review: all three generated PNGs opened and inspected. No Unreal map change or engine execution.
- Remaining risks: gate membership is proposed (3 per side); travel balance, vehicle speeds, tram behavior and multiplayer tutorial protection unresolved. W/E routes are regional progression, not short missions. Source layout hash checked unchanged.
- Confidence: HIGH in recorded rules and manifest consistency; gameplay balance and actual traversal unverified.
