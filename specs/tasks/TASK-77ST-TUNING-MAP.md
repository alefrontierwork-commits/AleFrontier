# TASK-77ST-TUNING-MAP: Illegal tuning workshop map

## Top-down L-shaped revision (2026-10-13)

- User requested a top-down camera and an L-shaped layout inspired by a winding, wall-defined dungeon reference. New map `/Game/TuningShop/Maps/L_ZeroTopDown` preserves the prior `/Game/TuningShop/Maps/L_TuningRun` file.
- Start/map/unlock console at the elbow (0,0). An 800 cm main corridor extends west, then south on the top-down image. Intake (-2600,1800), Parts (-5200,1800), Workshop (-1800,4200), Dyno (-1800,6800) branch from this spine; Dispatch (0,9800) is at its end. Four room-entry gates open together. Existing workshop props remain; low L partitions create alternative approaches. Boundary walls are generated from contiguous floor cells to avoid sealed entrances.
- Play camera faces directly downward; original map retains its quarter view. New map uses named marker positions for final gate, automatic arrival, and no-return gate. Existing four-motif progression and Clear fade are retained. This revision does not implement runtime room randomization.
- Native build and gameplay state smoke passed. `TuningLayoutSmoke_top.log` records actual pawn travel to each room entrance interior and back to hub (8 legs), with enemies disabled only for this navigation test. It is not an uninterrupted human combat playthrough. `TuningSmokeTest_top.log` separately passes combat, rest, four motifs, escalation, final entry/no-return/exit.
- Real game captures: `Foundry/Saved/Screenshots/TopDown_Play.png` and `TopDown_Layout.png`. Rebuilt lighting for top-view readability and rotated floor text. Build scripts: `build_topdown_l.py` and `polish_topdown_readability.py`.

## Clear presentation (2026-10-13)

- Winning through the exit console hides gameplay HUD and cursor, stops the current movement request, and prevents subsequent click movement. The world fades to black over 1.5 seconds; centered white `Clear` fades in from 0.6 to 1.5 seconds and remains displayed. Defeat does not trigger this overlay.
- `-TuningClearPreview` runs the existing complete progression smoke and captures the real HUD at intermediate/final transition stages, then exits. `clear_preview.log` reports TUNING_SMOKE_PASS; visually inspected `Foundry/Saved/Screenshots/Clear_Fading.png` and `Clear_Complete.png` confirm the darkening world and centered text on a fully black screen.
- FoundryEditor Development build passed (`evidence/clear_build.log`). Required repository checks are recorded in `evidence/clear_repo_verify.log` and the work-event log.

## Doorway collision repair (2026-10-13)

- Reproduced the reported two-motif state: Workshop and Intake collected, Dyno approach stopped at y1476 with a partial path ending y1520. A capsule sweep hit `Visual_Dyno_FrontKick`. Saved Parts trim/pillar also crossed the north doorway and had collision enabled.
- Split north/south decorative trim around 480 cm openings, moved central decorative pillars/lights beside doors, and moved the Parts engine clutter out of the approach. Base walls and gameplay gates retain their collision. Visual-only meshes now persist the NoCollision profile, actor collision off, and navigation relevance off. Updated decoration generators to preserve these settings.
- Rebuilt navigation in a fully initialized editor via `rebuild_doorway_nav_editor.py`. Commandlet-only rebuilding produced unusable nav data and was replaced by this editor procedure. Saved map: 505 actors.
- Extended `-TuningGateMoveSmoke` from corridor-only destinations (1300 cm) to room-interior destinations (2250 cm), requiring at least 2100 cm actual pawn progress. `-TuningTwoMotifRoutes` stages two cleared rooms using enemy hit/interaction APIs before testing. Setup and between-route repositioning are teleports; each tested hub-to-room route uses the same movement function as mouse clicks.
- PASS: `doorway_full_editor_check.log` confirms all four room interiors at two motifs; `doorway_zero_final.log` confirms all four at zero motifs. Both check initial gate blocking before unlock. Final saved-map verifier passes all visual collision and doorway-clearance checks. Full gameplay state smoke passes four motifs, escalation, final entry, no-return, and exit (`doorway_full_state.log`). These are automated checks, not a continuous human playthrough.
- FoundryEditor Development build passed (`doorway_build.log`). Required `scripts/harness_check.ps1` and `scripts/verify.ps1` passed; final rerun is recorded in `evidence/doorway_final_repo_verify.log` and the work-event log.

