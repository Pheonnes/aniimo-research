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


## 12. Well and Leisure resource producers — row-level lifecycle reconciliation

Research pass: 2026-12-02. This section expands HPF-1C Gate B for the Well and five Leisure producers. These are no-input resource-gathering jobs; output enters the producer stockpile after the required work completes. Hauling is a separate later stage.

### 12.1 Well — 10 formula rows, five water resources

Well unlocks at RV4, has six levels, one Water worker slot and a Faithful +20% reported work-efficiency match. Facility levels unlock at RV4, RV8, RV11, RV13, RV17 and RV21. Output capacity is 300 at levels 1–2 and 340 at levels 3–6. Electric mode unlocks at RV12; power draw is 30/60/90/120/150/180 across levels 1–6. Placement progression: one at RV4, two at RV8, three at RV14 and four at RV19.

| Formula | Facility Lv | Output | Workload | E-mode | Additional gate |
| --- | ---: | ---: | ---: | --- | --- |
| Well Water | 1 | 10 | 1,800 | 30 min | none |
| Quick Well Water | 1 | 15 | 1,800 | 30 min | Resource Detector Lv1 |
| Plain Fresh Water | 2 | 8 | 2,250 | 30 min | none |
| Quick Plain Fresh Water | 3 | 17 | 2,700 | 30 min | Resource Detector Lv4 |
| Deep Rock Spring Water | 4 | 6 | 2,700 | 30 min | none |
| Quick Deep Rock Spring Water | 4 | 9 | 2,700 | 30 min | Resource Detector Lv6 |
| Natural Mineral Spring | 5 | 6 | 2,700 | 30 min | none |
| Quick Natural Mineral Spring | 5 | 9 | 2,700 | 30 min | Resource Detector Lv7 |
| Snowmelt Cold Spring | 6 | 6 | 2,700 | 30 min | none |
| Quick Snowmelt Cold Spring | 6 | 9 | 2,700 | 30 min | Resource Detector Lv10 |

Quick entries are alternate higher-yield formula rows for the same five water resources, not extra resource types. Yield multipliers: Well Water 1.5×, Plain Fresh Water 2.125×, and the three spring grades 1.5×. E-mode is listed at 30 minutes at 100% supply; a source model reports 25 minutes at 120% grid efficiency. Staffed Water workload time is separate and depends on worker level, food and personality.

Water dependency edges: Well Water → River-Washed Stones (5) and Pottery (8); Plain Fresh Water → Premium Potato Soup (8) and Strawberry Juice (8); Deep Rock Spring Water → Porcelain (6) and Ginseng Water (6); Natural Mineral Spring → Coconut Milk (6) and Agave Drink (6); Snowmelt Cold Spring → Potato Starch (6) and Quicksilver Springstone (6).

### 12.2 Nimbus Bed — Wool and Petals

Nimbus Bed unlocks at RV10; max level 3; two placements from RV16. Output cap is 80 at Lv1 and 120 at Lv2–3. Three no-input, family-restricted formulas:
- Wool ×4, workload 2,250, Nimbi-family only.
- Quick Wool ×6, workload 2,700, Resource Detector Lv5, Nimbi-family only.
- Petals ×6, workload 2,700, Iris-family only.
Quick Wool is 1.5× standard yield. Do not treat family-locked output as assignable to any generic Leisure worker. No Electric mode is listed.

### 12.3 Dewy House — Aromathyst

Dewy House unlocks at RV6; Lv2 unlocks at RV11. Output cap rises from 80 to 240; placement cap reaches two at RV17. Both formulas are no-input and family-locked to Dewy/Fragrancier:
- Aromathyst ×4, workload 2,250.
- Quick Aromathyst ×12, workload 2,700, Resource Detector Lv3.
Quick yield is 3× standard. Aromathyst is listed at 56 Home Coins each in the Co-op Store snapshot. No Electric mode is listed.

### 12.4 Starfall Hammock — Star and Gold-Speck Cap

Starfall Hammock unlocks at RV12; Lv2 unlocks at RV21. Placement cap is one at RV12 and two at RV18. Output cap is 40. Both no-input formulas require Leisure Lv3 and 2,700 workload:
- Star ×2; Cool −1 environment; Aniiland lists 390 Home Coins each.
- Gold-Speck Cap ×8; Warm +1 environment; Aniiland lists 289 Home Coins each.
Star is associated with Celestis/Coinwisp family; exact eligibility should be checked against the live formula panel. Gold-Speck Cap is the higher-level formula. No Electric mode is listed.

### 12.5 Tidewhisper Sandcastle — Sea Salt, Pearl and Sweet Cone

Tidewhisper Sandcastle unlocks at RV5; levels unlock at RV5, RV8, RV13, RV20 and RV22. Placement cap reaches two at RV14. Output cap is 200 at Lv1 and 460 at Lv2–5. Five no-input formula rows:
- Sea Salt ×10, workload 1,800; eligible Panpanta/Piopiota/Popota/Susuta family.
- Quick Sea Salt ×23, workload 2,250; Resource Detector Lv2; same family.
- Pearl ×2, workload 2,700; Warmth +1 environment; eligible Sherro/Sheldon/Shelly family.
- Quick Pearl ×4, workload 2,700; Resource Detector Lv9; same family.
- Sweet Cone ×2, workload 2,700; Cold −2 environment; eligible Sugartini/Sugarslime/Sugarfish family.
Quick Sea Salt yield is 2.3× standard; Quick Pearl is 2× standard. Source-reported sale values: Sea Salt 16 each, Pearl 450 each, Sweet Cone 1,266 each. No Electric mode is listed.

### 12.6 Floral Windmill — Scales

