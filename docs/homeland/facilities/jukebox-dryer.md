# Jukebox Dryer — Facility Audit

**Research snapshot:** 2026-12-01  
**Source build:** AniimoTools page dated 28 Nov 2026, says in-game checked 27 Nov; AniimoGuide build 1.1.3846247, checked 23 Nov; AniimoGuide facility page updated 31 Oct.  
**Evidence boundary:** structured source transcription plus arithmetic calculations. No new in-client stopwatch test was conducted.

## Facility identity and function

- Category: Materials Processing.
- Unlock: RV4.
- Maximum: 8 facility levels, final tier unlocks at RV21.
- Work ability: Dark, recipe requirements Dark Lv1–Lv3.
- Personality: Nimble gives +20% work efficiency.
- Footprint: 2.5 × 2.5.
- Habitability: 10.
- Output storage: 20.
- Aniimo worker slots: 1.
- Placement cap: 1 from RV4; 2 from RV11.
- E-mode: available from RV12, requires powered coverage; no Aniimo required while in E-mode.

This is a drying/processing facility, not a crop-growing facility. Inputs are harvested crops or processed products such as Tofu; outputs are one processed item per batch.

## Upgrade and power table

| Facility level | RV unlock | Upgrade cost | Cumulative upgrade spend (calculated) | Power draw in E-mode | Storage |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 4 | 540 initial build | 540 | 15 | 20 |
| 2 | 5 | 1,800 | 2,340 | 30 | 20 |
| 3 | 7 | 8,200 | 10,540 | 45 | 20 |
| 4 | 10 | 36,000 | 46,540 | 60 | 20 |
| 5 | 12 | 143,000 | 189,540 | 75 | 20 |
| 6 | 14 | 300,000 | 489,540 | 90 | 20 |
| 7 | 18 | 910,000 | 1,399,540 | 105 | 20 |
| 8 | 21 | 2,180,000 | 3,579,540 | 120 | 20 |

**Cost anomaly:** AniimoGuide's page lists the “bought at this level” value for Level 8 as 2,658,530, but its own Level 7 cumulative value is 1,399,540 and the listed Level 8 upgrade is 2,180,000. Adding the listed upgrade costs gives 3,579,540, a difference of 921,010 from the displayed Level 8 purchase figure. Treat the Level 8 cumulative/purchase price as unresolved; the upgrade cost itself is independently listed as 2,180,000. Do not use the anomalous figure in a budget without checking the live Furniture Store.

## Complete recipe ledger

All outputs are ×1 per batch. Workload is not elapsed time. Prices are Co-op Store sale values in Home Coins.

| Unlock tier | Product | Input(s) | Workload | Required Dark | Sale value |
| --- | --- | --- | ---: | ---: | ---: |
| Lv1 | Potato Chips ×1 | Potato ×8 | 54 | Lv1 | 110 |
| Lv2 | Dried Lemon Slices ×1 | Lemon ×8 | 54 | Lv1 | 190 |
| Lv3 | Dried Cherry Blossom ×1 | Cherry Blossom ×7 | 68 | Lv2 | 410 |
| Lv3 | Dried Bean Curd ×1 | Tofu ×1 | 68 | Lv2 | 330 |
| Lv4 | Dried Apple Slices ×1 | Apple ×8 | 68 | Lv2 | 510 |
| Lv4 | Dried Strawberries ×1 | Strawberry ×8 | 68 | Lv2 | 690 |
| Lv5 | Dried Ginseng ×1 | Ginseng ×3 | 81 | Lv3 | 1,120 |
| Lv5 | Nuts ×1 | Chestnut ×7 + Walnut ×6 | 162 | Lv3 | 1,980 |
| Lv6 | Dried Grapes ×1 | Grapes ×9 | 81 | Lv3 | 1,210 |
| Lv6 | Shredded Coconut ×1 | Coconut ×5 | 81 | Lv3 | 1,470 |
| Lv7 | Dried Cranberries ×1 | Cranberry ×7 | 81 | Lv3 | 2,080 |
| Lv7 | Dried Flowers ×1 | Petals ×6 | 81 | Lv3 | 1,990 |
| Lv8 | Agave Fiber ×1 | Agave ×6 | 81 | Lv3 | 2,280 |
| Lv8 | Dried Orange Flower ×1 | Orange Flower ×8 | 81 | Lv3 | 2,660 |

