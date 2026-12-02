Last updated: 2026-12-02
Status: SOURCE-RECONCILED SECONDARY-SOURCE AUDIT COMPLETE; RV LEVEL 7 UNLOCK AND RECIPE NOTE CHANNEL NEED CLIENT VERIFICATION
Scope: Phonolfactory Table facility progression, 16 active formulas, ingredients, workloads, Electric execution, Perfumery staffing, module/Recipe Note gates, dependency edges and stockpile-to-Home/RV-Warehouse lifecycle.

## 1. Reconciled inventory

**16 active formulas** are listed by AniimoTools, AniimoPlay and Aniiland. The three sources agree on the formula count and current formula set. No Harvest Moon archive rows are included in the 16-row current catalogue.

The current catalogue contains:
- 1 Level 1 formula.
- 2 Level 2 formulas.
- 3 Level 3 formulas.
- 1 Level 4 formula.
- 2 Level 5 formulas.
- 4 Level 6 formulas.
- 3 Level 7 formulas.

Electric mode is a second execution method for the same formula, not an additional recipe/product.

## 2. Facility profile and progression

| Facility level | RV unlock | Upgrade cost | Outright purchase price | Power draw | Active formula count at tier |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | RV6 | 4,200 | 4,200 | 15 | 1 |
| 2 | RV7 | 12,300 | 16,500 | 30 | 2 |
| 3 | RV10 | 27,000 | 43,500 | 45 | 3 |
| 4 | RV14 | 149,000 | 192,500 | 60 | 1 |
| 5 | RV17 | 400,000 | 592,500 | 75 | 2 |
| 6 | RV19 | 720,000 | 1,312,500 | 90 | 4 |
| 7 | RV21 provisional; RV22 in AniimoTools | 2,850,000 | 3,439,500 | 105 | 3 |

Additional profile:
- Facility unlock: RV6.
- Placement cap: one from RV6; two from RV13.
- Listed output/stock cap: 20 (unit semantics not independently verified).
- Electric mode unlock: RV12.
- Habitability: 10.
- Footprint: 3.5 × 3.5.
- Work type: Perfumery; recommended skill levels 2–3.
- Matching personality: Instinctive, +20% staffed work efficiency.
- Power draw: 15 / 30 / 45 / 60 / 75 / 90 / 105 by facility level.

**RV Level 7 discrepancy:** AniimoTools lists the final facility upgrade at RV22. AniimoPlay and Aniiland list RV21. Adopt RV21 provisionally on two-source agreement, but do not treat the final unlock threshold as live-client verified.

## 3. Active formula catalogue

All recipes yield one output item per batch. Sale values are community catalogue snapshots in Home Coins, not guaranteed current in-client prices.