Floral Windmill unlocks at RV18, has one level and one placement. Both no-input formulas require Light and an enforced Sunlamp gate; without Sunlamp the job does not run. Workload is 2,700; Leisure Lv3 recommended:
- Scales ×8, standard.
- High-Speed/Quick Scales ×12, Resource Detector Lv8.
Quick yield is 1.5× standard. AniimoTools lists 210 Home Coins per Scale, giving gross batch values of 1,680 and 2,520. Scales feed Gemstone Dust and Premium Gemstone Dust (8 Scales per batch). No Electric mode is listed.

### 12.7 Lifecycle and hauling handoff

For the Well and five Leisure producers: select unlocked formula → satisfy family/ability and environment gates → complete workload → output enters facility stockpile → Hauling Aniimo transfers it through Storage Unit infrastructure → output appears in Home/RV Warehouse. No seed, crop-growth or mining-byproduct stage applies. Live-client pickup timing, carrying capacity, trips, transfer order and Warehouse arrival quantities remain unverified. Do not convert workload to elapsed time without actual worker level, personality, food/energy and assistance state.

### 12.8 Source reconciliation and confidence

- Well: 10 entries/five outputs, cross-checked AniimoPlay, Metabot and AniimoTools; high secondary-source agreement.
- Well levels/RV/storage/power: AniimoPlay and AniimoTools agree on six levels, 300→340 capacity and 30→180 power; high.
- Leisure yields and family restrictions: AniimoTools, AniimoCamp and Aniiland; high for yields, medium for family taxonomy/alias spelling.
- Environment gates: Star Cool −1, Gold-Speck Cap Warm +1, Pearl Warmth +1, Sweet Cone Cold −2 and Floral Windmill Light/Sunlamp enforced. Live-client verification remains required.
- Workload is not real elapsed time. No live stopwatch data was collected in this pass.
- Stock-cap semantics and hauling remain unverified; listed caps are catalogue values, not proven per-item transfer limits.

Sources:
- AniimoPlay Well: https://aniimoplay.com/homeland/facilities/well
- AniimoTools Well: https://aniimotools.dev/systems/homeland/stations/well/
- Metabot Well: https://metabot.gg/en/aniimo/homeland/facilities/well
- AniimoTools Nimbus Bed: https://aniimotools.dev/systems/homeland/stations/nimbus-bed/
- AniimoTools Dewy House: https://aniimotools.dev/systems/homeland/stations/dewy-house/
- AniimoTools Tidewhisper Sandcastle: https://aniimotools.dev/systems/homeland/stations/tidewhisper-sandcastle/
- AniimoTools Starfall Hammock: https://aniimotools.dev/systems/homeland/stations/starfall-hammock/
- AniimoTools Floral Windmill: https://aniimotools.dev/systems/homeland/stations/floral-windmill/
- AniimoCamp family/environment and production catalogue: https://aniimocamp.com/library/system-recipes/
- Aniiland materials catalogue: https://aniiland.wintira.win/field-library/recipes-aniimo-materials
- AniimoTools full recipe catalogue: https://aniimotools.dev/systems/recipes/

Last updated: 2026-12-02.

Dropbox Paper supplement: https://www.dropbox.com/scl/fi/eesf1f5xo0cl8z9qz1weg/Aniimo-Homeland-Well-Leisure-Resource-Producer-Lifecycle-Audit-2026-12-02.paper?rlkey=nvwckqkwzoi8ddi06vp5l3y5p&dl=0

## 13. Processor chain audit — Carousel Mill, Woodworking Bench and Chimney Kiln

Second processor research pass completed 2026-12-02. Dedicated source-reconciled supplement documents 14 Carousel Mill formulas, four Woodworking Bench formulas and four Chimney Kiln formulas, with input/output quantities, workload, facility/RV unlocks, Electric timers and power progression.

Key dependency chains:
- Woodland Wood Block ×8 → Rough Lumber ×1 → Standard Planks ×1 (8 Rough Lumber) → Laminated Beams ×1 (8 Standard Planks) → Densified Timber Component ×1 (4 Laminated Beams). One Densified Timber Component therefore requires 2,048 Wood Block.
- Mine Mineral Sand ×8 → Coarse-Sifted Ore ×1 → Sintered Ore Brick ×1 (8 Coarse-Sifted Ore) → Refined Ore ×1 (8 Sintered Ore Brick) → Microcrystalline Ore Plate ×1 (4 Refined Ore). One plate therefore requires 2,048 Mineral Sand.
- Carousel Mill has 14 distinct formula rows from Wheatmeal through Sorghum Flour; all outputs are one per batch. Its level 7 unlocks at RV21; Electric mode begins at RV12.

All three processors have a listed output cap of 20. Stock-cap unit semantics and live Hauling transfer behavior remain unverified. No live-client stopwatch data was collected.

Dropbox Paper supplement: https://www.dropbox.com/scl/fi/l6jess8xcqhguxn9mxl1a/Aniimo-Homeland-Carousel-Mill-Woodworking-Bench-Chimney-Kiln-Production-Chains-2026-12-02.paper?rlkey=6j9f010qe5cirfmg8brk0v30m&dl=0

Last updated: 2026-12-02.

Dropbox Paper processor supplement: https://www.dropbox.com/scl/fi/l6jess8xcqhguxn9mxl1a/Aniimo-Homeland-Carousel-Mill-Woodworking-Bench-Chimney-Kiln-Production-Chains-2026-12-02.paper?rlkey=6j9f010qe5cirfmg8brk0v30m&dl=0

## 14. Jukebox Dryer, Bouncy Brew Keg & Claw Game Cooker audit — 2026-12-02

