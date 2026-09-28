# NORTH STATION — Industrial power facility

UE 5.7 visual development pass based on the existing Outant graybox.

Current scope is **Zone 1: power facility exterior**, the opening of a six-zone level. See [한국어 작업 기록](WORK_RECORD_KO.md) for the full zone sequence, current population, validation limits and pending proposals. The existing CONTROL sign has not yet been changed to the proposed NORTH ACCESS label.

## Open

Open `OutantLevelDemo/OutantLevelDemo.uproject` in UE 5.7. The startup map is `/Game/PowerFacility/Maps/L_PowerFacility`. The baseline is retained at `/Game/Outant/Maps/L_Outant_Blockout`.

## Design

The current map uses the requested dark blue-gray night backdrop, reduced cool directional light, warm service lights and cyan cooling/control illumination. The preceding daylight map is retained in `backups/L_PowerFacility_daylight.umap`; daylight captures remain in the main capture folder. Night captures are in `OutantLevelDemo/Saved/PowerFacilityCaptures/Night/`.

- Two faceted cooling towers form the rear silhouette.
- Orange operations tower and glazed control building mark the destination.
- Central turbine equipment and overhead gantry frames replace the abstract center prop.
- Teal coolant pipes and intake tanks distinguish the low route.
- Yellow safety rails, supports and markings distinguish the elevated maintenance route.
- Concrete civil works, pump houses and a station gate establish a built industrial site.

All new geometry uses editable Unreal basic mesh actors. No purchased assets or generated concept images are required. Existing route geometry, start point and 12 dummy actors were retained. This is a visual prototype, not an engineering-accurate power station.

## Evidence and scope

`OutantLevelDemo/Saved/BuildReports/power_facility.json` records saved-map reload checks: 547 actors, 405 new mesh actors, 4 cameras and 12 preserved dummies. A subsequent lighting pass adds one fill light (548 actors; `lighting_refinement.json`). Actual engine screenshots are written to `OutantLevelDemo/Saved/PowerFacilityCaptures/`.

This pass does not add combat, quest progression, functioning generators or a working shortcut unlock. Runtime movement, collision/navigation interactions after art placement and packaged-build behavior require a separate playtest. Scene reload checks do not prove playability.

## Automation

- `Scripts/build_power_facility.py`: run using the full editor's `-ExecutePythonScript` argument. The commandlet path crashed in EditorFramework during the earlier attempt.
- `Scripts/capture_power_facility.py`: run in the full editor with `-ExecCmds="py <absolute-script-path>"`; captures asynchronously and then exits.
- `Scripts/refine_power_lighting.py`: run after the builder using `-ExecCmds="py <absolute-script-path>"`; applies the final fill light/exposure settings, saves and reloads the map, then captures four views.
- `Scripts/apply_night_power.py`: run after the daylight pass to apply the current night look, save/reload-check the 11 practical lights and dark backdrop, and capture into the separate Night folder.
- Engine runs used `-DDC-ForceMemoryCache` because the initial default cache graph failed to initialize.

## Repository verification

`scripts/harness_check.ps1`: PASS. `scripts/verify.ps1`: FAIL in an unrelated existing Data Cleaning Toolkit ZIP consistency check (`data_cleaning_toolkit.xlsx` is stale inside the delivery ZIP). 32 JavaScript tests passed before that failure. The ZIP was not modified by this task. Overall repository verification remains incomplete.