## Korean hub guidance (2026-10-13)

- Added a persistent Korean sequence: collect the blank map at the workbench, activate the bay-access console, then choose a room. The current objective and interaction hints change after map pickup and unlocking.
- Screen-space labels point to the actual map table and access console. The current target is gold, the pending console is gray, and completed markers disappear. Labels reserve space for the map HUD.
- The HUD uses the engine's bundled DroidSansFallback runtime font, including Korean glyphs. `-TuningGuidePreview` produces three real rendered screenshots in `Foundry/Saved/Screenshots/Guide_*.png` for start, map acquired, and unlocked states; this flag is only for visual QA.

## Goal

Create a new Unreal Engine level for the agreed one-run, five-room illegal tuning workshop concept while preserving the existing Foundry map.

## Scope

- In scope: central connector, four interchangeable workshop room identities, final dispatch room, blockout props, sightlines, motif interaction markers, rest markers, player start, navigation bounds, and evidence capture.
- In scope: verify what the new level actually supports in Unreal Engine and distinguish visual markers from functioning gameplay.
- Out of scope: five selectable difficulty settings and XP/currency rewards.

## Inputs and evidence

- Existing project: `outputs/77st_ld_20261012/Foundry/Foundry.uproject`.
- Existing reference map: `/Game/Foundry/Maps/L_FoundryRooms`.
- User-approved room roles, topology, motif sequence, rest behavior, and final-room lock in this conversation.
- Player view: fixed southwest quarter view. Keep near-side walls below the view line so room enemies and motif objects are readable.

## Acceptance criteria

- [x] The existing Foundry map remains present.
- [x] A separate TuningShop level loads in UE 5.7 and contains a hub, four room identities, and a final room.
- [ ] Quarter-view occlusion is checked in a live player camera. The blockout wall-height rule is implemented, but playable camera framing is not yet confirmed.
- [ ] Captures show the full layout and each distinct room. Top, hub, intake, and parts captures exist; UE exited during the remaining captures.
- [x] Core one-run state progression is supported by a headless game-mode smoke test: map pickup, attack, room clear, motif interaction/UI state, rest, two-motif escalation, four-motif final entry, no-return gate relocation, and final exit condition. Manual input playthrough and runtime room permutation remain unverified.
- [x] `scripts/harness_check.ps1` passes, followed by `scripts/verify.ps1` after allowing its synthetic Git fixtures to write temporary `.git` directories.

## Risk and authority

- Risk level: MEDIUM (local Unreal project modification).
- External action required: NO.
- Sensitive-data handling: Do not copy applicant documents or private data into the new level or event log.

## Completion record

- Status: INCOMPLETE. The saved UE map is a verified blockout; a playable run is not implemented.
- Files changed: `build_tuning_map.py`, `capture_tuning_map.py`, `verify_tuning_map.py`, `/Game/TuningShop/Maps/L_TuningRun`, TuningShop materials, this task file, and local evidence/captures.
- Verification command and result: UE 5.7 build exited 0 with local DDC; UE 5.7 independent reload exited 0 and found 159 actors; `scripts/harness_check.ps1` exited 0; `scripts/verify.ps1` exited 0 with 293+18+1 Python tests, 32 JS tests, and 132 formula cases after a sandbox Git-fixture failure. GUI capture stopped with exit 3 after four exports, then a targeted retry also exited 3.
- Evidence produced: `evidence/tuning_map_build.json`, `evidence/tuning_map_verify.json`, and four `ue_shots/tuning/*.png` captures.
- Remaining risks: No actual playthrough; four room identities are fixed in the saved layout seed and only change when the builder is rerun; no combat, interaction, map UI, rest, or win/lose logic. The full-layout capture clips the north and south edges.
- Confidence: HIGH for saved blockout structure, LOW for gameplay and complete visual QA.

