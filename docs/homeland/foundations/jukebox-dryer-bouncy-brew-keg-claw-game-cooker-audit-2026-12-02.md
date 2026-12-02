# Aniimo Homeland — Jukebox Dryer, Bouncy Brew Keg & Claw Game Cooker Audit
Research and source reconciliation: 2026-12-02

## Scope and method

This audit covers three processing facilities in the 29-facility Homeland catalogue. It reconciles source-native recipe counts against individual formula rows, captures exact input/output quantities, workload, Electric-mode time, RV/facility unlocks, power draw, output capacity, worker ability/personality, recipe-note/module gates and downstream dependencies. Secondary-source records are not treated as live-client verification. Formula rows are counted as distinct production entries; where an alternate unlock, seasonal row or source-specific count differs, it is identified rather than silently merged.

## 1. Jukebox Dryer — 14 formulas

**Facility profile:** Unlock RV4; eight levels at RV4, RV5, RV7, RV10, RV12, RV14, RV18 and RV21. One placement from RV4; two from RV11. Output cap 20 at all levels. Electric mode unlocks RV12. Power draw by level: 15/30/45/60/75/90/105/120. Work ability Dark, recommended levels 1–3; Nimble personality provides +20% reported work efficiency. Habitability 10; footprint 2.5×2.5.

| Lv | RV unlock | Formula | Inputs | Output | Work | E-mode @100% | Sale value |
| ---: | ---: | --- | --- | ---: | ---: | --- | ---: |
| 1 | 4 | Potato Chips | Potato ×8 | 1 | 54 | 54 s | 110 |
| 2 | 5 | Dried Lemon Slices | Lemon ×8 | 1 | 54 | 54 s | 190 |
| 3 | 7 | Dried Cherry Blossom | Cherry Blossom ×7 | 1 | 68 | 54 s | 410 |
| 3 | 7 | Dried Bean Curd | Tofu ×1 | 1 | 68 | 54 s | 330 |
| 4 | 10 | Dried Apple Slices | Apple ×8 | 1 | 68 | 54 s | 510 |
| 4 | 10 | Dried Strawberries | Strawberry ×8 | 1 | 68 | 54 s | 690 |
| 5 | 12 | Dried Ginseng | Ginseng ×3 | 1 | 81 | 54 s | 1,120 |
| 5 | 12 | Nuts | Chestnut ×7 + Walnut ×6 | 1 | 162 | 1m48s | 1,980 |
| 6 | 14 | Dried Grapes | Grapes ×9 | 1 | 81 | 54 s | 1,210 |
| 6 | 14 | Shredded Coconut | Coconut ×5 | 1 | 81 | 54 s | 1,470 |
| 7 | 18 | Dried Cranberries | Cranberry ×7 | 1 | 81 | 54 s | 2,080 |
| 7 | 18 | Dried Flowers | Petals ×6 | 1 | 81 | 54 s | 1,990 |
| 8 | 21 | Dried Orange Flower | Orange Flower ×8 | 1 | 81 | 54 s | 2,660 |
| 8 | 21 | Agave Fiber | Agave ×6 | 1 | 81 | 54 s | 2,280 |

The 14 formulas are consistent between AniimoPlay and AniimoTools. All produce one output. Electric time is recipe-specific and fixed at nominal grid supply, not the staffed Dark-work duration. At 120% grid supply, the 54-second recipe becomes 45 seconds and the 108-second Nuts recipe becomes 90 seconds. Do not multiply the fixed Electric timer by the Nimble bonus; the personality bonus applies to staffed work, not E-mode.

**Downstream edges:** Potato → Potato Chips; Lemon → Dried Lemon Slices; Cherry Blossom → Dried Cherry Blossom; Tofu → Dried Bean Curd; Apple → Dried Apple Slices; Strawberry → Dried Strawberries; Ginseng → Dried Ginseng; Chestnut + Walnut → Nuts; Grapes → Dried Grapes; Coconut → Shredded Coconut; Cranberry → Dried Cranberries; Petals → Dried Flowers; Orange Flower → Dried Orange Flower; Agave → Agave Fiber.

## 2. Bouncy Brew Keg — 20 formulas

