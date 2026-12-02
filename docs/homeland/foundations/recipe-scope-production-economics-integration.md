Last updated: 2026-12-02
Evidence cutoff: public source snapshots through 2026-12-02
Status: source reconciliation and calculated comparisons; not live-client verification.

## 1. Recipe-count scope reconciliation

| Source | Published count | Stated scope | Correct interpretation |
| --- | ---: | --- | --- |
| AniimoFR | 240 | Searchable recipes across its displayed facility list | Source-specific index count |
| Metabot | 263 facility + 39 hand-crafting | Retail-data facility recipes plus hand-crafting | Keep the two scopes separate |
| AniimoTools | 468 | Formula rows across 23 stations, with normal/Electric alternatives, quick variants, growing and production | Expanded formula-row count, not unique outputs |
| AniimoGuide | 29 facilities | Facility families including production, auxiliary and Aniimo facilities | Facility count, not recipe count |

These counts are not additive and do not count the same thing. Canonicalize by output + facility + formula variant + unlock + prerequisites. Preserve source, capture date/build, unique output vs formula row, Electric mode, quick/premium variant, seasonal/archive status, hand-crafting inclusion, family/environment gates and note/module gates. Electric mode is an alternate execution mode for an existing formula, not a new output. Quick/Premium variants are distinct formulas when yield/workload/module requirements differ.

## 2. Crop and tree inventory

AniimoTools (28 Nov 2026) describes Farmland as 16 crops, two season-limited, and Woodland as 13 trees. The older 21-name Farmland list combines crop names, event/season labels and formula variants; it must not be represented as 21 evergreen crop species. Keep species, normal formula, quick/premium formula, seasonal formula, Recipe Note, module and environmental gate as separate fields.

The working mixed Farmland output/formula list remains: Wheat, Cotton, Potato, Rice, Sugarcane, Soybean, Strawberry, Agave, Lavender, Rose, Ginseng, Grapes, Cranberry, Premium Wheat, Moondew Radish, Waxing Moon Pepper, Captain Spud, Sorghum, Premium Potato, Magic Pumpkin and Memory Lanternfruit. Event and quest availability must be rechecked before recommendations.

### Farmland raw-sale benchmarks

AniimoTools reports per-plot gross Co-op value/hour; these are source-modelled rates, not measured client results.

| Formula | Yield | Growth | Gross sale/cycle | Gross/plot-hour |
| --- | ---: | ---: | ---: | ---: |
| Sorghum | 10 | 40m | 2,480 | 3,720 |
| Quick Agave | 10 | 40m | 2,400 | 3,600 |
| Premium Potato | 6 | 40m | 2,316 | 3,474 |
| Quick Strawberry | 26 | 40m | 1,586 | 2,379 |
| Cranberry | 7 | 40m | 1,470 | 2,205 |
| Agave | 6 | 40m | 1,440 | 2,160 |
| Ginseng | 3 | 40m | 840 | 1,260 |
| Grapes | 9 | 40m | 837 | 1,256 |
| Quick Rice | 79 | 40m | 790 | 1,185 |
| Premium Wheat | 15 | 40m | 780 | 1,170 |
| Quick Potato | 46 | 40m | 368 | 552 |
| Rose | 8 | 40m | 312 | 468 |
| Wheat | 5 | 4m | 5 | 75 |

High-output rows require the corresponding RV/module unlocks. Climate/light gates, seed price, watering/rain, staffing, facility stock, hauling, mutation, order demand and downstream material demand all affect realized value. Gross sale/hour is not net profit.

### Woodland yields and Wood Block byproducts

| Formula | Yield | Wood Blocks | Growth | Gross sale/cycle |
| --- | ---: | ---: | ---: | ---: |
| Willow Wood | 5 | 1 | 11m | 15 |
| Bamboo | 10 | 8 | 40m | 130 |
| Lemon | 8 | 8 | 40m | 128 |
| Cherry Blossom | 7 | 21 | 40m | 308 |
| Apple | 8 | 21 | 40m | 312 |
| Maple Syrup | 9 | 21 | 40m | 315 |
| Quick Bamboo | 23 | 21 | 40m | 299 |
| Palm Bark | 6 | 47 | 40m | 720 |
| Chestnut | 7 | 47 | 40m | 700 |
| Walnut | 6 | 47 | 40m | 720 |
| Quick Lemon | 42 | 47 | 40m | 672 |
| Natural Rubber | 3 | 75 | 40m | 1,110 |
| Coconut | 5 | 75 | 40m | 1,100 |
| Quick Maple Syrup | 30 | 75 | 40m | 1,050 |
| Cocoa | 6 | 122 | 40m | 1,860 |
| Orange Flower | 8 | 122 | 40m | 1,840 |
| Quick Coconut | 8 | 122 | 40m | 1,760 |

Wood Blocks are byproducts, not recipe inputs. Include them in gross raw value, but reserve/deduct them if committed to downstream crafting. Heat/cooling/light gates can reduce realized output or prevent a formula from running.

