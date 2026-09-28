# Industrial power facility visual pass

## Goal
Turn the existing Outant UE5 graybox into a recognizable low-poly industrial power facility, with real Unreal map and rendered evidence.

## Current handoff (2026-09-26)

- The user clarified that this map is Zone 1, the exterior opening area. Full sequence: exterior; north facility interior; underground bunker armory; south facility interior; underground bunker computer room; underground bunker control room.
- Zones 2–6 are not implemented by this task. Current population is 6 guards, 4 junior researchers and 2 senior researchers within Zone 1.
- Environment/model save-reload and capture reports pass. Runtime playability remains unverified; repository verification remains blocked by the unrelated product ZIP mismatch.
- NORTH ACCESS signage and a north-interior entry objective were proposed but have not been implemented.
- Consolidated Korean handoff: outputs/industrial_powerplant_20260926/WORK_RECORD_KO.md. Historical stop/failure records below describe earlier attempts, not a current editor-execution block.

## Scope
- Isolated working copy under outputs/industrial_powerplant_20260926/OutantLevelDemo.
- New map, materials, industrial silhouettes, route-specific decoration, cameras.
- Preserve source project and baseline map. No new combat or quest functionality.

## Inputs and evidence
- Existing OutantLevelDemo project, build script, and isometric capture.
- User selected industrial power generation facility theme.

## Acceptance criteria
- [x] New map saves and reloads in UE 5.7.
- [x] Cooling towers, turbine equipment, service catwalk and pipe channel are distinguishable.
- [x] Actual engine renders inspected; source graybox retained.
- [x] scripts/harness_check.ps1 passes (10 required artifacts and policy links).
- [ ] scripts/verify.ps1 passes.

## Risk and authority
- LOW: local reversible copy and new map. No uploads or external publishing.
- Editor launch subject to environment approval where required.

## Completion record
- Status: INCOMPLETE; engine retries paused for human review under docs/security.md.
- Files: isolated project copy; Scripts/build_power_facility.py; Content/PowerFacility material assets and initial map copy.
- Python AST syntax validation: PASS. Industrial scene build/render/reload: NOT COMPLETE.
- Attempt 1: sandbox engine startup failed because no writable cache nodes were available (build.log).
- Attempt 2: elevated engine startup also failed on cache graph (build_elevated.log).
- Attempt 3: -DDC-ForceMemoryCache passed startup, loaded baseline map, saved an initial new map copy and 14 material assets, then EXCEPTION_ACCESS_VIOLATION in EditorFramework/UnrealEd (build_memory.log). Exact offending editor operation is unknown. Earlier progress/event wording placed the crash at map loading; the final log shows materials had already saved.
- harness_check.ps1: exit 0. verify.ps1: exit 1 after 32 JavaScript tests passed; unrelated product validator reports delivery ZIP contains a stale copy of data_cleaning_toolkit.xlsx. No unrelated product files changed.
- Next proposed step, subject to human review: run the builder through a full editor session, with staged operation logs, rather than the Python commandlet. Do not treat generated material files or the initial map copy as a completed facility.

## Resumed work (user explicitly authorized continuation)

- Full-editor execution generated the geometry without the commandlet crash. First reload check caught that save_map had not switched the active editing world. Fixed with explicit load_level(MAP), restored the copied baseline from source, then rebuilt.
- build_editor_v2.log / power_facility.json: PASS. New map reload contains 547 actors, including 405 new meshes, 12 original dummies and 4 cameras.
- capture_editor_v2.log / capture_report.json: four 1600x900 engine screenshots produced. Inspected overview, entry, turbine and cooling views.
- Actual captures showed crushed shadows. Added a shadowless fill light and adjusted camera exposure in refine_power_lighting.py. Saved-map reload passes with 548 actors (lighting_refinement.json).
- Original source and retained working-copy baseline map SHA256 both EE889680081DEC3F4EC5633B6BC84E9A4B177438A02E6E94644906E52BA97239.
- Runtime playtesting and navigation validation are not performed. Existing low-route dummies intersect the floor in the captured baseline-derived placement; this visual pass does not claim to resolve inherited gameplay issues.
- Repository verify.ps1 still fails on the unrelated existing stale product workbook inside delivery ZIP. Overall task is not marked fully verified.

## Dark atmosphere revision

- User requested a darker background and atmosphere. Retained daylight map backup, reduced cool ambient lighting and added dark sky geometry, 11 warm/cyan worklights and emissive control glazing.
- First run stopped before map save on renamed fog color property. Installed UE5.7 header confirmed FogInscatteringLuminance; corrected property.
- night_pass.json: PASS; saved-map reload contains 582 actors, 11 worklights and dark backdrop. Night renders use a separate output folder.
- Runtime playtesting remains outside this visual revision. Repository verification retains the unrelated stale workbook ZIP failure.

## Low-poly monster visual revision

- User requested low-poly monsters to place in the facility. Added reusable Breacher, Sentry and Warden static meshes and replaced visuals on the existing 12 patrol actors (6/5/1).
- Reload checks in robots.json PASS: mesh references, unchanged positions/patrol flags and visual collision disabled.
- First builder run saved facility replacements but crashed while saving the showcase. Replaced a cross-map camera-settings struct reference with camera-owned settings; second builder run passed and rendered four showcase views.
- Triangle-budget check initially failed for the Sentry mesh. Added measured LOD0 reduction. robot_mesh_stats.json PASS: Breacher 1920 triangles, Sentry 1200, Warden 1200; five material slots each.
- New separate showcase map and saved in-map close-up camera. Rigid visuals only; no skeletal animation or new combat logic. Runtime behavior not verified.
- See outputs/industrial_powerplant_20260926/ROBOTS.md for asset paths and reproduction.

## Human researcher population

- User requested one robot type on the exterior, junior researchers in the middle, and senior researchers deepest inside.
- Added two rigid humanoid low-poly meshes: visible skin/hair, short coat and cyan probe for Junior; long coat and amber electrical equipment for Senior. Each measured 1800 LOD0 triangles. Retained Sentry (1200 triangles) as the single guard type.
- Saved-map reload report researcher_population.json PASS: 6 exterior/perimeter guards, 4 central juniors, 2 seniors at the control-facility approach; all original positions and patrol flags preserved.
- Pre-change map backup retained. New placement cameras and documentation in RESEARCHERS.md. No skeletal animation or new researcher combat logic; runtime patrol not validated.
- harness_check.ps1 PASS (10 artifacts); verify.ps1 FAIL after 32 JavaScript tests passed, same unrelated stale workbook in product delivery ZIP. Overall verification remains incomplete.
- Visual review follow-up: moved the Junior camera away from the foreground turbine and moved ENEMY_M04_melee to (1600,950,390) for equipment clearance. All other positions retained.
