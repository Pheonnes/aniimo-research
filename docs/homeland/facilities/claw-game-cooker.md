# Claw Game Cooker — Facility Audit

**Research snapshot:** 2026-12-01  
**Source baseline:** AniimoTools page dated 28 Nov 2026, says checked in-game 27 Nov; AniimoGuide/Aniimoplay build 1.1.3846247, checked 23 Nov / 31 Oct; Aniimo Camp and Aniiland recipe indexes for cross-check.  
**Evidence boundary:** structured source transcription and derived calculations; no new in-client stopwatch test was performed.

## Facility identity

- Category: Materials Processing.
- Unlock: RV4.
- Maximum: 7 levels, final tier unlocks at RV19.
- Work ability: Fire; recipe requirements Fire Lv1–Lv3.
- Personality: Practical gives +20% work efficiency.
- Footprint: 3.5 × 3.5.
- Habitability: 10.
- Output storage: 20.
- Worker slots: 1 Aniimo.
- Placement cap: 1 from RV4; 2 from RV11.
- E-mode: RV12 onward, requires powered coverage; no Aniimo required while operating in E-mode.
- Function: cooks raw and processed food ingredients into dishes; some recipes depend on Kitchen Module, Recipe Notes or seasonal windows.

## Upgrade and power table

| Facility level | RV unlock | Upgrade cost | Cumulative spend (source) | Power draw in E-mode | Storage |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 4 | 540 initial build | 540 | 15 | 20 |
| 2 | 5 | 1,800 | 2,340 | 30 | 20 |
| 3 | 7 | 8,200 | 10,540 | 45 | 20 |
| 4 | 9 | 31,000 | 41,540 | 60 | 20 |
| 5 | 12 | 143,000 | 184,540 | 75 | 20 |
| 6 | 16 | 480,000 | 664,540 | 90 | 20 |
| 7 | 19 | 960,000 | 1,624,540 | 105 | 20 |

The cumulative figures reconcile with the listed upgrade costs. The RV unlock progression is not evenly spaced: the final two tiers require RV16 and RV19 respectively.

## Recipe count and source reconciliation

- AniimoTools' 28 Nov in-game-checked page reports **16 recipes** and includes Sea Salt Roasted Pumpkin.
- Aniimoplay's 31 Oct data-file page reports **17 recipes** and includes Roasted Waxing Moon Pepper as a seasonal recipe.
- Aniimo Camp's recipe library also lists Roasted Waxing Moon Pepper as a limited-window Season Recipe, unlocked by Recipe Note: Roasted Waxing Moon Pepper.
- These pages do not show identical active-season snapshots. Preserve the 16 currently listed by AniimoTools and the additional seasonal Roasted Waxing Moon Pepper as a separate historical/seasonal record. Do not force the 17 count to mean all 17 are simultaneously craftable on every date.
- A separate recipe, Sea Salt Roasted Pumpkin, is also season-gated and unlocked by Formula Notes - Salt-Roasted Pumpkin. It is listed on AniimoTools and Aniimoplay.

## Complete recipe ledger

All products yield ×1 per batch. Home Coin sale prices are Co-op Store values.

