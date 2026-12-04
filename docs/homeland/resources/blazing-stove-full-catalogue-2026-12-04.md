# Blazing Stove — Complete Current Recipe Catalogue

**Snapshot:** 2026-12-04  
**Scope:** 21 current formulas, including two Magical Wonder Night seasonal formulas. Two ended Harvest Moon formulas are retained in the facility audit as historical records and excluded from the active graph. Electric execution is a method variant, not another formula identity.

## Current formulas

All batches yield ×1. Sale values are source-reported Home Coin snapshots. Electric timers are separate from staffed work and are not encoded as extra product formulas.

| Tier / RV | Recipe | Inputs per batch | Workload | Fire req. | Sale | Unlock / notes |
|---|---|---|---:|---:|---:|---|
| Lv1 / RV8 | Cherry Blossom Rice Ball | Salted Cherry Blossom ×1 + Milled Rice ×1 | 203 | Lv2 | 1,410 | Base |
| Lv1 / RV8 | Creamy Potato Soup | Potato ×15 + Plain Fresh Water ×8 | 135 | Lv2 | 750 | Base |
| Lv1 / RV8 | Premium Potato Soup | Potato ×15 + Plain Fresh Water ×8 | 135 | Lv2 | 880 | Kitchen Module Lv3 |
| Lv1 / RV8 | Soy Sauce Fried Rice | Milled Rice ×1 + Soy Sauce ×1 | 203 | Lv2 | 1,280 | Base |
| Lv2 / RV10 · seasonal | Honey-Glazed Pumpkin Cup | Sea Salt Roasted Pumpkin ×1 + Candied Lanternfruit ×1 | 338 | Lv2 | 4,430 | Formula Notes; Magical Wonder Night; tier conflict: source Lv1 vs Lv2 |
| Lv2 / RV10 · seasonal | Magic Pumpkin Cake | Magic Pumpkin ×8 + Milled Rice ×1 | 135 | Lv2 | 1,120 | Formula Notes; Magical Wonder Night; tier conflict: source Lv1 vs Lv2 |
| Lv2 / RV10 | Soy Sauce Tofu | Tofu ×1 + Soy Sauce ×1 | 203 | Lv2 | 1,470 | Base |
| Lv2 / RV10 | Sugar-Roasted Chestnuts | Chestnut ×7 + Rock Candy ×1 | 203 | Lv2 | 2,470 | Base |
| Lv2 / RV10 | Tanghulu | Strawberry ×8 + Rock Candy ×1 | 203 | Lv2 | 2,260 | Base |
| Lv3 / RV13 | Walnut Cake | Walnut ×6 + Rice Drink ×1 | 243 | Lv3 | 3,550 | Base |
| Lv3 / RV13 | Ginseng Chestnut Cake | Ginseng Powder ×1 + Chestnut ×7 | 162 | Lv3 | 2,510 | Base |
| Lv3 / RV13 | Steamed Vermicelli Roll | Rice Drink ×1 | 162 | Lv3 | 2,510 | Base |
| Lv4 / RV16 | Jello | Petals ×6 + Maple Sugar Chunk ×1 + Deep Rock Spring Water ×6 | 243 | Lv3 | 4,790 | Base |
| Lv4 / RV16 | Rich Grape Compote | Grape Juice ×1 + Dried Grapes ×1 | 243 | Lv3 | 5,050 | Base |
| Lv4 / RV16 | Strawberry Candy | Strawberry ×8 + Malt Sugar ×1 | 324 | Lv3 | 6,840 | Recipe Note: Strawberry Candy |
| Lv4 / RV16 | Premium Jello | Petals ×6 + Maple Sugar Chunk ×1 + Deep Rock Spring Water ×6 | 243 | Lv3 | 5,520 | Kitchen Module Lv6 |
| Lv5 / RV18 | Strawberry Cream Puff | Refined Flour ×1 + Strawberry ×16 + Coconut Oil ×1 | 243 | Lv3 | 5,650 | Base |
| Lv5 / RV18 | Cranberry Chocolate | Cocoa Spread ×1 + Dried Cranberries ×1 | 405 | Lv3 | 13,480 | Base |
| Lv6 / RV22 | Shredded Coconut Cake | Potato Starch ×1 + Shredded Coconut ×1 | 243 | Lv3 | 10,480 | Base |
| Lv6 / RV22 | Cranberry Soft Cake | Potato Starch ×1 + Dried Cranberries ×1 | 243 | Lv3 | 11,060 | Base |
| Lv6 / RV22 | Orange Flower Rice Drink | Sorghum Fermented Mash ×1 + Dried Orange Flower ×1 | 243 | Lv3 | 13,170 | Formula Notes; Home Shop bot route source-reported |

## Facility and staffing model

