# Homeland Resource Completion, Collection & RV Storage Master Register — 2026-12-02

Last updated: 2026-12-02
Status: ACTIVE RESEARCH REGISTER — SOURCE RECONCILED; LIVE TRANSFER VALIDATION OPEN
Scope: Farmland crop plots, Mine, and all 23 resource-producing facilities in the RV Homeland. Woodland tree lifecycle is documented separately and cross-linked here. Six additional non-producing/support families are included in the system boundary where they affect production, environment, power or transfer.

## 1. Facility-count and catalogue boundary

The current source catalogue distinguishes 23 facilities that produce resources or processed items from the broader 29-family functional facility catalogue. The 23 comprise 9 material producers, 12 material processors and 2 item-production stations. The remaining families are support or Aniimo facilities (power, temperature, lighting and hatching). Do not count the six support families as additional production stations.

The source-native recipe count is 263 facility recipes in Metabot's retail-data catalogue. AniimoTools' 468-row recipe book uses a different expanded scope, including execution variants such as Electric mode; these totals are not interchangeable. AniimoGuide lists 25 Farmland recipes, while Metabot reports 26 Farmland retail records; the additional Captain Spud entry is retained as a separate special/quest-linked source record pending in-client reconciliation.

## 2. Standard resource lifecycle

### 2.1 Raw resource facilities

Farmland: plot preparation/reclaiming → sowing → growth → watering when required (rain now waters automatically during rain after the 26 Nov update) → reaping/harvesting → plot stockpile → Hauling Aniimo → Storage Unit → Home/RV Warehouse.

Woodland: plot reclaiming → sowing → growth → watering when required → logging/harvest → Woodland stockpile (primary tree resource plus Wood Block) → Hauling → Home/RV Warehouse. Full tree lifecycle and all 13 tree species/17 formulas are separately documented in the Woodland lifecycle record.

Mine: Earth worker mines selected ore → primary ore and Mineral Sand byproduct are generated together → Mine output stockpile → Hauling → Storage Unit → Home/RV Warehouse.

Well: Water worker fetches the selected water type → water output enters Well stockpile → Hauling → Storage Unit → Home/RV Warehouse. Quick variants are facility-level formula alternatives, not additional independent water types.

Leisure material producers: eligible family Aniimo perform the facility's play/leisure action → material output accumulates in the facility stockpile → Hauling → Storage Unit → Home/RV Warehouse. These are no-input gathering jobs; family eligibility and facility-specific restrictions must be retained.

### 2.2 Processing and item-production facilities

Processing stations do not grow or mine their own inputs. Their cycle is: required input items must first be in Home/RV storage → the selected formula consumes its listed inputs → the matching Homeland ability performs the work (or Electric mode runs the powered timer where available) → completed output enters the processor's stockpile → Hauling transfers the completed output into Home/RV storage. The output then becomes an input for later recipes or is available for orders/sale.

A station being complete does not mean its output is already in the Warehouse. Production completion, stockpile occupancy, Hauling pickup, and Home Storage arrival are separate timestamps and separate states.

## 3. All 23 resource-producing facilities

Counts and unlocks are source-native. Stock figures are the facility output-cap values reported by the facility data tables; they are not assumed to mean raw item quantity, batch count or warehouse slots until that interpretation is confirmed in the live client.

