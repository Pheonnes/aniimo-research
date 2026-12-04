# Auxiliary Infrastructure and Hatchinator Coverage Audit

**Date:** 2026-12-04  
**Scope:** Crackle Generator, Crackle Power Pole, Heat Furnace, Cooling Unit, Sunlamp and Hatchinator.  
**Evidence boundary:** Existing facility audits and structured specification reviewed; no new live-client tests performed.

## 1. Coverage

These six facilities complete the 29-family documentation inventory. They are not ordinary recipe producers and therefore correctly have no downstream recipe formulas in the canonical production graph.

| Facility | Primary function | Worker / ability | Capacity or coverage | Unlock / progression |
|---|---|---|---|---|
| Crackle Generator | Generates grid power for E-mode facilities | 1 Lightning Aniimo | 11×11 grid range; output up to 1,500 W at Lv5 | Power Module RV12, then RV14/16/18/20 |
| Crackle Power Pole | Extends connected power-grid coverage | No worker | 7×7 range; no power generation | Power Module RV12; cap 6/12/18/24/30 through RV20 |
| Heat Furnace | Provides Warm/Scorching climate | 1 Fire Aniimo | 9×9 climate coverage | RV7; placement 1 at RV7, 2 RV12, 3 RV17 |
| Cooling Unit | Provides Cool/Freeze climate | 1 Ice Aniimo | 9×9 climate coverage | RV7; placement 1 at RV7, 2 RV13, 3 RV17 |
| Sunlamp | Provides Light climate | 1 Light Aniimo | 9×9 light coverage | RV9; placement 1 at RV9, 2 RV13, 3 RV19 |
| Hatchinator | Incubates eggs | No worker | 1 active egg slot per Home device | RV2; cap 1/4/5/6/7/8/9/10 at RV2–RV9 |

## 2. Crackle Generator — power supply

- Five levels; Power Module levels unlock at RV12, RV14, RV16, RV18 and RV20.
- Power Module and Generator upgrades are separate progression/cost tracks.
- One Lightning worker is required per Generator; no matching personality bonus is listed.
- Full output by Generator level: 600 W, 800 W, 1,000 W, 1,200 W, 1,500 W.
- After the 12 November 2026 power-output change, Generator Levels 3–5 require Lightning Lv3 for full output; older Lv4 requirements are historical and superseded.
- Generator range is 11×11. Connected Poles and Generators form a shared grid.
- E-mode facilities draw power only when switched on with a recipe selected and operating in E-mode. Normal staffed operation draws no grid power.
- The 120% supply ceiling is calculated as total Generator output divided by 1.2. At three Level 5 Generators and 4,500 W output, the grid's 120% draw ceiling is 3,750 W.
- This facility is a power source, not a recipe facility. Its Lightning worker assignment is a separate staffing cost from the E-mode facilities it supports.

## 3. Crackle Power Pole — grid extension

- No worker, recipe, output storage, power generation or E-mode.
- 7×7 coverage; Generator range is 11×11.
- A Pole joins a grid when its range overlaps a Generator or an already-connected Pole.
- An E-mode facility connects when its footprint intersects powered coverage, according to the current builder guide.
- Home Shop cost is 3,600 Home Coins per Pole.
- Placement cap increases 6 / 12 / 18 / 24 / 30 at Power Module RV12 / 14 / 16 / 18 / 20.
- Poles extend coverage only; they do not increase Generator wattage or the 120% power ceiling.
- Exact tile-edge/corner geometry and RV21/RV22 placement caps remain live verification targets.

## 4. Climate and Light infrastructure

### Heat Furnace
- One level; RV7 unlock; one Fire worker.
- Fire Lv1 supplies Warm (+1); Fire Lv2 or higher supplies Scorching (+2).
- 9×9 coverage; placement 1 at RV7, 2 at RV12, 3 at RV17.
- No E-mode, grid power or product storage; no matching personality.
- Supports crop, Woodland and Leisure outputs requiring Warm/Scorching.
- A temperature mismatch one step away is source-reported at 80%; two-step mismatch at 50%. No Light-gated output should be treated as working without Light.

