# Dance Pad Polisher — Complete EXP Consumable Catalogue

**Snapshot:** 2026-12-04  
**Scope:** Three EXP-consumable recipes, output quantities and EXP yield, Lightning staffing, Electric timers and Farmland dependencies.

## Canonical recipe catalogue

| Formula | Polisher level / RV | Input per batch | Output per batch | Workload | Required Lightning | EXP per item | EXP per batch |
|---|---|---|---|---:|---:|---:|---:|
| Growth Bud | Lv1 / RV2 | Potato ×23 | Growth Bud ×3 | 1,200 | Lv1 | 1,000 | 3,000 |
| Growth Flower | Lv2 / RV5 | Soybean ×16 | Growth Flower ×2 | 3,000 | Lv2 | 5,000 | 10,000 |
| Growth Fruit | Lv3 / RV7 | Rose ×8 | Growth Fruit ×1 | 5,400 | Lv3 | 25,000 | 25,000 |

## Facility progression

| Level | RV unlock | Upgrade cost | Cumulative path | Power draw |
|---|---:|---:|---:|---:|
| 1 | RV2 | Initial build 170 | 170 | 30 |
| 2 | RV5 | 2,900 | 3,070 | 60 |
| 3 | RV7 | 12,000 | 15,070 | 90 |

- Full upgrade path: 15,070 Home Coins; direct-buy Level 3 price also 15,070.
- One placement, one worker slot and output storage listed as 20.
- E-mode unlocks at RV12.
- No matching personality bonus is listed.
- Footprint 4.5 × 4.5 and Habitability 10 are older data-file-derived values; the later in-game-checked station table omits those fields.

## Staffing and Electric execution

**Work ability:** Lightning. Staff by ability level and availability, not personality.

| Recipe | Workload | Required Lightning | Required-level time | Lightning Lv4 time |
|---|---:|---:|---:|---:|
| Growth Bud | 1,200 | Lv1 | 20m | 8m |
| Growth Flower | 3,000 | Lv2 | 40m | 22m13s |
| Growth Fruit | 5,400 | Lv3 | 60m | 45m |

Empty food bowl applies a ×0.2 work-rate modifier. Player assistance adds 120 work/min separately; it is active-play throughput, not unattended production.

**E-mode** (available from RV12):

| Recipe | 100% supply | 120% supply |
|---|---:|---:|
| Growth Bud | 20m | 16m40s |
| Growth Flower | 40m | 33m20s |
| Growth Fruit | 60m | 50m |

Lightning Lv4 staffing is faster than E-mode for all three recipes. E-mode is mainly a worker-release option, not a speed-max option.

## Farmland input dependencies

- Growth Bud: Potato ×23. Standard Potato is a small-output crop; the source audit records a Level 4 Quick Potato formula yielding 46 per 40-minute cycle with Ecological Module Lv3.
- Growth Flower: Soybean ×16; one source-reported 40-minute crop batch supplies one Polisher batch.
- Growth Fruit: Rose ×8; one source-reported 40-minute crop batch supplies one Polisher batch. Rose has a cool preferred environment.

Crop growth, sowing, watering, harvesting, preparation and hauling are separate stages. The 26 November automatic-rain-watering change does not justify collapsing these into one timer.

## What the Polisher produces in EXP

- Growth Bud ×3 = 3,000 EXP per batch.
- Growth Flower ×2 = 10,000 EXP per batch.
- Growth Fruit ×1 = 25,000 EXP per batch.

The item EXP values are corroborated by Aniimo Pocket, AniimoVerse and EXP calculator records. The batch output quantities come from the in-game-checked station record and current Home Recipes index.

## When the Polisher is not in the active facility plan

The full recipe catalogue remains available in the canonical database, but an active production plan should not allocate crops, a Lightning worker or grid power to this facility unless Growth-item demand justifies it.

If the player does not operate the Polisher:
- Exclude all three Polisher formulas from active production scheduling.
- Do not reserve Potato, Soybean or Rose for EXP-item production.
- Do not assign a Lightning Aniimo or allocate 30/60/90 power to the Polisher.
- Treat any Growth items already owned or acquired elsewhere as inventory inputs to the Aniimo EXP plan.
- Compare external Growth-item acquisition and existing stock before deciding whether home production is worth enabling.

The facility's catalogue and dependencies should not be deleted or hidden from the database merely because it is inactive in a player's chosen plan.

## Crop opportunity-cost reference

Source-reported raw crop prices: Potato 8, Soybean 11, Rose 39 Home Coins each.

| Batch | Raw crop input value | Total EXP | EXP per raw Home Coin |
|---|---:|---:|---:|
| Growth Bud ×3 | 184 | 3,000 | 16.30 |
| Growth Flower ×2 | 176 | 10,000 | 56.82 |
| Growth Fruit ×1 | 312 | 25,000 | 80.13 |

These are crop-opportunity-cost comparisons, not full net-profit figures. They exclude seeds, crop work, environmental effects, water, hauling, power and other possible uses of the crops. Growth Fruit has the strongest listed EXP-to-raw-crop-value ratio, but its 45-minute Lightning Lv4 processing time and Rose supply still matter.

## Data boundaries and unresolved fields

- No matching personality bonus is listed.
- Current live Co-op Store sale values for the raw crops should be refreshed if profitability is recalculated.
- Quick Potato output and current watering/environment interactions remain source-modelled.
- External Growth-item acquisition and the target Aniimo's exact remaining EXP requirement belong in the EXP planner, not in the facility recipe record.
- No new gameplay tests were performed.

## Sources

- [AniimoTools — Dance Pad Polisher](https://aniimotools.dev/systems/homeland/stations/dance-pad-polisher/)
- [Aniimo Camp — Home Recipes](https://aniimocamp.com/library/system-recipes/)
- [AniimoTools — Crops & Facilities](https://aniimotools.dev/systems/homeland/crops-and-facilities/)
- [Aniimo Pocket — Growth Bud](https://www.aniimopocket.com/items/growth-bud/)
- [Aniimo Pocket — Growth Flower](https://www.aniimopocket.com/items/growth-flower/)
- [Aniimo Pocket — Growth Fruit](https://www.aniimopocket.com/items/growth-fruit/)
- [AniimoVerse — Progression](https://www.aniimoverse.com/guides/progression)
- Facility source ledger: `docs/homeland/facilities/dance-pad-polisher.md`

Last organized: 2026-12-04.
