# Simmering Pot — Facility Audit

**Research snapshot:** 2026-12-01  
**Source baseline:** AniimoTools dated 28 Nov 2026 and checked in-game 27 Nov; Aniimoplay build 1.1.3846247 checked 31 Oct; Aniiland 3.1.7; Aniimo Camp/Wikily recipe cross-checks.  
**Evidence boundary:** structured source transcription and derived timing. No new stopwatch test was performed.

## Facility identity

- Category: Materials Processing.
- Unlock: RV5.
- Maximum: 7 levels, final tier at RV21.
- Work ability: Fire; recipe requirements Fire Lv1–Lv3.
- Personality: Tenacious gives +20% work efficiency.
- Footprint: 1.5 × 1.5.
- Habitability: 10.
- Output storage: 20.
- Worker slots: 1.
- Placement cap: 1 from RV5; 2 from RV12.
- E-mode: RV12 onward, powered coverage required; no Aniimo needed while operating in E-mode.
- Function: simmering/cooking processor for porridges, jams, concentrates, sugars, syrups and spreads. Several outputs are intermediate ingredients for other Homeland facilities.

## Upgrade and power table

| Facility level | RV unlock | Upgrade cost | Cumulative spend | Power draw in E-mode | Storage |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 5 | 1,200 initial | 1,200 | 15 | 20 |
| 2 | 7 | 12,300 | 13,500 | 30 | 20 |
| 3 | 9 | 16,000 | 29,500 | 45 | 20 |
| 4 | 12 | 72,000 | 101,500 | 60 | 20 |
| 5 | 15 | 230,000 | 331,500 | 75 | 20 |
| 6 | 18 | 910,000 | 1,241,500 | 90 | 20 |
| 7 | 21 | 2,180,000 | 2,510,500 | 105 | 20 |

The cumulative spend reconciles with the individual upgrade costs. The second placement unlocks at RV12.

## Recipe count reconciliation

- AniimoTools' 28 Nov in-game-checked page reports 17 recipes. It includes Golden Lantern Pumpkin Soup but does not list Umbral Sweet Spicy Sauce.
- Aniimoplay's 31 Oct page reports 18 recipes, including Umbral Sweet Spicy Sauce and Golden Lantern Pumpkin Soup.
- Aniiland 3.1.7 reports 18 recipes and distinguishes one Magical Night recipe and one archived Harvest Moon recipe.
- Aniimo Camp and Wikily list Umbral Sweet Spicy Sauce as a season recipe with a Recipe Note.
- Working catalog: 17 evergreen/current AniimoTools rows plus Umbral Sweet Spicy Sauce as a separate seasonal record, for 18 known recipe records. Whether the seasonal row is craftable on a given date must be checked in-client.

## Complete recipe ledger

All products yield ×1. Prices are Co-op Store Home Coin values.