### Cooling Unit
- One level; RV7 unlock; one Ice worker.
- Ice Lv1 supplies Cool (−1); Ice Lv2 supplies Freeze (−2).
- 9×9 coverage; placement 1 at RV7, 2 at RV13, 3 at RV17.
- No E-mode, grid power or product storage; no matching personality.
- Supports cold-preferring crop, Woodland and Leisure outputs.
- Climate zones combine by signed temperature values in the source model; e.g. Freeze −2 plus Warm +1 gives Cool −1 in the overlap.

### Sunlamp
- One level; RV9 unlock; one Light worker (minimum Light Lv1).
- 9×9 coverage; placement 1 at RV9, 2 at RV13, 3 at RV19.
- No E-mode, grid power or product storage; no matching personality.
- Light is independent of temperature. Light-gated production is reported as 0% / no work without a Sunlamp.
- Supports light-gated Farmland, Woodland and Floral Windmill outputs.
- The current in-game-checked 1/2/3 placement progression supersedes older item summaries that say only one placement.

## 5. Hatchinator — non-production workflow

- One level, RV2 unlock, 2×2 footprint, Habitability 5, no worker, no work ability, no power and no E-mode.
- Each Home Hatchinator has one active egg slot.
- Placement progression: RV2 1; RV3 4; RV4 5; RV5 6; RV6 7; RV7 8; RV8 9; RV9 10.
- First device is a quest reward; additional Home Shop devices cost 320 Home Coins each.
- Incubation uses an Egg-specific real-world timer and continues while offline.
- A completed timer does not release the slot: the player must complete the reveal/claim sequence.
- Caress is a Home Hatchinator interaction that reduces remaining time. Exact reduction amount, refresh count and event/Monthly Pass modifiers remain community-reported and patch-sensitive.
- Outpost Hatchinator is separate, with three slots and different compatibility rules. Do not merge its capacity with Home devices.
- Hatchinator is not a production facility and should not be included in recipe throughput or worker staffing optimization.

## 6. Cross-facility dependencies

- Crackle Generator + connected Pole network enable E-mode in the 16 supported processing/item facilities. Power demand must be computed from the selected facilities' exact level and active recipe state.
- Heat Furnace and Cooling Unit climate zones can overlap. The final signed temperature, not the presence of a particular appliance alone, determines the plot/station climate.
- Sunlamp Light is an independent environmental axis; a Light-gated recipe may also require Warm, Cool, Scorching or Freeze.
- Environmental appliances occupy a worker slot while active. Their workers cannot simultaneously staff a production recipe.
- Climate/light infrastructure has no product output and must not be represented as ingredient-producing facilities.
- Hatchinator is a separate egg incubation workflow, not part of Homeland production dependencies.

## 7. Unresolved / verification queue

1. Confirm exact 7×7 / 11×11 grid tile geometry, edge/corner overlap and multi-Generator connection behavior in current Edit mode.
2. Verify Power Pole placement cap after RV20; current sources explicitly establish 30 at RV20 but do not establish RV21/RV22.
3. Verify Heat Furnace and Cooling Unit placement caps at RV21/RV22; current tables carry forward three from RV17.
4. Verify Sunlamp placement cap at RV21/RV22; current table carries forward three from RV19.
5. Test whether multiple identical climate appliances stack or merely maintain the same climate state.
6. Confirm worker hunger, sickness, travel or idle behavior and whether climate/light support stops immediately.
7. Confirm Hatchinator exact Caress reduction, daily/refresh count, event bonuses and Monthly Pass modifiers in the current client.
8. Keep the generator's 12-Nov power-output change versioned; never revive the superseded Level 5 Lightning Lv4 requirement.

## 8. Sources inspected

- `docs/homeland/facilities/crackle-generator.md`
- `docs/homeland/facilities/crackle-power-pole.md`
- `docs/homeland/facilities/heat-furnace.md`
- `docs/homeland/facilities/cooling-unit.md`
- `docs/homeland/facilities/sunlamp.md`
- `docs/homeland/facilities/hatchinator.md`
- `data/homeland/facilities/facility-specifications.json`
- Facility-specific source links, in-game-check dates and community measurements are retained in each focused audit.

## 9. Status

**Coverage:** 6/6 facilities; all six are correctly modeled outside the ordinary recipe graph.  
**Normalization:** Generator/pole power rules and environment constraints need machine-readable linkage to dependent facilities/formulas.  
**Live verification:** Not performed in this audit.  
**No production values were changed.**