**Facility profile:** Unlock RV6; six levels at RV6, RV9, RV13, RV17, RV19 and RV22. One placement from RV6; two from RV13. Output cap 20. Electric mode unlocks RV12. Power draw 15/30/45/60/75/90. Work ability Water, recommended levels 2–3; Energetic personality +20% reported efficiency. Habitability 10; footprint 3×3.

| Lv | RV unlock | Formula | Inputs | Output | Work | E-mode @100% | Sale value |
| ---: | ---: | --- | --- | ---: | ---: | --- | ---: |
| 1 | 6 | Toasted Rice Green Tea | Milled Rice ×2 + Well Water ×8 | 1 | 135 | 1m48s | 740 |
| 1 | 6 | Wheat Tea | Wheat ×50 + Well Water ×10 | 1 | 135 | 1m48s | 330 |
| 1 | 6 | Gleam Fruit Nectar | Memory Lanternfruit ×8 + Plain Fresh Water ×8 | 1 | 135 | 1m48s | 1,180 |
| 2 | 9 | Apple Juice | Apple ×8 + Plain Fresh Water ×8 | 1 | 135 | 1m48s | 1,000 |
| 2 | 9 | Potato Kvass | Potato ×15 + Rock Candy ×1 + Plain Fresh Water ×8 | 1 | 270 | 3m36s | 2,640 |
| 2 | 9 | Strawberry Juice | Strawberry ×8 + Plain Fresh Water ×8 | 1 | 135 | 1m48s | 1,180 |
| 2 | 9 | Sugarcane Juice | Sugarcane ×6 | 1 | 68 | 54s | 650 |
| 3 | 13 | Grape Juice | Grapes ×9 + Deep Rock Spring Water ×6 | 1 | 162 | 1m48s | 2,390 |
| 3 | 13 | Ginseng Water | Dried Ginseng ×1 + Deep Rock Spring Water ×6 | 1 | 162 | 1m48s | 2,670 |
| 3 | 13 | Grape Lemon Drink | Grapes ×9 + Lemon ×16 + Deep Rock Spring Water ×6 | 1 | 243 | 2m42s | 2,970 |
| 3 | 13 | Walnut Milk | Walnut ×6 + Deep Rock Spring Water ×6 | 1 | 162 | 1m48s | 2,270 |
| 4 | 17 | Cranberry Juice | Cranberry ×7 + Natural Mineral Spring ×6 | 1 | 162 | 1m48s | 4,060 |
| 4 | 17 | Coconut Cooler | Coconut ×5 | 1 | 81 | 54s | 1,650 |
| 5 | 19 | Coconut Cocoa | Coconut ×5 + Cocoa Powder ×1 | 1 | 162 | 1m48s | 4,930 |
| 5 | 19 | Hot Cocoa | Cocoa Powder ×1 + Natural Mineral Spring ×6 | 1 | 162 | 1m48s | 5,330 |
| 5 | 19 | Orange Flower Dew | Orange Flower ×8 + Natural Mineral Spring ×6 | 1 | 162 | 1m48s | 4,700 |
| 5 | 19 | Agave Drink | Agave Syrup ×1 + Natural Mineral Spring ×6 | 1 | 243 | 2m42s | 6,610 |
| 6 | 22 | Red Sorghum Rice Drink | Sorghum Fermented Mash ×1 | 1 | 162 | 1m48s | 8,250 |
| 6 | 22 | Cocoa Sweet Cone | Sweet Cone ×2 + Cocoa Spread ×1 | 1 | 405 | 4m30s | 15,380 |
| 6 | 22 | Sugar Core Sweet Cone | Sweet Cone ×2 + Agave Syrup ×1 | 1 | 243 | 2m42s | 8,340 |

**Unlock gates:** Potato Kvass requires Recipe Note: Potato Kvass, purchasable from the Home Shop bot. Gleam Fruit Nectar requires Formula Notes: Gleam Fruit Nectar and is a seasonal formula available only during its event window. These are distinct acquisition methods; do not treat the unlock note as a batch ingredient.

**Timing interpretation:** At 120% power, nominal Electric timers shorten by dividing by 1.2 (e.g. 1m48s → 1m30s; 54s → 45s; 4m30s → 3m45s). Staffed Water work rates are independent of the Electric timer. The Keg's Energetic bonus applies to staffed production only.