| Facility tier | Product | Inputs | Workload | Required Fire | Sale value | Unlock condition |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Lv1 | Bread | Wheatmeal ×2 + Well Water ×5 | 108 | Lv1 | 280 | Base |
| Lv1 | Premium Bread | Wheatmeal ×2 + Well Water ×5 | 108 | Lv1 | 330 | Kitchen Module Lv2 |
| Lv1 / seasonal | Roasted Waxing Moon Pepper | Waxing Moon Pepper ×8 + Sea Salt ×23 | 162 | Lv3 | 1,520 | Recipe Note; seasonal window |
| Lv1 / seasonal | Sea Salt Roasted Pumpkin | Magic Pumpkin ×8 + Sea Salt ×23 | 135 | Lv2 | 1,180 | Formula Notes - Salt-Roasted Pumpkin; seasonal window |
| Lv2 | Roasted Soybeans | Soybean ×16 + Sea Salt ×10 | 108 | Lv1 | 450 | Base at Lv2 |
| Lv3 | Apple Tart | Wheatmeal ×1 + Apple ×8 | 135 | Lv2 | 590 | Base at Lv3 |
| Lv3 | Maple Candy Roasted Potatoes | Potato ×8 + Maple Syrup ×9 + Sea Salt ×10 | 203 | Lv2 | 850 | Base at Lv3 |
| Lv3 / Recipe Note | Rose Shortbread | Rose Concentrate ×1 + Wheatmeal ×1 | 203 | Lv2 | 1,310 | Recipe Note: Rose Griddle Cakes |
| Lv4 | Apple Candy | Apple ×8 + Rock Candy ×1 | 203 | Lv2 | 1,980 | Base at Lv4 |
| Lv4 | Lavender Cookies | Lavender Powder ×1 + Wheatmeal ×1 | 135 | Lv2 | 1,040 | Base at Lv4 |
| Lv5 | Caramel Nut Chips | Nuts ×1 + Maple Syrup ×9 | 243 | Lv3 | 3,130 | Base at Lv5 |
| Lv5 | Grape Candy | Grapes ×9 + Rock Candy ×1 | 243 | Lv3 | 2,850 | Base at Lv5 |
| Lv6 | Coconut Cookie | Shredded Coconut ×1 + Refined Flour ×1 | 162 | Lv3 | 3,700 | Base at Lv6 |
| Lv6 | Maple Candy Star | Maple Sugar Chunk ×1 + Star ×2 | 162 | Lv3 | 2,810 | Base at Lv6 |
| Lv7 | Berry Chocolate Coconut Pudding | Cocoa Spread ×1 + Strawberry ×16 + Coconut Milk ×1 | 567 | Lv3 | 17,890 | Base at Lv7 |
| Lv7 | Flower Bread | Refined Flour ×1 + Dried Flowers ×1 | 162 | Lv3 | 4,610 | Base at Lv7 |
| Lv7 | Premium Berry Chocolate Coconut Pudding | Cocoa Spread ×1 + Strawberry ×16 + Coconut Milk ×1 | 567 | Lv3 | 20,270 | Kitchen Module Lv7 |

**Important unlock distinction:** Rose Shortbread is called Rose Griddle Cakes in its Recipe Note. The note name and final product name differ. The seasonal Waxing Moon Pepper recipe uses a Recipe Note; Sea Salt Roasted Pumpkin uses Formula Notes. Keep these as separate note items.

## Worker timing model

AniimoTools' current processing table gives Fire workload per minute by recipe-requested level and worker's Fire level:

| Recipe asks | Fire Lv1 | Fire Lv2 | Fire Lv3 | Fire Lv4 |
| --- | ---: | ---: | ---: | ---: |
| Lv1 | 60 | 180 | 240 | 300 |
| Lv2 | 45 | 60 | 180 | 240 |
| Lv3 | 30 | 45 | 60 | 180 |

Work-stage seconds = workload ÷ effective workload/minute × 60.

Modifiers:
- Practical personality: ×1.2 work rate (20% faster).
- Empty food bowl: ×0.2 work rate (80% slower).
- One Aniimo worker slot.
- Player assistance is reported to add 120 workload/minute on most work steps; station Work Efficiency excludes the player while the timer above the station includes the player's work.

Representative derived times before modifiers:
- 108 workload / Fire Lv1 at matching level: 108s; Fire Lv4: 21.6s.
- 135 workload / Fire Lv2 at matching level: 135s; Fire Lv4: 33.75s.
- 203 workload / Fire Lv2: 203s; Fire Lv4: 50.75s.
- 243 workload / Fire Lv3: 243s; Fire Lv4: 81s.
- 567 workload / Fire Lv3: 567s; Fire Lv4: 189s.

Apply Practical by dividing the time by 1.2; empty food multiplies it by 5. These are calculations from the published rate table, not stopwatch observations.

## E-mode

- E-mode opens at RV12.
- Power draw is 15 / 30 / 45 / 60 / 75 / 90 / 105 by facility level.
- E-mode requires powered coverage and does not require an Aniimo worker.
- Source-reported batch timers at 100% power efficiency: 1m48s for 108/135/162 workload rows, 2m42s for 203/243 workload rows, and 6m18s for 567 workload rows.
- At 120% supply the corresponding timers are reported as 1m30s, 2m15s and 5m15s.
- The source says full power efficiency can improve E-mode throughput by up to 20%.

Treat E-mode as its own batch-time system; do not apply the normal Fire workload table to it.

## Fire worker suitability

AniimoTools lists 25 Fire Aniimo/form profiles:

- Fire Lv4 (4): Infergon Prismana, Magmarex Prismana, Scorchhowl Prismana, Sparkelf Prismana.
- Fire Lv3 (10): Ekrim Prismana, Flamerion, Ignitis Prismana, Infergon, Inferlupa Prismana, Magmarex, Scorchhowl, Scorchhowl Highland, Scorchhowl Thunderstorm, Sparkelf.
- Fire Lv2 (7): Flameruff, Flameruff Highland, Ignitis Highland, Inferlupa, Lavazar, Sparki, Squashel.
- Fire Lv1 (4): Emberpup, Emberpup Highland, Squarrel, Wisptis Highland.