Third processor research pass: source-reconciled formula and lifecycle audit saved as a dedicated report. Jukebox Dryer: 14 formula rows, eight levels, RV4–21, two placements from RV11, Dark/Nimble. Bouncy Brew Keg: 20 formula rows, six levels, RV6–22, two placements from RV13, Water/Energetic. Claw Game Cooker: 16 active formulas plus one archived Harvest Moon formula (Roasted Waxing Moon Pepper), reconciling the 17-row source count. Sea Salt Roasted Pumpkin tier conflict remains: AniimoTools Lv1 vs Aniiland Lv4.

The report captures each formula's inputs, output, workload, nominal Electric timer, sale snapshot, RV unlock, power draw, personality match, module/seasonal/Recipe Note gates and downstream dependency edges. All three list output cap 20 and Electric mode from RV12. E-mode time scales by grid supply; the facility personality bonus applies to staffed work only.

Dropbox Paper audit: https://www.dropbox.com/scl/fi/p1te9i4xvbvt5uic6opbm/Aniimo-Homeland-Jukebox-Dryer-Bouncy-Brew-Keg-Claw-Game-Cooker-Audit-2026-12-02.paper?rlkey=9807kizvqap2u35tz69po7bzj&dl=0
GitHub audit: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/jukebox-dryer-bouncy-brew-keg-claw-game-cooker-audit-2026-12-02.md
Notion master register: https://app.notion.com/p/42a201aef3358147a46ace13c86f356e

Live-client hauling capacity, trip timing, stock-cap semantics and Claw Game Cooker's unidentified 17th row remain open. No live stopwatch tests were performed.

Last updated: 2026-12-02.

## 15. Claw Game Cooker count reconciliation — 2026-12-02

The previous checkpoint's unresolved 17th-row status is superseded. Cross-checking Aniiland's current recipe table resolves the count as 16 active formulas plus one archived Harvest Moon formula, Roasted Waxing Moon Pepper (Waxing Moon Pepper ×8 + Sea Salt ×23 → ×1, 162 workload, sale snapshot 1,520). The archived row is reference-only and not a current production option. AniimoTools enumerates the 16 active rows; AniimoPlay and Aniiland expose a 17-row total including the archived formula.

A separate conflict remains: Sea Salt Roasted Pumpkin is assigned to Claw Game Cooker Lv1 in AniimoTools, but Aniiland lists Lv4. Keep the tier provisional until verified in the live client.

The dedicated report has been corrected in GitHub and Dropbox. Notion checkpoint updated. Dropbox Paper report revision 4.

Last updated: 2026-12-02.

## 16. Simmering Pot formula & lifecycle audit — 2026-12-02

Source reconciliation: **17 current formulas + 1 archived Harvest Moon formula**. AniimoTools enumerates 17 current rows; AniimoPlay and Aniiland expose the archived Umbral Sweet Spicy Sauce as an additional historical row. Golden Lantern Pumpkin Soup is the Magical Wonder Night seasonal formula.

Facility profile: RV5 unlock; seven levels through RV21; two placements from RV12; output cap 20; Electric mode from RV12; power 15–105; Fire staffing with Tenacious +20%.

The audit records all 17 current formulas plus archived Umbral Sweet Spicy Sauce separately, with exact ingredients, yields, workloads, E-mode timers, sale snapshots, unlock gates and dependency edges. Stockpile-to-Hauling-to-Warehouse lifecycle and unresolved live-client hauling metrics are documented.

Dropbox Paper: https://www.dropbox.com/scl/fi/i0mka8he4ple6g7vi3iil/Aniimo-Homeland-Simmering-Pot-Formula-Lifecycle-Audit-2026-12-02.paper?rlkey=e1felvuvbzl1y38eji34ybq0d&dl=0
GitHub report: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/simmering-pot-formula-lifecycle-audit-2026-12-02.md
Notion master register: https://app.notion.com/p/42a201aef3358147a46ace13c86f356e

No live-client stopwatch or hauling-capacity test was performed. Last updated: 2026-12-02.


## 17. Blazing Stove formula & lifecycle audit — 2026-12-02

Source reconciliation closes the current formula inventory at **21 active formulas** (19 regular plus two Magical Wonder Night formulas) and **two archived Harvest Moon formulas** (Moondew Radish Slices and Umbral Hot Pot). AniimoTools reports 21 active; AniimoPlay and Aniiland display 23 rows because the two archived rows are included. Electric execution variants are not additional products.

Facility profile: RV8 unlock; six levels at RV8, RV10, RV13, RV16, RV18 and RV22; two placements from RV15; listed stock cap 20; Electric mode from RV12; power 15–90; Fire staffing with Nimble +20%; Habitability 10; footprint 2.5 × 1.75.

The dedicated audit catalogs all 21 active formulas with exact inputs, output, workload, nominal Electric timer, 120%-grid calculated timer, sale snapshot, unlock tier and recipe/module/season gates. Two Harvest Moon rows are archived separately. Magical Night formula tier discrepancy is retained: AniimoTools places Honey-Glazed Pumpkin Cup and Magic Pumpkin Cake in the Level 1 section, while AniimoPlay and Aniiland both place them at Level 2; Level 2 is the provisional working value.

Dropbox Paper audit: https://www.dropbox.com/scl/fi/hb2yef7kzs7q0jqh0n417/Aniimo-Homeland-Blazing-Stove-Formula-Lifecycle-Audit-2026-12-02.paper?rlkey=yzp0f9po8kk5p1ljlb7xd5z5s&dl=0
GitHub audit: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/blazing-stove-formula-lifecycle-audit-2026-12-02.md
Notion audit: https://app.notion.com/p/42a201aef3358164b0a0e6d9d106d949

