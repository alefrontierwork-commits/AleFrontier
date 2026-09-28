# Ruined Downtown — collapsed buildings and blocked routes

Original low-poly ruined-city revision. The intact city and canyon versions are preserved in their sibling output folders. No employer assets are used.

## Open
- UE 5.7 project: `RuinedDowntown/RuinedDowntown.uproject`.
- Map: `/Game/RuinedDowntown/Maps/L_RuinedRelay`.
- Blender: `Ruined_Downtown.blend`, editable individual mesh objects in named collections.
- `Previews/overview.png`, `topview.png`, `streetview.png` are Blender renders, not Unreal screenshots.
- Select and pilot `Camera_Overview`, `Camera_Relay`, or `Camera_Top` in the Unreal World Outliner.

## Changes
- Quarter-view visibility revision: central towers 04, 05, 06, 07, 14 and 15 are fully collapsed into debris no taller than 1.9 m. The central plaza and cross streets are exposed; ten perimeter towers remain standing. Pre-edit Blender source is in `Backups/`.
- Broken floor plates, missing facade bays, exposed support columns and rebar replace intact tower shells.
- Four towers have substantially reduced height; the others retain a damaged skyline.
- Large fallen floor panels and columns rest on connected, visible concrete/debris cores. These have real mesh volume rather than relying on invisible barriers.
- Collapse groups block the north terminal street, east cross-street ends, northwest street end and back alleys.
- Perimeter rubble leaves openings for the south entry and southwest exit. Central relay approaches and a route back to the west exit are reserved.

## Verification boundaries

Current revision: 10 standing damaged towers, 6 fully collapsed building sites, and 43 rubble closure groups; 3,704 mesh objects, 48,048 triangles, 8 FBX exports. The overview was visually inspected after central collapse. Blender update and focused Unreal reimport exited 0; route checks again passed 39 clear route rays and 215 blocked closure rays. Current dimensions/counts are in `evidence/central_collapse.json` and `scene_manifest.json`; `evidence/blender_build.json` is the initial ruined-city generation record. Collision/material reload evidence is in `evidence/unreal_reload.json`.
`check_layout.py` reloads the Blender scene and tests parallel rays at 1.3 m height, including ±0.45 m offsets along a planned entry/relay/exit route. It also checks five sample rays through each rubble closure. Results: `evidence/routes.json`. These checks establish sampled mesh clearance/obstruction, not player-capsule navigation, jumping, climbing, or complete perimeter leak detection.

`verify_unreal.py` reloads the saved map, checks the expected mesh groups and all material slots, and requires complex-as-simple collision plus BlockAll. Results: `evidence/unreal_reload.json`. The environment has no custom player controller, enemies, gate logic or physics destruction simulation. Buildings are not designed as traversable interiors. Engine rendering and gameplay traversal still need a later in-editor pass.

Repository validation: run `scripts/harness_check.ps1` followed by `scripts/verify.ps1`. The pre-existing Data Cleaning Toolkit ZIP/workbook mismatch currently blocks full verification; unrelated product files have not been changed.

## Rebuild
`build_ruined.py` uses layout helpers from `../city_lowpoly_20260928/build_city.py` and primitives/export settings from `../outpost_lowpoly_20260928/build_blender.py`. Keep those sibling folders for regeneration. Delivered Blender, FBX and Unreal files do not need the scripts to open. The UE generator targets a fresh map and refuses to overwrite an existing one.
