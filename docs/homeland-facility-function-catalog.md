# Homeland facility-by-facility function catalogue

As of 2026-12-02. The JSON catalogue at [data/homeland-facility-function-catalog.json](../data/homeland-facility-function-catalog.json) is the structured source of truth for facility profiles.

## Why the previous classification was insufficient

A category label such as “auxiliary” does not describe the operational role. The facilities have distinct mechanics: seed-based cultivation, tree growth, mining, water extraction, Aniimo-specific material gathering, cooking, milling, textile production, smelting, perfumery, item production, storage logistics, temperature/light control, electrical generation/distribution, and egg incubation. These roles impose different inputs, workers, environmental conditions, placement constraints and downstream dependencies.

## Corrected count interpretation

- **23 recipe-bearing families:** 9 Materials Production, 12 Materials Processing and 2 Item Production.
- **29 functional families** in the AniimoVerse grouping: 23 recipe-bearing + 5 Auxiliary Facilities + 1 Aniimo Facility.
- **30 named components in the source union:** the 23 recipe-bearing facilities plus Storage Unit, Heat Furnace, Cooling Unit, Sunlamp, Crackle Generator, Crackle Power Pole and Hatchinator.
- AniimoVerse includes Storage Unit and groups Generator + Power Pole as one functional power-network family.
- AniimoGuide and Daily Aniimo list Generator and Power Pole separately but omit Storage Unit from their displayed 29-name catalogues. Their totals match while membership differs. Therefore “29” is not a canonical list of 29 distinct named objects.

## Facility profiles

### Materials Production — 9

| Facility | Function / output examples | Work ability | Important dependency |
| --- | --- | --- | --- |
| Farmland | Seed-based crops, including seasonal crops | Grass, Water, Dark, Earth | Crop-specific stages; some formulas use Grass for the final stage instead of Dark; temperature/light gates apply |
| Woodland | Trees and plants; fruit, nuts, bark, rubber, timber and Wood Blocks | Grass, Water, Dark, Earth | Temperature/light gates; Wood Blocks feed Woodworking Bench |
| Mine | Rock, Clay, Shell, Copper Ore, Quartz Ore, Gem, Silver Ore | Earth | Rock/Clay/Shell feed Aniipod Maker; Mineral Sand is a separate Mine byproduct (also obtainable from Dirt Mounds) used by Chimney Kiln |
| Well | Water grades used by drink and food recipes | Water | Feeds brewing and cooking chains |
| Nimbus Bed | Wool from Nimbi; Petals from Iris at higher level | Leisure | Exact Aniimo family controls output |
| Tidewhisper Sandcastle | Sea Salt from Susuta; Pearl from Shelly at higher level | Leisure | Pearl has a Warm condition in the detailed facility source; environment interaction needs row-level validation |
| Dewy House | Aromathyst from Dewy/Fragrancier | Leisure | Aromathyst feeds Phonolfactory Table |
| Starfall Hammock | Star from Celestis/Stellarys | Leisure | Star has a Cool condition in the detailed facility source |
| Floral Windmill | Scales from Flutternym, Gracewing or Somniwing | Leisure | Scales need Sunlamp coverage and feed Crafting Table |

### Materials Processing — 12

| Facility | Function / output examples | Work ability | Important dependency |
| --- | --- | --- | --- |
| Crafting Table | Furniture, appearance items and crafted goods | Artisanship | Rose Freshener, including Premium, is Artisanship—not Perfumery |
| Blazing Stove | Fast cooking: rice balls, soups, cakes, candy, Jello | Fire | Recipe-specific farm/woodland and processed inputs |
| Claw Game Cooker | Bread, roasted foods, cookies and premium dishes | Fire | Premium Berry Chocolate Coconut Pudding is a high-value chain |
| Simmering Pot | Porridge, sauces, jams, sugars and spreads | Fire | Several outputs are intermediate ingredients |
| Chimney Kiln | Mineral Sand → Coarse-Sifted Ore → Sintered Ore Brick → Refined Ore → Microcrystalline Ore Plate | Fire | Required ore-material chain for RV upgrades above level 7; do not assign Earth just because input is ore |
| Bouncy Brew Keg | Tea, juice, milk and other drinks | Water | Uses water grades and farm/woodland inputs |
| Pickling Jar | Soy Sauce, pickles, vinegars, salted goods, wine and candied fruit | Dark | Sea Salt and produce inputs |
| Jukebox Dryer | Dried produce and materials | Dark | Drying is distinct from marinating |
| Carousel Mill | Flour, milled crops, tofu, powders, oils and intermediate ingredients | Wind | Feeds cooking, drink and crafting chains |
| Joy Wheel Loom | Thread, yarn, fabric and rope | Wind | Cotton, Wool and Palm Bark; fabric feeds Crafting Table |
| Phonolfactory Table | Incense, soap, perfume and lotion | Perfumery | Only Fragrancier and Dewy are listed as Perfumery workers |
| Woodworking Bench | Wood Blocks → Rough Lumber → Standard Planks → Laminated Beams → Densified Timber Components | Artisanship | Required timber-material chain for RV upgrades |