Stockpile-to-Hauling-to-Home/RV-Warehouse lifecycle is documented. Live-client hauling capacity, trip timing, stock-cap semantics, Fire staffing stopwatch and Electric grid-rate measurements remain open. Last updated: 2026-12-02.


## 18. Phonolfactory Table formula & lifecycle audit — 2026-12-02

Source reconciliation closes the current inventory at **16 active formulas**; AniimoTools, AniimoPlay and Aniiland agree on the count and formula set. Facility profile: RV6 unlock; seven levels; final upgrade threshold conflict RV21 (AniimoPlay/Aniiland) vs RV22 (AniimoTools); two placements from RV13; listed stock cap 20; Electric mode from RV12; power 15–105; Perfumery work with Instinctive +20%.

The focused audit records all 16 formulas with ingredients, workload, Electric timer, sale snapshot, facility/RV tier, module/Recipe Note gate and dependency links. Three Crafting Module gates are recorded (Advanced Lemon Incense Lv3, Premium Soap Lv5, Premium Mixed Perfume Lv7). Lotion requires Recipe Note: Lotion; acquisition channel remains unresolved between Home Shop bot and the earlier Dream Spark exchange catalogue. Natural Mineral Spring / Natural Mineral Spring Water source wording is normalized to the existing Well resource.

Dropbox Paper audit: https://www.dropbox.com/scl/fi/7xouv17n8f1xmb04mv2a4/Aniimo-Homeland-Phonolfactory-Table-Formula-Lifecycle-Audit-2026-12-02.paper?rlkey=536em7tpbf1zh92wzo6gmtp6h&dl=0
GitHub audit: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/phonolfactory-table-formula-lifecycle-audit-2026-12-02.md
Notion audit: https://app.notion.com/p/42a201aef3358158a81bfc253cf297a5

Stockpile-to-Hauling-to-Home/RV-Warehouse lifecycle is documented. Live-client final RV unlock, Recipe Note acquisition, staffing time, Electric grid-rate, hauling capacity, trip timing and stock-cap semantics remain open. Last updated: 2026-12-02.


## 19. Pickling Jar tier correction — 2026-12-02

Cross-source reconciliation identified a facility-tier discrepancy for the current seasonal Candied Lanternfruit formula. AniimoTools places it in the Level 1 section; AniimoPlay and Aniiland place it at Level 2 / RV10. The focused audit now records Level 2 / RV10 as the provisional working tier on two-source agreement, preserving the AniimoTools disagreement. The recipe remains seasonal, requires Formula Notes - Candied Lanternfruit, consumes Memory Lanternfruit ×8 + Rock Candy ×1, has 203 work, Dark Lv2 requirement and listed sale value 2,260.

The active Pickling Jar inventory remains 12 formulas. AniimoPlay and Aniiland's 13-row lists include the ended Harvest Moon Umbral Pickle separately; do not add it to current production.

Dropbox Paper audit: https://www.dropbox.com/scl/fi/dmz65sg8v0eheruk1iapa/Pickling-Jar-Complete-Facility-Audit-2026-12-02.paper?rlkey=nhrskl1iic7tek9fkmxbew3im&dl=0
GitHub audit: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/facilities/pickling-jar.md
Notion audit: https://app.notion.com/p/42a201aef33581a484d5d720b506d88d

Focused audit content is mirrored in all three stores. Live-client recipe-panel confirmation remains open. Last updated: 2026-12-02.


## 20. Carousel Mill source reconciliation — 2026-12-02

AniimoTools (checked 27 Nov 2026), AniimoPlay (build 1.1.3846247 checked 31 Oct 2026) and Aniiland Planner 3.1.7 (updated 31 Oct 2026) agree on the current 14-formula inventory, seven levels, RV unlocks RV2/5/9/13/16/18/21, 20 output capacity, placement one from RV2 / two from RV9, E-mode RV12 and power draw 15–105. Tenacious is the matching personality (+20% staffed work).

The Level 7 direct-purchase price is listed as 3,506,970 Home Coins by AniimoTools and AniimoPlay. Summing the listed sequential upgrade costs yields 3,508,970, a 2,000-coin discrepancy. Keep the source-reported purchase price and arithmetic upgrade sum separate pending live Furniture Store verification.

The three-source formula cross-check supports recipe inputs, workloads, outputs and sale snapshots. The pre-existing Source gross/hour column remains attributed only to Aniimoguide's 23 Nov 2026 snapshot and is not independently validated by the three sources. Natural Mineral Spring / Natural Mineral Spring Water is normalized to the canonical Well resource alias.

Dropbox Paper consolidated audit: https://www.dropbox.com/scl/fi/bj7zzp7qvytn6q3c14eew/Carousel-Mill-Consolidated-Facility-Audit-2026-12-02.paper?rlkey=e9n0b9bkqmkescfwg78u4ru1q&dl=0
GitHub facility index: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/facilities/carousel-mill.md
Notion facility record: https://app.notion.com/p/42a201aef33581c4bed8cdade635008c
Notion upgrades: https://app.notion.com/p/42a201aef3358184899cd77e107840de
Notion recipes: https://app.notion.com/p/42a201aef335818a9c7cd7d83b0442d3
Notion timing: https://app.notion.com/p/42a201aef33581419825eb97568c5c6b

Last updated: 2026-12-02.


## 21. Crafting Table source reconciliation — 2026-12-02

Current working inventory: **32 active formulas** (29 regular + three Magical Wonder Night formulas) plus **one archived Harvest Moon formula**, Harvest Platter.

Source-native count reconciliation:
- AniimoTools: 32 active formulas, including Magic Pumpkin Lantern, Memory Lantern and Glowfruit Lantern Set; excludes Harvest Platter from current count.
- AniimoPlay: 33 rows = 32 active + archived Harvest Platter.
- Aniiland: 32 rows = 31 active + archived Harvest Platter; its current table omits Glowfruit Lantern Set.

