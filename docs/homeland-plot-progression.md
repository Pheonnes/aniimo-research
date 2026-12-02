# Homeland plot progression (RV 1–22)

As of 2026-12-02. This reference separates maximum plot placement capacity from the plots required to upgrade the RV, facility-level unlocks, and the player's actual placed facilities.

## Confirmed pattern

- Farmland starts at 4 plots at RV1. Capacity increases by 2 per RV from RV2 through RV19, reaching 40. It remains at 40 for RV20 and RV21, then increases to 42 at RV22.
- Woodland is unavailable at RV1 and starts at 3 plots at RV2. Capacity increases by 1 per RV from RV3 through RV19, reaching 20. It remains at 20 for RV20 and RV21, then increases to 21 at RV22.
- Combined growable plot capacity is 4 at RV1, 9 at RV2, 12 at RV3, 58 at RV19, 60 at RV20 and RV21, and 63 at RV22.

## Full capacity table

| RV | Farmland max | Change | Woodland max | Change | Combined |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 4 | — | Not unlocked | — | 4 |
| 2 | 6 | 2 | 3 | 3 | 9 |
| 3 | 8 | 2 | 4 | 1 | 12 |
| 4 | 10 | 2 | 5 | 1 | 15 |
| 5 | 12 | 2 | 6 | 1 | 18 |
| 6 | 14 | 2 | 7 | 1 | 21 |
| 7 | 16 | 2 | 8 | 1 | 24 |
| 8 | 18 | 2 | 9 | 1 | 27 |
| 9 | 20 | 2 | 10 | 1 | 30 |
| 10 | 22 | 2 | 11 | 1 | 33 |
| 11 | 24 | 2 | 12 | 1 | 36 |
| 12 | 26 | 2 | 13 | 1 | 39 |
| 13 | 28 | 2 | 14 | 1 | 42 |
| 14 | 30 | 2 | 15 | 1 | 45 |
| 15 | 32 | 2 | 16 | 1 | 48 |
| 16 | 34 | 2 | 17 | 1 | 51 |
| 17 | 36 | 2 | 18 | 1 | 54 |
| 18 | 38 | 2 | 19 | 1 | 57 |
| 19 | 40 | 2 | 20 | 1 | 60 |
| 20 | 40 | 0 | 20 | 0 | 60 |
| 21 | 40 | 0 | 20 | 0 | 60 |
| 22 | 42 | 2 | 21 | 1 | 63 |

## Facility level unlocks are separate

- Farmland: Lv1 RV1, Lv2 RV2, Lv3 RV5, Lv4 RV7, Lv5 RV9, Lv6 RV12, Lv7 RV16, Lv8 RV21.
- Woodland: Lv1 RV2, Lv2 RV4, Lv3 RV7, Lv4 RV11, Lv5 RV14, Lv6 RV18.

A player can therefore gain additional plot capacity without unlocking a new facility level at that same RV. Plot count and plot level must be tracked independently.

## Upgrade gates are not capacity

Examples from the RV progression table: RV2 asks for 4 Farmland; RV3 asks for 6 Farmland and 3 Woodland; RV4 asks for 8 Farmland, 4 Woodland and 2 Mines. RV19 asks for 38 Farmland and 19 Woodland; RV20 asks for 40 Farmland, 20 Woodland and 10 Mines; RV21 has no plot-count gate listed; RV22 asks for 40 Farmland plots at Lv8 and 4 Wells.

Important: RV22's 40 Lv8 Farmland gate is checked before the RV22 placement cap rises to 42. Do not confuse the pre-upgrade gate with post-upgrade capacity.

## Production implications and limits

Plot count is only a structural ceiling. It does not prove every plot is owned, placed, upgraded, staffed, supplied or environmentally viable. Production may instead be limited by facility level, recipe unlocks, formula-specific work stages, Aniimo ability and level, worker food/energy, shared inputs, temperature, sunlight, power, storage and hauling.

The current RV19–RV22 table confirms a deliberate plateau at RV20 and RV21. The next plot expansion occurs at RV22. Do not extrapolate the earlier +2/+1 pattern through the plateau.

## Evidence and version scope

- Aniiland, Planner 3.1.7, reviewed 2026-10-31: complete RV1–RV22 placement table; its author describes in-game testing and screenshots.
- AniimoGuide, updated 2026-11-23, build 1.1.3846247: RV progression and placement data; RV19–RV22 capacity and gate details cross-check the pattern.
- Aniimoplay, updated 2026-10-29, build 1.1.3846247: independent RV progression table.
- AniimoTools: RV19–RV22 capacity changes and gate corroboration.

Confidence is HIGH for the recorded progression table because multiple recent references agree. This is not yet a fresh direct-client replication by this research project. Recheck after relevant patches.

## Sources
- https://aniiland.pages.dev/field-library/facility-unlocks
- https://aniimoguide.com/homeland/rv-levels
- https://aniimoplay.com/homeland/rv-levels
- https://aniimotools.dev/systems/homeland/rv-levels/


## Additional base-mechanics cross-checks

### Plot capacity versus workforce

Plot capacity is not worker capacity. AniimoVerse's current free-player build-order guide says RV2 raises Home Aniimo capacity to 8 and that a Farmland plot draws on four of the five early work roles (Grass, Water, Dark, Earth and Hauling). A single Aniimo may cover several abilities, so do not multiply plots by four and assume four separate Aniimo per plot; instead, model ability coverage and worker concurrency. The same guide says an unstaffed facility produces nothing and still consumes placed-facility capacity. This is a strong reason not to equate 42 late-game plots with 42 active production lines.

### Woodland source-page anomaly

AniimoGuide's Woodland detail page includes the line “How many you can place RV 1: 3” even though it says Woodland unlocks at RV2, its own RV1–22 capacity table marks RV1 Woodland unavailable and lists 3 at RV2, and Aniiland's table agrees. Treat RV2=3 as the reconciled capacity; preserve the RV1 label as a likely page-table error, not an RV1 unlock.

Sources: [AniimoVerse early Homeland priorities](https://www.aniimoverse.com/guides/homeland-priorities); [AniimoGuide Woodland page](https://aniimoguide.com/homeland/facilities/woodland); [AniimoGuide RV progression](https://aniimoguide.com/homeland/rv-levels); [Aniiland facility unlocks](https://aniiland.pages.dev/field-library/facility-unlocks).