| Tier | Product | Inputs | Workload | Required Fire | Sale value | Unlock condition |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Lv1 | Plain Rice Porridge | Milled Rice ×2 + Well Water ×5 | 108 | Lv1 | 660 | Base |
| Lv1 / seasonal | Golden Lantern Pumpkin Soup | Magic Pumpkin ×8 + Memory Lanternfruit ×8 + Plain Fresh Water ×8 | 203 | Lv2 | 1,830 | Formula Notes - Lantern Pumpkin Soup; seasonal window |
| Lv1 / seasonal | Umbral Sweet Spicy Sauce | Moondew Radish ×8 + Waxing Moon Pepper ×8 + Sea Salt ×23 | 243 | Lv3 | 2,390 | Recipe Note: Umbral Sweet and Spicy Sauce; seasonal |
| Lv2 | Rose Concentrate | Rose ×12 + Well Water ×8 | 135 | Lv2 | 770 | Base |
| Lv3 | Rock Candy | Sugarcane ×6 + Plain Fresh Water ×8 | 135 | Lv2 | 1,180 | Base |
| Lv3 | Strawberry Jam | Strawberry ×8 | 68 | Lv2 | 650 | Base |
| Lv3 | Maple Candy Apple Jam | Maple Syrup ×9 + Apple ×8 | 135 | Lv2 | 950 | Base |
| Lv4 | Chestnut Purée | Chestnut ×7 | 81 | Lv3 | 980 | Base |
| Lv4 | Grape Jam | Grapes ×9 | 81 | Lv3 | 1,120 | Base |
| Lv4 / Recipe Note | Ginseng Porridge | Dried Ginseng ×1 + Milled Rice ×2 | 162 | Lv3 | 2,440 | Recipe Note: Ginseng Porridge |
| Lv5 | Maple Sugar Chunk | Maple Syrup ×18 | 81 | Lv3 | 1,060 | Base |
| Lv5 | Malt Sugar | Premium Wheat ×15 + Milled Rice ×2 + Deep Rock Spring Water ×6 | 243 | Lv3 | 3,440 | Base |
| Lv6 | Cocoa Spread | Cocoa Powder ×1 + Malt Sugar ×1 | 324 | Lv3 | 8,350 | Base |
| Lv6 | Cranberry Jam | Cranberry ×7 + Malt Sugar ×1 | 324 | Lv3 | 7,350 | Base |
| Lv6 | Agave Syrup | Agave ×6 + Plain Fresh Water ×9 | 162 | Lv3 | 3,080 | Base |
| Lv7 | Potato Starch | Premium Potato ×6 + Snowmelt Cold Spring ×6 | 162 | Lv3 | 6,280 | Base |
| Lv7 | Sorghum Porridge | Sorghum ×10 + Snowmelt Cold Spring ×6 | 162 | Lv3 | 6,440 | Base |
| Lv7 | Orange Flower Syrup | Orange Flower ×8 + Agave Syrup ×1 | 243 | Lv3 | 7,400 | Base |

## Worker timing model

Fire workload per minute by recipe-requested level and worker level:

| Recipe asks | Fire Lv1 | Fire Lv2 | Fire Lv3 | Fire Lv4 |
| --- | ---: | ---: | ---: | ---: |
| Lv1 | 60 | 180 | 240 | 300 |
| Lv2 | 45 | 60 | 180 | 240 |
| Lv3 | 30 | 45 | 60 | 180 |

Work-stage seconds = workload ÷ effective workload/minute × 60.

Modifiers:
- Tenacious personality: ×1.2 work rate (20% faster).
- Empty food bowl: ×0.2 work rate (80% slower).
- One Aniimo worker slot.
- Player assistance is reported to add 120 workload/minute on most work steps; station Work Efficiency excludes the player while the live timer includes the player's work.

Representative derived work-stage times:
- 108 workload / Fire Lv1 at matching level = 108s; Fire Lv4 = 21.6s.
- 135 workload / Fire Lv2 = 135s; Fire Lv4 = 33.75s.
- 68 workload / Fire Lv2 = 68s; Fire Lv4 = 17s.
- 81 workload / Fire Lv3 = 81s; Fire Lv4 = 27s.
- 162 workload / Fire Lv3 = 162s; Fire Lv4 = 54s.
- 243 workload / Fire Lv3 = 243s; Fire Lv4 = 81s.
- 324 workload / Fire Lv3 = 324s; Fire Lv4 = 108s.

Apply Tenacious by dividing time by 1.2; an empty bowl multiplies time by 5. These are derived estimates, not stopwatch results.

## E-mode

- E-mode opens at RV12.
- Power draw by facility level: 15 / 30 / 45 / 60 / 75 / 90 / 105.
- E-mode requires powered coverage and no Aniimo worker.
- Source-reported 100% batch timers: 54s for 68/81 workload, 1m48s for 108/135/162, 2m42s for 203/243, and 3m36s for 324.
- At 120% supply, the modeled timers are 45s, 1m30s, 2m15s and 3m respectively.
- The source reports up to 20% faster production at full efficiency.

Treat E-mode as a separate fixed-batch system, not as staffed workload time.

## Fire worker suitability

The source lists 25 Fire Aniimo/form profiles:
- Fire Lv4 (4): Infergon Prismana, Magmarex Prismana, Scorchhowl Prismana, Sparkelf Prismana.
- Fire Lv3 (10): Ekrim Prismana, Flamerion, Ignitis Prismana, Infergon, Inferlupa Prismana, Magmarex, Scorchhowl, Scorchhowl Highland, Scorchhowl Thunderstorm, Sparkelf.
- Fire Lv2 (7): Flameruff, Flameruff Highland, Ignitis Highland, Inferlupa, Lavazar, Sparki, Squashel.
- Fire Lv1 (4): Emberpup, Emberpup Highland, Squarrel, Wisptis Highland.