**Downstream edges:** Milled Rice + Well Water → Toasted Rice Green Tea; Wheat + Well Water → Wheat Tea; Memory Lanternfruit + Plain Fresh Water → Gleam Fruit Nectar; Apple + Plain Fresh Water → Apple Juice; Potato + Rock Candy + Plain Fresh Water → Potato Kvass; Strawberry + Plain Fresh Water → Strawberry Juice; Sugarcane → Sugarcane Juice; Grapes + Deep Rock Spring Water → Grape Juice; Dried Ginseng + Deep Rock Spring Water → Ginseng Water; Grapes + Lemon + Deep Rock Spring Water → Grape Lemon Drink; Walnut + Deep Rock Spring Water → Walnut Milk; Cranberry + Natural Mineral Spring → Cranberry Juice; Coconut → Coconut Cooler; Coconut + Cocoa Powder → Coconut Cocoa; Cocoa Powder + Natural Mineral Spring → Hot Cocoa; Orange Flower + Natural Mineral Spring → Orange Flower Dew; Agave Syrup + Natural Mineral Spring → Agave Drink; Sorghum Fermented Mash → Red Sorghum Rice Drink; Sweet Cone + Cocoa Spread → Cocoa Sweet Cone; Sweet Cone + Agave Syrup → Sugar Core Sweet Cone.

## 3. Claw Game Cooker — 16 active rows + one archived seasonal row

**Facility profile:** Unlock RV4; seven levels at RV4, RV5, RV7, RV9, RV12, RV16 and RV19. One placement from RV4; two from RV11. Output cap 20. Electric mode unlocks RV12. Power draw 15/30/45/60/75/90/105. Work ability Fire, recommended levels 1–3; Practical personality +20% reported efficiency. Habitability 10; footprint 3.5×3.5.

AniimoTools' 28 Nov 2026 source-native record enumerates 16 active formula rows. AniimoPlay's 31 Oct 2026 facility index reports 17 recipes. Cross-checking Aniiland's current recipe table identifies 16 current/usable rows plus one archived Harvest Moon formula: Roasted Waxing Moon Pepper (Waxing Moon Pepper ×8 + Sea Salt ×23, output ×1, 162 workload, sale snapshot 1,520). This archived formula is historical reference only and must not be counted as a currently usable production option. The 17-row source count is therefore reconciled as 16 current rows + 1 archived seasonal row.

| Lv | RV unlock | Formula | Inputs | Output | Work | E-mode @100% | Sale value |
| ---: | ---: | --- | --- | ---: | ---: | --- | ---: |
| 1 | 4 | Bread | Wheatmeal ×2 + Well Water ×5 | 1 | 108 | 1m48s | 280 |
| 1 | 4 | Premium Bread | Wheatmeal ×2 + Well Water ×5 | 1 | 108 | 1m48s | 330 |
| 1 | 4 | Sea Salt Roasted Pumpkin | Magic Pumpkin ×8 + Sea Salt ×23 | 1 | 135 | 1m48s | 1,180 |
| 2 | 5 | Roasted Soybeans | Soybean ×16 + Sea Salt ×10 | 1 | 108 | 1m48s | 450 |
| 3 | 7 | Maple Candy Roasted Potatoes | Potato ×8 + Maple Syrup ×9 + Sea Salt ×10 | 1 | 203 | 2m42s | 850 |
| 3 | 7 | Apple Tart | Wheatmeal ×1 + Apple ×8 | 1 | 135 | 1m48s | 590 |
| 3 | 7 | Rose Shortbread | Rose Concentrate ×1 + Wheatmeal ×1 | 1 | 203 | 2m42s | 1,310 |
| 4 | 9 | Lavender Cookies | Lavender Powder ×1 + Wheatmeal ×1 | 1 | 135 | 1m48s | 1,040 |
| 4 | 9 | Apple Candy | Apple ×8 + Rock Candy ×1 | 1 | 203 | 2m42s | 1,980 |
| 5 | 12 | Grape Candy | Grapes ×9 + Rock Candy ×1 | 1 | 243 | 2m42s | 2,850 |
| 5 | 12 | Caramel Nut Chips | Nuts ×1 + Maple Syrup ×9 | 1 | 243 | 2m42s | 3,130 |
| 6 | 16 | Maple Candy Star | Maple Sugar Chunk ×1 + Star ×2 | 1 | 162 | 1m48s | 2,810 |
| 6 | 16 | Coconut Cookie | Shredded Coconut ×1 + Refined Flour ×1 | 1 | 162 | 1m48s | 3,700 |
| 7 | 19 | Flower Bread | Refined Flour ×1 + Dried Flowers ×1 | 1 | 162 | 1m48s | 4,610 |
| 7 | 19 | Berry Chocolate Coconut Pudding | Cocoa Spread ×1 + Strawberry ×16 + Coconut Milk ×1 | 1 | 567 | 6m18s | 17,890 |
| 7 | 19 | Premium Berry Chocolate Coconut Pudding | Cocoa Spread ×1 + Strawberry ×16 + Coconut Milk ×1 | 1 | 567 | 6m18s | 20,270 |