| Facility | Category | RV unlock | Max level | Source recipe count | Main work ability | Facility stock cap | Electric mode |
| --- | --- | ---: | ---: | ---: | --- | ---: | --- |
| Farmland | Material production | 1 | 8 | 25–26 | Grass / Water / Earth / Dark stages | 5→40 | No |
| Woodland | Material production | 2 | 6 | 17 | Grass / Water / Earth / Dark stages | 8→28 | No |
| Mine | Material production | 3 | 7 | 7 | Earth | 120→200 | RV12; 30→210 power |
| Nimbus Bed | Material production | 10 | 3 | 3 | Leisure | 80→120 | No |
| Dewy House | Material production | 6 | 2 | 2 | Leisure / family-locked | 80→240 | No |
| Starfall Hammock | Material production | 12 | 2 | 2 | Leisure / family-locked | 40 | No |
| Tidewhisper Sandcastle | Material production | 5 | 5 | 5 | Leisure / family-locked | 200→460 | No |
| Floral Windmill | Material production | 18 | 1 | 2 | Leisure / family-locked | 240 | No |
| Well | Material production | 4 | 6 | 10 | Water | 300→340 | RV12; 30→180 power |
| Carousel Mill | Material processing | 2 | 7 | 14 | Wind | 20 | RV12; 15→105 power |
| Crafting Table | Material processing | 3 | 9 | 33 | Artisanship | 20 | RV12; 15→135 power |
| Jukebox Dryer | Material processing | 4 | 8 | 14 | Dark | 20 | RV12; 15→120 power |
| Claw Game Cooker | Material processing | 4 | 7 | 17 | Fire | 20 | RV12; 15→105 power |
| Joy Wheel Loom | Material processing | 7 | 5 | 7 | Wind | 20 | RV12; 15→75 power |
| Phonolfactory Table | Material processing | 6 | 7 | 16 | Perfumery | 20 | RV12; 15→105 power |
| Bouncy Brew Keg | Material processing | 6 | 6 | 20 | Water | 20 | RV12; 15→90 power |
| Simmering Pot | Material processing | 5 | 7 | 18 | Fire | 20 | RV12; 15→105 power |
| Blazing Stove | Material processing | 8 | 6 | 23 | Fire | 20 | RV12; 15→90 power |
| Woodworking Bench | Material processing | 6 | 4 | 4 | Artisanship | 20 | RV12; 15→60 power |
| Chimney Kiln | Material processing | 6 | 4 | 4 | Fire | 20 | RV12; 15→60 power |
| Pickling Jar | Material processing | 8 | 6 | 13 | Dark | 20 | RV12; 15→90 power |
| Aniipod Maker | Item production | 3 | 3 | 3 | Lightning | 20 | RV12; 30→90 power |
| Dance Pad Polisher | Item production | 2 | 3 | 3 | Lightning | 20 | RV12; 30→90 power |

The nine raw-material facilities are Farmland, Woodland, Mine, Well and the five Leisure producers. The 12 material processors and two item-production stations transform stored inputs into downstream products. Storage/transfer requirements apply to both raw producers and processors.

## 4. Ability and worker rules that affect completion time

The active formula's Ability Distribution is authoritative. Do not assign every ability associated with a building to every recipe if the selected formula does not request that stage.

The 13 Homeland work abilities cover the system: Grass, Water, Earth, Dark, Fire, Wind, Lightning, Ice, Light, Artisanship, Leisure, Perfumery and Hauling. Hauling is not a production-stage substitute; it is the transfer stage after output has accumulated.

For formula timing, keep these quantities separate:
- Recipe workload (work units required).
- Worker's relevant ability level and personality.
- Food/energy state.
- Work Efficiency/personality bonus.
- Player assistance, if used.
- Electric-mode fixed timer and actual grid efficiency.
- Real-time growth timers (Farmland/Woodland), which are not the same as worker workload.
- Stockpile waiting time and Hauling delay.

Source guidance reports a 20% work-efficiency bonus for matching personalities at specific facilities: Playful at Mine and Pickling Jar; Judicious at Crafting Table, Nimbus Bed and Tidewhisper Sandcastle; Instinctive at Dewy House and Phonolfactory Table; Faithful at Well, Joy Wheel Loom and Starfall Hammock; Tenacious at Carousel Mill and Simmering Pot; Practical at Claw Game Cooker and Chimney Kiln; Nimble at Jukebox Dryer, Blazing Stove and Floral Windmill; Energetic at Bouncy Brew Keg and Woodworking Bench. These are source-reported station bonuses, not a substitute for checking the live formula panel.

## 5. Farmland — crop output at growth and harvest completion

Farmland is RV1, has eight upgrade levels and a maximum of 42 placements by RV22. Its stock-cap progression is 5, 10, 15, 20, 25, 30, 35 and 40 at levels 1–8. The source table records 25 standard/seasonal/Quick formula rows; Metabot's retail-data count of 26 includes a separate Captain Spud record that the 25-row Farmland guide does not list.