## Quarter-view revision (2026-10-12)

- Rebuilt the map for a fixed southwest quarter-view composition: south and west room/corridor walls are 110 cm; north and east room/corridor walls remain 380 cm. Near-side doorway lintels were removed to expose room interiors.
- UE 5.7 editor build and independent map reload both exited 0. The reload checked the 110/380 cm hub walls and both isometric review cameras; see `evidence/tuning_map_verify.json`.
- The TopDown template remains the assigned game mode. The live player-camera angle and occlusion have not been confirmed in PIE, so this revision establishes map visibility geometry rather than a verified playable quarter-view camera.

## Live capture follow-up (2026-10-12)

- Goal: record a real game-mode movement clip from `/Game/TuningShop/Maps/L_TuningRun` and verify that the character changes position on screen.
- The game-mode viewport launched and displayed the map from a quarter view. Its first run showed `NAVMESH NEEDS TO BE REBUILT`, so navigation generation was changed to Dynamic before attempting the clip.
- Combat, motif collection, rest, and final-room completion are outside the implemented runtime and must not be described as filmed gameplay.
- Game mode loaded the map with `BP_TopDownGameMode_C`; the viewport screenshot shows the character and a quarter-view scene. Dynamic navigation removed the initial navmesh rebuild warning.
- Three input attempts did not move the character: (1) posted mouse click before navigation rebuild, (2) posted mouse click after dynamic navigation, (3) synthetic window activation followed by mouse click. The capture shell has no foreground desktop window (`GetForegroundWindow` returned 0), so input delivery is the suspected blocker. No fourth autonomous input attempt is planned without human review.
- `record_tuning_game.ps1` captures the visible Foundry window with `PrintWindow`; `encode_tuning_frames.py` converts frames to MP4 and decodes the result for a frame-count check. A 2-second pipeline check passed (8/8 decoded frames at 1296x759), but this is an idle diagnostic clip, not gameplay evidence.
- Next action: a human operates the live game window while the prepared recorder captures movement; verify changed character position before describing any output as a gameplay clip.
- On request, Unreal Editor was relaunched with `L_TuningRun` and the log confirmed the map load. The user reported that the window was not visible. The editor then exited with `WindowsPlatformCrashContext.EngineUnhandledExceptionFilter` and status 3; the cause is unknown. The saved `evidence/editor_relaunch.png` is a local window capture, not evidence that the user saw the editor.
- Status: BLOCKED on a user-visible interactive Unreal session. No actual movement video has been produced. Do not repeat the same GUI launch/capture attempt without a changed environment or human review.

## Original prop pass (2026-10-12)

- User requested recognizable placed objects before gameplay recording. Blender 5.1 generated eight original FBX static meshes: two tuned-car colorways, parts rack, hydraulic lift, dyno rollers, workbench, records terminal, and shipping crate.
- Unreal imported the eight meshes into `/Game/TuningShop/Meshes`. A commandlet import crashed on a Slate assertion after saving the first mesh; the GUI import wrote all eight assets and its report, then exited with a separate shutdown error. Independent UE commandlet reload and map validation confirmed all referenced assets and expected sizes.
- The map now uses 19 instances of these meshes across the hub, four workshop rooms, and final dispatch. Procedural material updates removed broad self-illumination from floor, walls, and most props; neutral lights were reduced for quarter-view contrast.
- UE 5.7 map build exited 0. Independent reload exited 0 with 134 actors and eight representative prop identity/scale checks. A game-mode frame shows the new hub workbench and improved contrast. Room-level visual framing and user-driven gameplay capture remain to be checked.
- Gameplay logic remains outside this prop pass: combat, motif interactions, rest, per-run permutation, and final-room completion are still not functional.