### Input opportunity-cost cross-check

The crop/facility table gives raw batch sale values for many of the inputs. The following is the *conversion uplift* per batch: processed output sale value minus the raw input batch's sale value. It is not net profit per hour and excludes processor time, power, hauling, seed costs and any upstream processing.

| Product | Raw input batch value | Processed sale value | Conversion uplift |
| --- | ---: | ---: | ---: |
| Potato Chips | 64 (8 × Potato; 46 Potato raw batch sells for 368) | 110 | +46 |
| Dried Lemon Slices | 128 (Lemon ×8) | 190 | +62 |
| Dried Cherry Blossom | 308 (Cherry Blossom ×7) | 410 | +102 |
| Dried Apple Slices | 312 (Apple ×8) | 510 | +198 |
| Dried Strawberries | 488 (Strawberry ×8) | 690 | +202 |
| Nuts | 1,420 (Chestnut ×7 = 700; Walnut ×6 = 720) | 1,980 | +560 |
| Dried Ginseng | 840 (Ginseng ×3) | 1,120 | +280 |
| Dried Grapes | 837 (Grapes ×9) | 1,210 | +373 |
| Shredded Coconut | 1,100 (Coconut ×5) | 1,470 | +370 |
| Dried Cranberries | 1,470 (Cranberry ×7) | 2,080 | +610 |
| Agave Fiber | 1,440 (Agave ×6) | 2,280 | +840 |
| Dried Orange Flower | 1,840 (Orange Flower ×8) | 2,660 | +820 |

**Unpriced input rows:** Tofu and Petals are not assigned an opportunity cost here because the retrieved crop-price table does not provide a directly comparable raw-batch value for those exact inputs. Tofu is a processed input from the Carousel Mill, so its full-chain cost must include soybeans and mill capacity. Petals need a separate acquisition/byproduct valuation.

The highest absolute conversion uplifts among the directly comparable raw inputs are Agave Fiber (+840), Dried Orange Flower (+820), Dried Cranberries (+610), and Nuts (+560). These are not automatically the best hourly recipes: the raw input may have higher-value alternative processing uses, and the Jukebox Dryer can become the bottleneck.

## Worker timing model

AniimoTools' current in-game checked table gives Dark workload per minute by the recipe's requested level and the worker's Dark level:

| Recipe asks | Dark Lv1 | Dark Lv2 | Dark Lv3 | Dark Lv4 |
| --- | ---: | ---: | ---: | ---: |
| Lv1 | 60 | 180 | 240 | 300 |
| Lv2 | 45 | 60 | 180 | 240 |
| Lv3 | 30 | 45 | 60 | 180 |

Work-stage seconds = workload ÷ effective workload per minute × 60.

Modifiers:
- Nimble personality: ×1.2 work rate (20% faster).
- Empty food bowl: ×0.2 work rate (80% slower).
- The facility has one Aniimo slot.
- Player assistance is reported to add 120 workload/minute to the Aniimo's rate on most work steps; the station's Work Efficiency value does not include the player, while the live timer does.

Representative derived times before modifiers:

| Recipe requirement | Workload | At matching level | One level above | Dark Lv4 |
| --- | ---: | ---: | ---: | ---: |
| Dark Lv1 | 54 | 54s at Lv1 | 18s at Lv2 | 10.8s |
| Dark Lv2 | 68 | 68s at Lv2 | 22.7s at Lv3 | 17s |
| Dark Lv3 | 81 | 81s at Lv3 | — | 27s |

Apply Nimble by dividing the time by 1.2; an empty bowl multiplies the time by 5. For example, a Dark Lv3 worker on a Dark Lv3 recipe: 81 workload / 60 per minute = 81s; Nimble reduces the modeled work stage to 67.5s. These are model calculations from the published rate table, not stopwatch measurements.

## E-mode model

- E-mode unlocks at RV12.
- E-mode batch timers are reported separately from Aniimo workload and do not require a worker.
- The source reports 54-second base batches for most 54/68/81-workload recipes and 108 seconds for Nuts (162 workload), at 100% power efficiency.
- At 120% supply, the corresponding modeled times are 45 seconds and 90 seconds.
- Power draw scales by facility level from 15 at Lv1 to 120 at Lv8.
- The source states full efficiency can provide up to 20% faster E-mode production.

