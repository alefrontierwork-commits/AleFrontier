# Ruined downtown map revision

## Goal
Revise the original low-poly city with heavily damaged towers and building-collapse rubble that visibly blocks inaccessible perimeter roads and alleys. Retain entry, relay and west exit connectivity.

## Scope and authority
Original local geometry only. No gameplay, destruction simulation, or external publication. Keep the intact city version.

## Acceptance
- [x] Ruined Blender scene, FBX, inspected renders and Unreal map.
- [x] Visible solid rubble closures, geometric route/closure checks.
- [x] Unreal save/reload, materials, dimensions and collision configuration checked.
- [x] Run harness_check.ps1 then verify.ps1; distinguish pre-existing failure.

## Result

### Central visibility revision
User requested complete collapse of central buildings obscuring roads in quarter view. Replaced Towers 04/05/06/07/14/15 with rubble capped at measured 1.9 m. Current scene: 3,704 meshes / 48,048 triangles. Blender source backed up, revised `.blend`, FBX, all previews and UE tower asset saved. `lower_central.py` final exit 0; `update_towers.py` exit 0 and saved-map material/collision assertions passed; `check_layout.py` exit 0, 39 route rays and 215 closure rays passed. Overview inspected: plaza and adjacent streets are now exposed. Earlier statistics below describe the pre-revision build. First helper extraction attempt stopped before save and was corrected. Overall repository verification remains blocked by the known toolkit ZIP mismatch.
Created `outputs/ruined_city_20260928/`: 16 damaged towers, 43 rubble closure groups, 4,565 meshes, 59,004 triangles, 8 FBX groups, 3 visually inspected Blender renders. Blender generation, separate scene reload/mesh checks, UE generation and separate collision/material reload each exited 0. Evidence: `evidence/blender_build.json`, `evidence/routes.json` (39 clear route rays / 215 blocked closure rays), `evidence/unreal_build.json`, `evidence/unreal_reload.json`.

The first slow Blender generation was interrupted before final outputs; direct mesh construction then completed. Geometry checks do not establish player-controller traversal, jumping/climbing prevention or every possible perimeter leak. Unreal rendering is not visually verified.

Harness check passes. Full repository verification remains blocked by the existing toolkit ZIP containing a stale `data_cleaning_toolkit.xlsx` after 32 JS tests pass. No overall completion claim and no upload. Prior intact city and canyon versions preserved.
