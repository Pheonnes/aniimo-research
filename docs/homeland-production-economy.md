# Homeland production economy — raw outputs, processing, completion time and Home Coin value

As of 2026-12-02. Status: IN PROGRESS.

The initial structured economy dataset contains 25 Farmland methods (23 current station rows plus two ended seasonal rows), 17 Woodland methods, 7 Mine methods, 10 Well methods, 14 family-only resource methods, 8 timber/ore processing-chain stages and 60 processed sale/value examples. This is a foundation dataset, not the complete recipe catalogue.

## New full method-catalogue reference

AniimoTools' Home Recipes page, updated 20 November 2026, reports **468 method rows across 23 stations**. The rows include different execution methods such as standard work and Electric-mode variants, so 468 must not be reported as 468 unique recipe outputs. The same page separates 42 timed crop recipes from 34 worked recipes that can be sped up by worker meals, and identifies 14 family-restricted recipes and 31 recipes with environmental requirements.

This is a different measurement from the earlier Metabot 263 normalized facility rows, AniimoTools' earlier 254 headline station rows, and Wikily's 201 unique recipe cards. Preserve each count and its scope. The next normalization pass must match rows by station, output, inputs, tier, method and unlock gate.

## Production time is not one number

### Timed crops and trees

- Crops/trees have real-time countdowns; they are not calculated from worker work units in the same way as processing.
- The current method catalogue identifies Plant Growth Tonic as the crop/tree speed-up item.
- Record the base real-time cycle, environmental penalty/requirement, mutation eligibility, seed input, crop/tree output, byproducts, storage and hauling separately.
- Example: Standard Wheat is 5 Wheat from 1 Wheat Seed in 4 minutes; Quick Wheat is 42 Wheat from 1 seed in 20 minutes. Quick means a separate higher-output formula, not necessarily a shorter elapsed cycle.
- Woodland yields Wood Block byproducts; do not merge those into the primary crop's sale value.

### Worker-work recipes

For a work-based step:

`completion minutes = workload units / effective work units per minute`

The effective rate depends on the work category, required ability level, worker's exact ability level, matching personality and food state. On most work steps where player assistance is supported, the player adds +120 work units/minute independently of the Aniimo's level, food and personality.

**Processing work-rate matrix (kitchens, workshops, perfumery):**

| Required ability | Worker Lv1 | Worker Lv2 | Worker Lv3 | Worker Lv4 |
| --- | ---: | ---: | ---: | ---: |
| Lv1 | 60 | 180 | 240 | 300 |
| Lv2 | 45 | 60 | 180 | 240 |
| Lv3 | 30 | 45 | 60 | 180 |

**Field / Mine / Well / play / Aniipod work-rate matrix:**

| Required ability | Worker Lv1 | Worker Lv2 | Worker Lv3 | Worker Lv4 |
| --- | ---: | ---: | ---: | ---: |
| Lv1 | 60 | 90 | 120 | 150 |
| Lv2 | 45 | 75 | 105 | 135 |
| Lv3 | 30 | 60 | 90 | 120 |

The two matrices are not interchangeable. Mine/Well times must use the field matrix; processing stations use the processing matrix.

Other source-reported modifiers:
- Matching facility personality: 20% faster Aniimo work rate where that facility has a personality match.
- Empty food bowl: Aniimo work rate falls to one-fifth.
- Player assistance: +120 work units/minute on most supported work steps, regardless of the Aniimo's level, food or personality. Apply this after modifying the Aniimo's own rate; do not apply the Aniimo's hunger/personality multiplier to the player's contribution. Player assistance affects the completion timer but does not count toward the station's Aniimo Work Efficiency.
- Energizing Work Meal speeds up worked recipes.
- Plant Growth Tonic shortens timed crop/tree recipes.
- Player assistance does not shorten Electric-mode fixed timers or real-time crop/tree growth countdowns.

### Electric mode

Electric mode uses a fixed real-time timer and power draw rather than Aniimo work units. The mode unlocks from RV12 for the listed stations. Keep Electric and Aniimo-work methods as separate method rows. Do not compare their timer without also considering power availability, recipe output, worker staffing and power allocation.

