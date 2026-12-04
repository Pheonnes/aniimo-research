# Claw Game Cooker — Complete Recipe Catalogue

**Snapshot:** 2026-12-04  
**Evidence boundary:** source transcription and dependency normalization from the existing facility audit; no new gameplay test or stopwatch measurement.

## Recipe-count reconciliation

The current AniimoTools ledger reports 16 recipes. Aniimoplay and Aniimo Camp include Roasted Waxing Moon Pepper as an additional seasonal recipe. This catalogue therefore retains 16 current-source rows plus one separately flagged seasonal row (17 total records). Sea Salt Roasted Pumpkin is also season-gated. Seasonal availability is not assumed to be active year-round.

## Complete recipe catalogue

All recipes yield ×1. Sale values are source-reported Co-op Store Home Coin snapshots, not guaranteed current prices.

| Tier / RV | Recipe | Inputs | Workload | Fire req. | Sale value | Unlock / gate |
|---|---|---|---:|---:|---:|---|
| Lv1 / RV4 | Bread | Wheatmeal ×2 + Well Water ×5 | 108 | Lv1 | 280 | Base |
| Lv1 / RV4 | Premium Bread | Wheatmeal ×2 + Well Water ×5 | 108 | Lv1 | 330 | Kitchen Module Lv2 |
| Lv1 / RV4 · seasonal | Roasted Waxing Moon Pepper | Waxing Moon Pepper ×8 + Sea Salt ×23 | 162 | Lv3 | 1,520 | Recipe Note; seasonal window |
| Lv1 / RV4 · seasonal | Sea Salt Roasted Pumpkin | Magic Pumpkin ×8 + Sea Salt ×23 | 135 | Lv2 | 1,180 | Formula Notes - Salt-Roasted Pumpkin; seasonal window |
| Lv2 / RV5 | Roasted Soybeans | Soybean ×16 + Sea Salt ×10 | 108 | Lv1 | 450 | Facility progression |
| Lv3 / RV7 | Apple Tart | Wheatmeal ×1 + Apple ×8 | 135 | Lv2 | 590 | Facility progression |
| Lv3 / RV7 | Maple Candy Roasted Potatoes | Potato ×8 + Maple Syrup ×9 + Sea Salt ×10 | 203 | Lv2 | 850 | Facility progression |
| Lv3 / RV7 | Rose Shortbread | Rose Concentrate ×1 + Wheatmeal ×1 | 203 | Lv2 | 1,310 | Recipe Note: Rose Griddle Cakes |
| Lv4 / RV9 | Apple Candy | Apple ×8 + Rock Candy ×1 | 203 | Lv2 | 1,980 | Facility progression |
| Lv4 / RV9 | Lavender Cookies | Lavender Powder ×1 + Wheatmeal ×1 | 135 | Lv2 | 1,040 | Facility progression |
| Lv5 / RV12 | Caramel Nut Chips | Nuts ×1 + Maple Syrup ×9 | 243 | Lv3 | 3,130 | Facility progression |
| Lv5 / RV12 | Grape Candy | Grapes ×9 + Rock Candy ×1 | 243 | Lv3 | 2,850 | Facility progression |
| Lv6 / RV16 | Coconut Cookie | Shredded Coconut ×1 + Refined Flour ×1 | 162 | Lv3 | 3,700 | Facility progression |
| Lv6 / RV16 | Maple Candy Star | Maple Sugar Chunk ×1 + Star ×2 | 162 | Lv3 | 2,810 | Facility progression |
| Lv7 / RV19 | Berry Chocolate Coconut Pudding | Cocoa Spread ×1 + Strawberry ×16 + Coconut Milk ×1 | 567 | Lv3 | 17,890 | Facility progression |
| Lv7 / RV19 | Flower Bread | Refined Flour ×1 + Dried Flowers ×1 | 162 | Lv3 | 4,610 | Facility progression |
| Lv7 / RV19 | Premium Berry Chocolate Coconut Pudding | Cocoa Spread ×1 + Strawberry ×16 + Coconut Milk ×1 | 567 | Lv3 | 20,270 | Kitchen Module Lv7 |