| # | Formula | Facility level / RV | Inputs | Work | Electric 100% | Electric 120% | Sale |
| ---: | --- | --- | --- | ---: | ---: | ---: | ---: |
| 1 | Bamboo Joss Stick | Lv1 / RV6 | Bamboo ×15; Aromathyst ×2 | 135 | 1m48s | 1m30s | 470 |
| 2 | Rose Incense | Lv2 / RV7 | Rose ×12; Aromathyst ×2 | 135 | 1m48s | 1m30s | 790 |
| 3 | Cherry Incense | Lv2 / RV7 | Dried Cherry Blossom ×1; Aromathyst ×4 | 135 | 1m48s | 1m30s | 840 |
| 4 | Lavender Incense | Lv3 / RV10 | Lavender ×11; Aromathyst ×2 | 135 | 1m48s | 1m30s | 1,270 |
| 5 | Lemon Incense | Lv3 / RV10 | Lemon ×12; Aromathyst ×2 | 135 | 1m48s | 1m30s | 700 |
| 6 | Advanced Lemon Incense | Lv3 / RV10 + Crafting Module Lv3 | Lemon ×12; Aromathyst ×2 | 135 | 1m48s | 1m30s | 900 |
| 7 | Herbal Ginseng Aroma | Lv4 / RV14 | Ginseng Powder ×1; Aromathyst ×8 | 162 | 1m48s | 1m30s | 2,360 |
| 8 | Soap | Lv5 / RV17 | Coconut Oil ×1; Petals ×6; Deep Rock Spring Water ×6 | 243 | 2m42s | 2m15s | 5,500 |
| 9 | Premium Soap | Lv5 / RV17 + Crafting Module Lv5 | Coconut Oil ×1; Petals ×6; Deep Rock Spring Water ×6 | 243 | 2m42s | 2m15s | 6,320 |
| 10 | Mixed Perfume | Lv6 / RV19 | Dried Flowers ×1; Natural Mineral Spring Water ×6 | 162 | 1m48s | 1m30s | 4,850 |
| 11 | Orange Flower Incense | Lv6 / RV19 | Orange Flower ×8; Aromathyst ×8 | 162 | 1m48s | 1m30s | 3,640 |
| 12 | Lotion | Lv6 / RV19 + Recipe Note | Orange Flower ×8; Coconut Oil ×2 | 162 | 1m48s | 1m30s | 7,030 |
| 13 | Premium Mixed Perfume | Lv6 / RV19 + Crafting Module Lv7 | Dried Flowers ×1; Natural Mineral Spring Water ×6 | 162 | 1m48s | 1m30s | 5,520 |
| 14 | Coconut Milk Lotion | Lv7 / RV21 provisional | Coconut Milk ×1; Aromathyst ×8 | 243 | 2m42s | 2m15s | 7,030 |
| 15 | Orange Flower Skin Balm | Lv7 / RV21 provisional | Dried Orange Flower ×1; Aromathyst ×8; Snowmelt Cold Spring ×6 | 243 | 2m42s | 2m15s | 8,130 |
| 16 | Gold Dust Sachet | Lv7 / RV21 provisional | Dried Flowers ×1; Gold Dust ×1 | 162 | 1m48s | 1m30s | 6,920 |

Electric 100% values are nominal source-listed timers. The 120% column is calculated as nominal time ÷ 1.2; it is a grid-efficiency estimate, not an independently timed client observation. Electric mode frees the Perfumery worker but consumes the level-specific continuous power draw.

## 4. Unlock and access gates

- Advanced Lemon Incense: Crafting Module Level 3.
- Premium Soap: Crafting Module Level 5.
- Premium Mixed Perfume: Crafting Module Level 7.
- Lotion: Recipe Note: Lotion.

**Lotion note acquisition conflict:** AniimoTools identifies Recipe Note: Lotion as purchasable from the Home Shop bot. The earlier Recipe Note & Seasonal Formula Unlock Catalogue also listed Lotion among the one-Dream-Spark exchange entries, but that mapping was not independently verified. Treat the acquisition channel as unresolved until checked in the live shop UI.

## 5. Perfumery staffing and Electric execution

Perfumery work rates reported by AniimoTools:
- For recipes recommending Perfumery Lv2: Lv1 45 work/min; Lv2 60; Lv3 180; Lv4 240.
- For recipes recommending Perfumery Lv3: Lv1 30 work/min; Lv2 45; Lv3 60; Lv4 180.
- Instinctive personality multiplies staffed work rate by 1.2.
- Empty food bowl multiplies work rate by 0.2.
- Player assistance can add work separately; do not fold this into the Aniimo's Work Efficiency statistic.

The source lists only two Perfumery-capable Aniimo/form entries:
- Fragrancier — Perfumery Lv3.
- Dewy — Perfumery Lv1.

Operational implication:
- Fragrancier is the only listed native Perfumery Lv3 worker and is the natural staffed choice for Lv3-recommended formulas.
- Dewy is Perfumery Lv1, below the Lv2 minimum recommendation for most early recipes; use only if no better alternative and account for the slower work rate.
- Instinctive is the matched personality and provides +20% staffed work efficiency.
- Compare a single scarce Fragrancier's opportunity cost against Electric power consumption before staffing multiple Phonolfactory Tables.
- A Lv4 Perfumery worker is not listed in the source roster; do not assume one exists in the current Aniimo pool without verification.