### Full chain elapsed time

A production chain includes raw material availability, the processor's work or fixed timer, upstream queues, parallel station count, storage capacity, hauling and any environmental blockers. A processing timer alone is not the time from planting/mining to sale.

## Seed costs and net raw value

The Seed Shop has a cost per seed, which must be charged on every Farmland/Woodland cycle. The current source lists Wheat Seed at 0 Home Coins, Potato and Willow seeds at 1, Bamboo and Lemon at 8, Rice and Soybean at 12, Cotton/Rose/Maple/Apple/Cherry at 21, Sugarcane/Strawberry/Lavender at 32, Palm/Walnut/Chestnut at 47, Grape/Ginseng at 56, Rubber/Coconut at 75, Agave/Cranberry at 97, Cocoa/Bitter Orange at 122 and Sorghum at 165. Premium Wheat and Premium Potato use the base Wheat/Potato seed, not a separate premium seed. Magic Pumpkin and Memory Lanternfruit use seasonal seed formulas costing 4 Weird Jelly Beans each (not Home Coins); their event-currency opportunity cost is tracked separately from ordinary Seed Shop prices.

For crop/tree rows, report both gross crop Coin/hour and net crop Coin/hour after seed cost. Both rates still exclude worker stages, climate slowdown, harvesting, hauling and byproduct sale value.

## Raw-vs-processed economics

- Record every output quantity, raw input quantity, byproduct, batch sale value, unit sale value, seed/input cost and currency.
- **Gross batch value** = sum of sellable output quantity × its supported unit sale value.
- **Raw opportunity cost** = the Home Coin value of the raw inputs consumed, using the raw item's supported sale value.
- **Net processing value added** = processed output value − raw input opportunity cost − other per-batch costs.
- **Raw Coin/hour** and **processed net Coin/hour** use the actual elapsed time and facility throughput, not only the recipe timer.
- Do not set self-produced input costs to zero. If the raw material could have been sold, its value is an opportunity cost.
- Do not include Wood Block or Mineral Sand byproduct revenue until each byproduct's own sale value is sourced.
- Facility purchase and upgrade costs are separate capital costs; optionally amortize them in a long-run ROI model rather than inserting them as recipe ingredients.
- Mutations, seasonal prices, orders, rewards and bonuses are separate scenarios, not the baseline.

## Initial raw-production coverage

| Facility | Rows in current dataset | Current evidence |
| --- | ---: | --- |
| Farmland | 25 | 23 regular rows plus Moondew Radish and Waxing Moon Pepper seasonal rows; seed inputs, quantities, crop timers, sale values where available, environmental gates, mutation eligibility and Ecological Module gates |
| Woodland | 17 | Tree/plant outputs, seed inputs, Wood Block byproducts, timers, sale values where available, environmental gates and Ecological Module gates |
| Mine | 7 | Rock, Clay, Shell, Copper Ore, Quartz Ore, Gem and Silver Ore; Mineral Sand byproducts; work cost, worker times and Electric-mode timers |
| Well | 10 | Well Water, Plain Fresh Water, Deep Rock Spring Water, Natural Mineral Spring and Snowmelt Cold Spring; standard/Quick outputs, work cost, worker times and Electric-mode timers |

### Byproduct caution

The station tables show primary-product sale values separately from the accompanying byproducts. Store Mineral Sand and Wood Block quantities as byproducts, but do not assume their value is included in the primary output's sale total. Their own sell values and their downstream use must be researched independently.

## Seasonal processed recipes

The active Home Season has additional processed outputs: Sea Salt Roasted Pumpkin (1,180), Magic Pumpkin Lantern (650), Memory Lantern (1,220), Golden Lantern Pumpkin Soup (1,830), Magic Pumpkin Cake (1,120), Glowfruit Lantern Set (2,710) and Honey-Glazed Pumpkin Cup (4,430). The related Formula Notes are seasonal Home Season Whimsy Shop unlocks, not the Dream Spark Recipe Notes listed separately below. The event window ends 9 December 2026. Because Magic Pumpkin and Memory Lanternfruit raw sale values conflict across sources, their input opportunity costs are not assigned a single value. The two further stages with fully priced processed inputs are Glowfruit Lantern Set (+840 over Memory Lantern + Magic Pumpkin Lantern) and Honey-Glazed Pumpkin Cup (+990 over Sea Salt Roasted Pumpkin + Candied Lanternfruit).