Exact form matters. A Prismana or regional form can carry a higher Fire level than the base family. Practical is a separate efficiency modifier, applied after the worker meets the required Fire level.

## Production-chain and investment implications

1. **Bread / Premium Bread:** depends on Wheatmeal from Carousel Mill and Well Water from Well. Premium Bread additionally requires Kitchen Module Lv2. Do not evaluate this as a single-facility recipe; include the Mill and Well capacity.
2. **Roasted Soybeans:** requires 16 Soybeans and 10 Sea Salt. Its input burden is substantial; Sea Salt acquisition/price must be included before judging the 450-coin output.
3. **Apple Tart:** requires Wheatmeal and 8 Apples. Apple is a Woodland output; Wheatmeal is a Mill output.
4. **Maple Candy Roasted Potatoes:** requires Potato, Maple Syrup and Sea Salt; the Maple Syrup is Woodland output and Potato is Farmland output. This recipe competes with other uses of Maple Syrup.
5. **Rose Shortbread:** requires Rose Concentrate from Simmering Pot and Wheatmeal from Carousel Mill. It is note-gated, not merely facility-tier-gated.
6. **Lavender Cookies:** requires Lavender Powder and Wheatmeal, both Carousel Mill outputs.
7. **Apple Candy:** requires Rock Candy from Simmering Pot and Apples from Woodland.
8. **Caramel Nut Chips:** requires Nuts from Jukebox Dryer plus Maple Syrup from Woodland; this is a multi-stage chain with dryer throughput as a bottleneck.
9. **Grape Candy:** requires Grapes and Rock Candy; both are constrained by upstream crop and Simmering Pot supply.
10. **Coconut Cookie:** requires Shredded Coconut from Jukebox Dryer and Refined Flour from Carousel Mill.
11. **Maple Candy Star:** requires Maple Sugar Chunk from Simmering Pot and Star from the relevant production source; check Star availability and source before treating it as sustainable.
12. **Berry Chocolate Coconut Pudding:** depends on Cocoa Spread, Strawberry ×16 and Coconut Milk. Its 567 workload is the largest in this facility; the E-mode batch is also the longest at 6m18s (100% supply).
13. **Flower Bread:** requires Refined Flour and Dried Flowers from Jukebox Dryer.
14. **Premium Berry Chocolate Coconut Pudding:** same ingredient quantities and workload as regular version, but needs Kitchen Module Lv7 and sells for 2,380 more per batch. If both are available, premium is the higher gross return for the same listed input bundle and work.
15. **Seasonal recipes:** Roasted Waxing Moon Pepper and Sea Salt Roasted Pumpkin should be excluded from evergreen production plans unless their recipe window is active. Recipe Note and Formula Notes unlocks are distinct.

The largest gross sale values are the two Berry Chocolate Coconut Puddings, but their ingredients are expensive multi-stage products and the 567-work batch is slow. High output value does not imply high net profit/hour. Evaluate full-chain opportunity cost and bottlenecks.

## Source and unresolved verification register

- [AniimoTools — Claw Game Cooker](https://aniimotools.dev/systems/homeland/stations/claw-game-cooker/) — 28 Nov 2026, says checked in-game 27 Nov; current 16-recipe table, worker rates, inputs, work, sale values and E-mode.
- [Aniimoplay — Claw Game Cooker](https://aniimoplay.com/homeland/facilities/claw-game-cooker) — 31 Oct 2026; 17-recipe snapshot including seasonal Roasted Waxing Moon Pepper, upgrade ladder and E-mode.
- [Aniimo Camp — Home Recipes](https://aniimocamp.com/library/system-recipes/) — cross-check for recipe ingredients, work, note unlocks and seasonal status.
- [Aniiland — Cooking Recipes](https://aniiland.pages.dev/field-library/recipes-cooking) — independent current data 3.1.7, reports 17 recipes and distinguishes Magical Night/archived Harvest Moon items.
- [AniimoGuide — Claw Game Cooker](https://aniimoguide.com/homeland/facilities/claw-game-cooker) — older data-file cross-check.

Open:
- Verify whether Roasted Waxing Moon Pepper is currently active, archived, or rotated out; retain as seasonal until checked.
- Verify Sea Salt Roasted Pumpkin seasonal window and Formula Notes availability.
- Capture current Kitchen Module gates (Lv2 and Lv7) and Recipe Note unlocks in-client.
- Verify current E-mode timers at 100% and 120% power.
- Price Sea Salt, Star and processed ingredients at upstream opportunity cost; then calculate net profit/hour.
- Measure full batch-to-haul throughput with a Practical worker and compare E-mode.