## 6. Production dependencies and canonical graph edges

Primary resource and processor dependencies:
- Woodland → Bamboo, Rose, Cherry Blossom, Lemon, Lavender, Orange Flower and Coconut.
- Jukebox Dryer → Dried Cherry Blossom and Dried Orange Flower.
- Dewy House → Aromathyst (standard ×4 or Quick ×12).
- Farmland → Lavender and other crop inputs.
- Jukebox Dryer / other drying routes → Dried Flowers.
- Simmering Pot → Coconut Oil.
- Well → Deep Rock Spring Water, Natural Mineral Spring Water and Snowmelt Cold Spring.
- Simmering Pot / Jukebox Dryer / upstream food processors → Ginseng Powder and other prepared ingredients.
- Bouncy Brew Keg → Coconut Milk.
- Mine / other ore-processing chain → Gold Dust.

Key new edges:
- Bamboo ×15 + Aromathyst ×2 → Bamboo Joss Stick.
- Rose ×12 + Aromathyst ×2 → Rose Incense.
- Dried Cherry Blossom + Aromathyst ×4 → Cherry Incense.
- Lavender ×11 + Aromathyst ×2 → Lavender Incense.
- Lemon ×12 + Aromathyst ×2 → Lemon Incense / Advanced Lemon Incense.
- Ginseng Powder + Aromathyst ×8 → Herbal Ginseng Aroma.
- Coconut Oil + Petals ×6 + Deep Rock Spring Water ×6 → Soap / Premium Soap.
- Dried Flowers + Natural Mineral Spring Water ×6 → Mixed Perfume / Premium Mixed Perfume.
- Orange Flower ×8 + Aromathyst ×8 → Orange Flower Incense.
- Orange Flower ×8 + Coconut Oil ×2 → Lotion.
- Coconut Milk + Aromathyst ×8 → Coconut Milk Lotion.
- Dried Orange Flower + Aromathyst ×8 + Snowmelt Cold Spring ×6 → Orange Flower Skin Balm.
- Dried Flowers + Gold Dust → Gold Dust Sachet.

Alias normalization:
- AniimoTools uses “Natural Mineral Spring”; Aniiland uses “Natural Mineral Spring Water.” Map both source labels to the existing canonical Well resource Natural Mineral Spring Water, while retaining the original source wording in raw evidence.

## 7. Stockpile, collection and Home/RV Warehouse lifecycle

1. All listed ingredients must first be available in Home/RV Warehouse.
2. Select an unlocked Phonolfactory Table formula and provide exact input quantities.
3. Assign a Perfumery-capable Aniimo meeting the recommended ability level, or use Electric mode after RV12 with adequate Crackle supply.
4. Staffed production consumes work; Electric production uses the fixed recipe timer and facility power draw.
5. Completed fragrance/cosmetic output enters the Phonolfactory Table stockpile.
6. A Hauling-capable Aniimo collects stockpiled output and transfers it through the Storage Unit system.
7. Output arrives in Home/RV Warehouse and becomes available to downstream Crafting Table recipes, orders or sale.

Do not treat recipe completion as Warehouse arrival. Processing complete → stockpile occupied → pickup → transport → Warehouse arrival are separate states.

Unverified:
- Per-trip hauling capacity and whether it varies by Hauling level.
- Number of trips required for one batch or a full stockpile.
- Hauling travel speed and route-distance effects.
- Automatic pickup/priority behavior across multiple stations.
- Whether the 20-cap represents items, batches, stacks or another internal unit.
- Behavior when stockpile is full or no hauler is assigned.
- Whether Electric-mode output follows the same hauling behavior as staffed output.

## 8. Confidence, conflicts and validation protocol

High confidence:
- 16 active formulas and their ingredients/workloads/sale snapshots.
- Seven facility levels and power progression.
- Perfumery ability and Instinctive +20% personality match.
- Crafting Module gates for Advanced Lemon Incense, Premium Soap and Premium Mixed Perfume.