## Recipe Notes, Formula Notes and Dream Sparks

These are distinct unlock categories:
- **Recipe Note:** a named item that teaches a recipe. The current Dream Spark Exchange listing has six named Recipe Notes at 1 Dream Spark each, with a one-item total exchange limit per note: Rose Griddle Cakes (unlocks Rose Shortbread), Potato Kvass, Ginseng Porridge, Strawberry Candy, Flowers in a Bottle and Lotion.
- **Formula Notes:** a separate named item class. Some are seasonal quest rewards, while at least one—Formula Notes - Orange Flower Rice Drink—is listed in the Dream Spark Exchange for 1 Dream Spark.
- **Seasonal window:** owning/using the note does not automatically mean the production method remains available outside its event window. Store note ownership/unlock, recipe production window and seed/input availability independently.
- Dream Spark sources listed by AniimoPocket include RV reward milestones (RV3, RV5 and RV6) and Home Season reward milestones. Exact player inventory is a separate state.

The two ended Farmland crops Moondew Radish and Waxing Moon Pepper, and their downstream dishes, are recorded as ended 28 October 2026. Magic Pumpkin and Memory Lanternfruit are current Home Season formulas whose seeds cost 4 Weird Jelly Beans each. The current in-game-checked crop guide says Moondew Radish, Waxing Moon Pepper, Magic Pumpkin and Memory Lanternfruit are not sold at the Co-op Store. However, AniimoPocket's current item pages report Magic Pumpkin and Memory Lanternfruit at 61 Home Coins each (8 per harvest = 488), matching Daily Aniimo's 488-per-harvest table. This is a direct three-source conflict; no sale value is selected for Magic Pumpkin or Memory Lanternfruit until in-game sale behavior is verified. Moondew Radish and Waxing Moon Pepper remain single-source reports of not being sold. Their Dream Spark cost/acquisition route is not inferred from the six currently listed Dream Spark Recipe Notes.

## Storage and throughput constraints

The current facility reference gives stock caps, not extra yield. Farmland holds 5/10/15/20/25/30/35/40 units from levels 1–8; Woodland 8/12/16/20/24/28 from levels 1–6; Mine 120 at level 1 and 200 at levels 2–7; Well 300 at levels 1–2 and 340 at levels 3–6. Most processing stations hold 20 units at every level, while leisure/resource facilities have their own caps. When a station reaches its stock cap, it stops until Hauling clears stock. This can make real throughput lower than the ideal recipe rate.

## Worked raw and processing examples

### Raw outputs: crop/tree vs Mine/Well work

| Output | Batch output | Primary batch sale | Work / cycle | Completion without player | With player help | Notes |
| --- | ---: | ---: | ---: | --- | --- | --- |
| Wheat | 5 | 5 | 4 min growth | 4 min growth | Not applicable | Seed costs 0; 75 gross and net Home Coins per plot-hour before worker-stage delays |
| Potato | 2 | 16 | 10m40 growth | 10m40 growth | Not applicable | Seed costs 1; net is 15 per cycle, about 84.4 per plot-hour |
| Cocoa | 6 + 122 Wood Blocks | 1,860 | 40 min growth | 40 min growth | Not applicable | Cocoa seed costs 122; primary crop net 1,738 per cycle, 2,607 per plot-hour; Wood Blocks unpriced |
| Mine Rock | 6 Rock + 3 Mineral Sand | 42 | 900 work | 15 min at Earth Lv1; 6 min at Lv4 | 5 min at Lv1; 3m20 at Lv4 | E-mode 15 min at 100%, 12m30 at 120%; Mineral Sand is a separate byproduct |
| Well Water | 10 | 120 | 1,800 work | 30 min at Water Lv1; 12 min at Lv4 | 10 min at Lv1; 6m40 at Lv4 | E-mode 30 min at 100%, 25 min at 120% |
| Quick Well Water | 15 | 180 | 1,800 work | 30 min at Water Lv1; 12 min at Lv4 | 10 min at Lv1; 6m40 at Lv4 | Same workload as standard Well Water, 50% more output; Resource Detector Lv1 gate |

