# Low-poly facility security robots

Three reusable UE5 Static Mesh assets are in `/Game/PowerFacility/Robots/`.

| Role | Asset | Triangles at LOD0 | Existing placements |
|---|---|---:|---:|
| Breacher: orange armor, twin gripping gauntlets | SM_SM_Breacher | 1,920 | 6 melee |
| Sentry: teal armor, ranged barrel, sensor mast | SM_SM_Sentry | 1,200 | 5 ranged |
| Warden: pale heavy armor, shield and hammer | SM_SM_Warden | 1,200 | 1 elite |

Geometry is authored from angular parts and merged into one reusable mesh per role. Each mesh has five material slots and a feet-at-origin pivot. Height is approximately 184–188 cm. Eye/core accents remain emissive in the night map. Sentry and Warden use reduced LOD0 geometry; detailed measured statistics are in `OutantLevelDemo/Saved/BuildReports/robot_mesh_stats.json`.

The 12 existing patrol actors in `/Game/PowerFacility/Maps/L_PowerFacility` now use these meshes on their existing MarkerMesh components. Saved-map reload checks verify each mesh reference, unchanged actor position and patrol flag, and disabled collision on the visual mesh. The original Character capsule remains responsible for collision. These are rigid visual prototypes: no skeleton, walk animation, attack animation or new combat AI was added. Runtime movement and navigation have not been playtested in this pass. Inherited floor/capsule placement issues may remain.

`/Game/PowerFacility/Maps/L_RobotShowcase` is a separate presentation map. Final showcase renders are under `Saved/PowerFacilityCaptures/RobotsFinal/`; night-map renders under `Saved/PowerFacilityCaptures/RobotsInMap/` (paths relative to the Unreal project folder).

## Reproduction

Run full-editor scripts in order: `build_security_robots.py`, `capture_robot_context.py` (triangle budget/reduction and in-map views), `capture_final_robot_lineup.py`. The pre-replacement night map is backed up at `backups/L_PowerFacility_before_robots.umap` outside Content. The default enemy Blueprint asset itself is unchanged; replacements are saved per existing map instance. Mesh assets can be reused for future actors.

## Verification limits

Engine evidence: `robots.json`, `robot_mesh_stats.json` and per-folder `capture_report.json`.
Repository harness passes. Full `scripts/verify.ps1` remains blocked by the existing unrelated stale `data_cleaning_toolkit.xlsx` inside its delivery ZIP. No claim of overall repository verification or gameplay completion is made.