Seasonal formula facility-tier discrepancies:
- Magic Pumpkin Lantern and Memory Lantern: AniimoPlay/Aniiland Lv4 vs AniimoTools Level 1 section.
- Glowfruit Lantern Set: AniimoPlay Lv5; AniimoTools Level 1 section; Aniiland omits it.
Use AniimoPlay's Lv4/Lv5 tiers provisionally and retain the disagreements pending live-client verification.

Premium Rose Freshener work ability: AniimoPlay/Aniiland Perfumery Lv2 vs AniimoTools Artisanship Lv2. Use Perfumery Lv2 provisionally on two-source agreement, verify live formula.

Flowers in a Bottle Recipe Note acquisition remains unresolved: AniimoTools says Home Shop bot; earlier Recipe Note catalogue includes an unverified Dream Spark Exchange entry.

Level 9 direct-purchase price is 4,473,320 Home Coins in AniimoTools/AniimoPlay; listed sequential upgrade costs sum to 5,924,320, a 1,451,000-coin discrepancy. Preserve both figures pending live Furniture Store verification.

Dropbox Paper consolidated audit: https://www.dropbox.com/scl/fi/wb1cebir4e0xp5xmadnmm/Crafting-Table-Consolidated-Facility-Audit-2026-12-02.paper?rlkey=qm4rdima1ro4xkru4g8zxmikd&dl=0
GitHub facility index: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/facilities/crafting-table.md
Notion recipes: https://app.notion.com/p/42a201aef335812fb669c86815bb985d
Notion upgrades: https://app.notion.com/p/42a201aef33581238ad2f54f9c4a1e74
Notion timing: https://app.notion.com/p/42a201aef33581b3ac39c523e96be255

Last updated: 2026-12-02.


## 22. Woodworking Bench calculation correction & RV ore-chain reconciliation — 2026-12-02

The Woodworking Bench audit's Woodland supply arithmetic has been corrected. The full RV7–22 wood-product chain requires 7,435,760 Wood Blocks from scratch. At the RV22 maximum layout of 21 Level 6 Woodlands, 122 Wood Blocks per 40-minute cycle yields 64.05/minute; the correct theoretical supply time is **116,093 minutes / 1,934.9 hours / 80.62 continuous days**. The previous 1,934,885-minute figure was a factor-of-16.67 minutes/hours conversion error. This maximum-cap model is not available throughout RV6–22 progression: Woodland Lv6 unlocks at RV18 and the 21-plot cap at RV22.

The 1,061,890 total woodworking batches and E-mode machine-time floors remain unchanged: one Bench 331.84 days at 100% or 276.53 days at 120%; four Level 4 Benches 82.96 days at 100% or 69.13 days at 120%, assuming continuous inputs and 240 power. These are theoretical machine-time floors, not actual progression ETAs.

A separate ore-chain source conflict affects the paired Chimney Kiln material demand:
- AniimoTools, AniimoPlay, Metabot and Aniimo.th.gl converge on RV21 = 460 and RV22 = 1,320 Microcrystalline Ore Plates.
- Aniiland Planner 3.1.7 lists RV21 = 3,720 and RV22 = 10,500.
- AniimoWiki lists RV21 = 3,720 and RV22 = 10,580.
The four-source convergent working scenario totals 2,270 Microcrystalline Ore Plates for RV19–22; Aniiland totals 14,710; AniimoWiki totals 14,790. Preserve source-native values and require live RV upgrade-panel confirmation. This does not alter the Woodworking Bench's 2,910 Densified Timber Component demand.

Dedicated errata supplement:
- GitHub: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/woodworking-bench-rv-material-chain-errata-2026-12-02.md
- Notion: https://app.notion.com/p/42a201aef33581e7b985d47bb8616820
- Dropbox: https://www.dropbox.com/scl/fi/f440xawtkhbv37wohxrf4/Aniimo-Homeland-Woodworking-Bench-Complete-Formula-Upgrade-RV-Material-Lifecycle-Audit-2026-12-02.paper?rlkey=nw51rzj0p9f9cwjokxpotnskd&dl=0

Main Woodworking Bench audit: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/facilities/woodworking-bench.md
Dropbox main audit: https://www.dropbox.com/scl/fi/bcwx132pbcf1q8kqdgooj/Woodworking-Bench-Complete-Facility-Audit-2026-12-02.paper?rlkey=vtop8d0qppq8dra10eak5mxz5&dl=0
Notion facility record: https://app.notion.com/p/42a201aef33581689eaacb51f4b005ce

Last updated: 2026-12-02.


## 23. Chimney Kiln RV ore-chain source conflict and throughput corrections — 2026-12-02

RV21/RV22 Microcrystalline Ore Plate requirements conflict:
- AniimoTools, AniimoPlay, Metabot and Aniimo.th.gl converge on RV21 = 460 and RV22 = 1,320.
- Aniiland Planner 3.1.7 lists 3,720 and 10,500.
- AniimoWiki lists 3,720 and 10,580.
Preserve all source-native values pending live RV upgrade-panel confirmation.

Derived full-chain scenarios:

| Metric | Four-source convergent | Aniiland | AniimoWiki |
| --- | ---: | ---: | ---: |
| RV19–22 Microcrystalline Ore Plates | 2,270 | 14,710 | 14,790 |
| Refined Ore batches | 10,440 | 60,200 | 60,520 |
| Sintered Ore Brick batches | 86,170 | 484,250 | 486,810 |
| Coarse-Sifted Ore batches | 693,560 | 3,878,200 | 3,898,680 |
| Total Kiln batches | 792,440 | 4,437,360 | 4,460,800 |
| Mineral Sand for Kiln chain | 5,548,480 | 31,025,600 | 31,189,440 |
| Total Mineral Sand incl. direct RV3–6 | 5,549,550 | 31,026,670 | 31,190,510 |

