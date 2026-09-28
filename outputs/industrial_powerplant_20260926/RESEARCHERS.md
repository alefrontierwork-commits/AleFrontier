# Facility population

Current map: `/Game/PowerFacility/Maps/L_PowerFacility`.

| Zone | Population | Mesh | LOD0 triangles |
| --- | --- | --- | --- |
| Exterior entrance and perimeter service routes | 6 security robots | `/Game/PowerFacility/Robots/SM_SM_Sentry` | 1200 |
| Central turbine yard | 4 junior researchers | `/Game/PowerFacility/Researchers/SM_SM_Junior` | 1800 |
| Deepest control-facility approach | 2 senior researchers | `/Game/PowerFacility/Researchers/SM_SM_Senior` | 1800 |

Researchers use visible human skin, hair, lab coats and handheld equipment. Juniors have short coats, goggles, orange armbands, cyan probes and sample cases. Seniors have long coats, gray hair, power gauntlets and amber electrodes. These are simple rigid mesh prototypes, substantially simpler than the illustrative concept art.

Existing 12 enemy actors retain their identifiers and patrol flags. ENEMY_M04_melee moves to (1600,950,390) to clear the turbine equipment; other positions stay unchanged. Editor folders group them by population role; historical melee/ranged/elite actor labels are not new combat classes. All face the entrance. The innermost group stands before the control building; this does not create a traversable building interior.

Builder: `OutantLevelDemo/Scripts/build_researcher_population.py`. The pre-change map is retained at `backups/L_PowerFacility_before_researchers.umap`. Existing unused robot assets remain available.

Evidence: `OutantLevelDemo/Saved/BuildReports/researcher_population.json` records saved-map reload, all 12 mesh assignments, preserved positions/patrol flags and measured triangle budgets. Engine screenshots are in `OutantLevelDemo/Saved/PowerFacilityCaptures/ResearcherPopulation/`.

Scope: visual models and zone assignments. No skeletal animation, researcher attack behavior, runtime pathing or combat validation was added. Harness check passed. Repository verify failed after 32 JavaScript tests passed because the existing unrelated Data Cleaning Toolkit delivery ZIP contains a stale workbook; global verification remains incomplete.
