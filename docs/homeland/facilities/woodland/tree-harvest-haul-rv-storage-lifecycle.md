# Woodland — Complete Tree Harvest, Byproduct & RV Storage Lifecycle

Last updated: 2026-12-02
Research status: SOURCE-RECONCILED BASELINE; LIVE-CLIENT HAUL TIMING NOT VERIFIED
Scope: all Woodland tree species and Quick formula variants, from seed input through completed growth, gathering/logging, facility stockpile and hauling to Home/RV storage.

## 1. Inventory boundary

The current Woodland inventory contains 17 production formulas representing 13 distinct tree species. The four Quick formulas are alternate high-yield formulas for Bamboo, Lemon, Maple and Coconut; they do not add new tree species. Wood Block is a secondary output from the same tree batch, not an independent planted tree. Some data sources count 18 Woodland rows because they list Wood Block as its own item/output row; the production catalogue should count 17 formulas plus the Wood Block byproduct record.

## 2. All trees and formula outputs

All normal tree batches consume one matching seed. Growth time is 10 min 40 sec for Willow Wood and 40 min for all other listed Woodland formulas. Each completed batch also yields the Wood Block quantity associated with the Woodland facility level.

| RV unlock | Woodland level | Tree / formula | Seed consumed | Primary output | Wood Block | Total resource units | Growth | Unit sale price | Seed price | Environmental condition |
| --- | ---: | --- | --- | ---: | ---: | ---: | --- | ---: | ---: | --- |
| RV2 | 1 | Willow Wood | Willow Seed ×1 | Willow Wood ×5 | 1 | 6 | 10m 40s | 3 | 1 | None listed |
| RV4 | 2 | Bamboo | Emerald Bamboo Seed ×1 | Bamboo ×10 | 8 | 18 | 40m | 13 | 8 | None listed |
| RV4 | 2 | Lemon | Lemon Tree Seed ×1 | Lemon ×8 | 8 | 16 | 40m | 16 | 8 | None listed |
| RV7 | 3 | Apple | Apple Tree Seed ×1 | Apple ×8 | 21 | 29 | 40m | 39 | 21 | Cool −1; without condition source reports 80% speed |
| RV7 | 3 | Cherry Blossom | Cherry Tree Seed ×1 | Cherry Blossom ×7 | 21 | 28 | 40m | 44 | 21 | Warm +1; without condition source reports 80% speed |
| RV7 | 3 | Maple Syrup | Maple Tree Seed ×1 | Maple Syrup ×9 | 21 | 30 | 40m | 35 | 21 | Freeze −2; without condition source reports 50% speed |
| RV7 + Ecological Module Lv2 | 3 | Quick Bamboo | Emerald Bamboo Seed ×1 | Bamboo ×23 | 21 | 44 | 40m | 13 | 8 | No separate climate condition listed |
| RV11 | 4 | Chestnut | Chestnut Tree Seed ×1 | Chestnut ×7 | 47 | 54 | 40m | 100 | 47 | Warm +1; without condition source reports 80% speed |
| RV11 | 4 | Palm Bark | Palm Tree Seed ×1 | Palm Bark ×6 | 47 | 53 | 40m | 120 | 47 | Warm +2; without condition source reports 50% speed |
| RV11 + Ecological Module Lv4 | 4 | Quick Lemon | Lemon Tree Seed ×1 | Lemon ×42 | 47 | 89 | 40m | 16 | 8 | No separate climate condition listed |
| RV11 | 4 | Walnut | Walnut Tree Seed ×1 | Walnut ×6 | 47 | 53 | 40m | 120 | 47 | Light; no work without Sunlamp |
| RV14 | 5 | Coconut | Coconut Tree Seed ×1 | Coconut ×5 | 75 | 80 | 40m | 220 | 75 | Warm +2; without condition source reports 50% speed |
| RV14 | 5 | Natural Rubber | Rubber Tree Seed ×1 | Natural Rubber ×3 | 75 | 78 | 40m | 370 | 75 | Warm +2; without condition source reports 50% speed |
| RV14 + Ecological Module Lv6 | 5 | Quick Maple Syrup | Maple Tree Seed ×1 | Maple Syrup ×30 | 75 | 105 | 40m | 35 | 21 | Freeze −2; without condition source reports 50% speed |
| RV18 | 6 | Cocoa | Cocoa Seed ×1 | Cocoa ×6 | 122 | 128 | 40m | 310 | 122 | Warm +2; without condition source reports 50% speed |
| RV18 | 6 | Orange Flower | Bitter Orange Tree Seed ×1 | Orange Flower ×8 | 122 | 130 | 40m | 230 | 122 | Light; no work without Sunlamp |
| RV18 + Ecological Module Lv8 | 6 | Quick Coconut | Coconut Tree Seed ×1 | Coconut ×8 | 122 | 130 | 40m | 220 | 75 | Warm +2; without condition source reports 50% speed |