The Mine matching personality is Playful, not Practical. The earlier audit's Mine E-mode at 120% supply time is corrected from 70.0 to 58.4 days for the convergent scenario. The 70.1-day estimate belongs to ten Earth Lv3 staffed Mines at 55 Mineral Sand/min.

The four-Kiln calculation previously showed total machine-hours as elapsed time. Correct four-parallel-Kiln elapsed time for the convergent scenario is 61.9 days at 100% and 51.6 days at 120%. For Aniiland and AniimoWiki ore scenarios, four-Kiln elapsed times are 346.7/288.9 days and 348.5/290.4 days respectively. All are idealized endgame steady-state models, not progression ETAs.

Dedicated errata:
- GitHub: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/chimney-kiln-rv-ore-chain-reconciliation-2026-12-02.md
- Notion: https://app.notion.com/p/42a201aef33581419f32e00b16d7ee6a
- Dropbox: https://www.dropbox.com/scl/fi/k64qgg91lhg102og1pvpf/Chimney-Kiln-RV-Ore-Chain-Source-Reconciliation-2026-12-02-1.paper?rlkey=p7ff68gx6w0cjb8rfb9za91zb&dl=0

Main facility records:
- GitHub: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/facilities/chimney-kiln.md
- Notion: https://app.notion.com/p/42a201aef33581d18531c1089ad93fc4
- Dropbox consolidated audit: https://www.dropbox.com/scl/fi/bj7zzp7qvytn6q3c14eew/Carousel-Mill-Consolidated-Facility-Audit-2026-12-02.paper?rlkey=e9n0b9bkqmkescfwg78u4ru1q&dl=0

Last updated: 2026-12-02.


## 24. RV6–22 dual-chain production model — 2026-12-02

A new integrated model connects Woodland → Wood Block → Woodworking Bench → Densified Timber Component and Mine → Mineral Sand → Chimney Kiln → Microcrystalline Ore Plate.

Woodworking chain from scratch:
- RV7–22 wood material demand: Rough Lumber 4,910; Standard Planks 4,050; Laminated Beams 2,300; Densified Timber Components 2,910.
- Recursive conversion requires 1,061,890 Woodworking Bench batches and 7,435,760 Wood Blocks.
- At RV22 maximum Woodland capacity (21 Level 6 plots ×122 Wood Blocks per 40-minute cycle), the idealized raw supply floor is 80.62 continuous days. This is not a sequential progression ETA because Level 6 unlocks RV18 and 21 plots RV22.
- Four Level 4 Woodworking Benches at 120% E-mode have a theoretical 69.13-day machine-time floor, assuming 240 power and continuous inputs.

Ore chain has three source scenarios:
- Four-source convergent: 2,270 RV19–22 Microcrystalline Ore Plates; 792,440 Kiln batches; 5,549,550 total Mineral Sand including direct RV3–6 demand.
- Aniiland: 14,710 plates; 4,437,360 Kiln batches; 31,026,670 Mineral Sand.
- AniimoWiki: 14,790 plates; 4,460,800 Kiln batches; 31,190,510 Mineral Sand.
AniimoTools/AniimoPlay/Metabot/Aniimo.th.gl converge on RV21=460 and RV22=1,320; Aniiland and AniimoWiki list materially higher values. Live RV panel confirmation remains open.

The corrected endgame capacity comparison identifies Woodland raw supply as the slower wood-chain stage; within the ore chain, four Kilns are slower than ten Earth Lv4 Playful Mines, while Mine E-mode shifts the bottleneck to Mineral Sand supply. All capacities are idealized endgame steady-state ceilings, not progression ETAs.

Model links:
- GitHub: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/rv6-22-dual-chain-production-model-2026-12-02.md
- Notion: https://app.notion.com/p/42a201aef335811c8f43f38d6f7e90f5
- Dropbox: https://www.dropbox.com/scl/fi/su0zng8mxtnb57ypa5x7r/RV6-22-Dual-Chain-Production-Model-Woodworking-Ore-Processing-2026-12-02.paper?rlkey=j82kt365dy2w7h7tu7rsltgx4&dl=0

Last updated: 2026-12-02.


## 25. RV2–22 phased resource supply and upgrade-gate model — 2026-12-02

The new phased model replaces the earlier RV22 maximum-layout shortcut with a level-by-level JIT resource gate calculation. It uses the Woodland/Mine levels and placement caps available before each target upgrade, and credits plot-clearance refunds only after the plot becomes available.

Key results:
- RV2–22 direct and recursive material demand is converted to raw Wood Blocks and Mineral Sand.
- All 15 listed plot refunds total 25,800 Wood Blocks and 12,900 Mineral Sand.
- The 21st Woodland plot is unlocked only after RV22; the pre-RV22 cap is 20.
- Four-source RV21/RV22 plate scenario: 460 / 1,320.
- Combined sequential JIT material-gate floor: 114.60 days with Woodland climate supported and recommended-level Playful Mine staffing / E-mode 120%.
- Optimized Earth Lv4 Playful Mine staffing: 113.73 days (the Wood chain becomes the limiting path).
- No level-5/6 Woodland climate support fallback: 197.58 days.
- Aniiland / AniimoWiki higher RV21/RV22 plate scenarios: 401.48 / 403.20 days under baseline Mine assumptions.
- RV2 bootstrap resolved: Prologue: The Wondrous RV awards ×5 Wood Blocks before RV2; ×3 are spent and ×2 remain. The optional Clear the Plot Home Quest reward (×1,000 Wood Blocks / ×500 Mineral Sand) is documented but excluded until its availability timing and player completion are verified.
- These are theoretical resource-gate floors, not player ETAs; inventory, stockpiling, hauling, storage, workers, power, quests, habitability, facility costs and construction overlap remain excluded.