Exact form matters. The same Fire worker pool applies to Claw Game Cooker, but Tenacious rather than Practical is the personality bonus for Simmering Pot.

## Cross-facility production chains

Simmering Pot is a key intermediate processor. Outputs are used elsewhere:

- **Rose Concentrate → Rose Shortbread** at Claw Game Cooker; requires the Rose Griddle Cakes Recipe Note.
- **Rock Candy → Apple Candy / Grape Candy** at Claw Game Cooker.
- **Maple Sugar Chunk → Maple Candy Star** at Claw Game Cooker.
- **Malt Sugar → Cocoa Spread → Berry Chocolate Coconut Pudding** at Claw Game Cooker.
- **Malt Sugar → Cranberry Jam** as an alternative branch.
- **Agave Syrup → Orange Flower Syrup** at Simmering Pot Lv7.
- **Dried Ginseng → Ginseng Porridge** requires Jukebox Dryer plus this facility's Recipe Note.
- **Milled Rice / Well Water / Deep Rock Spring Water / Plain Fresh Water / Snowmelt Cold Spring** are upstream products from Carousel Mill, Well and other sources.
- Premium Wheat, Premium Potato and Sorghum are high-RV Farmland outputs; Orange Flower and Maple Syrup are Woodland outputs.

### Investment implications

1. The largest listed gross outputs are Cocoa Spread (8,350), Orange Flower Syrup (7,400), Cranberry Jam (7,350), Sorghum Porridge (6,440) and Potato Starch (6,280). Their input chains are multi-stage and should not be ranked by gross sale alone.
2. Malt Sugar is a shared bottleneck for Cocoa Spread and Cranberry Jam. If both chains are active, calculate upstream Premium Wheat, Milled Rice, Deep Rock Spring Water and facility throughput.
3. Cocoa Spread is a major downstream bottleneck for Berry Chocolate Coconut Pudding; a slow 324-work Simmering Pot batch plus Claw Game Cooker workload makes it a long chain.
4. Agave Syrup has a second downstream use in Orange Flower Syrup; allocate Agave and water supply based on the target product and competing uses.
5. Rose Concentrate, Rock Candy and Maple Sugar Chunk are intermediate goods, not final products only. Their opportunity cost includes the value of downstream goods they enable.
6. Seasonal recipes must not be included in evergreen Home production plans unless their event window is active.
7. Output storage is 20; hauling and downstream inventory can stall production.

## Source and unresolved verification register

- [AniimoTools — Simmering Pot](https://aniimotools.dev/systems/homeland/stations/simmering-pot/) — 28 Nov 2026, checked in-game 27 Nov; 17 recipes, ingredients, work, sale values, worker rates and E-mode.
- [Aniimoplay — Simmering Pot](https://aniimoplay.com/homeland/facilities/simmering-pot) — 31 Oct 2026; 18 recipes and facility upgrade ladder.
- [Aniimo Camp — Home Recipes](https://aniimocamp.com/library/system-recipes/) — recipe and note cross-check.
- [Wikily — Simmering Pot](https://wikily.gg/aniimo/homeland-crafting/facilities/simmering-pot) — facility tier and recipe unlock cross-check.
- [Aniiland — Cooking Recipes](https://aniiland.pages.dev/field-library/recipes-cooking) — current 3.1.7 record, 18 recipes and seasonal/archived classification.

Open:
- Verify current availability of Umbral Sweet Spicy Sauce and Golden Lantern Pumpkin Soup; retain seasonal/archived flags until checked.
- Verify Ginseng Porridge Recipe Note and Golden Lantern Formula Notes unlock sources in the live client.
- Confirm E-mode timers at 100% and 120% supply.
- Calculate net chain values after upstream ingredient opportunity cost, processor hours, power, hauling and storage.
- Measure full batch-to-haul throughput with Tenacious worker and E-mode.
