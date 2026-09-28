# Relay Outpost — low-poly environment study

Original map for the proposed shooter portfolio case. No employer meshes, maps, textures, documents, or JSON were copied. This is a new spatial interpretation of the agreed canyon → relay defense → exit structure.

## Open

- Unreal Engine 5.7: open `Outpost/Outpost.uproject`. Startup map: `/Game/Outpost/Maps/L_RelayOutpost`.
- In the World Outliner select `Camera_Overview`, then Pilot to see the whole environment. `Camera_Relay` and `Camera_Top` are also available.
- Blender 5.1: open `Outpost_LowPoly.blend`. All 173 mesh objects remain separately editable in named collections.
- `Meshes/`: seven FBX groups for terrain, cliffs, relay, cover, buildings, gate, and details. In Unreal each group is a single mesh; individual prop repositioning is currently done in Blender then re-exported.
- `Previews/overview.png`, `topview.png`, `relay.png` are Blender renders, not Unreal screenshots.

## Layout

Ground footprint: 76 × 98 m. The Blender design uses X east, Y north, Z up. FBX export/import preserves dimensions in Unreal centimeters (terrain bounds 7600 × 9800 cm).

- South: canyon entry with 10 m road.
- Center: relay, 6.2 m radius visual zone marker, low 1.05 m cover and high 1.7 m cover.
- North/east: approach lanes intended for later reinforcement logic.
- West: open exit gantry with an orange accent. There is no operable door yet.
- Surrounding original faceted rocks, three facility buildings, containers, tanks, and light masts.

## Current limits

Geometry/art first pass only. No custom player controller, shooting, enemy AI, spawn triggers, interaction, timer, pause/resume behavior, gate logic, or multiplayer. Buildings are solid masses, not enterable interiors. Perimeter openings and map edges are not final gameplay boundaries. Collision is configured as complex-as-simple; walking and navigation have not been tested. Combat spacing and sight lines require a later playable pass.

## Verification

- Blender background generation exited 0: 173 mesh objects, 4,460 triangles, 7 FBX exports, 3 renders. Assertions checked export files and triangle budget. `evidence/blender_build.json`.
- All three Blender previews opened and visually inspected.
- Unreal commandlet final run exited 0: imported 7 FBX groups, assigned palette materials, checked centimeter scale, saved and reloaded `.umap`, confirmed 7 environment actors. `evidence/unreal_build.json`.
- Unreal import produced smoothing-group / near-zero tangent warnings; solid-color materials do not use normal maps. Real-time engine appearance is not yet visually verified.
- `powershell -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1`: PASS, 10 required artifacts.
- `powershell -ExecutionPolicy Bypass -File .\scripts\verify.ps1`: FAIL, pre-existing `delivery ZIP contains a stale copy of data_cleaning_toolkit.xlsx`; preceding JavaScript tests 32/32 passed. Full repository validation remains blocked. No commit/push was performed for this task.

## Rebuild

Run `build_blender.py` with Blender in background mode; it generates the Blender file, grouped FBX, manifest, and previews. Run `build_unreal.py` through UE 5.7's Python commandlet using `-NullRHI -unattended -ini:Engine:[ConsoleVariables]:Interchange.FeatureFlags.Import.FBX=False` against this project. The Unreal generator is intended for a fresh generated map, not a user-edited map; preserve edits before regeneration.

API references: [Blender FBX export](https://docs.blender.org/api/main/bpy.ops.export_scene.html), [Unreal 5.7 FBX static mesh import](https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/FbxStaticMeshImportData.html?application_version=5.7).