Full model:
- GitHub: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/rv2-22-phased-resource-supply-upgrade-gate-model-2026-12-02.md
- Notion: https://app.notion.com/p/42a201aef335810bb35fd0ca7b43c70e
- Dropbox: https://www.dropbox.com/scl/fi/dx49za49rxy7rm11r7r1w/Aniimo-RV2-22-Phased-Resource-Supply-Upgrade-Gate-Model-2026-12-02.paper?rlkey=laff9rpf691cil21qvlxeqak5&dl=0

HPF-1B remains 2/5 gates complete (A/B complete, C/D in progress, E open). HPF-1A remains 0/7 fully closed. Overall foundation estimate remains 85% qualitative and unchanged.

Last updated: 2026-12-02.


## Bootstrap and optional quest-reward correction — 2026-12-02

The RV2 bootstrap is now resolved. **Prologue: The Wondrous RV** awards Wood Block ×5 at the “Collect your RV” step, before the RV2 upgrade. RV2 consumes ×3 and leaves ×2. After RV2, Plot 2 returns ×40; RV3 consumes ×25 and Plot 3 then returns ×80. This leaves ×97 before RV4, so the RV4 Wood Block ×100 gate has a residual deficit of **×3**, not ×5. The phased table and Wood chain duration were corrected; the combined four-source JIT floor remains 114.60 days to two decimals.

A separate Home Quest, **Clear the Plot** (festival-ground debris step in “Moonlight, Harvest, and Gathering”), awards Wood Block ×1,000 and Mineral Sand ×500. This is not the numbered Plot 2–16 clearance refund. It is a conditional one-time quest reward, and it is a post-RV20 optional reward, so it remains excluded from the baseline. If claimed before the relevant gates, it reduces cumulative raw material requirements by 1,000 Wood Blocks and 500 Mineral Sand. World pickups, variable Home Order rewards and finite 1:1 Resource Exchange options are also documented as optional sources, not baseline production.

Corrected baseline raw-material totals for the four-source RV21/RV22 scenario:
- Net Wood Blocks: 7,411,933 (recursive woodworking chain + direct RV2–6 costs − plot refunds − Prologue ×5).
- Net Mineral Sand: 5,536,650 (recursive ore chain + direct RV4–6 costs − plot refunds).
- If the optional Clear the Plot reward is claimed and usable before the gates, conditional totals fall to 7,410,933 Wood Blocks and 5,536,150 Mineral Sand.

Source links:
- Prologue quest reward: https://aniimo.gamevault.in/en/quests/prologue-the-wondrous-rv/
- Clear the Plot reward: https://aniimo.gamevault.in/en/quests/clear-the-plot-2/
- Wood Block source register: https://aniimo.gg/item/wood-block/
- Mineral Sand source register: https://www.aniimo.gg/item/mineral-sand/

Last updated: 2026-12-02.


## Clear the Plot quest availability bound — 2026-12-02

The one-time Home Quest reward of Wood Block ×1,000 and Mineral Sand ×500 is now bounded to the post-RV20 part of progression. The quest belongs to “Moonlight, Harvest, and Gathering,” which follows “The World Inside the RV”; that chapter's final milestone asks for RV20 with an Aniimo. Therefore this reward cannot fund RV2–20 gates. If claimed before RV21/RV22, it can offset raw inputs for those final processed-material requirements. In the baseline rate model, allocating the 1,000 Wood Blocks to RV21 and 500 Mineral Sand to RV22 saves approximately 24 minutes total; this does not change the rounded baseline because the reward remains excluded from the 114.60-day headline.

Sources:
- The World Inside the RV, final RV20 milestone and next chapter: https://aniimo.guide/en/quests/the-world-inside-the-rv
- Moonlight, Harvest, and Gathering: https://aniimo.guide/en/quests/moonlight-harvest-and-gathering
- Clear the Plot reward: https://aniimo.gamevault.in/en/quests/clear-the-plot-2/

Last updated: 2026-12-02.


## 26. Blazing Stove source-row reconciliation — 2026-12-02

Blazing Stove now provides a station-level localization of 10 of the 83 method-row difference between AniimoTools 468 and AniimoCamp 385. AniimoTools has 46 method rows (23 identities × Normal/Electric); AniimoPlay/Aniiland have 23 identities (21 current + 2 archived); AniimoCamp has 18 identities (16 current + 2 archived), missing five current formulas and their Electric variants. AniimoCamp also omits the RV22/Lv6 tier and lists power only to 75 rather than 90. The remaining 73 method rows remain unresolved.

- GitHub crosswalk: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/recipes/recipe-method-normalization-dependency-crosswalk.md
- Notion recipe hub: https://app.notion.com/p/429201aef33581559131c97dca56ed7b
- Dropbox crosswalk: https://www.dropbox.com/scl/fi/2aol06ychrk7wvlg2wqxa/Aniimo-Homeland-Recipe-Method-Normalization-Dependency-Crosswalk-2026-12-02.paper?dl=0

HPF-1A remains ACTIVE with 0/7 fully closed gates. This checkpoint advances row-level reconciliation but does not close the full inventory or dependency graph.

Last updated: 2026-12-02.


## 27. Bouncy Brew Keg source-row reconciliation — 2026-12-02