**Unlock gates:** Premium Bread requires Kitchen Module Lv2. Premium Berry Chocolate Coconut Pudding requires Kitchen Module Lv7. Sea Salt Roasted Pumpkin requires Formula Notes: Salt-Roasted Pumpkin and is seasonal. Rose Shortbread is unlocked by Recipe Note: Rose Griddle Cakes. Unlock items are not batch ingredients. Archived Harvest Moon formula: Roasted Waxing Moon Pepper requires Recipe Note: Roasted Waxing Moon Pepper and uses Waxing Moon Pepper ×8 + Sea Salt ×23; it is not part of the current production set. Sea Salt Roasted Pumpkin's facility-tier assignment differs between AniimoTools (Lv1 row) and Aniiland (Lv4); keep its unlock tier provisional until live-client confirmation.

**Timing interpretation:** Nominal Electric timers are listed at 100% grid supply; 120% grid supply reduces the timer by dividing by 1.2. Practical +20% applies to staffed Fire work, not the Electric timer. Fire ability-level rates vary by recipe-recommended level.

**Downstream edges:** Wheatmeal + Well Water → Bread/Premium Bread; Magic Pumpkin + Sea Salt → Sea Salt Roasted Pumpkin; Soybean + Sea Salt → Roasted Soybeans; Potato + Maple Syrup + Sea Salt → Maple Candy Roasted Potatoes; Wheatmeal + Apple → Apple Tart; Rose Concentrate + Wheatmeal → Rose Shortbread; Lavender Powder + Wheatmeal → Lavender Cookies; Apple + Rock Candy → Apple Candy; Grapes + Rock Candy → Grape Candy; Nuts + Maple Syrup → Caramel Nut Chips; Maple Sugar Chunk + Star → Maple Candy Star; Shredded Coconut + Refined Flour → Coconut Cookie; Refined Flour + Dried Flowers → Flower Bread; Cocoa Spread + Strawberry + Coconut Milk → Berry Chocolate Coconut Pudding variants.

## 4. Shared production → stockpile → Hauling → Home/RV Storage lifecycle

For all three processors:
1. Inputs must be available in Home/RV Warehouse.
2. The selected formula consumes the exact listed input quantities.
3. A matching worker ability and required ability level complete the recipe workload; the facility personality match provides the documented +20% work-efficiency bonus.
4. Alternatively, Electric mode uses the fixed real-time timer once RV12 and sufficient Crackle power are available.
5. Finished output enters the facility stockpile (source-listed cap 20).
6. A Hauling Aniimo transfers stockpiled output through the Storage Unit system to Home/RV Warehouse.
7. Warehouse arrival makes the output available to later processors, orders, upgrades or sale.

The stock cap of 20 is source-listed for all three. Its exact unit semantics and full-stock behavior are not independently verified. No per-trip carrying capacity, trip count, route speed or end-to-end delivery duration is inferred here. These require live-client observation.

## 5. Reconciliation, caveats and confidence

