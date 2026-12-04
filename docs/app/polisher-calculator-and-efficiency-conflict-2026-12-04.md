# App Calculation Model — Polisher Rate Integration & Efficiency-Table Conflict

**Record:** APP-CALC-POLISHER-2026-12-04  
**Status:** Polisher recipe calculator implemented; generic processing-rate normalization BLOCKED  
**Date:** 2026-12-04

## Implemented calculator

The app now has `app/recipe-planner.html`, backed by `calculatePolisherRecipe()` in `app/optimizer.js`. It reads the local roster key `aniimo-optimizer-roster-v1` and calculates the Dance Pad Polisher's three documented recipes.

| Recipe | Workload | Required Lightning | L1 | L2 | L3 | L4 | Electric 100% | Electric 120% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Growth Bud | 1,200 | 1 | 60 | 90 | 120 | 150 | 20m | 16m40s |
| Growth Flower | 3,000 | 2 | — | 75 | 105 | 135 | 40m | 33m20s |
| Growth Fruit | 5,400 | 3 | — | — | 90 | 120 | 60m | 50m |

Rates are work/minute. Dashes indicate a worker below the recipe's required ability level and therefore excluded from candidates.

The calculator:
- filters to owned/available roster instances;
- requires the exact Lightning level threshold;
- ranks eligible workers by the documented recipe-specific work rate;
- applies the documented ×0.2 empty-food-bowl multiplier;
- leaves unknown food state unassumed and shows fed/empty scenarios;
- compares Electric base timers at 100% and 120% supply;
- does not apply a personality bonus because none is listed for the Polisher.

The timing formula is `workload ÷ work_per_minute × 60`. The derived candidate times are E4 calculations from the E3 source rate table, not controlled-client timing results.

## Source discrepancy: general processing efficiency

The canonical structured file `data/homeland/worker-suitability/worker-suitability-model-2026-12-03.json` records Processing `worker_4` as `[500, 400, 300, 100]` for Steps 1–4.

The narrative record `docs/homeland/work-abilities/worker-suitability-and-production-staffing-2026-12-03.md` records the same row as `[500, 400, 100, 100]`.

This changes the predicted Lv4 performance on Step 3 from 300% to 100%, a material threefold difference. The JSON is not silently preferred over the narrative or vice versa.

**Control:** Generic processing-station speed ranking is blocked until the source table is re-opened and the precise Lv4/Step3 value is verified against the original production-simulator source and, ideally, a controlled in-client test. The Polisher calculator is unaffected because it uses its own explicit Lightning work/minute table rather than this generic processing matrix.

## Scope limitations

- Crop growth and crop supply are not included.
- Harvesting, reclaiming, sowing, environmental modifiers and hauling are not included.
- Output-buffer saturation/collection and queue downtime are not included.
- Player assistance (+120 work/min in the facility audit) is excluded because it requires active play.
- Electric operation requires sufficient grid supply and does not use a worker.
- The model does not infer the user's owned Aniimo or acquisition access.

## Automated tests

The app test suite covers hard-constraint roster filtering and Polisher recipe-specific ranking, food penalty, unknown food handling and Electric timers. GitHub Actions workflow: `.github/workflows/aniimo-app-tests.yml`.

## Next data gate

1. Resolve the Processing Lv4/Step3 discrepancy from the original source.
2. Normalize the remaining facility-class rate tables as source-native structured data.
3. Connect recipe records and upstream resource formulas without flattening source conflicts.
4. Add complete-cycle and supply constraints before presenting full min-max rankings.
5. Validate calculator outputs against stopwatch measurements in the current game build.

## Sources

- Dance Pad Polisher audit: `docs/homeland/facilities/dance-pad-polisher.md`.
- Worker suitability JSON: `data/homeland/worker-suitability/worker-suitability-model-2026-12-03.json`.
- Worker suitability narrative: `docs/homeland/work-abilities/worker-suitability-and-production-staffing-2026-12-03.md`.

Last updated: 2026-12-04.