### Item Production — 2

| Facility | Function / output examples | Work ability | Important dependency |
| --- | --- | --- | --- |
| Aniipod Maker | Rock → Aniipod; Clay → Aniipod Pro; Shell → Aniipod Mega | Lightning | Mine inputs; supports catching |
| Dance Pad Polisher | Growth Bud, Growth Flower and Growth Fruit | Lightning | Spare crops; reported EXP grants are 1,000 / 5,000 / 25,000 |

### Auxiliary Facilities — 5 functional families

| Family | Function | Work ability | Important dependency |
| --- | --- | --- | --- |
| Storage Unit | Moves fully stacked facility output into Home storage | Hauling | Logistics endpoint; not a recipe producer |
| Heat Furnace | Local Scorching/Warm temperature support | Fire | Range-limited; target set on Details panel |
| Cooling Unit | Local Cool/Freeze temperature support | Ice | Range-limited; heat/cooling overlap can change the resulting band |
| Sunlamp | Artificial-light support | Light | AniimoVerse says one per Homeland; AniimoTools reports 1 at RV9, 2 at RV13, 3 at RV19 — current limit conflicts |
| Crackle Generator + Crackle Power Pole | Generator creates electricity; poles distribute it | Lightning on Generator only; no separate Pole worker identified | RV 12 + Power Module; grid/range and power availability; enables Electric Mode on 16 listed machines |

### Aniimo Facilities — 1

| Facility | Function | Work ability | Important dependency |
| --- | --- | --- | --- |
| Hatchinator | Incubates eggs on a real-time timer | None identified | RV 2; Incubation Reaction Module at RV 9 speeds Homeland incubation; Eggceleration weekends reportedly double speed; food does not help |

## Cross-system mechanics that affect optimization

1. **Formula-specific staffing:** the selected recipe's Ability Distribution is authoritative. Facility-level job labels are only a starting point. Farmland and Woodland have multiple stages; individual crop formulas can differ.
2. **Exact-form worker identity:** regional and Prismana forms can change ability coverage. A species-level worker assumption is unsafe.
3. **Personality:** the current staffing guide reports +20% work efficiency for a matching personality letter on 19 facility types. This is work efficiency, not a guaranteed item-yield increase. Fill required job coverage before optimizing personality.
4. **Food:** the staffing guide says an unfed worker contributes only 20% of normal workload. Worker food is a production condition.
5. **Electric Mode:** from RV 12 with the Power Module, 16 listed facilities can run on electricity/timers without an Aniimo assigned to the machine. The Generator still needs a Lightning worker; Power Poles extend distribution.
6. **Environmental placement:** Heat Furnace, Cooling Unit and Sunlamp only affect facilities inside displayed range. AniimoVerse says one Sunlamp per Homeland, while AniimoTools' newer in-game-checked page reports 1 at RV9, 2 at RV13 and 3 at RV19. Treat the limit as conflicting until checked in the current client. Use range overlays and verify both edges of each plot group.
7. **Storage:** Hauling transfers fully stacked output into Home storage. A capped output facility may be a logistics bottleneck rather than a production-speed bottleneck.
8. **Incubation is separate:** Hatchinator uses a real-time egg timer, not the worker workload system.

## Environmental count conflict retained

The November 14 AniimoVerse guide reports 26 gated formulas: 18 temperature-gated and 8 light-gated. Its summary text gives Heat Furnace 9, Cooling Unit 7 and Sunlamp 5 formulas, while its tables list 10, 8 and 8 distinct output names. AniimoCamp reports 25 environment-tagged recipe rows and distinguishes enforced requirements from other conditions. AniimoPocket reports graded speed penalties when climate is off-target; AniimoFrance documents specific overlap outcomes. These source models are not yet reconciled. Some outputs are produced by leisure facilities (for example Star and Gold-Speck Cap at Starfall Hammock; Pearl and Sweet Cone at Tidewhisper Sandcastle), not only by crop plots.