## 3. Workload versus elapsed time

Track preparation/planting, staffed work, real-time growth, climate/light wait, Electric-mode timer and power, queue/storage idle, hauling/transfer, downstream processing and sale/order availability separately.

For one work stage:
stage seconds = remaining workload / combined eligible worker rate per minute × 60.

AniimoTools publishes distinct rate families:

| Operation class | Recipe asks | Worker Lv1 | Lv2 | Lv3 | Lv4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Processing | Lv1 | 60 | 180 | 240 | 300 |
| Processing | Lv2 | 45 | 60 | 180 | 240 |
| Processing | Lv3 | 30 | 45 | 60 | 180 |
| Field/Mine/Well/leisure/Aniipod | Lv1 | 60 | 90 | 120 | 150 |
| Field/Mine/Well/leisure/Aniipod | Lv2 | 45 | 75 | 105 | 135 |
| Field/Mine/Well/leisure/Aniipod | Lv3 | 30 | 60 | 90 | 120 |

Rates are work units/minute. Do not apply the field Lv1 rate table to processors. AniimoTools also reports +20% matching-personality efficiency and a ×0.2 rate modifier when the food bowl is empty; these remain community-source figures pending controlled client tests. AniimoVerse separately warns operation classes use different rates.

Electric mode is a real-time alternative with fixed batch duration, power draw and facility-specific unlocks. It is not equivalent to a staffed recipe with an assumed worker rate. Include grid capacity, load ceiling and power interruptions.

## 4. Raw vs processed economics

- Raw gross = raw yield × current raw unit sale price + saleable byproduct value.
- Processor gross = finished yield × current finished unit sale price.
- Input opportunity cost = every consumed ingredient × its best alternative value (sale, order, RV progression or another recipe).
- Net batch value = finished gross + eligible byproducts − input opportunity cost − explicit costs.
- Net Home Coin/hour = net batch value ÷ measured end-to-end cycle hours.
- Worker-hours include all stages, not just the final processor.
- Capacity-adjusted throughput is limited by crop supply, processor capacity, power, storage and hauling.

Do not call gross processed revenue profit. Compare processing against selling the raw ingredients. Record one-time facility/module/Recipe Note/Dream Spark investment separately from recurring batch economics. If price, demand or full-cycle time is missing, net profit is not calculable.

## 5. Patch and source caveats

- AniimoTools Home Recipes updated 20 Nov 2026: 468 formula rows, workload rates, personality/food modifiers, family/environment gates and Electric-mode alternatives.
- AniimoTools Crops and Facilities dated 28 Nov 2026: crop/tree inventory, raw sale rates, level unlocks, storage, placement and byproducts.
- AniimoVerse Homeland guide updated 14 Nov 2026: staged workload, worker distribution and hauling.
- AniimoGuide facility dataset: build 1.1.3846247, checked 23 Nov 2026.
- Aniimoplay Farmland: 25 recipe rows; updated 31 Oct 2026, older snapshot.
- Official 26 Nov patch confirms rain automatically waters Home crops. Exact post-patch per-crop timer and yield effects still require timed client tests. Older profit models assuming two manual watering operations or a 75% timer need revalidation.
- Recipe Notes are unlock dependencies, not recurring batch ingredients. Some notes are Dream Spark Exchange purchases; others are quest rewards. Do not assign Spark costs to all notes.

## 6. Validation queue

| Priority | Test | Evidence required |
| --- | --- | --- |
| P0 | Rain effect on growth timer | Three matched crop cycles in rain and dry weather |
| P0 | Field vs processor rate curves | Workload panel + stopwatch at worker levels 1–4 |
| P0 | Wood Block quantity/value | Harvest inventory delta and Co-op price |
| P0 | Storage/hauling saturation | Timed storage-full and haul-distance tests |
| P1 | Electric vs staffed throughput | Batch time, power draw, downtime and freed worker |
| P1 | Climate penalties/range | Same formula with/without valid effect |
| P1 | Recipe Note/Dream Spark mapping | Exact note, price, formula unlock and current stock |
| P2 | Raw vs processed net return | Current prices, input opportunity cost, byproducts and full-chain time |

## Sources

- AniimoTools Home Recipes: https://aniimotools.dev/systems/recipes/
- AniimoTools Crops and Facilities: https://aniimotools.dev/systems/homeland/crops-and-facilities/
- AniimoVerse Homeland guide: https://www.aniimoverse.com/guides/homeland
- AniimoGuide facilities: https://aniimoguide.com/homeland/facilities
- Aniimoplay Farmland: https://aniimoplay.com/homeland/facilities/farmland
- Metabot Homeland: https://metabot.gg/en/aniimo/homeland/facilities
- AniimoFR recipes: https://aniimofrance.com/en/homeland/recettes/
- Official Nov 26 patch: https://aniimo.com/newslist/detail/100312

Evidence classification: third-party game-data extraction, community-maintained databases and source-reported calculations. No live-client measurements are claimed.