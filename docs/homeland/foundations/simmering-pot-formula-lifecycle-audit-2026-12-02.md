# Aniimo Homeland — Simmering Pot Formula & Lifecycle Audit
Research and source reconciliation: 2026-12-02

## Scope and source-count reconciliation

This audit covers Simmering Pot's current processing inventory, unlock progression, exact formula inputs/outputs, workloads, Electric timers, Fire staffing, personality, seasonal/Recipe Note gates and downstream dependencies.

Source-native counts differ:
- AniimoTools (checked 27 Nov 2026) enumerates 17 current formula rows.
- AniimoPlay (game-data build 1.1.3846247, checked 31 Oct 2026) lists 18 rows, including Umbral Sweet Spicy Sauce.
- Aniiland Planner 3.1.7 describes 18 entries including one Magical Night formula and one archived Harvest Moon formula.

Reconciliation: **17 current production formulas + 1 archived Harvest Moon formula**. The archived formula is Umbral Sweet Spicy Sauce and should not be counted as currently available. Golden Lantern Pumpkin Soup is the Magical Wonder Night seasonal formula.

## Facility profile

Unlock RV5. Seven levels unlock at RV5, RV7, RV9, RV12, RV15, RV18 and RV21. One placement from RV5; two placements from RV12. Output cap 20 at all levels. Electric mode unlocks RV12. Power draw by level: 15/30/45/60/75/90/105. Work ability Fire, recommended levels 1–3; Tenacious personality gives +20% reported work efficiency. Habitability 10; footprint 1.5×1.5.

| Lv | RV unlock | Formula | Inputs | Output | Work | E-mode @100% | Sale value |
| ---: | ---: | --- | --- | ---: | ---: | --- | ---: |
| 1 | 5 | Plain Rice Porridge | Milled Rice ×2 + Well Water ×5 | 1 | 108 | 1m48s | 660 |
| 1 | 5 | Golden Lantern Pumpkin Soup | Magic Pumpkin ×8 + Memory Lanternfruit ×8 + Plain Fresh Water ×8 | 1 | 203 | 2m42s | 1,830 |
| 2 | 7 | Rose Concentrate | Rose ×12 + Well Water ×8 | 1 | 135 | 1m48s | 770 |
| 3 | 9 | Rock Candy | Sugarcane ×6 + Plain Fresh Water ×8 | 1 | 135 | 1m48s | 1,180 |
| 3 | 9 | Strawberry Jam | Strawberry ×8 | 1 | 68 | 54s | 650 |
| 3 | 9 | Maple Candy Apple Jam | Maple Syrup ×9 + Apple ×8 | 1 | 135 | 1m48s | 950 |
| 4 | 12 | Chestnut Purée | Chestnut ×7 | 1 | 81 | 54s | 980 |
| 4 | 12 | Grape Jam | Grapes ×9 | 1 | 81 | 54s | 1,120 |
| 4 | 12 | Ginseng Porridge | Dried Ginseng ×1 + Milled Rice ×2 | 1 | 162 | 1m48s | 2,440 |
| 5 | 15 | Maple Sugar Chunk | Maple Syrup ×18 | 1 | 81 | 54s | 1,060 |
| 5 | 15 | Malt Sugar | Premium Wheat ×15 + Milled Rice ×2 + Deep Rock Spring Water ×6 | 1 | 243 | 2m42s | 3,440 |
| 6 | 18 | Cocoa Spread | Cocoa Powder ×1 + Malt Sugar ×1 | 1 | 324 | 3m36s | 8,350 |
| 6 | 18 | Cranberry Jam | Cranberry ×7 + Malt Sugar ×1 | 1 | 324 | 3m36s | 7,350 |
| 6 | 18 | Agave Syrup | Agave ×6 + Plain Fresh Water ×9 | 1 | 162 | 1m48s | 3,080 |
| 7 | 21 | Potato Starch | Premium Potato ×6 + Snowmelt Cold Spring ×6 | 1 | 162 | 1m48s | 6,280 |
| 7 | 21 | Sorghum Porridge | Sorghum ×10 + Snowmelt Cold Spring ×6 | 1 | 162 | 1m48s | 6,440 |
| 7 | 21 | Orange Flower Syrup | Orange Flower ×8 + Agave Syrup ×1 | 1 | 243 | 2m42s | 7,400 |

### Archived formula — Harvest Moon (not currently usable)

| Formula | Inputs | Output | Work | Historical sale value | Status |
| --- | --- | ---: | ---: | ---: | --- |
| Umbral Sweet Spicy Sauce | Moondew Radish ×8 + Waxing Moon Pepper ×8 + Sea Salt ×23 | 1 | 243 | 2,390 | Archived Harvest Moon seasonal recipe |

AniimoPlay lists the archived formula as a seasonal entry. Aniiland explicitly identifies Harvest Moon as an archive, not a current planning recipe. Do not include it in the 17-current-formula count.

## Unlock and dependency gates