## Recipe count units remain separate

- AniimoTools: 254 headline recipe rows across 23 recipe-bearing stations; it reports 27 staffed stations total (the 23 recipe stations plus Crackle Generator, Heat Furnace, Cooling Unit and Sunlamp).
- AniimoGuide: 262 facility rows; its Farmland page lists 25 recipes.
- Aniimoplay: 262 facility rows; its Farmland page also lists 25 recipes.
- Metabot: 263 normalized facility recipe rows; its Farmland page lists 26, including Captain Spud. Metabot says a powered copy is merged into the same row with both times.
- AniimoCamp: 385 method-specific rows; its page shows normal and Electric versions separately for eligible recipes. The exact 122-row difference from Metabot still needs row-by-row reconciliation.
- Wikily: 201 unique recipe cards, with methods compared within each card.
- AniimoVerse: 783 headline formulas versus 640 in descriptive text.

The 262/263 difference remains a source-inclusion difference, not a proven summary arithmetic defect. Captain Spud is the strongest candidate for the one-row Farmland delta between Metabot and the 25-row AniimoGuide/Aniimoplay pages. AniimoTools adds another scope: 254 base rows, with lower counts at Farmland, Crafting Table, Claw Game Cooker, Simmering Pot, Blazing Stove and Pickling Jar. Its Farmland page lists 23 recipes but its level table shows raw plus notation (23+3 at max); do not interpret the plus component without source definition. Never sum or subtract these different units.

## Source register