The Mine/Well Coin/hour figures are single-worker primary-output rates. Example: Rock is 168 Coins/hour with a level-1 worker, 420 with level 4, 504 with level 1 plus player help and 756 with level 4 plus player help. Well Water is 240/600/720/1,080 respectively. These exclude byproduct value, food/personality modifiers, storage and hauling.

### Processing value added

| Processed output | Raw inputs' Co-op value | Processed sale value | Value added |
| --- | ---: | ---: | ---: |
| Rose Concentrate | 564 | 770 | +206 |
| Rock Candy | 854 | 1,180 | +326 |
| Strawberry Jam | 488 | 650 | +162 |
| Maple Candy Apple Jam | 627 | 950 | +323 |
| Creamy Potato Soup | 488 | 750 | +262 |
| Premium Potato Soup | 488 | 880 | +392 |
| Agave Syrup | 1,854 | 3,080 | +1,226 |
| Potato Starch | 4,626 | 6,280 | +1,654 |
| Porcelain | 2,100 | 2,960 | +860 |
| Rubber Duck | 1,110 | 1,540 | +430 |
| Maple Sugar Chunk | 630 | 1,060 | +430 |
| Roasted Soybeans | 336 | 450 | +114 |
| Strawberry Candy | 3,928 | 6,840 | +2,912 |
| Flowers in a Bottle | 4,950 | 7,700 | +2,750 |
| Cranberry Jam | 4,910 | 7,350 | +2,440 |
| Cocoa Spread | 5,910 | 8,350 | +2,440 |
| Cranberry Chocolate | 10,430 | 13,480 | +3,050 |
| Glowfruit Lantern Set | 1,870 | 2,710 | +840 |
| Honey-Glazed Pumpkin Cup | 3,440 | 4,430 | +990 |

These are recipe-batch comparisons using the raw items' Co-op sale values as opportunity costs. They are not profit/hour rankings: they exclude the upstream time needed to produce intermediate ingredients, station queues, storage, hauling, power, facility capital and any unpriced ingredient. Some inputs are themselves processed goods, so the complete chain still has to be costed. Glowfruit Lantern Set's +840 and Honey-Glazed Pumpkin Cup's +990 are valid intermediate-product comparisons. Seasonal Magic Pumpkin/Memory Lanternfruit input prices remain conflicting, so Sea Salt Roasted Pumpkin, Magic Pumpkin Lantern and Golden Lantern Pumpkin Soup have conditional value-added estimates only, not canonical net values.

Example completion: Maple Sugar Chunk uses 18 Maple Syrup, sells for 1,060, and has 630 Home Coins of raw-input opportunity cost, so it adds 430 before labor and other costs. Its 81-work processing step takes 81 seconds at Fire Lv3, 27 seconds at Lv4, 27 seconds at Lv3 with player assistance, or 16.2 seconds at Lv4 with player assistance. The Electric timer is separate.

## Family-only raw resource production

The full recipe reference identifies 14 family-restricted methods across five leisure/resource facilities. These are not ordinary universal Leisure jobs: only the listed species families can perform them, regardless of ability level; the recommended Leisure level still determines work rate. The exact-form scope is not yet reconciled, so the species family list must not be treated as proof that every regional/Prismana form is eligible.