| Crop / formula | Farmland Lv | Growth | Output per completed plot cycle | Sale per unit (Home Coins) | Notes |
| --- | ---: | --- | ---: | ---: | --- |
| Wheat | 1 | 4 min | 5 | 1 | Starter crop |
| Moondew Radish | 1 | 40 min | 8 | 74 | Seasonal/Recipe Note gate |
| Waxing Moon Pepper | 1 | 40 min | 8 | 74 | Seasonal/Recipe Note gate |
| Potato | 2 | 10m 40s | 2 | 8 | Standard |
| Quick Wheat | 2 | 20 min | 42 | 1 | Quick formula / Ecological Module |
| Rice | 3 | 40 min | 18 | 10 | Standard |
| Soybean | 3 | 40 min | 16 | 11 | Standard |
| Cotton | 4 | 40 min | 7 | 44 | Standard |
| Quick Potato | 4 | 40 min | 46 | 8 | Quick formula / Ecological Module |
| Rose | 4 | 40 min | 8 | 39 | Cool condition listed |
| Lavender | 5 | 40 min | 7 | 69 | Adequate light listed |
| Strawberry | 5 | 40 min | 8 | 61 | Cool condition listed |
| Sugarcane | 5 | 40 min | 6 | 81 | Scorching condition listed |
| Magic Pumpkin | 5 | 30 min | 8 | 61 | Seasonal formula note |
| Memory Lanternfruit | 5 | 30 min | 8 | 61 | Seasonal formula note |
| Ginseng | 6 | 40 min | 3 | 280 | Cool condition listed |
| Grapes | 6 | 40 min | 9 | 93 | Adequate light listed |
| Premium Wheat | 6 | 40 min | 15 | 52 | Premium formula |
| Quick Rice | 6 | 40 min | 79 | 10 | Quick formula / Ecological Module |
| Agave | 7 | 40 min | 6 | 240 | Scorching condition listed |
| Cranberry | 7 | 40 min | 7 | 210 | Freeze condition listed |
| Quick Strawberry | 7 | 40 min | 26 | 61 | Quick formula / Ecological Module |
| Premium Potato | 8 | 30 min | 6 | 386 | Premium formula |
| Quick Agave | 8 | 30 min | 10 | 240 | Quick formula / Ecological Module |
| Sorghum | 8 | 30 min | 10 | 248 | Adequate light listed |

Captain Spud: Metabot lists a special Farmland output from Sweet Potato Seeds with a 13.3-minute source timer and Earth/Grass/Dark stages. It is not present in the 25-row AniimoGuide crop list. Output quantity, exact availability and current formula behavior need direct client verification before it is merged into the standard crop inventory.

Seed costs, unlock requirements and module gates remain in the focused Farmland recipe record. Sale prices above are per unit, not total batch value; do not use them as net profit. Raw batch sale value = yield × sale/unit. A full economic rate additionally requires seed cost, current growth time, tending workload, harvest time, storage waiting and hauling.

### Farmland cycle and post-patch watering

The source-listed crop stages are Earth reclaiming/plot preparation, Grass sowing, Water watering where required, Dark reaping/harvest where required, then stockpiling and Hauling. The 26 November 2026 official update changed one important step: rain now waters crops at Home automatically without player or Aniimo action. This supersedes the older blanket assumption that every crop must be watered twice by Aniimo. It does not prove that Water has disappeared from every formula's Ability Distribution or that rain is continuous. Record rain/non-rain state and inspect the active formula panel.

### Mutations

Farmland crops can mutate; Woodland trees do not. The Plant Research Module controls mutation types/chances. Source-reported combined mutation chance rises from 0.05% without module to 0.405% at Module Lv4. The mutation is determined during the growing cycle and appears before the harvest action. The first mutated crop may remain in the field for manual pickup; later automatic collection can be enabled through the Home Index. Mutation outputs are special inventory items, not an additional guaranteed ordinary crop yield.

## 6. Mine — primary ore plus Mineral Sand at completion

Mine unlocks at RV3, has seven levels, one Earth worker slot, Playful personality bonus, output cap 120 at Lv1 and 200 at Lv2–7. Electric mode unlocks at RV12; power draw rises 30/60/90/120/150/180/210 across Mine levels 1–7. The placement cap reaches 10 Mines at RV19.

| Mine level | Primary output per job | Mineral Sand byproduct | Combined resource units | Workload | Required Earth | Electric timer | Primary batch sale |
| ---: | --- | ---: | ---: | ---: | ---: | --- | ---: |
| 1 | Rock ×6 | 3 | 9 | 900 | 1 | 15 min | 42 |
| 2 | Clay ×10 | 16 | 26 | 2,250 | 2 | 30 min | 220 |
| 3 | Shell ×6 | 32 | 38 | 2,250 | 2 | 30 min | 456 |
| 4 | Copper Ore ×5 | 56 | 61 | 2,700 | 3 | 30 min | 800 |
| 5 | Quartz Ore ×4 | 86 | 90 | 2,700 | 3 | 30 min | 1,200 |
| 6 | Gem ×2 | 122 | 124 | 2,700 | 3 | 30 min | 1,700 |
| 7 | Silver Ore ×2 | 165 | 167 | 2,700 | 3 | 30 min | 2,310 |

