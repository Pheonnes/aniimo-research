Last updated: 2026-12-02
Status: SOURCE-RECONCILED SECONDARY-SOURCE AUDIT COMPLETE; LIVE-CLIENT VALIDATION OPEN
Scope: Blazing Stove facility progression, all active formulas, archived seasonal rows, work and Electric execution, unlock gates, recipe dependencies, and stockpile-to-Home/RV-Warehouse lifecycle.

## 1. Reconciled inventory

**21 active formulas:** 19 regular formulas plus two Magical Wonder Night seasonal formulas. **Two archived Harvest Moon formulas** are retained separately and are not current production options.

The source counts reconcile as follows:
- AniimoTools: 21 active recipes.
- AniimoPlay: 23 displayed rows, comprising 21 active formulas plus two archived Harvest Moon rows.
- Aniiland: 23 listed rows, comprising 21 active formulas plus two archived Harvest Moon rows; its heading labels the data set as 23 recipes, so the active/archive distinction must be read from the row-level event labels.
- Aniimo Camp's system recipe index exposes staffed and Electric execution variants separately. These are execution methods for the same formula, not separate products.

The 21 active count is therefore adopted. Do not add Electric variants or archived event rows to the current formula total.

## 2. Facility profile and progression

| Facility level | RV unlock | Upgrade cost | Power draw | Listed active recipe tier |
| --- | ---: | ---: | ---: | --- |
| 1 | RV8 | 5,900 | 15 | Base recipes |
| 2 | RV10 | 16,300 | 30 | Soy Sauce Tofu, Sugar-Roasted Chestnuts, Tanghulu; Magical Night formulas are assigned here by AniimoPlay and Aniiland |
| 3 | RV13 | 61,000 | 45 | Ginseng Chestnut Cake, Steamed Vermicelli Roll, Walnut Cake |
| 4 | RV16 | 240,000 | 60 | Jello, Premium Jello, Rich Grape Compote, Strawberry Candy |
| 5 | RV18 | 680,000 | 75 | Cranberry Chocolate, Strawberry Cream Puff |
| 6 | RV22 | 2,850,000 | 90 | Cranberry Soft Cake, Orange Flower Rice Drink, Shredded Coconut Cake |

Additional profile:
- Facility unlock: RV8.
- Placement cap: one from RV8; two from RV15.
- Listed output/stock cap: 20 (unit semantics not independently verified).
- Electric mode unlock: RV12.
- Habitability: 10.
- Footprint: 2.5 × 1.75.
- Work type: Fire; recommended skill levels 2–3.
- Matching personality: Nimble, +20% staffed work efficiency.
- Power draw: 15 / 30 / 45 / 60 / 75 / 90 by facility level.

## 3. Active formula catalogue

All recipes yield one output item per batch. Sale values are community catalogue snapshots in Home Coins, not guaranteed current in-client prices.