| Facility | Output per batch | Batch sale | Work | Recommended Leisure | Eligible family species | RV/facility gate | Extra condition/module |
| --- | ---: | ---: | ---: | ---: | --- | ---: | --- |
| Dewy House | Aromathyst ×4 | 224 | 2,250 | Lv2 | Fragrancier, Dewy | RV6 / Lv1 | — |
| Dewy House | Aromathyst ×12 | 672 | 2,700 | Lv3 | Fragrancier, Dewy | RV11 / Lv2 | Resource Detector Lv3 |
| Floral Windmill | Scales ×8 | 1,680 | 2,700 | Lv3 | Somniwing, Gracewing, Flutternym | RV18 / Lv1 | Sunlamp required |
| Floral Windmill | Scales ×12 | 2,520 | 2,700 | Lv3 | Somniwing, Gracewing, Flutternym | RV18 / Lv1 | Resource Detector Lv8; Sunlamp required |
| Nimbus Bed | Wool ×4 | 560 | 2,250 | Lv2 | Turbo, Dreaple, Nimbi | RV10 / Lv1 | — |
| Nimbus Bed | Wool ×6 | 840 | 2,700 | Lv3 | Turbo, Dreaple, Nimbi | RV13 / Lv2 | Resource Detector Lv5 |
| Nimbus Bed | Petals ×6 | 1,380 | 2,700 | Lv3 | Irisal, Irisalis, Iris | RV16 / Lv3 | — |
| Starfall Hammock | Star ×2 | 780 | 2,700 | Lv3 | Stellarys, Celestis | RV12 / Lv1 | Cold -1; 80% speed without Cooling Unit |
| Starfall Hammock | Gold-Speck Cap ×8 | 2,312 | 2,700 | Lv3 | Pouchwisp, Coinwisp | RV21 / Lv2 | Warmth +1; 80% speed without Heat Furnace |
| Tidewhisper Sandcastle | Sea Salt ×10 | 160 | 1,800 | Lv1 | Panpanta, Piopiota, Popota, Susuta | RV5 / Lv1 | — |
| Tidewhisper Sandcastle | Sea Salt ×23 | 368 | 2,250 | Lv2 | Panpanta, Piopiota, Popota, Susuta | RV8 / Lv2 | Resource Detector Lv2 |
| Tidewhisper Sandcastle | Pearl ×2 | 900 | 2,700 | Lv3 | Sherro, Sheldon, Shelly | RV13 / Lv3 | Warmth +1; 80% speed without Heat Furnace |
| Tidewhisper Sandcastle | Pearl ×4 | 1,800 | 2,700 | Lv3 | Sherro, Sheldon, Shelly | RV20 / Lv4 | Resource Detector Lv9; Warmth +1 |
| Tidewhisper Sandcastle | Sweet Cone ×2 | 2,532 | 2,700 | Lv3 | Sugartini, Sugarslime, Sugarfish | RV22 / Lv5 | Cold -2; 50% speed without Cooling Unit |

Raw item sale values are Aromathyst 56, Scales 210, Wool 140, Petals 230, Star 390, Gold-Speck Cap 289, Sea Salt 16, Pearl 450 and Sweet Cone 1,266 Home Coins each. Batch sale values above match the item prices multiplied by the output quantity.

These resource facilities have no recipe ingredient input. Their main constraints are family availability, Leisure work rate, environmental conditions, stock capacity and hauling. Their storage caps are distinct from output quantity: Dewy House 80/240; Floral Windmill 240; Nimbus Bed 80/120/120; Starfall Hammock 40/40; Tidewhisper Sandcastle 200/460/460/460/460.

Player assistance is not confirmed for these family-only steps and is excluded from their baseline completion-time calculations. Matching facility personality still gives +20% Aniimo work rate where supported: Instinctive at Dewy House, Nimble at Floral Windmill, Judicious at Nimbus Bed and Tidewhisper Sandcastle, Faithful at Starfall Hammock.

## E-mode power and generator economics

E-mode unlocks at RV12 with Power Module Lv1. It runs a supported facility without an assigned Aniimo, but it still needs a Lightning Aniimo on each Crackle Generator and Hauling Aniimo to move completed output. The 16 supported facilities are Mine, Well, Carousel Mill, Crafting Table, Jukebox Dryer, Claw Game Cooker, Joy Wheel Loom, Phonolfactory Table, Bouncy Brew Keg, Simmering Pot, Blazing Stove, Woodworking Bench, Chimney Kiln, Pickling Jar, Aniipod Maker and Dance Pad Polisher. Farmland, Woodland and leisure/resource facilities have no E-mode.