## Room-detail modeling pass (2026-10-12)

- User reviewed the live Workshop screenshot and found the map too sparse. Blender 5.1 produced seven more original low-poly static meshes: tire stack, tool cabinet, air compressor, engine pallet, exhaust rack, oil drum, and engine hoist. The project now has 15 original prop mesh types.
- The seven new FBX files imported into `/Game/TuningShop/Meshes`; `evidence/tuning_prop_import.json` records their material slots. The rebuilt map adds 25 instances across the four ordinary rooms, dispatch room, and start hub. The hub received four corner props after a live game frame showed its first impression remained bare.
- UE 5.7 map build and independent reload exited 0. `evidence/tuning_map_build.json` and `evidence/tuning_map_verify.json` both report PASS with 166 actors; the independent check verifies representative new mesh identities and dimensions.
- The automated editor scene-capture attempt did not produce new room images. A later live game-mode frame (`evidence/frames_20261012_233223/frame_0000.jpg`) shows the revised Workshop with its compressor, engine hoist, crate, and existing car/lift visible; the hub and other rooms still need visual review at the final layout. These mesh additions do not implement enemy combat, motif interaction, rest, or final-room logic.

## Runtime gameplay pass (2026-10-12)

- Added a native Foundry runtime module while preserving the original Foundry level and its global game mode. `/Game/TuningShop/Maps/L_TuningRun` now selects `ATuningGameMode`, retains the TopDown Blueprint pawn/controller, and starts `ATuningRunDirector` plus a Canvas HUD.
- Modeled and imported `SM_RogueMechanic`. The director replaces 16 tagged enemy spawn markers with visible, damageable actors: three in each ordinary room and four in final dispatch. They remain passive beyond 650 cm, chase within that radius, and damage the player in melee. `F` attacks the nearest enemy within 450 cm; `E` interacts with the blank map, room console, or final exit; `R` restores health and energy inside a cleared room. Enemy movement is direct and does not use a navigation path.
- The blank map appears on the HUD after pickup. A room console yields its distinct drawn symbol only after all three local enemies die; acquisition order is unrestricted. At two symbols, surviving ordinary-room enemies gain health and damage. At four, the player moves automatically to final dispatch and the gate moves to the exit threshold to block return. The final exit console opens after all four final enemies die.
- UE 5.7 `FoundryEditor` and `Foundry` Development targets both compile. Independent editor reload checks the native game mode, robot mesh, and 26 gameplay tags in the saved map. A headless game-mode run with `-TuningSmokeTest` logs `TUNING_SMOKE_PASS map=1 attack=1 rest=1 unordered_motifs=4 escalation=1 final_entry=1 no_return=1 final_exit=1` after executing the state transitions; see `evidence/tuning_runtime_smoke.log`.
- Live game captures show the HUD at run start, a colored mechanic attacking in Workshop, one Workshop symbol drawn on the map, and all four symbols at final entry (`evidence/frames_20261012_235414/frame_0000.jpg`, `frames_20261012_235451/frame_0000.jpg`, `frames_20261012_235601/frame_0000.jpg`). The preview flags teleport or advance state for visual QA; they are not a human-played run.
- Remaining work: manually confirm F/E/R input and click movement through a full run; improve combat feedback and AI pathing around props; implement room placement randomization on each run; replace blockout floor/walls and text markers with final art. Five selectable difficulties and rewards remain deferred by user scope.

## Player attack input repair (2026-10-13)