- [AniimoVerse Homeland guide](https://www.aniimoverse.com/guides/homeland) — updated 2026-11-14; current facility families, outputs, environmental conditions, storage and power.
- [AniimoVerse staffing guide](https://www.aniimoverse.com/guides/homeland-staffing) — updated 2026-11-14; exact-form workers, facility abilities/stages, personality bonuses and Hauling.
- [Daily Aniimo facility index](https://dailyaniimo.com/homeland/facilities) — data snapshot 2026-10-09; facility list, unlocks and Electric Mode.
- [AniimoGuide facility catalogue](https://aniimoguide.com/homeland/facilities) — updated 2026-10-31; build 1.1.3846247.
- [Metabot facility catalogue](https://metabot.gg/en/aniimo/homeland/facilities) — updated 2026-11-05; build 1.0.3857679.
- Individual Daily Aniimo facility pages are linked in the JSON record for each facility; all facility-specific pages state game data as of 2026-10-09.


## Recipe-level staffing conflicts that block optimization

The facility-wide staffing guide and formula-level datasets do not fully agree:

AniimoTools' current in-game-checked station pages confirm Grass/Water/Earth/Dark for Farmland and Woodland; Water for Well and Bouncy Brew Keg; and Perfumery for Phonolfactory Table. Metabot's recipe job column omits Water/Perfumery on these rows, so its dashes are incomplete extraction fields, not evidence that no worker is required.

Metabot's 215 job memberships reconcile only its populated fields: 263 rows = 211 rows with at least one job value + 52 dash rows; 215 memberships = 211 job-bearing rows +4 extra memberships from multi-job Farmland recipes. The 52 dash rows are Farmland 5, Woodland 1, Well 10, Bouncy Brew Keg 20 and Phonolfactory Table 16. This is not a complete game staffing count. The exact Ability Distribution for each formula still needs row-by-row mapping and current-client validation.

## Further facility-specific details added

- Starfall Hammock has two outputs: Star from Celestis and Gold-Speck Cap from Coinwisp. Their reported climate conditions differ (Cool versus Warm).
- Tidewhisper Sandcastle has Sea Salt from Susuta, Pearl from Shelly, and Sweet Cone from Sugarfish; Pearl is reported Warm and Sweet Cone Cold. Quick recipes are separate unlock rows.
- Nimbus Bed, Dewy House and Floral Windmill also have quick output formulas tied to specific Aniimo species and Resource Detector upgrades.
- Mine's seven recipe outputs are Rock, Clay, Shell, Copper Ore, Quartz Ore, Gem and Silver Ore; Mineral Sand is a secondary output/byproduct of every Mine recipe and is also obtainable from Dirt Mounds. Well has five output types, including Snowmelt Cold Spring.

## Climate and power mechanics: source-specific evidence

- AniimoPocket reports 9×9 climate areas for Heat Furnace/Cooling Unit/Sunlamp, an 11×11 Generator area and 7×7 Power Pole area. Any part of a field or machine footprint inside the area counts. A hot/cold overlap applies the cold setting over the hot setting; one linked generator group is a separate grid, and connected facilities share power.
- AniimoFrance reports overlap outcomes: Scorching + Cool produces Warm; Warm + Freezing produces Cool; Scorching + Freezing produces no climate.
- AniimoPocket reports one climate step off target at 80% speed, two steps at 50%, further away at 20%; some light-gated recipes can stop without light. AniimoVerse says out-of-band temperature formulas stall. AniimoCamp distinguishes enforced from non-enforced requirements.
- MOANIIMO's November 12 power guide reports generator outputs of 600/800/1000/1200/1500 W by level, processing draw of facility level ×15 W, and Mine/Well/Aniipod Maker/Dance Pad Polisher draw of level ×30 W. AniimoPocket provides the grid geometry and says disconnected linked generator groups are separate grids. These are community measurements/rules and remain provisional pending client verification.


## E-mode specifics added from the November 12 guide

At RV 12, the Power Module unlocks E-mode. The 16 eligible facilities are Mine, Well, Carousel Mill, Crafting Table, Jukebox Dryer, Claw Game Cooker, Joy Wheel Loom, Phonolfactory Table, Bouncy Brew Keg, Simmering Pot, Blazing Stove, Woodworking Bench, Chimney Kiln, Pickling Jar, Aniipod Maker and Dance Pad Polisher. Farmland, Woodland, leisure stations, Hatchinator, Heat Furnace, Cooling Unit and Sunlamp are excluded.

A Generator requires one Lightning worker. Full output at generator levels 1–5 requires Lightning levels 1, 2, 3, 3 and 3. Power Poles extend the grid; the individual Pole requirement remains source-dependent, with no separate worker identified in the individual guide. E-mode machines still require Hauling to move completed output.

Source: [MOANIIMO E-mode guide](https://aniimo.kr/en/systems/camper-home-electric-mode-guide) (updated 2026-11-12); [AniimoPocket Home builder](https://www.aniimopocket.com/homeland/builder/).


## Mineral Sand dependency resolved

Mineral Sand is not an eighth Mine recipe. Its [Metabot item record](https://metabot.gg/en/aniimo/items/mineral-sand) describes it as a byproduct produced by Mines in the Home and also obtainable from Dirt Mounds in the world. It is the input to Chimney Kiln's first recipe, Coarse-Sifted Ore. The Mine therefore has seven recipe outputs plus a separate byproduct stream.

## Additional formula-job omissions

Metabot's individual facility pages show dashes in the job column for all 16 Phonolfactory Table recipes, all 10 Well recipes and all 20 Bouncy Brew Keg recipes. AniimoTools' current in-game-checked pages confirm Perfumery for Phonolfactory and Water for Well/Bouncy, so Metabot's dashes are incomplete fields. The exact per-recipe ability-stage requirements still need row-level comparison across AniimoTools, AniimoCamp and current client panels.


## Exact reconciliation of the 215 job memberships

Metabot's 263 recipe rows and its 215 displayed job memberships can now be reconciled at the extraction-row level:

- 263 recipe rows = 211 rows with at least one job value + 52 rows with a dash in the job field.
- 215 job memberships = 211 job-bearing rows + 4 additional memberships from multi-job recipes.
- The 4 extra memberships are on Farmland Wheat (Grass + Dark), Captain Spud (Earth + Grass + Dark) and Quick Wheat (Grass + Dark).
- The 52 dash rows are Farmland 5, Woodland 1, Well 10, Bouncy Brew Keg 20 and Phonolfactory Table 16.

Therefore, 263 − 215 = 48 is not a missing-recipe deficit; it is 52 dash rows offset by 4 extra memberships. A dash is a source-field state, not proof that the in-game recipe requires no worker. AniimoTools' current in-game-checked station pages confirm Water/Perfumery and four work types for Farmland/Woodland that Metabot omits. The 215 total is only Metabot's populated field count, not complete game staffing coverage.


## Current in-game station census — AniimoTools, checked 2026-11-27

[AniimoTools Home stations](https://aniimotools.dev/systems/homeland/stations/) reports 27 stations that take Aniimo: 23 recipe-bearing stations plus four staffed support stations (Crackle Generator, Heat Furnace, Cooling Unit and Sunlamp). It does not include Storage Unit, Crackle Power Pole or Hatchinator in that 27-station count. This is a staffing-scope count, not the 29 functional-family count or 30 named-component union.

Its 23 recipe-bearing station pages sum to 254 base recipe rows. Per-facility counts are stored as `aniimotools_recipe_rows` in the JSON catalogue. Compared with Metabot's 263, AniimoTools is nine lower: Farmland −3, Crafting Table −1, Claw Game Cooker −1, Simmering Pot −1, Blazing Stove −2 and Pickling Jar −1. Its individual level tables use plus notation; preserve that raw notation instead of assuming the headline count is exhaustive.

The AniimoTools work-type and personality matrix confirms:
- Farmland/Woodland: Grass, Water, Earth and Dark (all recommended Lv.1).
- Well/Bouncy Brew Keg: Water; Phonolfactory Table: Perfumery.
- Other recipe stations: Mine Earth; Leisure stations Leisure; Carousel/Joy Wind; Crafting/Woodworking Artisanship; cooking/smelting Fire; drying/pickling Dark; Aniipod/Dance Pad Lightning.
- The four staffed auxiliary stations are Generator (Lightning), Heat Furnace (Fire), Cooling Unit (Ice) and Sunlamp (Light).
- The same source confirms the 19 personality bonuses already mapped.

## Farmland and Woodland details from current station pages

Farmland (RV1–21, 8 levels) has output storage 5/10/15/20/25/30/35/40 and 23 listed recipe rows; its max-level table shows raw notation 23+3. It recommends level-1 workers and reports workload 60/90/120/150 per minute at Aniimo levels 1–4; an empty food bowl multiplies work by 0.2. Its recipe-level work requirements vary: some recipes use Grass/Water/Dark, some add Earth, and some do not require Dark. Environmental examples include Rose/Strawberry Cold −1 at 80% without cooling, Cranberry Cold −2 at 50%, Sugarcane/Agave Warmth +2 at 50%, and mandatory Sunlamp for Lavender/Grapes/Sorghum and listed seasonal formulas.

Woodland (RV2–18, 6 levels) has output storage 8/12/16/20/24/28. Its 17 recipe rows produce Wood Block as a byproduct, with quantity varying by recipe. Its recipe rows use combinations of Grass/Water/Earth/Dark; it is not simply a Dark-only timber station. Environment examples include Warm/Cold modifiers and Walnut's mandatory Sunlamp condition.

Source pages: [Farmland](https://aniimotools.dev/systems/homeland/stations/farmland/) and [Woodland](https://aniimotools.dev/systems/homeland/stations/woodland/), both published 2026-11-28 and checked in-game 2026-11-27.


## Mine and Woodland quantitative production data

The current AniimoTools Mine page (checked in-game 2026-11-27) gives seven levels unlocked at RV3/6/9/12/15/18/21. Primary outputs by level are Rock×6, Clay×10, Shell×6, Copper Ore×5, Quartz Ore×4, Gem×2 and Silver Ore×2. Mineral Sand is a secondary output at 3/16/32/56/86/122/165 per level respectively; it is not an eighth recipe. Output storage is 120 at level 1 and 200 at levels 2–7. Work amounts are 900/2250/2250/2700/2700/2700/2700, with Earth requirements 1/2/2/3/3/3/3. E-mode power draw is 30/60/90/120/150/180/210 W. The source lists Playful personality (+20% work efficiency).

The Woodland page confirms Wood Block as a secondary output alongside each tree/plant output. It has six levels, RV unlocks 2/4/7/11/14/18, and output storage 8/12/16/20/24/28. Wood Block quantities vary by recipe and level; do not treat Wood Block as a separate recipe row.

The same AniimoTools source gives worker rates by required ability level (work units/minute for Aniimo levels 1–4):
- Required Lv.1: 60 / 90 / 120 / 150
- Required Lv.2: 45 / 75 / 105 / 135
- Required Lv.3: 30 / 60 / 90 / 120
- Empty food bowl: 20% of normal work.
- Player assistance adds 120 work units/minute on most steps; this is not assumed universal and does not apply to fixed E-mode timers without evidence.

Sources: [Mine](https://aniimotools.dev/systems/homeland/stations/mine/), [Woodland](https://aniimotools.dev/systems/homeland/stations/woodland/), and [AniimoTools station index](https://aniimotools.dev/systems/homeland/stations/).


### Work-rate exception retained

AniimoTools' Phonolfactory Table and Bouncy Brew Keg pages show different work-rate values from the general Mine/Well progression for required ability levels 2 and 3. Both pages report Lv.2 requirement 45/60/180/240 and Lv.3 requirement 30/45/60/180 (Aniimo worker levels 1–4), while the general progression is 45/75/105/135 and 30/60/90/120. This is a source-internal discrepancy. Preserve the station-specific values, but do not use them in optimization until checked in-game.


## Staffed support facilities and the storage-scope conflict

AniimoTools' current station pages confirm four staffed support facilities beyond the 23 recipe-bearing stations:

- **Crackle Generator:** 5 levels, Power Module levels 1–5, outputs 600/800/1000/1200/1500 W. Requires a Lightning Aniimo (Lv.1–3); 24 current forms carry Lightning. Placement limits: 1 at RV12, 2 at RV15, 3 at RV18. Each Generator is staffed; Power Pole is distribution, not a separate staffed station.
- **Heat Furnace:** one level, RV7, Fire Lv.1 required, 25 Fire forms; covers 9×9 and gives its climate only while a worker is assigned. Placement limits 1 at RV7, 2 at RV12, 3 at RV17.
- **Cooling Unit:** one level, RV7, Ice Lv.1–2 required, 30 Ice forms; covers 9×9 and is active only while staffed. Placement limits 1 at RV7, 2 at RV13, 3 at RV17.
- **Sunlamp:** one level, RV9, Light Lv.1 required, 11 Light forms; covers 9×9 and is active only while staffed. Placement limits 1 at RV9, 2 at RV13, 3 at RV19.

AniimoTools' 27 staffed-station count is exactly 23 recipe stations plus these four support stations. It excludes Storage Unit, Power Pole and Hatchinator. AniimoVerse separately associates Storage Unit with Hauling, so the Storage Unit/Hauling relationship remains a source-scope question: determine whether Hauling is a station assignment or a global transport role. Hatchinator is module-driven rather than a staffed station. Power Pole distributes Generator power and is not separately staffed in the current station index.

AniimoTools reports current work-type pool sizes for some abilities: Water 50, Wind 47, Artisanship 47, Dark 46, Fire 25, Lightning 24, Perfumery 2, Ice 30 and Light 11. Do not infer counts for Grass, Earth or Leisure where the page did not state one.

Sources: [Crackle Generator](https://aniimotools.dev/systems/homeland/stations/crackle-generator/), [Heat Furnace](https://aniimotools.dev/systems/homeland/stations/heat-furnace/), [Cooling Unit](https://aniimotools.dev/systems/homeland/stations/cooling-unit/), [Sunlamp](https://aniimotools.dev/systems/homeland/stations/sunlamp/).


## Full staffed-station census from AniimoTools (checked 2026-11-27)

The following is the source's 27-station staffing scope, not the 29-family functional scope. Recipe counts are the AniimoTools station overview headline counts (254 total across the 23 recipe-bearing stations). Personality is a +20% bonus where listed.

| Station | Recipe rows | Levels | RV unlock range | Work type / recommended level | Personality |
|---|---:|---:|---|---|---|
| Farmland | 23 | 8 | RV1–21 | Grass/Water/Earth/Dark Lv.1 | — |
| Woodland | 17 | 6 | RV2–18 | Grass/Water/Earth/Dark Lv.1 | — |
| Mine | 7 | 7 | RV3–21 | Earth Lv.1–3 | Playful |
| Nimbus Bed | 3 | 3 | RV10–16 | Leisure Lv.2–3 | Judicious |
| Dewy House | 2 | 2 | RV6–11 | Leisure Lv.2–3 | Instinctive |
| Starfall Hammock | 2 | 2 | RV12–21 | Leisure Lv.3 | Faithful |
| Tidewhisper Sandcastle | 5 | 5 | RV5–22 | Leisure Lv.1–3 | Judicious |
| Floral Windmill | 2 | 1 | RV18 | Leisure Lv.3 | Nimble |
| Well | 10 | 6 | RV4–21 | Water Lv.1–3 | Faithful |
| Carousel Mill | 14 | 7 | RV2–21 | Wind Lv.1–3 | Tenacious |
| Crafting Table | 32 | 9 | RV3–22 | Artisanship Lv.1–3 | Judicious |
| Jukebox Dryer | 14 | 8 | RV4–21 | Dark Lv.1–3 | Nimble |
| Claw Game Cooker | 16 | 7 | RV4–19 | Fire Lv.1–3 | Practical |
| Joy Wheel Loom | 7 | 5 | RV7–21 | Wind Lv.2–3 | Faithful |
| Phonolfactory Table | 16 | 7 | RV6–22 | Perfumery Lv.2–3 | Instinctive |
| Bouncy Brew Keg | 20 | 6 | RV6–22 | Water Lv.2–3 | Energetic |
| Simmering Pot | 17 | 7 | RV5–21 | Fire Lv.1–3 | Tenacious |
| Blazing Stove | 21 | 6 | RV8–22 | Fire Lv.2–3 | Nimble |
| Woodworking Bench | 4 | 4 | RV6–18 | Artisanship Lv.2–3 | Energetic |
| Chimney Kiln | 4 | 4 | RV6–18 | Fire Lv.2–3 | Practical |
| Pickling Jar | 12 | 6 | RV8–21 | Dark Lv.2–3 | Playful |
| Aniipod Maker | 3 | 3 | RV3–9 | Lightning Lv.1–3 | — |
| Dance Pad Polisher | 3 | 3 | RV2–7 | Lightning Lv.1–3 | — |
| Crackle Generator | — | 5 | Power Module Lv.1–5 | Lightning Lv.1–3 | — |
| Heat Furnace | — | 1 | RV7 | Fire Lv.1 required | — |
| Cooling Unit | — | 1 | RV7 | Ice Lv.1–2 required | — |
| Sunlamp | — | 1 | RV9 | Light Lv.1 required | — |

The 27-station count excludes Storage Unit, Crackle Power Pole and Hatchinator. Storage Unit/Hauling remains a separate scope question. AniimoTools is an unofficial fan resource that labels these pages “In the game” and records the check date; it is strong recent secondary evidence, not an official source.


### Sunlamp placement limit conflict

AniimoVerse's 2026-11-14 guide says one Sunlamp per Homeland. AniimoTools' page checked in-game 2026-11-27 reports placement limits of 1 at RV9, 2 at RV13 and 3 at RV19. The newer source is more recent, but the current client must settle the conflict; do not hard-code a one-lamp cap.


## Production outputs versus environmental support — clarified 2026-12-02

The three climate/light stations are **not product-producing facilities**. Heat Furnace, Cooling Unit and Sunlamp have no recipe outputs, no harvest outputs and no saleable-item production. They are staffed environmental-support stations whose job is to create the local condition required by selected production formulas.

| Support station | Environmental function | Worker requirement | Output items |
| --- | --- | --- | --- |
| Heat Furnace | Warm / Scorching temperature | Fire Lv.1 | None |
| Cooling Unit | Cool / Freeze temperature | Ice Lv.1–2 | None |
| Sunlamp | Artificial light | Light Lv.1 | None |

AniimoTools' current station pages report 9×9 coverage and that each station is active only while its required worker is assigned. The placement cap for Sunlamp remains conflicting: AniimoTools reports 1 at RV9, 2 at RV13 and 3 at RV19; AniimoVerse reports one per Homeland. Keep both values until checked in the current client.

### What “100% efficiency” means for Farmland and Woodland

Farmland and Woodland must be treated as formula-specific environmental production systems. The correct condition is the one listed for the selected crop/tree output; there is no single temperature or light setting that makes every plot optimal. Some formulas require Warm/Scorching, others Cool/Freeze, and some require Sunlamp light. Some formulas have no environmental requirement. If a required condition is missing, reported speed penalties or a hard stop may apply depending on the formula. The support station changes the local condition; it does not perform planting, watering, harvesting, collecting, logging or reclaiming.

The 100% target therefore means: **all environmental conditions required by that specific formula are satisfied within effective support coverage**. It does not mean every plot should be heated, cooled and illuminated simultaneously, and it does not imply an increase to item yield beyond the formula's stated output.

### Production facility baseline and output-catalogue boundary

The 23 recipe-bearing facilities remain grouped by actual role: 9 raw/Aniimo-material production, 12 materials processing and 2 item-production facilities. Their current known output names are recorded in the structured JSON under production_outputs. The lists are a baseline of named outputs, not yet a certified exhaustive recipe export: Quick/Electric variants, all input quantities, batch yields, unlock levels and per-recipe worker stages still require row-level reconciliation. Do not treat a count of output names as a recipe count.

The other named components have distinct non-production roles: Storage Unit transfers completed stacks (Hauling); Crackle Generator creates power and Power Poles distribute it; Hatchinator incubates eggs. These components also have no recipe-product outputs.

**Sources checked:** [AniimoTools crops and facilities](https://aniimotools.dev/systems/homeland/crops-and-facilities/) (facility list, current plot outputs, environmental station section and station placement); [AniimoTools Heat Furnace](https://aniimotools.dev/systems/homeland/stations/heat-furnace/); [Cooling Unit](https://aniimotools.dev/systems/homeland/stations/cooling-unit/); [Sunlamp](https://aniimotools.dev/systems/homeland/stations/sunlamp/); [AniimoVerse Homeland guide](https://www.aniimoverse.com/guides/homeland) (facility environmental mechanics); [AniimoVerse staffing guide](https://www.aniimoverse.com/guides/homeland-staffing) (support-station work abilities). Evidence remains provisional pending current-client checks of condition thresholds, coverage edges and Sunlamp placement limit.


## Recipe unlocks are separate from facility unlocks — 2026-12-02

A facility becoming placeable at an RV does not unlock all recipes in it. Recipe progression has at least three independent gates:

1. **Facility construction RV** — when the building can first be placed.
2. **Facility level / recipe level** — each recipe is listed at a required facility level; the facility level-to-RV crosswalk determines when that level can be reached.
3. **RV module gate** — Quick and Premium variants may require Ecological, Resource Detector, Kitchen or Crafting Module tiers. E-mode separately requires RV12 plus Power Module and a functioning grid.

The phrase “Bought at level” on facility pages refers to the cumulative Home Coin price to buy that facility at that level; it is not evidence that each recipe is bought individually. Current source tables describe recipes unlocking through facility levels and RV modules. No general recipe shop-purchase mechanism has been established yet.

### Examples showing why the distinction matters

| Recipe | Facility level | Facility level RV | Additional gate | Effective minimum RV |
| --- | ---: | ---: | --- | ---: |
| Quick Wheat | Farmland Lv.2 | RV2 | Ecological Module tier 1 | RV3 |
| Quick Potato | Farmland Lv.4 | RV7 | Ecological Module tier 3 | RV8 |
| Quick Bamboo | Woodland Lv.3 | RV7 | Ecological Module tier 2 | RV7 |
| Quick Lemon | Woodland Lv.4 | RV11 | Ecological Module tier 4 | RV11 |
| Quick Rice | Farmland Lv.6 | RV12 | Ecological Module tier 5 | RV12 |
| Quick Strawberry | Farmland Lv.7 | RV16 | Ecological Module tier 7 | RV17 |
| Quick Agave | Farmland Lv.8 | RV21 | Ecological Module tier 9 | RV21 |
| Aniipod Mega | Aniipod Maker Lv.3 | RV9 | None recorded | RV9 |
| Growth Fruit | Dance Pad Polisher Lv.3 | RV7 | None recorded | RV7 |
| Premium Mixed Perfume | Phonolfactory Table Lv.7 | RV22 | Crafting Module tier 7 at RV19 | RV22 |

### RV module recipe gates

- **Ecological Module:** Quick Wheat RV3; Quick Bamboo RV7; Quick Potato RV8; Quick Lemon RV11; Quick Rice RV12; Quick Maple Syrup RV14; Quick Strawberry RV17; Quick Coconut RV18; Quick Agave RV21.
- **Resource Detector:** Quick Well Water RV5; Quick Sea Salt RV8; Quick Aromathyst RV11; Quick Fresh Water RV12; Quick Wool RV13; Quick Deep Rock Spring Water RV15; Quick Natural Mineral Spring RV17; Quick Scales RV19; Quick Pearl RV20; Quick Snowmelt Cold Spring RV22.
- **Kitchen Module:** Premium Bread RV4; Premium Potato Soup RV8; Premium Sweet Rice Wine RV10; Premium Salted Lemon RV13; Premium Jello RV16; Premium Berry Chocolate Coconut Pudding RV19.
- **Crafting Module:** Premium River-Washed Stones RV5; Premium Rose Freshener RV7; Advanced Lemon Incense RV10; Premium Wind Chime RV12; Premium Soap RV17; Premium Gemstone Dust RV18; Premium Mixed Perfume RV19 (but Phonolfactory Table Lv.7 pushes effective RV to 22); Premium Quicksilver Springstone RV22.
- **Power Module:** E-mode opens at RV12; individual recipes still need the correct facility level and a supported Electric method.

The full 23-facility level-to-RV crosswalk and initial recipe gate examples are in `data/homeland-recipe-unlock-progression.json`. It is a structured starting point, not yet the full 263-row normalized recipe dataset.

Sources: [AniimoGuide facilities and individual pages](https://aniimoguide.com/homeland/facilities) (build 1.1.3846247, checked 2026-11-23); [Beskor RV module progression](https://aniimo.gg/homeland/rv/); [Metabot facility recipe table](https://metabot.gg/en/aniimo/homeland/facilities) (263 facility rows, build 1.0.3857679); [Wikily crafting](https://wikily.gg/aniimo/homeland-crafting) (201 unique cards; E-mode and Quick method comparisons).