Power draw:
- Processing facilities: facility level × 15 W.
- Mine, Well, Aniipod Maker and Dance Pad Polisher: facility level × 30 W.
- A facility draws power only when a recipe is selected, it is switched on and it is in E-mode.
- Connected facilities share the grid's total output; the supply rate is `min(1.2, generator output / active facility draw)`. If draw exceeds output, the grid slows below 100%.

Crackle Generator progression:

| Generator level | Power Module / RV gate | Output | Buy at level | Upgrade cost |
| ---: | --- | ---: | ---: | ---: |
| 1 | Module 1 / RV12 | 600 W | 21,000 | — |
| 2 | Module 2 / RV14 | 800 W | 66,000 | 45,000 |
| 3 | Module 3 / RV16 | 1,000 W | 186,000 | 120,000 |
| 4 | Module 4 / RV18 | 1,200 W | 526,000 | 340,000 |
| 5 | Module 5 / RV20 | 1,500 W | 1,246,000 | 720,000 |

One Lightning Aniimo is required per generator. MOANIIMO reports that after the 12 November 2026 update a Lightning Lv3 Aniimo can produce the full Lv5 generator output; preserve this as dated evidence. Generator placement limits: 1 at RV12, 2 at RV15, 3 at RV18. Generator coverage is 11×11; Power Pole coverage is 7×7 and each pole costs 3,600 Home Coins. The exact RV-by-RV pole cap remains open.

At 120% supply, total active facility draw must be no more than output ÷ 1.2: 500 W from a 600 W generator, about 833 W from 1,000 W, and 1,250 W from 1,500 W. For example, six Level5 processing facilities draw 450 W and can run at 120% from a 600 W generator; eight draw 600 W and run at 100%.

E-mode timer model:
- Required-level multiplier: Lv1 = 1.0, Lv2 = 1.25, Lv3 = 1.5.
- E-mode base seconds = workload units ÷ required-level multiplier.
- Actual E-mode seconds = base seconds ÷ grid supply rate.
- Examples: 34 work / Lv2 = about 27 sec at 100%, 22.5 sec at 120%; 162 work / Lv3 = 108 sec / 90 sec; 900 Mine work / Lv1 = 900 sec / 750 sec; 1,800 Well work / Lv1 = 1,800 sec / 1,500 sec.

E-mode ignores player assistance, Energizing Work Meal, weather and day/night. It frees the assigned Aniimo for another job, but its timer is not automatically faster than a higher-level worker: a worker one level above the requirement can be substantially faster. It is most useful where no suitable worker is available or where freeing a worker is more valuable than the extra grid capacity.

## Climate support facilities

Heat Furnace, Cooling Unit and Sunlamp are auxiliary utilities, not production stations. They produce no items and have no E-mode. Each requires a compatible assigned Aniimo; its climate is active only while staffed. Each covers a 9×9 square, and any plot/station overlapping the range receives the climate.

| Utility | Unlock / cost | Required worker | Climate levels | Placement limits |
| --- | --- | --- | --- | --- |
| Heat Furnace | RV7 / 8,200 Coins | Fire Lv1+ | Fire Lv1: Warmth +1; Fire Lv2: Warmth +2 | 1 at RV7, 2 at RV12, 3 at RV17 |
| Cooling Unit | RV7 / 8,200 Coins | Ice Lv1–2 | Ice Lv1: Cold -1; Ice Lv2: Cold -2 | 1 at RV7, 2 at RV13, 3 at RV17 |
| Sunlamp | RV9 / 15,700 Coins | Light Lv1 | Artificial Light | 1 at RV9, 2 at RV13, 3 at RV19 |

Climate-dependent outputs:
- Heat Furnace: Sugarcane, Agave, Palm Bark, Natural Rubber, Coconut and Cocoa need Warmth +2 (50% speed without it); Cherry Blossom, Chestnut, Gold-Speck Cap and Pearl need Warmth +1 (80% without it).
- Cooling Unit: Cranberry, Maple Syrup and Sweet Cone need Cold -2 (50% without it); Rose, Strawberry, Ginseng, Apple and Star need Cold -1 (80% without it).
- Sunlamp: Lavender, Grapes, Sorghum, Walnut, Orange Flower, Scales, Magic Pumpkin and Memory Lanternfruit need Light; without it, the affected work does not run.