- Golden Lantern Pumpkin Soup: Formula Notes — Lantern Pumpkin Soup; seasonal, only during its event window. The note unlock is separate from batch ingredients.
- Ginseng Porridge: Recipe Note: Ginseng Porridge, purchasable from the Home Shop bot.
- Umbral Sweet Spicy Sauce: archived Harvest Moon formula, historical Recipe Note gate; not current production.
- All other listed formulas are unlocked by facility/RV progression in the source table.

## Dependency graph edges

- Milled Rice ×2 + Well Water ×5 → Plain Rice Porridge.
- Magic Pumpkin ×8 + Memory Lanternfruit ×8 + Plain Fresh Water ×8 → Golden Lantern Pumpkin Soup.
- Rose ×12 + Well Water ×8 → Rose Concentrate.
- Sugarcane ×6 + Plain Fresh Water ×8 → Rock Candy.
- Strawberry ×8 → Strawberry Jam.
- Maple Syrup ×9 + Apple ×8 → Maple Candy Apple Jam.
- Chestnut ×7 → Chestnut Purée.
- Grapes ×9 → Grape Jam.
- Dried Ginseng ×1 + Milled Rice ×2 → Ginseng Porridge.
- Maple Syrup ×18 → Maple Sugar Chunk.
- Premium Wheat ×15 + Milled Rice ×2 + Deep Rock Spring Water ×6 → Malt Sugar.
- Cocoa Powder ×1 + Malt Sugar ×1 → Cocoa Spread.
- Cranberry ×7 + Malt Sugar ×1 → Cranberry Jam.
- Agave ×6 + Plain Fresh Water ×9 → Agave Syrup.
- Premium Potato ×6 + Snowmelt Cold Spring ×6 → Potato Starch.
- Sorghum ×10 + Snowmelt Cold Spring ×6 → Sorghum Porridge.
- Orange Flower ×8 + Agave Syrup ×1 → Orange Flower Syrup.

Archived only: Moondew Radish ×8 + Waxing Moon Pepper ×8 + Sea Salt ×23 → Umbral Sweet Spicy Sauce.

## Operational timing and staffing

For staffed Fire production, workload is converted to time using the recipe's recommended Fire level and the worker's actual ability level. The source-reported Fire work rates are:
- Recommended Lv1: worker Fire Lv1 60 work/min; Lv2 180; Lv3 240; Lv4 300.
- Recommended Lv2: worker Fire Lv1 45; Lv2 60; Lv3 180; Lv4 240.
- Recommended Lv3: worker Fire Lv1 30; Lv2 45; Lv3 60; Lv4 180.
- Tenacious personality multiplier: ×1.2.
- Empty food bowl multiplier: ×0.2.
- Player assistance adds 120 work/min to the station's timer but is not included in the station's Aniimo Work Efficiency stat.

Electric mode uses the fixed formula timer at 100% nominal supply, independent of assigned Aniimo. At 120% grid supply, divide the listed timer by 1.2. Examples: 54s → 45s; 1m48s → 1m30s; 2m42s → 2m15s; 3m36s → 3m.

## Full lifecycle to RV Storage

1. Inputs must be in Home/RV Warehouse.
2. Select unlocked formula; seasonal or Recipe Note gates must be satisfied.
3. The assigned Fire Aniimo performs the listed workload, or E-mode runs if RV12 and power supply are available.
4. Finished output enters Simmering Pot stockpile (source-listed cap 20).
5. Hauling Aniimo transfers stockpiled output via Storage Unit system to Home/RV Warehouse.
6. Warehouse arrival makes output available to later facilities, orders, sale or upgrades.

Output cap semantics, carrying capacity per trip, haul time, number of trips and no-hauler/full-stock behavior are not confirmed by public source tables. These require live-client measurement. Workload is not elapsed time.

## Confidence and unresolved validation

- 17 current formulas and 1 archived Harvest Moon row: AniimoTools, AniimoPlay and Aniiland reconciliation; high confidence in the 17+1 classification.
- Inputs, yields, workloads and sale snapshots: AniimoTools/AniimoPlay/Aniiland cross-check; high for current formulas.
- Facility progression, placement, output cap, power and E-mode unlock: AniimoTools and AniimoPlay agree; high.
- Current event availability of Golden Lantern Pumpkin Soup: source records identify Magical Wonder Night and note gate; confirm current client/event window before production planning.
- Sale prices are community-maintained snapshots and should be rechecked in the Co-op Store.
- No live stopwatch or Hauling test was performed.

## Sources

- AniimoTools Simmering Pot: https://aniimotools.dev/systems/homeland/stations/simmering-pot/
- AniimoPlay Simmering Pot: https://aniimoplay.com/homeland/facilities/simmering-pot
- Aniiland cooking recipes: https://aniiland.pages.dev/field-library/recipes-cooking
- AniimoCamp system recipes: https://aniimocamp.com/library/system-recipes/
- Wikily Simmering Pot: https://wikily.gg/aniimo/homeland-furniture/simmering-pot

Last updated: 2026-12-02.