## Staffing and facility operating model

- Facility unlock RV4; seven levels, with RV unlocks at 4, 5, 7, 9, 12, 16 and 19.
- Work ability Fire; recipe requirements range Lv1–Lv3. One worker slot.
- Practical personality: source-reported +20% work efficiency.
- E-mode unlocks RV12, requires powered coverage and no assigned Aniimo. Power draw by level: 15/30/45/60/75/90/105.
- Source-reported E-mode timers at 100% supply: 1m48s for 108/135/162 workloads, 2m42s for 203/243, and 6m18s for 567. At 120% supply: 1m30s, 2m15s and 5m15s respectively. These are source model values, not newly verified timers.
- Calculate staffed time from recipe-required Fire level and the exact Aniimo form's Fire level. Do not substitute a family-level generic rating.

## Production-chain dependencies

- Bread and Premium Bread share Wheatmeal + Well Water; Premium Bread adds Kitchen Module Lv2.
- Rose Shortbread consumes Rose Concentrate from Simmering Pot and Wheatmeal from Carousel Mill; its Recipe Note is named Rose Griddle Cakes.
- Apple Candy and Grape Candy consume Rock Candy; both compete for Simmering Pot supply.
- Maple Candy Star consumes Maple Sugar Chunk and Star. Star acquisition is not assigned an unsupported source in the graph.
- Caramel Nut Chips consumes Nuts from Jukebox Dryer and Maple Syrup from Woodland.
- Coconut Cookie consumes Shredded Coconut from Jukebox Dryer and Refined Flour from Carousel Mill.
- Berry Chocolate Coconut Pudding and its premium variant share the same ingredient quantities and workload. Premium adds Kitchen Module Lv7 and a source-listed +2,380 gross sale value; this is not net profit.
- Sea Salt is a consumed ingredient, not a formula unlock. Its acquisition/cost route is not resolved here.
- Seasonal rows remain distinct formulas and should be excluded from evergreen plans unless their windows are active.

## Timing model

The facility source gives workload/minute by requested Fire level and worker Fire level. Work-stage seconds = workload ÷ effective workload/minute × 60. Practical multiplies work rate by 1.2; an empty food bowl applies a ×0.2 work-rate modifier. Player assistance is separately reported as +120 work/minute and is not included in Aniimo Work Efficiency. E-mode uses its own fixed batch timer and must not be calculated from staffed Fire rates.

## Evidence and unresolved items

- AniimoTools (28 Nov 2026; states in-game check 27 Nov) lists 16 recipes and includes Sea Salt Roasted Pumpkin.
- Aniimoplay (31 Oct 2026) lists 17 including seasonal Roasted Waxing Moon Pepper.
- Aniimo Camp lists Roasted Waxing Moon Pepper as a limited-window Season Recipe.
- Aniiland's recipe index provides an independent seasonal/archive cross-check.
- Current activation windows for both seasonal recipes are not confirmed.
- Sea Salt and Star acquisition/opportunity costs remain unresolved; do not infer profitability from sale values alone.
- Kitchen Module and Recipe Note unlocks are gates, separate from batch ingredients.
- No live stopwatch or hauling validation was performed.

## Sources

- [AniimoTools — Claw Game Cooker](https://aniimotools.dev/systems/homeland/stations/claw-game-cooker/)
- [Aniimoplay — Claw Game Cooker](https://aniimoplay.com/homeland/facilities/claw-game-cooker)
- [Aniimo Camp — Home Recipes](https://aniimocamp.com/library/system-recipes/)
- [Aniiland — Cooking Recipes](https://aniiland.pages.dev/field-library/recipes-cooking)
- [AniimoGuide — Claw Game Cooker](https://aniimoguide.com/homeland/facilities/claw-game-cooker)
- Facility audit: `docs/homeland/facilities/claw-game-cooker.md`

Last organized: 2026-12-04.