Mineral Sand is produced by the same Mine job as the primary ore; it is not an eighth independent timed recipe. Coarse-Sifted Ore consumes Mineral Sand ×8 per batch. Primary batch sale values above exclude the Mineral Sand byproduct.

Staffed Mine estimates: Rock 15 min at Earth Lv1, 6 min at Earth Lv4; Clay/Shell 30 min at Earth Lv2, 16m40s at Earth Lv4; later ores 30 min at Earth Lv3, 22m30s at Earth Lv4. Electric mode is 15 min for Rock and 30 min for other ores at 100% supply; the source model gives 12m30s and 25m respectively at 120% grid efficiency. The Mine's Playful match bonus is source-reported at +20%.

## 7. All producer output families and downstream destinations

The raw-resource families feed the downstream processing network as follows:
- Farmland crops → Carousel Mill, Jukebox Dryer, Claw Game Cooker, Simmering Pot, Bouncy Brew Keg, Blazing Stove, Pickling Jar, Phonolfactory Table, Crafting Table and Dance Pad Polisher, depending on the item.
- Woodland tree products and Wood Block → Carousel Mill, Joy Wheel Loom, Crafting Table, Woodworking Bench, Phonolfactory Table and food processors.
- Mine ore and Mineral Sand → Aniipod Maker, Crafting Table, Carousel Mill and Chimney Kiln.
- Well water variants → brewing, cooking, crafting and formula chains that specify the corresponding water grade.
- Nimbus Bed → Wool and Petals; Dewy House → Aromathyst; Starfall Hammock → Star and Gold-Speck Cap; Tidewhisper Sandcastle → Sea Salt, Pearl and Sweet Cone; Floral Windmill → Scales.

Processor output families:
- Carousel Mill: flours, powders, milled rice, tofu, oils, milks and other milled intermediates.
- Crafting Table: crafted objects, ornaments, stones, dusts, lanterns and advanced items.
- Jukebox Dryer: dried crops/materials and fibres.
- Claw Game Cooker, Simmering Pot, Blazing Stove: cooked foods, snacks, soups, porridges, jams and syrups.
- Joy Wheel Loom: thread, yarn, fabrics, rope and mats.
- Phonolfactory Table: incense, perfume, soap, lotion and scented goods.
- Bouncy Brew Keg: teas, juices, drinks, sauces and related liquids.
- Woodworking Bench: Rough Lumber, Standard Planks, Laminated Beams and Densified Timber Component.
- Chimney Kiln: Coarse-Sifted Ore, Sintered Ore Brick, Refined Ore and Microcrystalline Ore Plate.
- Pickling Jar: soy sauce, pickles, vinegars, salted/candied ingredients and fermented outputs.
- Aniipod Maker: Aniipod, Aniipod Pro and Aniipod Mega.
- Dance Pad Polisher: Growth Bud, Growth Flower and Growth Fruit.

The canonical formula register remains the source of truth for exact inputs, output counts, formula unlocks, notes, E-mode variants and dependency edges. This master register does not replace the 263-row formula inventory or the individual 29-family facility audits.

## 8. Hauling and Home/RV Storage — shared transfer rules

Confirmed source-supported behavior:
- Hauling Aniimo pick up stockpiled facility output and carry it to Home storage.
- A Storage Unit is the transfer infrastructure; the Home guide describes fully stacked facility output being moved into Home storage.
- The output's presence in a facility stockpile is not the same as its arrival in the Warehouse.
- Facility placement and average haul distance matter to layout planning.
- Resource and processor stock caps differ by facility family and level.

Not yet verified in a controlled live-client test:
- Exact carrying capacity per Hauling trip.
- Whether a trip transfers all full output or a bounded number of stacks/items.
- Whether primary and secondary outputs (Wood Block, Mineral Sand) are transferred together or separately.
- Hauling speed by ability level, distance and pathing.
- Whether stock-cap figures represent batches, stacks, inventory slots or item units for every facility.
- Whether a facility resumes production immediately after pickup or after full transfer completes.
- Whether multiple Storage Units change total throughput, collection radius or only routing.
- How output behaves when Home Warehouse capacity is full.

Do not infer a hauling capacity from a facility's stock-cap number. No exact item-per-trip or seconds-per-tile value is adopted in this register.

## 9. Required live-client measurement protocol