- Unlock RV8; six levels unlock at RV8, RV10, RV13, RV16, RV18 and RV22.
- One worker slot; two-station placement cap from RV15; output storage listed as 20.
- Work ability Fire; recipe requirements Lv2–Lv3. Matching personality Nimble gives source-reported +20% staffed work efficiency.
- E-mode unlock RV12; power draw 15/30/45/60/75/90 by level. A pair of Level 6 Stoves draws 180 power.
- Worker rate depends on both recipe-required Fire level and the assigned form's actual Fire level. Nimble multiplies staffed work rate by 1.2; empty food bowl by 0.2. Player assistance is separate from Aniimo Work Efficiency.
- E-mode is an independent fixed-timer method and should not be derived from the staffed Fire rate table.

## Electric method timing reference

| Workload | 100% supply | 120% supply |
|---:|---:|---:|
| 135 | 1m48s | 1m30s |
| 203 | 2m42s | 2m15s |
| 243 | 2m42s | 2m15s |
| 324 | 3m36s | 3m00s |
| 338 | 4m30s | 3m45s |
| 405 | 4m30s | 3m45s |

120% values are source-model calculations, not stopwatch observations. Electric frees the Fire worker but consumes power; input availability, output storage and hauling still constrain sustained throughput.

## Dependency chains

- Cherry Blossom Rice Ball: Pickling Jar Salted Cherry Blossom + Carousel Mill Milled Rice.
- Potato soups: Farmland Potato + Well Plain Fresh Water; premium adds Kitchen Module Lv3.
- Soy Sauce Fried Rice / Soy Sauce Tofu: Carousel Mill Milled Rice or Tofu + Pickling Jar Soy Sauce.
- Sugar-Roasted Chestnuts: Woodland Chestnut + Simmering Pot Rock Candy.
- Tanghulu: Farmland Strawberry + Simmering Pot Rock Candy.
- Honey-Glazed Pumpkin Cup: seasonal Sea Salt Roasted Pumpkin + Pickling Jar Candied Lanternfruit.
- Walnut Cake: Woodland Walnut + Bouncy Brew Keg Rice Drink.
- Ginseng Chestnut Cake: Carousel Mill Ginseng Powder + Woodland Chestnut.
- Steamed Vermicelli Roll: Bouncy Brew Keg Rice Drink.
- Jello variants: Farmland Petals + Simmering Pot Maple Sugar Chunk + Well Deep Rock Spring Water.
- Rich Grape Compote: Bouncy Brew Keg Grape Juice + Jukebox Dryer Dried Grapes.
- Strawberry Candy: Farmland Strawberry + Simmering Pot Malt Sugar.
- Strawberry Cream Puff: Carousel Mill Refined Flour + Farmland Strawberry + Carousel Mill Coconut Oil.
- Cranberry Chocolate: Simmering Pot Cocoa Spread + Jukebox Dryer Dried Cranberries.
- Cranberry Soft Cake: Simmering Pot Potato Starch + Jukebox Dryer Dried Cranberries.
- Shredded Coconut Cake: Simmering Pot Potato Starch + Jukebox Dryer Shredded Coconut.
- Orange Flower Rice Drink: Pickling Jar Sorghum Fermented Mash + Jukebox Dryer Dried Orange Flower.

## Archived and seasonal separation

- Magical Wonder Night: Honey-Glazed Pumpkin Cup and Magic Pumpkin Cake are current catalogue seasonal formulas; do not assume year-round availability.
- Harvest Moon archive: Moondew Radish Slices and Umbral Hot Pot are ended seasonal recipes and excluded from the 21 active formula count.
- Electric rows in source indexes are execution methods, not additional formula identities.

## Source conflicts and unknowns

- Honey-Glazed Pumpkin Cup and Magic Pumpkin Cake: AniimoTools puts them in the Level 1 section; AniimoPlay and Aniiland label Level 2. Level 2/RV10 is provisionally retained; preserve the conflict.
- Aniimo Camp's Blazing Stove catalogue omits five current identities and has an older/incomplete Level 6/power slice; use the 21-row reconciliation in the facility audit.
- Sale values are source snapshots, not guaranteed current prices. Strawberry Cream Puff's 5,650 is now populated from the facility ledger.
- Storage cap unit semantics, hauling capacity and transfer timing remain unresolved.
- No new gameplay tests or stopwatch measurements were performed.

## Sources

- [AniimoTools — Blazing Stove](https://aniimotools.dev/systems/homeland/stations/blazing-stove/)
- [AniimoPlay — Blazing Stove](https://aniimoplay.com/homeland/facilities/blazing-stove)
- [Aniiland — Cooking Recipes](https://aniiland.pages.dev/field-library/recipes-cooking)
- [Aniimo Camp — Home Recipes](https://aniimocamp.com/library/system-recipes/)
- Facility audit: `docs/homeland/facilities/blazing-stove.md`
- Formula lifecycle audit: `docs/homeland/foundations/blazing-stove-formula-lifecycle-audit-2026-12-02.md`

Last organized: 2026-12-04.