| # | Formula | Facility level / RV | Inputs | Work | Electric 100% | Electric 120% | Sale |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: |
| 1 | Cherry Blossom Rice Ball | Lv1 / RV8 | Salted Cherry Blossom ×1; Milled Rice ×1 | 203 | 2m42s | 2m15s | 1,410 |
| 2 | Creamy Potato Soup | Lv1 / RV8 | Potato ×15; Plain Fresh Water ×8 | 135 | 1m48s | 1m30s | 750 |
| 3 | Premium Potato Soup | Lv1 / RV8 + Kitchen Module Lv3 | Potato ×15; Plain Fresh Water ×8 | 135 | 1m48s | 1m30s | 880 |
| 4 | Soy Sauce Fried Rice | Lv1 / RV8 | Milled Rice ×1; Soy Sauce ×1 | 203 | 2m42s | 2m15s | 1,280 |
| 5 | Soy Sauce Tofu | Lv2 / RV10 | Tofu ×1; Soy Sauce ×1 | 203 | 2m42s | 2m15s | 1,470 |
| 6 | Sugar-Roasted Chestnuts | Lv2 / RV10 | Chestnut ×7; Rock Candy ×1 | 203 | 2m42s | 2m15s | 2,470 |
| 7 | Tanghulu | Lv2 / RV10 | Strawberry ×8; Rock Candy ×1 | 203 | 2m42s | 2m15s | 2,260 |
| 8 | Honey-Glazed Pumpkin Cup | Lv2 / RV10 + seasonal Formula Notes | Sea Salt Roasted Pumpkin ×1; Candied Lanternfruit ×1 | 338 | 4m30s | 3m45s | 4,430 |
| 9 | Magic Pumpkin Cake | Lv2 / RV10 + seasonal Formula Notes | Magic Pumpkin ×8; Milled Rice ×1 | 135 | 1m48s | 1m30s | 1,120 |
| 10 | Ginseng Chestnut Cake | Lv3 / RV13 | Ginseng Powder ×1; Chestnut ×7 | 162 | 1m48s | 1m30s | 2,510 |
| 11 | Steamed Vermicelli Roll | Lv3 / RV13 | Rice Drink ×1 | 162 | 1m48s | 1m30s | 2,510 |
| 12 | Walnut Cake | Lv3 / RV13 | Walnut ×6; Rice Drink ×1 | 243 | 2m42s | 2m15s | 3,550 |
| 13 | Jello | Lv4 / RV16 | Petals ×6; Maple Sugar Chunk ×1; Deep Rock Spring Water ×6 | 243 | 2m42s | 2m15s | 4,790 |
| 14 | Premium Jello | Lv4 / RV16 + Kitchen Module Lv6 | Petals ×6; Maple Sugar Chunk ×1; Deep Rock Spring Water ×6 | 243 | 2m42s | 2m15s | 5,520 |
| 15 | Rich Grape Compote | Lv4 / RV16 | Grape Juice ×1; Dried Grapes ×1 | 243 | 2m42s | 2m15s | 5,050 |
| 16 | Strawberry Candy | Lv4 / RV16 + Recipe Note | Strawberry ×8; Malt Sugar ×1 | 324 | 3m36s | 3m00s | 6,840 |
| 17 | Cranberry Chocolate | Lv5 / RV18 | Cocoa Spread ×1; Dried Cranberries ×1 | 405 | 4m30s | 3m45s | 13,480 |
| 18 | Strawberry Cream Puff | Lv5 / RV18 | Refined Flour ×1; Strawberry ×16; Coconut Oil ×1 | 243 | 2m42s | 2m15s | 5,650 |
| 19 | Cranberry Soft Cake | Lv6 / RV22 | Potato Starch ×1; Dried Cranberries ×1 | 243 | 2m42s | 2m15s | 11,060 |
| 20 | Orange Flower Rice Drink | Lv6 / RV22 + Recipe Note | Sorghum Fermented Mash ×1; Dried Orange Flower ×1 | 243 | 2m42s | 2m15s | 13,170 |
| 21 | Shredded Coconut Cake | Lv6 / RV22 | Potato Starch ×1; Shredded Coconut ×1 | 243 | 2m42s | 2m15s | 10,480 |

Electric 100% values are the nominal source-listed timers. The 120% column is calculated as nominal time ÷ 1.2; it is a grid-efficiency estimate, not an independently timed client observation. Electric mode frees the Fire worker but consumes the level-specific continuous power draw.

## 4. Archived formulas — not current options

| Formula | Event status | Inputs | Work | Historical sale |
| --- | --- | --- | ---: | ---: |
| Moondew Radish Slices | Harvest Moon ended | Moondew Radish ×8; Rock Candy ×1 | 203 | 2,370 |
| Umbral Hot Pot | Harvest Moon ended | Moondew Radish ×8; Waxing Moon Pepper ×8; Plain Fresh Water ×8 | 203 | 2,150 |

Keep these as historical formula records. Do not include them in current production plans or active recipe totals.

## 5. Unlock and access gates

- Premium Potato Soup: Kitchen Module Level 3.
- Premium Jello: Kitchen Module Level 6.
- Strawberry Candy: Recipe Note: Strawberry Candy; Home Shop bot purchase.
- Orange Flower Rice Drink: Formula Notes: Orange Flower Rice Drink; Home Shop bot purchase.
- Honey-Glazed Pumpkin Cup: Formula Notes: Honey-Glazed Pumpkin Cup; seasonal Home Season Shop / Whimsy Shop availability.
- Magic Pumpkin Cake: Formula Notes: Magic Pumpkin Cake; seasonal Home Season Shop / Whimsy Shop availability.
- Archived Moondew Radish Slices and Umbral Hot Pot depend on ended Harvest Moon seasonal content.

**Tier discrepancy:** AniimoTools places Honey-Glazed Pumpkin Cup and Magic Pumpkin Cake in the Level 1 section. AniimoPlay and Aniiland both label them Level 2. Use Level 2 provisionally, retain the source conflict, and verify the live recipe panel before treating the tier as final.

## 6. Fire staffing and Electric execution

Fire work rates reported by AniimoTools:
- For recipes recommending Fire Lv2: Fire Lv1 45 work/min; Lv2 60; Lv3 180; Lv4 240.
- For recipes recommending Fire Lv3: Fire Lv1 30 work/min; Lv2 45; Lv3 60; Lv4 180.
- Nimble personality multiplies staffed work rate by 1.2.
- Empty food bowl multiplies work rate by 0.2.
- Player assistance can add work separately; do not fold this into the Aniimo's Work Efficiency statistic.