Sale prices are per primary-output item, not the value of the entire batch. Wood Block is shown separately and is not included in the primary-output sale price. Seed prices are the listed seed purchase costs. Prices are community-maintained snapshots and should be rechecked against the current Co-op Store and Seed Shop before an economic optimization.

## 3. Woodland level, stockpile limit and byproduct schedule

| Woodland level | RV unlock | Facility stockpile/output limit | Wood Block per completed tree batch |
| ---: | ---: | ---: | ---: |
| 1 | RV2 | 8 | 1 |
| 2 | RV4 | 12 | 8 |
| 3 | RV7 | 16 | 21 |
| 4 | RV11 | 20 | 47 |
| 5 | RV14 | 24 | 75 |
| 6 | RV18 | 28 | 122 |

The Wood Block amount is level-based, not species-based: every regular or Quick formula at the same Woodland level shares that level's Wood Block quantity. The published stockpile/output-limit values are recorded as shown by the facility references. The exact unit semantics of this limit (and whether the UI counts primary and secondary items as separate units, batches, or inventory slots) have not been independently confirmed in a live-client test; do not use it as a Home Storage capacity figure.

## 4. Production stages: from seed to Home/RV storage

1. Plot preparation / reclaiming — Earth ability.
2. Sowing — Grass ability; consumes one matching seed.
3. Growth — timer runs after planting. Willow Wood is 10m40s; all other current Woodland formulas are 40m.
4. Watering — Water ability where the selected formula's in-game Ability Distribution requires it.
5. Gathering / logging — Dark ability for formulas whose selected Ability Distribution requires the harvesting/logging stage. Some Woodland recipes list Earth + Grass + Water without Dark; follow the selected formula's live Ability Distribution rather than assigning every elemental worker to every recipe by assumption.
6. Facility stockpile — harvested primary output and Wood Block byproduct appear in the Woodland's output stockpile.
7. Hauling — an Aniimo with the Hauling ability collects stockpiled output and carries it to Home Storage (the RV/Home storage system). The resources become available there for downstream production, orders, or other uses.

### Ability-source reconciliation

The Woodland overview identifies Grass, Water, Earth and Dark as the four work types used across the facility. AniimoTools' detailed recipe table lists Earth/Grass/Water for some formulas and adds Dark for others. AniimoPlay and Aniiland's compact recipe tables often show Earth/Grass and sometimes Dark but do not consistently expose Water. Daily Aniimo's Willow walkthrough explicitly describes Earth reclaiming, Grass sowing, Water watering and Dark logging. This is a source-display discrepancy, not a reason to omit a work stage: the live formula's Ability Distribution is the operational authority for an individual batch. The source tables recommend level 1 for the elemental tasks.

## 5. Workload and elapsed-time accounting

Do not report growth timer as end-to-end delivery time.

- Aniiland records 11 work for each Woodland formula in its raw-material table.
- AniimoTools and Wikily display an 11-minute work figure for the Willow recipe and 40-minute real-time growth for the other recipes; Aniimo Camp lists Woodland growth timers as real time.
- AniimoTools' general elemental work-rate table reports 60/90/120/150 work per minute at ability levels 1–4 and a 0.2 multiplier when the worker food bowl is empty. These rate figures should not be multiplied against Aniiland's 11-work field until the source unit mapping is resolved.
- Hauling is a separate job after stockpiling. The available sources confirm the function but do not publish a verified Woodland-specific haul duration, per-trip item capacity, travel speed, or guaranteed number of trips for each tree batch.
- Therefore record separate timestamps/measurements for seed preparation, active work stages, growth completion, harvest completion, stockpile arrival, haul start, haul completion and Home Storage arrival. Full-cycle time = all active work + growth + waiting/queue + haul travel/transfer; do not collapse these into the growth timer.

## 6. Hauling and storage: what is confirmed vs unknown

Confirmed:
- Hauling Aniimo move stockpiled facility produce to Home Storage.
- Hauling is a separate Homeland ability/job from the elemental production stages.
- Woodland storage/output limits rise by level: 8, 12, 16, 20, 24, 28.
- Aniimo Camp's layout models storage-unit placement and average haul distance as part of production layouts. Its example layouts report average haul distances in tiles, showing that facility-to-storage distance is operationally relevant.