AniimoTools and AniimoPlay list 20 Bouncy Brew Keg identities through RV22/Level 6. AniimoCamp exposes 17 identities through Level 5, omitting Cocoa Sweet Cone, Red Sorghum Rice Drink and Sugar Core Sweet Cone; their Normal/Electric variants account for 6 method rows. Combined with Blazing Stove's 10, the 468-vs-385 source-row difference is now localized by 16 rows; 67 remain unresolved. AniimoCamp also lists power only to75 for both stations, versus90 in current six-level data.

- GitHub crosswalk: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/recipes/recipe-method-normalization-dependency-crosswalk.md
- Notion recipe hub: https://app.notion.com/p/429201aef33581559131c97dca56ed7b
- Dropbox crosswalk: https://www.dropbox.com/scl/fi/2aol06ychrk7wvlg2wqxa/Aniimo-Homeland-Recipe-Method-Normalization-Dependency-Crosswalk-2026-12-02.paper?dl=0

HPF-1A remains ACTIVE with 0/7 fully closed gates.

Last updated: 2026-12-02.


## 28. Phonolfactory Table source-row reconciliation — 2026-12-02

AniimoTools/AniimoPlay list 16 Phonolfactory Table recipes through RV22/Level 7; AniimoCamp exposes 13 identities through Level 6 and omits Coconut Milk Lotion, Gold Dust Sachet and Orange Flower Skin Balm. Their Normal/Electric variants account for 6 method rows. Combined with Blazing Stove (10) and Bouncy Brew Keg (6), the 468-vs-385 source-row gap is now localized by 22 rows; 61 remain unresolved. AniimoCamp's top power is 90 vs 105 in the seven-level current sources.

- GitHub crosswalk: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/recipes/recipe-method-normalization-dependency-crosswalk.md
- Notion recipe hub: https://app.notion.com/p/429201aef33581559131c97dca56ed7b
- Dropbox crosswalk: https://www.dropbox.com/scl/fi/2aol06ychrk7wvlg2wqxa/Aniimo-Homeland-Recipe-Method-Normalization-Dependency-Crosswalk-2026-12-02.paper?dl=0

HPF-1A remains ACTIVE with 0/7 fully closed gates.

Last updated: 2026-12-02.


## 29. Current recipe source-row reconciliation checkpoint — 2026-12-02

The current net method-row difference localized between AniimoTools (468) and AniimoCamp (385) is **26 of 83**, leaving **57 unresolved**. Station contributions:
- Blazing Stove 10
- Bouncy Brew Keg 6
- Pickling Jar 2
- Jukebox Dryer 4
- Joy Wheel Loom 2
- Tidewhisper Sandcastle 2

Do not add symmetric identity conflicts (Simmering Pot 4, Claw Game Cooker 4, Pickling Jar 6) to the net count. Phonolfactory Table's three Level 7 rows remain an uncounted capture ambiguity; Crafting Table's partial station text is also not counted without a complete source export.

Crosswalk: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/recipes/recipe-method-normalization-dependency-crosswalk.md
Notion: https://app.notion.com/p/429201aef33581559131c97dca56ed7b
Dropbox: https://www.dropbox.com/scl/fi/2aol06ychrk7wvlg2wqxa/Aniimo-Homeland-Recipe-Method-Normalization-Dependency-Crosswalk-2026-12-02.paper?dl=0

HPF-1A remains ACTIVE, 0/7 fully closed gates. Last updated: 2026-12-02.


## 30. Carousel Mill source-row reconciliation — 2026-12-02

AniimoTools/AniimoPlay list 14 Carousel Mill recipes through RV21/Lv7; AniimoCamp exposes 10 identities through Lv6 and omits Pearl Powder, Bright Silver Powder, Gold Dust and Sorghum Flour. Their Normal/Electric variants account for 8 method rows. Combined net localization is now 34 of 83, leaving49 unresolved. AniimoCamp's top power is90 vs105 in the seven-level current sources. Phonolfactory's three Level7 identities remain uncounted pending complete source export.

- GitHub crosswalk: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/recipes/recipe-method-normalization-dependency-crosswalk.md
- Notion recipe hub: https://app.notion.com/p/429201aef33581559131c97dca56ed7b
- Dropbox crosswalk: https://www.dropbox.com/scl/fi/2aol06ychrk7wvlg2wqxa/Aniimo-Homeland-Recipe-Method-Normalization-Dependency-Crosswalk-2026-12-02.paper?dl=0

HPF-1A remains ACTIVE, 0/7 fully closed gates.

Last updated: 2026-12-02.


## 31. Crafting Table source-row reconciliation — 2026-12-02

AniimoTools lists 32 current Crafting Table recipes and AniimoPlay lists 33 identities including archived Harvest Platter. The captured AniimoCamp section exposes 24 identities (23 current +1 archived), omitting nine current formulas: Magic Pumpkin Lantern, Memory Lantern, Glowfruit Lantern Set, Star Diamond, Pearl Face Cream, Quicksilver Springstone, Glitter Powder, Orange Flower Scented Mat and Premium Quicksilver Springstone. Their Normal/Electric variants account for18 method rows. Confirmed net localization is now52 of83, leaving31 unresolved. AniimoCamp top power120 vs135 in current nine-level data.

- GitHub crosswalk: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/recipes/recipe-method-normalization-dependency-crosswalk.md
- Notion recipe hub: https://app.notion.com/p/429201aef33581559131c97dca56ed7b
- Dropbox crosswalk: https://www.dropbox.com/scl/fi/2aol06ychrk7wvlg2wqxa/Aniimo-Homeland-Recipe-Method-Normalization-Dependency-Crosswalk-2026-12-02.paper?dl=0

HPF-1A remains ACTIVE, 0/7 fully closed gates.

Last updated: 2026-12-02.