Practical staffing implication:
- Use Fire Lv2 for the early Lv1–2 formula tier, and Fire Lv3 for most Lv3–6 formulas.
- A higher-level Fire worker can outperform the nominal recommendation tier.
- Nimble is the facility-matched personality; its +20% applies to staffed work, not to Electric timers.
- Compare worker opportunity cost against Electric power cost before choosing a permanent mode.

AniimoTools lists example workers by Fire level, including Flamerion, Infergon, Magmarex and Scorchhowl at Fire Lv3; Flameruff, Inferlupa, Lavazar and Sparki at Fire Lv2; and Emberpup at Fire Lv1. Check each current form and actual ability level in the player's roster before assigning.

## 7. Production dependencies and downstream chain links

Blazing Stove consumes upstream outputs from multiple previously catalogued stations:
- Farmland → Potato, Strawberry, Magic Pumpkin, and other crop inputs.
- Woodland → Chestnut, Walnut, Coconut and other tree inputs.
- Mine / Tidewhisper Sandcastle / other raw producers → Sea Salt and related material inputs.
- Simmering Pot → Rock Candy, Maple Sugar Chunk, Malt Sugar, Cocoa Spread, Potato Starch, Agave Syrup and related intermediates.
- Carousel Mill → Wheatmeal, Refined Flour and other milled outputs.
- Jukebox Dryer → Dried Grapes, Dried Cranberries, Dried Orange Flower, Shredded Coconut and related dried materials.
- Bouncy Brew Keg → Grape Juice and Rice Drink.
- Other processor outputs include Tofu, Soy Sauce, Ginseng Powder, Coconut Oil, Salted Cherry Blossom, Sorghum Fermented Mash and Candied Lanternfruit.

Key new edges to add to the canonical dependency graph:
- Salted Cherry Blossom + Milled Rice → Cherry Blossom Rice Ball.
- Potato + Plain Fresh Water → Creamy / Premium Potato Soup.
- Milled Rice + Soy Sauce → Soy Sauce Fried Rice.
- Tofu + Soy Sauce → Soy Sauce Tofu.
- Chestnut + Rock Candy → Sugar-Roasted Chestnuts.
- Strawberry + Rock Candy → Tanghulu.
- Sea Salt Roasted Pumpkin + Candied Lanternfruit → Honey-Glazed Pumpkin Cup.
- Magic Pumpkin + Milled Rice → Magic Pumpkin Cake.
- Ginseng Powder + Chestnut → Ginseng Chestnut Cake.
- Rice Drink → Steamed Vermicelli Roll.
- Walnut + Rice Drink → Walnut Cake.
- Petals + Maple Sugar Chunk + Deep Rock Spring Water → Jello / Premium Jello.
- Grape Juice + Dried Grapes → Rich Grape Compote.
- Strawberry + Malt Sugar → Strawberry Candy.
- Cocoa Spread + Dried Cranberries → Cranberry Chocolate.
- Refined Flour + Strawberry + Coconut Oil → Strawberry Cream Puff.
- Potato Starch + Dried Cranberries → Cranberry Soft Cake.
- Sorghum Fermented Mash + Dried Orange Flower → Orange Flower Rice Drink.
- Potato Starch + Shredded Coconut → Shredded Coconut Cake.

The active recipes are single-output batches. Premium variants generally preserve ingredient quantities while increasing sale value and requiring an additional module gate; do not assume their extra sale value is pure profit until input opportunity costs are included.

## 8. Stockpile, collection and Home/RV Warehouse lifecycle

1. Required inputs must be present in Home/RV Warehouse before the formula can execute.
2. Select an unlocked recipe and provide its exact input quantities.
3. Assign a Fire Aniimo that meets the recipe's recommended ability level, or use Electric mode once RV12 and adequate Crackle supply are available.
4. Staffed production consumes work; Electric production uses the fixed recipe timer and facility power draw.
5. Completed output enters the Blazing Stove stockpile.
6. A Hauling-capable Aniimo collects stockpiled output and transfers it through the Storage Unit system.
7. The completed product arrives in Home/RV Warehouse and becomes available to downstream processors, orders, upgrades or sale.

Do not treat recipe completion as Warehouse arrival. These are separate states: processing complete → stockpile occupied → pickup → transport → Warehouse arrival.

Unverified in this pass:
- Per-trip hauling capacity and whether it varies by Hauling level.
- Number of trips needed for a batch or a full stockpile.
- Travel speed and route-distance effects.
- Whether all outputs are hauled automatically or prioritized.
- Whether the 20-cap is items, batches, stacks or another internal unit.
- Behavior when the stockpile is full or no Hauling Aniimo is assigned.
- Whether Electric-mode output uses the same hauling logic and timing as staffed output.

## 9. Confidence, conflicts and validation protocol

High confidence from multi-source agreement:
- 21 active formula inventory plus two archived Harvest Moon formulas.
- Six facility levels, RV unlocks, placement unlock and listed power draws.
- Fire ability and Nimble +20% match.
- Recipe ingredients, workloads and sale snapshots for the active formula rows.