These conditions apply to both Farmland/Woodland outputs and certain family-only resource stations: Scales (Floral Windmill), Star (Starfall Hammock), Gold-Speck Cap and Pearl (Heat Furnace), and Sweet Cone (Tidewhisper Sandcastle). Climate therefore affects more than crop plots.

Open issues:
- AniimoVerse reports 18 temperature-dependent and 8 light-dependent formulas (26 total); facility pages list Quick methods separately, so row counts can differ.
- AniimoVerse says the target climate is set in the utility Details panel, while AniimoTools describes the climate as following the assigned Aniimo's Fire/Ice ability level. Target selection semantics are unresolved.
- Aniimo Field Guide reports overlapping heat/cooling coverage can combine climate levels; AniimoVerse recommends separate zones and warns a conflicting unit can worsen a plot. Stacking is provisional pending direct client testing.

## Processing-chain examples

**Wood Block → Densified Timber Component**

- Woodland produces Wood Block as a byproduct.
- Woodworking Bench: 8 Wood Block → Rough Lumber (34 work; Electric 27 seconds).
- 8 Rough Lumber → Standard Planks (34 work; Electric 27 seconds).
- 8 Standard Planks → Laminated Beams (41 work; Electric 27 seconds).
- 4 Laminated Beams → Densified Timber Component (41 work; Electric 27 seconds).

**Mineral Sand → Microcrystalline Ore Plate**

- Mine produces Mineral Sand as a byproduct.
- Chimney Kiln: 8 Mineral Sand → Coarse-Sifted Ore (34 work; Electric 27 seconds).
- 8 Coarse-Sifted Ore → Sintered Ore Brick (34 work; Electric 27 seconds).
- 8 Sintered Ore Brick → Refined Ore (41 work; Electric 27 seconds).
- 4 Refined Ore → Microcrystalline Ore Plate (41 work; Electric 27 seconds).

These chains show why raw and processed values must be compared: raw inputs have alternative sale value, and each conversion consumes a large quantity of upstream output. Output sale prices for the processed stages are still being normalized.

## Sources

- [AniimoTools Home Recipes — 468 method rows, updated 20 Nov 2026](https://aniimotools.dev/systems/recipes/)
- [AniimoTools Farmland — in-game checked 27 Nov 2026](https://aniimotools.dev/systems/homeland/stations/farmland/)
- [AniimoTools Woodland — in-game checked 27 Nov 2026](https://aniimotools.dev/systems/homeland/stations/woodland/)
- [AniimoTools Mine — in-game checked 27 Nov 2026](https://aniimotools.dev/systems/homeland/stations/mine/)
- [AniimoTools Well — in-game checked 27 Nov 2026](https://aniimotools.dev/systems/homeland/stations/well/)
- [AniimoPocket Dream Spark Exchange](https://www.aniimopocket.com/items/dream-spark/)
- [AniimoPocket Magical Wonder Night guide](https://www.aniimopocket.com/blog/magical-wonder-night-guide/)
- [AniimoFrance recipe index](https://aniimofrance.com/en/homeland/recettes/)
- [AniimoVerse Homeland guide](https://www.aniimoverse.com/guides/homeland)

## Outstanding work

1. Normalize all 468 method rows, separating unique outputs, standard recipes, Quick formulas, Electric-mode variants, family-only outputs and seasonal methods.
2. Reconcile 468 method rows with 263 Metabot rows, 254 older AniimoTools headline rows, 262 AniimoGuide/Aniimoplay rows and 201 Wikily unique cards.
3. Capture sale values for all raw and processed items, including Wood Block and Mineral Sand, from independent item-price evidence.
4. Verify seed costs, raw material purchase values and any other per-batch input costs.
5. Map all exact worker requirements, work units and completion times at each ability level for every worked recipe.
6. Complete all processor inputs/outputs and connect the entire production network, including multi-stage material chains.
7. Model storage, hauling, power draw, environmental blockers, food, personality and speed-up items.
8. Reconcile every Recipe Note/Formula Note to its Dream Spark or event acquisition source, one-time exchange limit, event window and post-event production availability.