- The previous runtime smoke test called `Attack()` and `Interact()` directly. The available live log showed input bindings initialized but no F attack event, so it did not establish that the player could kill an enemy with a key press.
- The tuning map now uses `ATuningPlayerController`. Its input component owns click navigation and F/E/R actions and forwards the gameplay keys to the director. F attacks the closest enemy within 700 cm, slightly beyond the enemy's 650 cm detection distance. A brief orange attack trace and hit/defeat message make the result visible.
- Both UE 5.7 Development targets compiled. A separate controller-input smoke run delivered F and E through `APlayerController::InputKey`; the log records `TUNING_KEY_F_RECEIVED`, enemy damage, `TUNING_KEY_E_RECEIVED`, map pickup, and `TUNING_INPUT_SMOKE_PASS` in `evidence/tuning_input_smoke.log`. The full state smoke again passed the room-clear gate, four symbols, escalation, final entry, and final exit in `evidence/tuning_runtime_smoke.log`.
- Manual keyboard input, cursor navigation, and an uninterrupted player-driven run still need to be confirmed in the visible game window. The input smoke is a controller event test, not a physical keyboard test.
- Repository verification followed the required order: `scripts/harness_check.ps1` exited 0 (10 required artifacts and policy links), then `scripts/verify.ps1` exited 0 (product gate; Python 293+18+1 passed). The updated map started in game mode with `TUNING_CONTROLLER_INPUT_READY` and 16 enemies; the current process has not supplied evidence of human key presses.

## Click movement repair (2026-10-13)

- The user showed the game running but reported that click movement did not work. A controller movement smoke run reproduced it: `TUNING_MOVE_NO_NAV`, zero movement. The saved map had a `NavMeshBoundsVolume`, but no usable generated navigation data in game mode.
- Configured the native controller for a visible, unlocked mouse cursor in Game and UI input mode. Click handling now logs receipt and world hit status, projects the destination onto navigation, and submits a move request. This separates missing mouse input from missing paths during further live checks.
- Rebuilt and saved navigation for only `/Game/TuningShop/Maps/L_TuningRun` using UE's `ResavePackages` commandlet with `-MapOnly -PackageSubString=L_TuningRun -BuildNavigationData`. A backup of the earlier `.umap` is in `evidence/L_TuningRun_before_nav_build.umap`. Run the same navigation build after rebuilding the map geometry.
- UE 5.7 `FoundryEditor` and `Foundry` Development targets compiled. A fresh game-mode movement smoke logged `TUNING_MOVE_REQUEST` and `TUNING_MOVE_SMOKE_PASS distance=256.2` in `evidence/tuning_move_smoke.log`. Independent map reload passed with 166 actors, and F/E input and full run-state smoke tests still pass in their evidence logs.
- A physical mouse click in the visible game window remains the final input check; the movement smoke issued a destination directly through the controller.

## Zero Chop Shop visual pass (2026-10-13)

- Kept the five-room runtime level and its 26 gameplay tags. Backed up the previous `.umap` at `outputs/77st_ld_20261012/evidence/L_TuningRun_before_visual_pass.umap` before editing.
- Added original concrete and painted-steel surface textures with oil marks and vertical wear, floor plate seams and drains, work-zone markings, wall bands, bay lights, and room-specific industrial details. Reused modeled garage props along room edges while disabling collision on every new visual actor. The saved map contains 496 actors.
- A UE-rendered 1600×1000 Workshop quarter-view is at `outputs/77st_ld_20261012/ue_shots/tuning/Tuning_Workshop_Iso.png`. It confirms a denser work bay, weathered floor, marked lift space, and adjusted palette. Top-view exports for the hub and all five room identities are under `ue_shots/tuning/`.
- Independent UE reload at `evidence/tuning_map_verify.json` passed after the final warm-texture import: the game mode, original props, 110/380 cm wall heights, and 26 gameplay tags remained intact. A game-mode state smoke also passed on the final map (`TUNING_SMOKE_PASS` for map pickup, attack, rest, four motifs, escalation, final entry and exit).
- The original concept art is a detailed cinematic target. This implementation remains a stylized low-poly level: the cars, mechanics, and small tools are not yet at the concept image's geometry and material fidelity. The Workshop screenshot is an editor scene capture, not a playable run recording.