For each raw producer and processor, capture one normal batch and one near-full-stock batch:
1. RV level, facility level, facility placement count and current build/version.
2. Selected formula, unlock note/module and exact input inventory.
3. Starting facility stock and Home Warehouse quantities.
4. Assigned Aniimo form, ability level, personality and food/energy state.
5. Environmental conditions and any relevant Heat Furnace, Cooling Unit, Sunlamp or power-grid coverage.
6. Production start, active work completion, growth completion (where applicable), and output-stockpile timestamps.
7. Exact primary output and every byproduct separately.
8. Stock-cap display before/after; note whether output count is represented as batches, stacks or item units.
9. Hauling Aniimo form/level, Storage Unit location, route distance, pickup time, delivery time, trip count and transferred quantities by item.
10. Warehouse before/after quantities; repeat at a second route distance to isolate travel time.

Minimum priority sequence:
- Farmland: starter Wheat, high-output Quick Agave/Sorghum, one environment-gated crop, one rainy and one dry cycle, one mutated crop.
- Mine: Rock, Clay, Silver Ore, each with staffed and Electric execution; count Mineral Sand separately.
- Well: ordinary and Quick water variants.
- Leisure producers: each output family and any family/Resource Detector gates.
- Processors: one short powered recipe, one longer unpowered recipe, one formula with multiple inputs, and one near-full-stock transfer test per station.

## 10. Research gates and progress

HPF-1C — Homeland Resource Completion, Collection & Hauling Lifecycle:
- Gate A — 23 producer inventory, unlocks, categories and output-cap baseline: COMPLETE at source-catalogue level.
- Gate B — crop/mining/resource batch yields, byproducts, stages and formula crosswalk: IN PROGRESS. Farmland and Mine baselines documented; Well, Leisure producers and all processor outputs still require row-level lifecycle reconciliation.
- Gate C — facility stock-cap semantics and full-stock trigger: IN PROGRESS. Numeric caps catalogued; meaning of cap units and behavior not fully client-verified.
- Gate D — Hauling/Storage capacity, distance and delivery-time measurements: OPEN.
- Gate E — live-client validation and three-store synchronized release: OPEN.

HPF-1C status: 1/5 gates fully closed. This is a new measurable submilestone beneath the Homeland Production Intelligence Foundation; it does not close HPF-1A or HPF-1B. No overall foundation percentage is changed on the basis of this partial pass.

## 11. Sources and source conflicts

- AniimoGuide complete facility catalogue (29 families, 23 producers, facility unlocks and source counts; build 1.1.3846247 checked 23 Nov 2026): https://aniimoguide.com/homeland/facilities
- AniimoGuide Farmland recipe detail (25 recipes, yields, growth, ability stages and sale values; checked 23 Nov 2026): https://aniimoguide.com/homeland/facilities/farmland
- AniimoGuide Mine detail (7 outputs, workloads, byproducts, Electric timers, storage, RV and placement progression; checked 23 Nov 2026): https://aniimoguide.com/homeland/facilities/mine
- AniimoTools crop/facility dataset (facility levels, output caps, RV unlocks, Electric draw and crop mutation model; 28 Nov 2026): https://aniimotools.dev/systems/homeland/crops-and-facilities/
- AniimoTools Mine dataset: https://aniimotools.dev/systems/homeland/stations/mine/
- Metabot retail-data recipe catalogue (263 facility recipes + 39 hand-crafted formulas; build 1.0.3857679, updated 5 Nov 2026): https://metabot.gg/en/aniimo/homeland/facilities
- AniimoVerse Homeland staffing and ability distribution: https://www.aniimoverse.com/guides/homeland-staffing
- AniimoVerse Homeland resource/storage lifecycle and Storage Unit behavior: https://www.aniimoverse.com/guides/homeland
- Beskor Hauling ability: https://www.aniimo.gg/homeland/work/
- Daily Aniimo Mineral Sand and Mine byproduct records: https://dailyaniimo.com/homeland/items/mineral-sand
- Official 26 November 2026 patch notice: rain automatically waters crops at Home: https://store.steampowered.com/news/app/4126040/view/686396970470736784

Source confidence:
- Facility inventory, unlock levels, output caps and recipe catalogues: strong agreement across structured secondary databases; underlying retail/client data is cited by those databases, not directly audited here.
- Farmland and Mine yields/workloads: strong multi-source agreement; live-client timing and stock semantics remain open.
- Rain watering change: official patch notice; formula-level Water job effects after patch remain open.
- Hauling: function and destination are source-confirmed; quantitative carrying capacity, trip time and stock-cap semantics are not published/verified.
- Seasonal/Recipe Note formulas and Captain Spud: maintain separate unlock/evidence records; do not assume permanent availability.

Last updated: 2026-12-02.