Medium / unresolved:
- Final Level 7 RV unlock: AniimoTools RV22 vs AniimoPlay/Aniiland RV21.
- Lotion Recipe Note acquisition channel: Home Shop bot vs earlier Dream Spark exchange catalogue entry.
- Natural Mineral Spring vs Natural Mineral Spring Water alias is normalized, but raw source wording differs.
- Sale prices are third-party snapshots.
- Electric 120% times are calculated, not live-tested.
- Stockpile cap semantics and hauling metrics are not client-verified.

Live-client validation checklist:
- Confirm RV Level 7 unlock threshold.
- Confirm Recipe Note: Lotion availability and price/channel.
- Confirm exact live ingredient names for Natural Mineral Spring Water.
- Record live recipe prices and inputs for all 16 formulas.
- Compare Fragrancier staffed output time with Electric mode at 100% and 120% grid supply.
- Record food state, personality, Perfumery level and player assistance.
- Measure stockpile before/after, hauler identity/level, distance, trips, elapsed transfer and Warehouse delta.
- Repeat with a near-full stockpile.

## 9. Source register

- AniimoTools Phonolfactory Table, checked 27 November 2026: https://aniimotools.dev/systems/homeland/stations/phonolfactory-table/
- AniimoPlay Phonolfactory Table, data build 1.1.3846247, checked 31 October 2026: https://aniimoplay.com/homeland/facilities/phonolfactory-table
- Aniiland crafting recipes, Planner 3.1.7, updated 31 October 2026: https://aniiland.pages.dev/field-library/recipes-crafting
- Wikily Phonolfactory Table: https://wikily.gg/aniimo/homeland-crafting/facilities/phonolfactory-table
- AniimoTools station work/personality index: https://aniimotools.dev/systems/homeland/stations/

Last updated: 2026-12-02.


## Phonolfactory Table — station-level source-native row reconciliation — 2026-12-02

| Source | Recipe identities / method rows | Interpretation |
|---|---:|---|
| AniimoTools facility detail | 16 current recipes | Seven levels through RV22/Lv7; power 15→105 |
| AniimoPlay facility detail | 16 current recipes | Independent build 1.1.3846247 snapshot corroborates the 16 named recipes and RV22 tier |
| AniimoCamp Home Recipes | 13 visible identities / 26 method rows | Captured section ends at Level 6; Normal and Electric variants are separate rows; top power 90 |

### Three RV22 / Level 7 identities absent from the captured AniimoCamp section

1. **Coconut Milk Lotion** — Coconut Milk ×1 + Aromathyst ×8.
2. **Gold Dust Sachet** — Dried Flowers ×1 + Gold Dust ×1.
3. **Orange Flower Skin Balm** — Dried Orange Flower ×1 + Aromathyst ×8 + Snowmelt Cold Spring ×6.

The three identities each have Normal and Electric execution rows in AniimoTools/AniimoPlay (six source-native method rows). However, AniimoCamp's station grouping implies 16 records while the accessible text capture exposes only 13 identities. Therefore these six rows are a capture/display ambiguity, not a proven underlying dataset omission, and they are **not added to the net method-row gap** pending a complete source export. AniimoCamp's captured section stops after Premium Mixed Perfume at Level 6 and reports top Electric power 90; AniimoTools/AniimoPlay include the seventh RV22 level and top power 105.

Phonolfactory's three Level 7 identities are retained as a capture/display ambiguity and excluded from the net total. Current net method-row gap localization:
- Blazing Stove: 10 rows.
- Bouncy Brew Keg: 6 rows.
- Pickling Jar: 2 rows.
- Jukebox Dryer: 4 rows.
- Joy Wheel Loom: 2 rows.
- Tidewhisper Sandcastle: 2 rows.
- **Total localized: 26 of 83; 57 remain unresolved** across other stations.

Sources:
- AniimoTools Phonolfactory Table, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/phonolfactory-table/
- AniimoPlay Phonolfactory Table, build 1.1.3846247: https://aniimoplay.com/homeland/facilities/phonolfactory-table
- AniimoCamp Home Recipes, captured 2 Dec 2026: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.