## Recorded one-run demonstration (2026-10-13)

- Fixed a playable-camera exposure mismatch discovered in a short window capture by adding an unbound post-process volume to only the tuning map. Updated its hub floor title to `ZERO CHOP SHOP`. A second live capture confirmed the garage floor texture and HUD are legible.
- Added an opt-in `-TuningRecordRun` demonstration driver. It dispatches the existing F/E/R controller inputs for map pickup, enemy attacks, four motif consoles, safe-room rest, and final exit. It stages the player at each room and enemy, so the video shows genuine runtime state changes but **does not prove continuous walking between rooms or human input**. Normal play without that launch flag is unchanged.
- `evidence/zero_chop_shop_full_run_20261013.mp4` is the 75-second raw window capture. `evidence/zero_chop_shop_playthrough_20261013.mp4` trims idle setup to 63.7 seconds and labels it `AUTOMATED PLAYTHROUGH`. The latter decodes all 382 frames at 6 fps and 1296×758; see `evidence/zero_chop_shop_video_qa.json`.
- The runtime log reached `TUNING_RECORD_RUN_PASS map=1 attacks=1 motifs=4 escalation=1 final=1 exit=1`. Sample frames were checked at hub start, three symbols with combat, and final `RUN CLEARED - EXIT OPEN`. The video has no audio.

## Central start and room access console (2026-10-13)

- The player start is now at the center of the hub `(0, 0, 100)`. The map workbench moved north to leave the spawn clear. A distinct access terminal is at `(-350, 0, 0)`.
- Four visible collision gates span the hub's north, south, east, and west corridors. At run start they are locked. After picking up the blank map, interacting with the hub access terminal opens all four gates; the four ordinary rooms remain available in any order. The HUD displays `BAYS LOCKED` or `BAYS OPEN`.
- The final room still opens only after four symbols, and its no-return rule is unchanged. A saved-map backup is at `evidence/L_TuningRun_before_hub_unlock.umap`.
- `FoundryEditor` and `Foundry` Development builds passed. Independent map verification found 497 actors and the required hub tags and central start. The runtime smoke passed with `room_unlock=1`, including map, combat, four motifs, rest, final entry, and exit. The movement smoke passed for a 256 cm hub path. A continuous manual mouse-click playthrough has not been verified yet.
- A route test exposed a pre-existing navigation seam and a decorative steel pillar across the north exit. The four hub corridor floors now overlap the hub, four explicit navigation links bridge the thresholds, and the hub doorway decoration was removed. Gate meshes stay physical barriers while locked but do not cut permanent navmesh polygons.
- After the access terminal opened the gates, autonomous `SimpleMoveToLocation` reached beyond all four thresholds: north `y=1257`, east `x=1256`, south `y=-1256`, west `x=-1256`. Before unlocking, the same north request did not cross. The final log records `TUNING_GATE_MOVE_PASS locked=1 unlocked_routes=4`. This is a runtime path test, not a human mouse click test.

## Two-information branching layout (2026-10-13)