Treat these as source-derived grid timers; do not calculate them by applying the staffed worker-rate table.

## Dark worker suitability

AniimoTools lists 46 Aniimo/forms with Dark work ability, split as follows:

- Dark Lv4 (7): Ekrim Prismana, Hexxin Prismana, Ignitis Prismana, Inferlupa Prismana, Pawney Prismana, Pouchwisp Prismana, Stellarys Prismana.
- Dark Lv3 (23): Blazen Prismana, Dreaple, Ekrim, Fragrancier, Gachapus Prismana, Glameep Prismana, Grizbo Prismana, Ignitis, Ignitis Forest, Ignitis Highland, Inferlupa, Jeburst Prismana, Magmarex Prismana, Pawney, Pawney Snowfield, Pouchwisp, Rookey, Rookey Snowfield, Stellarys, Stellarys Rainfall, Turbo Prismana, Waleetle Prismana, Whirlbite Prismana.
- Dark Lv2 (5): Glynsera Nighttime, Gracewing Nighttime, Hexxin, Jabster, Piopiota Nighttime.
- Dark Lv1 (11): Bonesky Nighttime, Celestis, Coinwisp, Dewy, Fenrier Nighttime, Flutternym Nighttime, Helmut, Helmut Snowfield, Wisptis, Wisptis Forest, Wisptis Highland.

Exact form matters. A Prismana or regional form may have a higher Dark level than the base family. The source's 46 count is Aniimo/form profiles, not necessarily 46 unique species.

## Optimization conclusions

1. For a low-RV account, Potato Chips and Dried Lemon Slices are early conversion options, but their uplift per batch is modest.
2. At Lv5–8, prioritize inputs with high conversion uplift only if their raw material has no more valuable competing use and the dryer has spare capacity.
3. Agave Fiber and Dried Orange Flower have the highest directly comparable per-batch uplifts in this batch, but their input production has environment gates: Agave needs Warmth +2 / Heat Furnace for full speed; Orange Flower needs Sunlamp or it will not work.
4. Nuts requires two raw material families (Chestnut and Walnut); Walnut has a Sunlamp requirement in Woodland. Include both supply constraints.
5. Dried Bean Curd depends on Tofu, which already consumes Carousel Mill capacity; treat this as a cross-facility chain rather than a simple one-step conversion.
6. A 20-item output store can stall production if hauling is not scheduled. Include hauling and downstream storage in any hourly output model.
7. Do not rank by sale value alone. Compare raw-input opportunity cost, processor time, worker assignment, power, storage, environment, and whether the output is required by orders or recipes.

## Source and unresolved verification register

- [AniimoTools — Jukebox Dryer](https://aniimotools.dev/systems/homeland/stations/jukebox-dryer/) — page dated 28 Nov 2026, says checked in-game 27 Nov; worker rates, recipe workload/inputs/sale values, E-mode, power and storage.
- [AniimoGuide — Jukebox Dryer](https://aniimoguide.com/homeland/facilities/jukebox-dryer) — updated 31 Oct 2026; facility level/RV/upgrade table, output prices and worker list; build 1.1.3846247 checked 23 Nov.
- [AniimoTools — Crops & Facilities](https://aniimotools.dev/systems/homeland/crops-and-facilities/) — 28 Nov 2026 raw crop values and facility context.
- [AniimoTools — Home Recipes](https://aniimotools.dev/systems/recipes/) — independent recipe ingredient/work cross-check.

Open:
- Verify Level 8 cumulative purchase price; current source's displayed purchase total conflicts with its listed upgrade arithmetic.
- Capture exact in-client E-mode timer at 100% and 120% supply.
- Check whether all 14 recipes and 20 output storage are unchanged after the 26 Nov patch.
- Measure real batch-to-haul completion and throughput with one worker, Nimble bonus and E-mode.
- Price Tofu and Petals at their upstream acquisition opportunity cost before including those rows in a net-profit ranking.
- Verify Level 11 second placement unlock and RV requirement in the current client.
