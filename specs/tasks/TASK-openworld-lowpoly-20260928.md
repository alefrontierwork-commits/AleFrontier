# TASK: Seamless low-poly Unreal world

## Goal
Build a playable UE 5.7 low-poly world from the approved dark aerial concept, joining six outer regions and the ruined affluent center without inter-region map changes.

## Scope
- Original geometry, one elongated figure-eight highway, physical outer barriers, dark lighting, third-person traversal.
- Planning scale: 12 km east-west, approximately 12 km north-south. 500 cm/s reference walking speed.
- Single resident persistent world for this lightweight blockout. No mission logic, combat, finished interiors or production streaming/performance claim.
- Preserve existing unrelated prototype projects.

## Inputs and evidence
- Approved dark aerial image in current chat, ending exec-a760f736-b3ad-481b-9c94-2bf430e8dcfe.png.
- Installed UE 5.7, local Epic third-person Blueprint template.
- Generated layout manifest, Unreal save/reload, collision and runtime traversal evidence.

## Acceptance criteria
- [x] Six regions plus ruined center exist in one saved Unreal map.
- [x] Connected highway with grade-separated crossing and region access roads.
- [x] Ground and road collision, physical boundary barriers, playable third-person character.
- [x] Independent map reload and sampled traversal checks pass.
- [x] Open resulting project in Unreal for the user.
- [ ] scripts/harness_check.ps1 then scripts/verify.ps1 pass; report unrelated blockers honestly.

## Risk and authority
- Risk: MEDIUM, local asset generation and editor launch authorized by user.
- External action: NO. No credentials or customer data.
- Do not overwrite other prototypes or fix unrelated product release assets.

## Forbidden
- No success claims without execution evidence.
- No production zero-hitch claims based on geometry checks.

## Completion record
- Files: `outputs/openworld_lowpoly_20260928/` source, project, saved native map and evidence.
- Build: UE commandlet exit 0, 57 groups / 57,080 instances saved to L_AshCity. Third-person template class loads.
- Probe: one HISM instance survives independent save/reload.
- Verification attempt 1: commandlet scene did not report boundary ray collision; moved to actual editor physics scene.
- Verification attempt 2: editor startup stopped on Python class alias mismatch; corrected from installed C++ ScriptName metadata.
- Verification attempt 3: editor ray hit returned, but NativeBreakFunc is not exposed as GameplayStatics.break_hit_result. Official HitResult API checked; tuple extraction patch prepared. No rerun yet.
- Human review requested under docs/security.md after three attempts. User approved continuing verification. Corrected documented native-break API and callback reentrancy.
- Actual editor physics: all sampled floors and 468 boundary rays found; four crossroad steps flagged by rigid horizontal sweep. Added 45cm step allowance and eleven real-character walking samples including four road-step crossings.
- Updated 63 groups / 67,734 instances with local streets, yards and southern slum fringe.
- Final editor verification PASS: 5,783 capsule sweeps with configured 45cm step allowance, no missing floors or blocked routes, 468 blocked boundary rays, 16m grade separation.
- Runtime verification PASS: eleven 8-second tests covering seven districts plus four road-step crossings, 35.96-37.64m per test, all grounded, unchanged PIE world. Test setup teleports between sites; this is not an end-to-end walking/performance benchmark.
- Actual engine renders saved for overview, seven regions and character. Representative screenshots visually reviewed.
- Automated editor session ended after runtime PASS. Normal interactive Unreal Editor launched on AshCity/L_AshCity; process 26316 responding, interactive-editor.log recorded.
- Harness check PASS. Repository verify FAIL at pre-existing Data Cleaning Toolkit delivery ZIP/workbook mismatch; JS 32 tests passed before gate stopped.
- Confidence: saved world and sampled traversal HIGH; all-map gameplay/performance NOT EXHAUSTIVELY TESTED. Overall completion remains blocked by unrelated repository product gate.