Medium confidence / requires client verification:
- Magical Night formula facility tier: AniimoTools Level 1 section vs AniimoPlay and Aniiland Level 2.
- Sale prices are third-party catalogue snapshots and may change.
- Electric 120% times are calculated from the listed nominal timer.
- Output cap semantics and exact transfer lifecycle.

Live-client validation checklist:
- Confirm active recipe count and archive state in the current build.
- Confirm Honey-Glazed Pumpkin Cup and Magic Pumpkin Cake facility tier.
- Confirm Kitchen Module Level 3 and 6 gates and the two Home Shop Recipe Note unlocks.
- Record each recipe's live ingredients, output and sale price.
- Test one Fire Lv2 and one Fire Lv3 worker with and without Nimble and food.
- Compare staffed time with Electric mode at 100% and 120% grid supply.
- Record stockpile count before/after a batch, then hauler identity, level, distance, trips, elapsed time and Warehouse delta.
- Repeat with a near-full stockpile to establish cap and pickup behavior.

## 10. Source register

- AniimoTools Blazing Stove, checked 27 November 2026: https://aniimotools.dev/systems/homeland/stations/blazing-stove/
- AniimoPlay Blazing Stove, data build 1.1.3846247, checked 31 October 2026: https://aniimoplay.com/homeland/facilities/blazing-stove
- Aniiland cooking and processing recipe table, Planner 3.1.7, updated 31 October 2026: https://aniiland.pages.dev/field-library/recipes-cooking
- Aniimo Camp complete system recipe index: https://aniimocamp.com/library/system-recipes/
- Metabot Homeland facility index: https://metabot.gg/en/aniimo/homeland/facilities

Last updated: 2026-12-02.


## Blazing Stove — station-level source-native row reconciliation — 2026-12-02

This is the first fully enumerated station-level localization of the 468-vs-385 source method-row difference.

| Source | Blazing Stove identities / rows | Interpretation |
|---|---:|---|
| AniimoTools facility detail | 21 active formulas | Current facility count; includes 2 Magical Wonder Night limited-window formulas and the 3 RV22/Lv6 formulas |
| AniimoTools Home Recipes index | 46 method rows | 23 identities × Normal/Electric; 21 active + 2 archived Harvest Moon identities |
| AniimoPlay facility detail / recipe index | 23 recipe identities | 21 current + 2 archived Harvest Moon; six facility levels, RV22/Lv6, power 15→90 |
| Aniiland Planner 3.1.7 | 23 recipe identities | 21 current + 2 archived Harvest Moon; 2 Magical Night formulas |
| AniimoCamp Home Recipes | 18 identities / 36 method rows | 16 current + 2 archived; Normal and Electric are separate method rows |

### Five current formulas missing from the AniimoCamp station section

1. Honey-Glazed Pumpkin Cup — Lv2, Magical Wonder Night seasonal Formula Notes.
2. Magic Pumpkin Cake — Lv2, Magical Wonder Night seasonal Formula Notes.
3. Cranberry Soft Cake — Lv6, RV22.
4. Orange Flower Rice Drink — Lv6, RV22, premium Formula Notes.
5. Shredded Coconut Cake — Lv6, RV22.

Each missing identity has both Normal and Electric execution rows in the source-native method tables. Therefore the five omitted identities account for **10 of the 83 method-row gap** between AniimoTools (468) and AniimoCamp (385). The remaining **73 method rows** are not yet localized and require station-by-station reconciliation.

### Independent corroboration of incomplete AniimoCamp tier data

AniimoCamp's Blazing Stove section lists Electric draw from 15 at Lv1 up to 75 at its top tier. AniimoTools and AniimoPlay list six levels, RV22/Lv6, and draw rising to 90. The missing three Lv6 formulas and the 75-vs-90 power ceiling are consistent with an incomplete/older Blazing Stove data slice in AniimoCamp; do not use its 18-identity count as the complete current formula catalogue.

### Source-native row semantics

Do not compare 468 and 385 as unique formula counts. Both pages count Normal and Electric execution variants separately. Compare identities after collapsing execution method, while preserving the two source-native method rows in the raw manifest. Current formula count remains 21; archived Harvest Moon identities remain separate historical rows.

Sources:
- AniimoTools recipe index: https://aniimotools.dev/systems/recipes/
- AniimoTools Blazing Stove: https://aniimotools.dev/systems/homeland/stations/blazing-stove/
- AniimoPlay Blazing Stove: https://aniimoplay.com/homeland/facilities/blazing-stove
- AniimoPlay recipe index: https://aniimoplay.com/homeland/recipes
- Aniiland cooking recipes, Planner 3.1.7: https://aniiland.pages.dev/field-library/recipes-cooking
- AniimoCamp Home Recipes: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.