- Jukebox Dryer: AniimoPlay and AniimoTools agree on 14 formula rows; all 14 inputs, outputs, workloads and sale values are itemized by AniimoTools. High secondary-source agreement.
- Bouncy Brew Keg: AniimoPlay and AniimoTools agree on 20 rows, six levels, RV22 final unlock, two placements at RV13, 20 output cap and Electric mode at RV12. Aniiland provides a separate 20-row input cross-check; AniimoTools provides detailed workload, unlock and sale-value data. High agreement.
- Claw Game Cooker: AniimoTools enumerates 16 active rows; AniimoPlay index reports 17; Aniiland identifies the additional row as archived Harvest Moon Roasted Waxing Moon Pepper. Count reconciled as 16 active + 1 archived. Sea Salt Roasted Pumpkin unlock tier remains conflicting (AniimoTools Lv1 vs Aniiland Lv4). High confidence for 16 active formula identities; medium confidence for seasonal-tier assignment pending live-client confirmation.
- Formula counts are not deduplicated across alternate unlocks or seasonal notes; premium variants are separate formula rows when the source lists them separately.
- Electric times represent 100% nominal supply; at 120% supply use timer ÷ 1.2. E-mode does not use an assigned Aniimo.
- Workload is not elapsed time. Staffed time depends on ability level, recipe recommendation, personality, food state and player assistance.
- Sale values are community-maintained source snapshots, not guaranteed live prices. Verify in Co-op Store before min-max calculations.
- No live-client stopwatch or hauling-capacity test was conducted.

## Sources

- AniimoPlay Jukebox Dryer: https://aniimoplay.com/homeland/facilities/jukebox-dryer
- AniimoTools Jukebox Dryer: https://aniimotools.dev/systems/homeland/stations/jukebox-dryer/
- AniimoPlay Bouncy Brew Keg: https://aniimoplay.com/homeland/facilities/bouncy-brew-keg
- AniimoTools Bouncy Brew Keg: https://aniimotools.dev/systems/homeland/stations/bouncy-brew-keg/
- Aniiland cooking recipes: https://aniiland.wintira.win/field-library/recipes-cooking
- AniimoCamp system recipes: https://aniimocamp.com/library/system-recipes/
- AniimoTools Claw Game Cooker: https://aniimotools.dev/systems/homeland/stations/claw-game-cooker/
- AniimoPlay Claw Game Cooker: https://aniimoplay.com/homeland/facilities/claw-game-cooker
- Wikily Claw Game Cooker: https://wikily.gg/aniimo/homeland-furniture/claw-game-cooker

Last updated: 2026-12-02.


## Bouncy Brew Keg — station-level source-native row reconciliation — 2026-12-02

| Source | Current identities / rows | Interpretation |
|---|---:|---|
| AniimoTools Bouncy Brew Keg | 20 recipe identities / 40 method rows | Six facility levels through RV22; Normal and Electric methods |
| AniimoPlay Bouncy Brew Keg | 20 recipe identities | Independent build 1.1.3846247 snapshot; same six-level ladder and 20 identities |
| AniimoCamp Home Recipes | 17 identities visible / 34 method rows | Captured section ends after Level 5; Normal and Electric alternatives are separate rows |

### Three Level 6 / RV22 identities absent from the captured AniimoCamp section

1. **Cocoa Sweet Cone** — Sweet Cone ×2 + Cocoa Spread ×1; Level 6, RV22.
2. **Red Sorghum Rice Drink** — Sorghum Fermented Mash ×1; Level 6, RV22.
3. **Sugar Core Sweet Cone** — Sweet Cone ×2 + Agave Syrup ×1; Level 6, RV22.

Each identity has Normal and Electric execution rows in AniimoTools/AniimoPlay. The three omitted identities therefore account for **6 method rows** in the source comparison. AniimoCamp's Blazing Stove and Bouncy Brew Keg sections both stop at a listed top power of 75, while AniimoTools/AniimoPlay show the Level 6 top power of 90; this is consistent with missing RV22-tier data in the captured AniimoCamp view.

This is classified as a bounded source-capture coverage gap, not proof that AniimoCamp's underlying dataset intentionally excludes the recipes. The visible page may be stale, filtered or incompletely rendered; retain the limitation until a refreshed full capture confirms the rows.

Sources:
- AniimoTools Bouncy Brew Keg, checked in-game 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/bouncy-brew-keg/
- AniimoPlay Bouncy Brew Keg, build 1.1.3846247, checked 31 Oct 2026: https://aniimoplay.com/homeland/facilities/bouncy-brew-keg
- AniimoCamp Home Recipes, captured 2 Dec 2026: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.
