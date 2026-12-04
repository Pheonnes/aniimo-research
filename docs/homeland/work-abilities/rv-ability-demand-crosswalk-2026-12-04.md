# RV Ability Demand and Catalogue Supply Crosswalk — 2026-12-04

**Record:** HWA-RV-ABILITY-DEMAND-2026-12-04  
**Status:** E4 diagnostic; not player-inventory data and not a staffing recommendation.

## Purpose

This crosswalk converts the existing per-RV workshop unlock plan into ability-slot demand, then compares that demand with the global worker-form catalogue by ability level. It answers: *which work abilities become the staffing pressure points as RV rises, and how broad is the catalogue candidate pool?*

It does **not** claim the player owns those forms, that all stations should be staffed, or that a multi-suitability Aniimo can cover multiple posts simultaneously.

## Ability demand at the all-workshops-staffed ceiling

| RV | Capacity | Workshop slots | Residual before field/logistics | Ability slot demand |
|---:|---:|---:|---:|---|
| 2 | 8 | 2 | 6 | Lightning 1; Wind 1 |
| 3 | 11 | 4 | 7 | Lightning 2; Artisanship 1; Wind 1 |
| 4 | 14 | 6 | 8 | Lightning 2; Artisanship 1; Fire 1; Dark 1; Wind 1 |
| 5 | 17 | 8 | 9 | Lightning 2; Artisanship 1; Fire 2; Dark 1; Wind 1; Leisure 1 |
| 6 | 20 | 13 | 7 | Lightning 2; Artisanship 2; Fire 3; Dark 1; Wind 1; Perfumery 1; Water 1; Leisure 2 |
| 7 | 22 | 14 | 8 | Lightning 2; Artisanship 2; Fire 3; Dark 1; Wind 2; Perfumery 1; Water 1; Leisure 2 |
| 8 | 24 | 16 | 8 | Lightning 2; Artisanship 2; Fire 4; Dark 2; Wind 2; Perfumery 1; Water 1; Leisure 2 |
| 9 | 26 | 16 | 10 | Lightning 2; Artisanship 2; Fire 4; Dark 2; Wind 2; Perfumery 1; Water 1; Leisure 2 |
| 10 | 28 | 20 | 8 | Lightning 2; Artisanship 4; Fire 5; Dark 2; Wind 2; Perfumery 1; Water 1; Leisure 3 |
| 11 | 30 | 22 | 8 | Lightning 2; Artisanship 4; Fire 6; Dark 3; Wind 2; Perfumery 1; Water 1; Leisure 3 |
| 12 | 32 | 25 | 7 | Lightning 3; Artisanship 4; Fire 7; Dark 3; Wind 2; Perfumery 1; Water 1; Leisure 4 |
| 13 | 34 | 27 | 7 | Lightning 3; Artisanship 4; Fire 7; Dark 3; Wind 2; Perfumery 2; Water 2; Leisure 4 |
| 14 | 36 | 31 | 5 | Lightning 3; Artisanship 5; Fire 8; Dark 3; Wind 3; Perfumery 2; Water 2; Leisure 5 |
| 15 | 38 | 34 | 4 | Lightning 4; Artisanship 5; Fire 9; Dark 4; Wind 3; Perfumery 2; Water 2; Leisure 5 |
| 16 | 40 | 35 | 5 | Lightning 4; Artisanship 5; Fire 9; Dark 4; Wind 3; Perfumery 2; Water 2; Leisure 6 |
| 17 | 42 | 36 | 6 | Lightning 4; Artisanship 5; Fire 9; Dark 4; Wind 3; Perfumery 2; Water 2; Leisure 7 |
| 18 | 43 | 41 | 2 | Lightning 5; Artisanship 6; Fire 10; Dark 4; Wind 3; Perfumery 2; Water 2; Leisure 9 |
| 19 | 44 | 41 | 3 | Lightning 5; Artisanship 6; Fire 10; Dark 4; Wind 3; Perfumery 2; Water 2; Leisure 9 |
| 20 | 45 | 41 | 4 | Lightning 5; Artisanship 6; Fire 10; Dark 4; Wind 3; Perfumery 2; Water 2; Leisure 9 |
| 21 | 46 | 41 | 5 | Lightning 5; Artisanship 6; Fire 10; Dark 4; Wind 3; Perfumery 2; Water 2; Leisure 9 |
| 22 | 47 | 41 | 6 | Lightning 5; Artisanship 6; Fire 10; Dark 4; Wind 3; Perfumery 2; Water 2; Leisure 9 |

## Main implications

- RV2 begins with one Wind and one Lightning station slot; these are the only workshop jobs in the current unlock plan.
- RV6 expands sharply to 13 workshop slots, including three Fire, two Artisanship, two Leisure, plus single Wind, Dark, Perfumery and Water roles.
- RV12 reaches 25 slots. Fire demand is seven, Artisanship four, Leisure four and Lightning three. Electric mode unlocks at this level and can reduce staffed demand for eligible machines, subject to power and logistics.
- RV17 reaches 36 slots; Leisure rises to seven and Fire to nine.
- RV18–22 have 41 workshop slots. Fire reaches ten, Leisure nine, Artisanship six and Lightning five. At RV18, only two capacity remain if every workshop is staffed, before field crews and hauling.
- Therefore, the late-game problem is not merely finding enough forms with the right ability. It is deciding which recipes/stations deserve staffing, then selecting the best exact forms without double-counting multi-ability Aniimo.

## Candidate-pool interpretation

The JSON records catalogue form counts for each ability at levels 1–4. Those are catalogue breadth indicators only. They are not player inventory counts, spawn/acquisition guarantees, or a recommendation to use the highest-level form indiscriminately. A lower-level form with a matching personality may outperform a higher-level mismatch on supported processing jobs.

## Required next calculation layer

For each facility recipe and RV:
1. Match the recipe's exact required ability level.
2. Calculate worker contribution using the correct station-class rate table.
3. Apply matching-personality bonus and food condition.
4. Compare candidate forms by effective output, not catalogue level alone.
5. Allocate each Aniimo to one post, then solve remaining role demand as a constrained assignment problem.
6. Add field input supply and hauling only when their measured marginal contribution is positive.
7. For RV12+, compare staffed vs Electric operation under the available grid budget.

## Limitations retained

- This is a workshop-slot demand crosswalk, not a finished recipe-specific roster.
- Current Farmland Ability Distribution after the rain-watering patch remains unresolved.
- The Wheatmeal timer / gross-per-hour conflict remains open.
- No controlled trial records have been populated.

## Sources

- [Per-RV production staffing plan](../../worker-suitability/rv-production-staffing-plan-2026-12-03.json)
- [Worker suitability model](../../worker-suitability/worker-suitability-model-2026-12-03.json)
- [Calculated RV staffing baseline](calculated-rv-staffing-baseline-2026-12-04.md)

Last updated: 2026-12-04.