Not yet verified:
- Exact carrying capacity per hauling trip.
- Exact haul work requirement per batch/item or per trip.
- Hauling speed by Hauling level in seconds per tile or per delivery.
- Whether a haul transfers the whole stockpile or a bounded amount per trip.
- Whether the displayed Woodland output limit counts item quantity, batch count, or storage slots.
- Exact Home Storage capacity and whether multiple storage units stack capacity linearly.
- Whether Wood Block is hauled in the same trip and with the same priority as the primary output.
- The point at which the facility resumes production if the stockpile is full or the hauler is absent.

These are explicit live-client test targets. Do not invent an item-per-trip number or a haul timer from the storage limit.

## 7. Downstream resource destinations

- Willow Wood → Wood Sculpture (Crafting Table).
- Bamboo → Bamboo Ware and Bamboo Joss Stick chains.
- Lemon → Dried Lemon Slices, Lemon Incense and related processing.
- Apple, Cherry Blossom, Maple Syrup, Chestnut, Palm Bark, Walnut, Coconut, Natural Rubber, Cocoa and Orange Flower feed their respective processing/crafting recipes in the canonical production graph.
- Wood Block → Rough Lumber (Woodworking Bench), 8 Wood Block per batch.

The complete downstream formula graph remains maintained in the canonical recipe catalogue; this lifecycle record defines the Woodland-origin resource and transfer boundary.

## 8. Live-client verification protocol

For each of the 17 formulas, run one controlled batch with:
- Woodland level and RV level recorded.
- Formula and module unlock recorded.
- Starting seed inventory and seed consumed recorded.
- Exact ability distribution and worker levels recorded.
- Food bowl state recorded.
- Climate/Sunlamp state recorded.
- Time of sowing, growth completion, harvest completion and stockpile update recorded.
- Primary output and Wood Block quantities counted separately.
- Facility stockpile before/after recorded.
- Hauler identity/level, starting position, path distance, trip count and elapsed haul time recorded.
- Home Storage before/after recorded by item.
- Repeat at least one batch with a different haul distance to isolate travel effect.

Priority live tests: (1) Willow, to establish the short growth baseline; (2) a multi-output level 3 tree; (3) a level 4/5 tree with environmental modifier; (4) Walnut or Orange Flower to validate Sunlamp gating; (5) each Quick formula to verify module-gated yield and byproduct; (6) a batch with storage nearly full to establish stockpile/haul behavior.

## 9. Evidence and confidence

Primary structured cross-checks:
- AniimoTools Woodland facility, source checked 27 Nov 2026; six levels, 17 formulas, facility stockpile values, worker types, recipe outputs, growth and climate gates: https://aniimotools.dev/systems/homeland/stations/woodland/
- AniimoPlay Woodland, build 1.1.3846247 checked 31 Oct 2026; 17 formulas and recipe ability/yield/time listings: https://aniimoplay.com/homeland/facilities/woodland
- Aniiland raw materials, Planner 3.1.7 reference updated 31 Oct 2026; 18 Woodland rows including Wood Block, seed costs, yields, growth, sale prices and skill fields: https://aniiland.wintira.win/field-library/recipes-materials
- Wikily Woodland, all 17 formulas, Wood Block quantities, climate/module gates and level unlocks: https://wikily.gg/aniimo/homeland-furniture/woodland/
- Daily Aniimo Willow Wood lifecycle, stage descriptions and four-role example: https://dailyaniimo.com/homeland/items/willow-wood
- Beskor Hauling ability: hauling transfers stockpiled facility output to Home Storage: https://www.aniimo.gg/homeland/work/
- Aniimo GameVault Hauling ability: https://aniimo.gamevault.in/en/homeland/abilities/hauling/
- Aniimo Camp layout examples, storage-unit placement and average haul distance: https://aniimocamp.com/camp/level-4/ and https://aniimocamp.com/camp/level-12/

Confidence:
- Tree species/formula inventory and primary yields: high secondary-source agreement.
- Wood Block byproduct quantities: high secondary-source agreement.
- Growth times: high agreement for 10m40s Willow and 40m other formulas; live-client repeat still desirable.
- Climate and module gates: source-supported, not independently re-tested in current client.
- Per-formula worker ability distribution: medium; source tables differ in how they expose Water/Dark roles.
- Harvest workload unit mapping: unresolved.
- Haul capacity, haul time and final Home Storage transfer quantity: unresolved; explicit client verification required.

Last updated: 2026-12-02.

