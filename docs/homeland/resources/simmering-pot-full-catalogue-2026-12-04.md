# Simmering Pot — Complete Current Recipe Catalogue

**Snapshot:** 2026-12-04  
**Source baseline:** AniimoTools checked 27 Nov 2026; AniimoPlay build 1.1.3846247 checked 31 Oct; Aniiland Planner 3.1.7; Aniimo Camp and Wikily cross-checks.  
**Evidence boundary:** source transcription and derived graph normalization only. No new gameplay or stopwatch test was performed.

## Scope reconciliation

The facility ledger contains **17 current formulas**, including Golden Lantern Pumpkin Soup as a seasonal Magical Wonder Night formula. Umbral Sweet Spicy Sauce is an archived Harvest Moon formula and is excluded from the active/current graph. Source listings that count 18 rows include that archived formula; this catalogue keeps its historical status separate.

## Current recipe catalogue

All products yield ×1. Sale values are source-reported Co-op Store Home Coin snapshots, not guaranteed current prices. Required Fire level is the recipe requirement, not the worker's actual assigned level.

| Facility tier / RV | Recipe | Inputs | Workload | Fire required | Sale value | Unlock / availability |
|---|---|---|---:|---:|---:|---|
| Lv1 / RV5 | Golden Lantern Pumpkin Soup | Magic Pumpkin ×8 + Memory Lanternfruit ×8 + Plain Fresh Water ×8 | 203 | Lv2 | 1,830 | Formula Notes - Lantern Pumpkin Soup; Magical Wonder Night seasonal window; seasonal event window |
| Lv2 / RV7 | Rose Concentrate | Rose ×12 + Well Water ×8 | 135 | Lv2 | 770 | Facility progression |
| Lv3 / RV9 | Rock Candy | Sugarcane ×6 + Plain Fresh Water ×8 | 135 | Lv2 | 1,180 | Facility progression |
| Lv3 / RV9 | Strawberry Jam | Strawberry ×8 | 68 | Lv2 | 650 | Facility progression |
| Lv3 / RV9 | Maple Candy Apple Jam | Maple Syrup ×9 + Apple ×8 | 135 | Lv2 | 950 | Facility progression |
| Lv4 / RV12 | Chestnut Purée | Chestnut ×7 | 81 | Lv3 | 980 | Facility progression |
| Lv4 / RV12 | Grape Jam | Grapes ×9 | 81 | Lv3 | 1,120 | Facility progression |
| Lv5 / RV15 | Maple Sugar Chunk | Maple Syrup ×18 | 81 | Lv3 | 1,060 | Facility progression |
| Lv6 / RV18 | Cranberry Jam | Cranberry ×7 + Malt Sugar ×1 | 324 | Lv3 | 7,350 | Facility progression |
| Lv6 / RV18 | Agave Syrup | Agave ×6 + Plain Fresh Water ×9 | 162 | Lv3 | 3,080 | Facility progression |
| Lv7 / RV21 | Potato Starch | Premium Potato ×6 + Snowmelt Cold Spring ×6 | 162 | Lv3 | 6,280 | Facility progression |
| Lv7 / RV21 | Sorghum Porridge | Sorghum ×10 + Snowmelt Cold Spring ×6 | 162 | Lv3 | 6,440 | Facility progression |
| Lv7 / RV21 | Orange Flower Syrup | Orange Flower ×8 + Agave Syrup ×1 | 243 | Lv3 | 7,400 | Facility progression |
| Lv1 / RV5 | Plain Rice Porridge | Milled Rice ×2 + Well Water ×5 | 108 | Lv1 | 660 | Base |
| Lv4 / RV12 | Ginseng Porridge | Dried Ginseng ×1 + Milled Rice ×2 | 162 | Lv3 | 2,440 | Recipe Note: Ginseng Porridge |
| Lv5 / RV15 | Malt Sugar | Premium Wheat ×15 + Milled Rice ×2 + Deep Rock Spring Water ×6 | 243 | Lv3 | 3,440 | Facility progression |
| Lv6 / RV18 | Cocoa Spread | Cocoa Powder ×1 + Malt Sugar ×1 | 324 | Lv3 | 8,350 | Facility progression |

## Staffing and operating model

- Ability: Fire; recipe requirements range from Lv1 to Lv3. Exact Aniimo form and its Fire level determine effective workload rate.
- Tenacious personality: source-reported +20% work efficiency.
- One worker slot; empty food bowl applies a source-reported ×0.2 work-rate modifier.
- Player assistance is reported as +120 workload/minute on most work steps, but is not included in the station's Aniimo Work Efficiency statistic.
- E-mode unlocks at RV12, requires powered coverage, and operates without an assigned Aniimo. Source-reported 100% timers are 54s, 1m48s, 2m42s or 3m36s according to workload band; 120% supply models 20% faster timers. These are not newly verified.

## Facility progression

Unlock RV5; seven levels unlock at RV5, RV7, RV9, RV12, RV15, RV18 and RV21. Placement cap increases from one to two at RV12. Output storage is source-listed as 20. E-mode power draw by level is 15/30/45/60/75/90/105. Upgrade costs and cumulative spend are retained in the facility audit page.

## Dependency implications

- Rose Concentrate feeds Rose Shortbread; Rock Candy and Maple Sugar Chunk feed candy recipes; Malt Sugar feeds Cocoa Spread and Cranberry Jam; Cocoa Spread feeds Berry Chocolate Coconut Pudding.
- Agave Syrup is both a final output and an input to Orange Flower Syrup.
- Ginseng Porridge requires a separate Recipe Note unlock. Golden Lantern Pumpkin Soup requires Formula Notes and the seasonal event window.
- Input quantities and output yield are represented as separate graph edges. Recipe Notes and seasonal availability are gates, not batch ingredients.
- Gross sale value is not profit. Upstream input costs, alternative uses, workload, E-mode power, storage and hauling must be included in a chain calculation.

## Excluded historical formula

**Umbral Sweet Spicy Sauce** — Moondew Radish ×8 + Waxing Moon Pepper ×8 + Sea Salt ×23; workload 243; Fire Lv3; historical sale value 2,390. Aniiland classifies this as archived Harvest Moon content. It is not included in the 17 current formulas or the active graph.

## Unresolved / evidence boundaries

- Golden Lantern Pumpkin Soup's current event-window availability is not verified; treat as seasonal and inactive outside its event.
- Sale prices are source snapshots and may change.
- E-mode timers and Fire workload rates are source-reported/modelled, not stopwatch-verified in this pass.
- Output storage cap semantics, hauling capacity, trip count and transfer timing remain unresolved.
- No current recipe values were invented to fill missing fields; the catalogue transcribes the source ledger.

## Sources

- [AniimoTools — Simmering Pot](https://aniimotools.dev/systems/homeland/stations/simmering-pot/)
- [AniimoPlay — Simmering Pot](https://aniimoplay.com/homeland/facilities/simmering-pot)
- [Aniimo Camp — Home Recipes](https://aniimocamp.com/library/system-recipes/)
- [Wikily — Simmering Pot](https://wikily.gg/aniimo/homeland-furniture/simmering-pot)
- [Aniiland — Cooking Recipes](https://aniiland.pages.dev/field-library/recipes-cooking)
- Canonical facility record: `docs/homeland/facilities/simmering-pot.md`
- Formula lifecycle audit: `docs/homeland/foundations/simmering-pot-formula-lifecycle-audit-2026-12-02.md`

Last organized: 2026-12-04.