- Active map: `/Game/TuningShop/Maps/L_ZeroIntel`; both startup map settings now select it. Previous maps are retained.
- Fixed start `(0,0,100)` leads to information 1, an 800 x 400 cm passage, and a junction. Rooms are 1600 x 1600 cm. Information 2 is east; optional preparation is south of information 2; boss is north of the junction.
- Both engine information sheets are obtained with E within 250 cm, without a monster-clear requirement. The HUD uses actual engine mesh captures from two viewpoints. Old four-symbol rules do not run in this map.
- The second sheet starts a 2-second boss-door camera shot and lowering animation, excluding that time from reward timing. The camera returns to the player without teleporting them. They may enter immediately or visit preparation. Crossing into the boss room closes the return door.
- Preparation is available once per run at its station: HP/energy restored and attack damage doubled. Health recovery is unavailable elsewhere; energy retains normal passive regeneration. These numerical values are provisional balance settings.
- Boss has 24 hit points and activates on entry. Defeating it triggers the black fade and centered Clear. Reward multiplier is `1 + 0.5/(1+entrySeconds/60) + 0.5/(1+fightSeconds/30)`, applied to base 500 XP and 1000 currency. Rewards are session result values, not a persistent account inventory. Difficulty-selection implementation remains outside this revision.
- `FoundryEditor` build succeeded. `-IntelSmoke -IntelPreview` passed acquisition, duplicate prevention, cinematic/no teleport, support-only recovery, one use, double damage, final entry and Clear/reward state checks. Its combat setup uses teleports/direct damage; it is not a human playthrough.
- `-IntelNavigation` walked seven successive targets with SimpleMoveToLocation, including the corridor, both information interactions, preparation, and boss entry. Guards are disabled only in this test. `evidence/intel_navigation_pass.log` records `INTEL_NAV_PASS`.
- Engine cards, door shot, and Clear result were inspected in rendered screenshots in `Foundry/Saved/Screenshots/Intel_*.png`. Balance and full human combat playthrough remain to be evaluated.

## Camera visibility and compact HUD (2026-10-13)

- For L_ZeroIntel, the top-down spring arm increased from 2600 to 3400 cm. FOV stays 60 degrees. Other maps retain their existing camera distance.
- Replaced the tall right-hand information stack with two horizontal 110 x 126 px cards, compacted the status panel to 320 x 126 px, and made sizes responsive down to 80 percent for narrow viewports. Bottom UI now contains only the context prompt and fits its text width. Panels use reduced opacity.
- Off-screen information targets no longer draw a long line over the map or cards. Visible targets receive a small local E label outside the top HUD region.
- FoundryEditor build passed. The rendered 888 x 500 compact HUD shows both engine images with the map center clear. Existing Intel smoke passed progression and ending. Evidence: camera_build.log, camera_ui_preview.log, Intel_CompactHUD.png.

## Ordinary enemy count and workshop props (2026-10-13)

- L_ZeroIntel now has four ordinary guard spawns (previously two): two in the junction and two in information room 2. Boss count remains one.
- Restored 42 workshop props across 14 mesh types, including cars, a lift, workbenches, shelves, tool cabinets, tires, drums and a compressor. Central travel bands, the short corridor and interaction approaches are kept clear. Existing engine pallet moved to (2250,650) to separate it from the car.
- Reproducible editor script: outputs/77st_ld_20261012/restore_intel_props.py. Original map backup: evidence/L_ZeroIntel_before_props.umap. Counts: evidence/intel_dressing.json.
- Rendered overview and gameplay images inspected. Runtime navigation passed all seven legs, both information interactions, preparation and boss entry. Guard AI is disabled only for this movement check; human combat balance remains unverified.

## Twelve ordinary enemies (2026-10-14)

- Increased ordinary enemies from 4 to 12: junction 4, information room 2 has 5, preparation area 3. Boss remains 1. Start, information 1 and the short passage retain their previous layout.
- Preparation is now an occupied combat area with the same once-per-run recovery/attack station. No new kill prerequisite was added to the station. Existing props are preserved.
- Script: increase_intel_guards.py; backup: evidence/L_ZeroIntel_before_12guards.umap. Synchronized restore_intel_props.py so later dressing rebuilds retain the 12-guard layout.

## Information 1 enemies (2026-10-14)

- Added 3 ordinary monsters in information room 1 at (1250,200), (1800,220), (2050,-350). Total ordinary enemies are now 15: information 1 = 3, junction = 4, information 2 = 5, preparation = 3; boss = 1.
- Information pickup still uses E without a kill prerequisite. Props and other area counts retain the prior configuration. Backup: evidence/L_ZeroIntel_before_info1guards.umap.
