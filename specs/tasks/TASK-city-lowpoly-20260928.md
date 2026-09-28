# TASK: Downtown low-poly map revision

## Goal and scope
Create a separate editable downtown version of the relay defense map: dense high-rise buildings, streets, central plaza, urban cover and west exit. Preserve the canyon version. No employer assets or gameplay implementation.

## Acceptance criteria
- [x] Blender source, FBX groups and three inspected renders.
- [x] UE 5.7 map import, dimensions and save/reload verified.
- [x] Repository harness and verification commands executed with failures explicitly reported.

## Authority
User authorized local map creation. No upload or deployment required.

## Result
Created `outputs/city_lowpoly_20260928`: 16 towers, 124×144 m, 1,142 meshes, 18,168 triangles, 6 FBX groups. Separate Unreal reload command exited 0 and checked six groups/materials/dimensions. Corrected overview framing, street camera projection and raised road markings after visual inspection. Evidence: `evidence/blender_build.json`, `evidence/city_layout.json`, `evidence/unreal_reload.json`.

Harness passed; repository verification fails on the existing Data Cleaning Toolkit delivery ZIP workbook mismatch (32 preceding JS tests pass). Full task verification remains blocked; no gameplay/Unreal visual playtest claimed. No upload performed.
