# Downtown Relay — low-poly city map

User-requested downtown alternative to the canyon map. Original procedural geometry; no employer assets. The canyon project remains intact.

## Open and edit
- UE 5.7: `Downtown/Downtown.uproject`, map `/Game/Downtown/Maps/L_DowntownRelay`.
- World Outliner: select and pilot `Camera_Overview`, `Camera_Relay`, or `Camera_Top` to inspect the map.
- Blender 5.1: `Downtown_LowPoly.blend`; individual objects and named collections are editable.
- `Meshes/`: six FBX groups. UE imports combine objects within each group; edit individual props in Blender and re-export.
- `Previews/overview.png`, `topview.png`, `streetview.png`: Blender renders, not Unreal screenshots.

## Design
- Footprint 124 × 144 m, 16 buildings with main roof heights 23–89 m (mechanical equipment and antennas extend higher).
- South boulevard entry → central relay island/plaza → west checkpoint exit.
- North/east cross streets reserved for reinforcement approaches.
- Different tower heights and glass/concrete facade rhythms, intersections, pedestrian crossings, traffic lights, bus shelters, trees, cars, planters, and jersey barriers.
- 1,142 mesh objects, 18,168 triangles; six exported groups.

## Verified scope and limits
Blender scene/export generation and camera rerender completed. Unreal separate reload verifies six environment groups, assigned material slots and 12400 × 14400 cm terrain bounds. Evidence is in `evidence/`.

Environment only: no enemy/player systems, interaction, timers, gate animation, or gameplay validation. Buildings are closed masses without interiors. Movement, sight lines, navigation and real-time Unreal rendering require later testing. Collision uses complex-as-simple. Initial Unreal build saved the map but exited 1 due to missing-material lookup logs; subsequent separate reload exited 0, and the generator now checks asset existence first.

`scripts/harness_check.ps1` passes. `scripts/verify.ps1` remains blocked by the pre-existing toolkit delivery ZIP workbook mismatch, after 32 JavaScript tests pass. Repository-wide completion is not claimed.

## Reproduction
`build_city.py` uses modeling/export helpers from sibling `../outpost_lowpoly_20260928/build_blender.py`; keep both folders for a source rebuild. The delivered `.blend`, FBX and Unreal project can be used without running the generator. `build_unreal.py` targets a fresh map and refuses to overwrite an existing one. `refine_previews.py` corrects camera framing and road-marking heights; `update_terrain.py` reimports only the terrain and runs `verify_unreal.py`.
