# Aniimo Homeland Recipe Method Normalization & Dependency Crosswalk — 2026-12-02

Last updated: 2026-12-02
Evidence cutoff: public source snapshots checked 2026-12-02
Status: normalization framework and first-pass source crosswalk; not a complete 468-row transcription and not live-client verification.

**Current source-row gap checkpoint (2026-12-02):** The station-by-station comparison now localizes **83 of the 83** AniimoTools-vs-AniimoCamp net method/recipe-row differences; **0 remain unassigned**. Contributions: Blazing Stove (10), Bouncy Brew Keg (8), Simmering Pot (8), Pickling Jar (4), Jukebox Dryer (4), Joy Wheel Loom (2), Tidewhisper Sandcastle (2), Carousel Mill (8), Starfall Hammock (1 visible station-section row), Crafting Table (18), Well (4), Farmland (4), Mine (2), Claw Game Cooker (2) and Phonolfactory Table (6). Phonolfactory's three Level7 formulas × Normal/Electric are confirmed Camp-visible capture gaps. Symmetric identity conflicts remain separate from the net total: Simmering Pot 4 rows, Pickling Jar 6 rows and Claw Game Cooker 4 rows.

## 1. Scope and source-count reconciliation

AniimoTools Home Recipes is the current row-level baseline selected for the first normalization pass: 468 displayed recipe/method rows across 23 stations, updated 20 November 2026. Its page separately labels 24 Quick recipes, 14 family-only recipes and 31 recipes with climate requirements. Those are overlapping attributes, not additive categories.

Other public counts remain distinct:
- AniimoVerse Homeland database: current page headline 783 production formulas; explanatory paragraph 640. This is an internal page conflict, not a verified total.
- AniimoVerse earlier 615 count: historical navigation snapshot; superseded by the current page observation but retained historically.
- Metabot: 263 facility recipes plus 39 hand-crafting recipes.
- AniimoFR: 240 recipe index entries.
- AniimoHomeland calculator: 208 source outputs in its current page description, with six upstream unverified rows.
- Wikily: 201 recipes across 29 facilities, with work and Electric modes compared as methods.

These are different catalogue scopes, row definitions and snapshots. Do not add them or average them. AniimoTools' 468 is the working normalization baseline because it exposes output, consumed inputs, workload or real-time timer, station tier, Quick and Electric alternatives, family and environment flags. It is still a fan-maintained dataset and is not proof of current client state.

## 2. Canonical identity model

Use three linked entities rather than one overloaded row:

### A. Output item
One canonical item identity with aliases, item type, base sale value, stack/storage behavior, acquisition routes and evidence status.

### B. Recipe formula
One unique production transformation. Canonical key:
`facility | output_item_id | formula_variant | unlock_gate | input_signature`
Fields:
- recipe_id and source_row_id
- canonical output item and quantity
- facility family, facility level/tier and earliest RV gate
- formula variant: base, Quick, Premium, seasonal, family-only, note-gated, module-gated
- each input item ID and quantity; distinguish consumed ingredients from catalyst/unconsumed requirement
- byproducts and quantities
- workload units OR real-time timer (never coerce one into the other)
- required Home Ability, recommended level and operation class
- environmental gate: light, warm/hot, cool/cold, or none; mark enforced vs speed penalty
- family restriction and eligible Aniimo families
- Recipe Note / Formula Note, module and quest/event gate
- season start/end and archive status
- source, source update date/build, evidence grade, last verified date

### C. Execution method
One formula may have multiple execution methods. Keep work-staffed and Electric as separate method rows linked to the same recipe_id. Store method-specific time, power draw, worker requirement, player-assistance applicability and output equivalence. Do not count Electric as a second unique output or formula unless the source explicitly changes inputs/yield.

## 3. Method and attribute rules

- Quick/Premium variants are distinct formula records when inputs, output yield, workload, tier or unlock conditions differ.
- Electric is an execution alternative for a supported formula; it retains the same inputs and output in the examples inspected.
- Seasonal formulas remain searchable after the event but must be marked unavailable/archived when their event window closes.
- Recipe Notes and Formula Notes are unlock dependencies, not per-batch ingredients.
- Family-only production is a hard eligibility gate; a matching elemental ability alone does not qualify.
- Environmental conditions must be split into enforced requirements versus rate penalties. The current AniimoTools page lists 31 environment-affected recipe rows: 9 light, 12 warm and 10 cool. This differs from the older 26-formula count in the earlier AniimoVerse guide snapshot. Preserve both with source dates; do not overwrite the older observation.
- AniimoTools identifies 14 family-only recipes and 24 Quick recipes. These attributes overlap with station and climate categories; they are not unique additions to the 468 total.

## 4. Verified source-row examples for schema testing

| Facility | Output / variant | Inputs | Work or timer | Tier | Distinguishing attributes |
| --- | --- | --- | --- | --- | --- |
| Dewy House | Aromathyst ×4 | none | 2,250 work | T1 | Dewy family; Fragrancier |
| Dewy House | Quick Aromathyst | none | 2,700 work | T2 | Dewy family; Quick |
| Tidewhisper Sandcastle | Sea Salt ×10 | none | 1,800 work | T1 | Susuta family |
| Tidewhisper Sandcastle | Quick Sea Salt | none | 2,250 work | T2 | Susuta family; Quick |
| Woodland | Willow Wood ×5 | Willow Seed ×1 | 11 min real time | T1 | timed growth |
| Woodland | Bamboo ×10 | Emerald Bamboo Seed ×1 | 40 min real time | T2 | timed growth |
| Aniipod Maker | Aniipod | Rock ×12 | 1,800 work | T1 | Lightning; E-mode alternative |
| Aniipod Maker | Aniipod — Electric | Rock ×12 | 30 min real time | T1 | execution method of same recipe |
| Mine | Rock ×6 | none | 900 work | T1 | Earth; E-mode alternative |
| Claw Game Cooker | Rose Shortbread | Rose Concentrate ×1 + Wheatmeal ×1 | 203 work | T3 | Recipe Note: Rose Griddle Cakes |
| Claw Game Cooker | Sea Salt Roasted Pumpkin | Magic Pumpkin ×8 + Sea Salt ×23 | 135 work | T1 | seasonal Formula Note; event-limited |
| Chimney Kiln | Coarse-Sifted Ore | Mineral Sand ×8 | 34 work | T1 | Fire; Electric alternative |

These examples are a schema-validation sample, not a claim that all 468 rows have been transcribed. The full source table must be imported and reconciled row-by-row before the normalized catalogue can be marked complete.

## 5. Workload, growth and execution timing

Store these clocks independently:
1. planting/preparation
2. real-time crop/tree growth
3. staffed work stage
4. Electric fixed timer
5. environment wait/penalty
6. queue or full-stock idle
7. hauling to warehouse
8. downstream processing and final collection/sale

For a staffed work stage:
`elapsed minutes = remaining work units / effective worker work units per minute`
Use the rate table for the specific operation class. AniimoTools reports different curves for processing versus field/mine/well/leisure/Aniipod. Do not apply processing rates to gathering stations. Matching personality (+20%) and empty-bowl (×0.2) effects are source-reported modifiers pending controlled client validation. Energizing Work Meal and Plant Growth Tonic apply to different categories of work/timed formula and must not be conflated.

Electric mode:
- Use the fixed timer and facility-level draw from the station page.
- Model shared generator capacity and the grid's maximum rate separately from the base timer.
- Keep the worker free-time benefit separate from total throughput; hauling remains required.
- Compare Electric against the best eligible staffed worker, not against a level-matched worker by default.

## 6. Dependency graph and economics

Represent each formula as directed edges from input items to output items. Each intermediate output can have multiple upstream recipes and multiple downstream consumers. The planner must:
- pool shared stock once across all target products
- round batches up to whole runs
- subtract owned stock once, not once per branch
- preserve alternative formulas rather than selecting one globally without context
- identify bottleneck stations, family-only workers, climate utilities, power, storage and hauling
- include first-batch lead time as well as steady-state rate

For each batch:
`raw opportunity cost = sum(input quantity × best alternative value per input)`
`net value added = output sale value + saleable byproducts − raw opportunity cost − explicit costs`
`net Home Coins/hour = net value added / complete elapsed cycle hours`

Do not call gross output revenue profit. If input price, output price, byproduct value, workload conversion, cycle time, stock cap or hauling rate is missing, mark the calculation incomplete rather than substituting zero.

## 7. Current conflicts and validation queue

| Issue | Current evidence | Required resolution |
| --- | --- | --- |
| Total formula count | AniimoTools 468; AniimoVerse headline 783 vs detail 640; Metabot 263+39; AniimoFR 240; calculator 208; Wikily 201 | Export/compare actual rows and definitions |
| Environment count | AniimoTools 31 (9 light, 12 warm, 10 cool); older AniimoVerse guide 26 | Compare row lists and test current client |
| Worker rates | AniimoTools operation-specific tables; Aniimo Play alternative rate model in existing Notion record | Timed client tests at worker levels 1–4 for representative operations |
| E-mode | Fixed timers and facility draw listed by station | Measure timer, grid load, interruptions and worker availability |
| Rain and growth | Official 26 Nov patch says rain waters crops; crop timer models differ | Matched rain/dry timed cycles, same crop and plot conditions |
| Stock/Hauling | Station caps and transfer can throttle output | Measure full-stock pause, haul distance and worker assignment |
| Recipe notes | Some notes exchange purchases, others quest/event unlocks | Verify exact note, price, ownership persistence and formula availability |

Priority order: (P0) row-level source import and source crosswalk; (P0) representative worker-rate and rain tests; (P0) output/byproduct and storage/hauling measurements; (P1) E-mode power/throughput comparison; (P1) note/module/season gate reconciliation; (P2) full net Coin/hour ranking.

## 8. Sources

- AniimoTools Home Recipes, updated 20 November 2026: https://aniimotools.dev/systems/recipes/
- AniimoVerse Homeland database, checked 2 December 2026: https://www.aniimoverse.com/homeland
- Metabot Homeland facilities: https://metabot.gg/en/aniimo/homeland/facilities
- AniimoHomeland recipe calculator: https://aniimohomeland.com/recipes/
- Wikily Homeland crafting: https://wikily.gg/aniimo/homeland-crafting
- AniimoFR recipe index: https://aniimofrance.com/en/homeland/recettes/
- Official 26 November update: https://aniimo.com/newslist/detail/100312

Evidence status: source-reported third-party data and calculated schema rules. No live-client verification is claimed.


## Source-baseline amendment — 2026-12-02

The 468-row AniimoTools baseline in the original first-pass section is no longer a sole baseline. Aniimo Camp currently lists 385 rows across the same 23 production stations. AniimoTools separately reports 14 family-only, 31 environment, 42 timed and 34 meal-accelerated worked rows; Aniimo Camp reports 11 species-only, 25 environment, 38 timed and 25 meal-accelerated worked rows. AniimoVerse headline/detail remain 783/640. The 83-row AniimoTools/Aniimo Camp gap and the overlapping category differences remain unexplained pending row-level comparison. Retain the original 468 snapshot as source A, add 385 as source B, and do not treat either as the deduplicated unique formula total. The source reconciliation record is authoritative for current comparisons: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/hpf-1-source-reconciliation-first-dependency-cluster.md

Last updated: 2026-12-02.


## Source inventory expansion and count-scope correction — 2026-12-02

A fresh source pass found additional catalogue definitions and corrected the earlier interpretation of the 468/385 comparison. Keep all totals source-native; none is a deduplicated unique-formula denominator.

| Source | Current published scope | Capture/build detail | Interpretation |
| --- | ---: | --- | --- |
| AniimoTools Home Recipes | 468 recipe rows; 23 production stations | Page updated 20 Nov 2026; checked 2 Dec | Recipe-row baseline A. Separately, its Home Stations page (28 Nov; in-game checked 27 Nov) says 27 stations take Aniimo. Its crops/facilities index describes 29 total facilities. These are three different structural counts, not a contradiction. |
| Aniimo Camp Home Recipes | 385 rows; 23 stations | Checked 2 Dec 2026 | Recipe-row baseline B; 83 fewer rows than AniimoTools. |
| Aniimo.gg Production Recipes | 615 shown | Current page crawl; no explicit build/capture definition visible | Separate source C. The page groups records by facility and includes repeated output names/variants; do not assume 615 unique canonical formulas. |
| AniimoPlay facility index | 29 total facilities; 23 recipe-producing facilities | Game-data build 1.1.3846247; checked 31 Oct 2026 | The 23 listed recipe-facility counts sum to 262 (derived arithmetic). Six remaining facilities are auxiliary/Aniimo facilities without recipe counts. |
| Metabot | 263 facility recipes + 39 hand-crafting recipes | Described as retail data | Close to AniimoPlay's derived 262 facility rows, but one-row difference remains unresolved; 39 hand-crafting is a separate scope. |
| AniimoVerse Homeland database | Headline 783; explanatory text 640 | Checked 2 Dec 2026 | Internal source conflict; retain both, neither is a verified total. |
| AniimoFR | 240 entries | Prior source snapshot | Scope still needs row-level comparison. |
| AniimoHomeland calculator | 208 source outputs | Current page description; six upstream rows flagged unverified | Output catalogue, not equivalent to recipe rows. |
| Wikily | 201 entries | Prior source snapshot | Different inclusion rules; row comparison pending. |

### Structural-count correction

AniimoTools' 468 recipe rows are explicitly described as covering 23 production stations. Its separate stations index says 27 stations of the Home take Aniimo, while the facility index describes 29 facility families overall. Aniimo Camp's 23-station count is therefore most safely read as its recipe-producing station groups, not as the complete count of every facility/work station in the Home. Do not compare these three numbers as if they measured the same thing.

AniimoPlay's published 29-facility index lists 23 facilities with recipe counts. Summing those listed counts gives 262. Metabot independently states 263 facility recipe rows. This is a useful near-match for a narrower facility-recipe scope, but the one-row difference and build-date gap need row-level reconciliation before treating them as equivalent.

### Category-counter comparison remains source-specific

- AniimoTools: 24 Quick, 14 family-only, 31 environment-affected (9 light, 12 warm, 10 cool), 42 timed crop rows, 34 worked rows accelerated by Energizing Work Meal.
- Aniimo Camp: 11 species-only, 25 environment rows, 38 timed crop rows, 25 meal-accelerated worked rows.
- These counters may overlap within a source and are not additive. The differences are not explained by the total-row gap.

### Aniimo.gg sample observations

The current Aniimo.gg recipe page displays 615 records and facility-grouped counts including Crafting Table 33, Blazing Stove 20, Farmland 16, Simmering Pot 15, Claw Game Cooker 14, Carousel Mill 14, Bouncy Brew Keg 13, Pickling Jar 12, Jukebox Dryer 12, Woodland 11, and a second Farmland group 10. It displays repeated output names in some groups (for example Potato/Wheat and Bamboo/Lemon entries at different listed times). This confirms that output-name deduplication alone is unsafe; facility, tier, input signature, timer/workload and unlock state must remain part of the row key. The page's 615 counter is retained as a separate source count, not accepted as a canonical formula total.

### Source-attribution correction

A prior note described an earlier 615 count as an AniimoVerse navigation snapshot. The newly retrieved current 615 page is Aniimo.gg (Beskor), while AniimoVerse's current Homeland page independently exposes 783 in its headline and 640 in its explanatory text. Until the earlier 615 capture can be re-opened and attributed unambiguously, record it as an unverified historical attribution rather than using it as an AniimoVerse baseline.

### Revised reconciliation tasks

| ID | Priority | Task | Required evidence |
| --- | --- | --- | --- |
| HPF-SRC-007 | P0 | Compare AniimoPlay 262 derived facility rows with Metabot 263 facility rows | Stable row lists; explain one-row difference |
| HPF-SRC-008 | P0 | Acquire Aniimo.gg 615 underlying row list | Export or stable per-row IDs; classify repeated outputs, tiers and variants |
| HPF-SRC-009 | P1 | Reconcile AniimoTools 23 production / 27 Aniimo-work stations / 29 facilities | Facility taxonomy crosswalk; identify which six non-recipe facility groups are excluded from recipe counts |
| HPF-SRC-010 | P1 | Correct historical 615 source attribution | Recover the exact prior source URL/snapshot or retain attribution as unknown |

### Updated evidence register

- AniimoTools recipe rows: https://aniimotools.dev/systems/recipes/
- AniimoTools Home Stations: https://aniimotools.dev/systems/homeland/stations/
- AniimoTools Crops & Facilities: https://aniimotools.dev/systems/homeland/crops-and-facilities/
- Aniimo Camp Home Recipes: https://aniimocamp.com/library/system-recipes/
- Aniimo.gg Production Recipes: https://www.aniimo.gg/homeland/recipes/
- AniimoPlay facilities (build 1.1.3846247, checked 31 Oct): https://aniimoplay.com/homeland/facilities
- Metabot Homeland facilities: https://metabot.gg/en/aniimo/homeland/facilities
- AniimoVerse Homeland: https://www.aniimoverse.com/homeland

### Current accounting

- Public source definitions catalogued in this comparison: 9.
- Distinct current recipe-row counters captured: 468, 385, 615, 262 (derived AniimoPlay facility sum), 263 facility + 39 hand-crafting, 783/640, 240, 208 and 201.
- Exact row-level reconciliation: not complete.
- Formal ingestion remains 0/468 AniimoTools and 0/385 Aniimo Camp validated rows; no claim of full ingestion is made for the other sources.
- Sample dependency rows remain 26; direct processing-uplift examples remain 5.
- Complete unique formula denominator: unknown.
- HPF-1 remains ACTIVE.

Last updated: 2026-12-02.


## Farmland row-level reconciliation — 2026-12-02

The 262-versus-263 facility-row difference is now localized to three named Farmland rows.

| Farmland source | Published count | Captain Spud | Moondew Radish | Waxing Moon Pepper |
| --- | ---: | --- | --- | --- |
| AniimoTools | 23 | No | No | No |
| AniimoPlay | 25 | No | Yes | Yes |
| Metabot | 26 | Yes | Yes | Yes |

Metabot lists 26 recipes across eight levels and includes all three rows. AniimoPlay lists 25 and includes Moondew Radish and Waxing Moon Pepper as seasonal, but omits Captain Spud. AniimoTools' maximum-level Farmland table lists 23 and omits all three.

- Metabot 26 vs AniimoPlay 25: one-row difference is Captain Spud (collaboration-gated).
- Metabot 26 vs AniimoTools 23: three-row difference is Captain Spud plus Moondew Radish and Waxing Moon Pepper (Harvest Moon seasonal).
- AniimoPlay 25 vs AniimoTools 23: two-row difference is Moondew Radish and Waxing Moon Pepper.
- The 262 vs 263 total difference is therefore fully localized to Captain Spud in the published Farmland counts.
- This resolves published count arithmetic, not current in-client availability. Keep all three rows in the canonical catalogue with collaboration, seasonal and availability-status fields; do not silently count them as evergreen.

HPF-SRC-007 (AniimoPlay 262 vs Metabot 263 facility rows): RESOLVED at count level. HPF-SRC-009 (23 production / 27 Aniimo-work stations / 29 facilities): OPEN. HPF-SRC-008 (Aniimo.gg 615 row acquisition) and HPF-SRC-010 (historical 615 attribution): OPEN.

Sources:
- Metabot Farmland: https://metabot.gg/en/aniimo/homeland/facilities/farmland
- AniimoPlay Farmland: https://aniimoplay.com/homeland/facilities/farmland
- AniimoTools Crops & Facilities: https://aniimotools.dev/systems/homeland/crops-and-facilities/

Last updated: 2026-12-02.


## HPF-1A execution schema — 2026-12-02

HPF-1A is now the active submilestone for canonical catalogue construction. Minimum normalized keys are canonical_formula_id; source_name/source_url/source_row_id/capture_date/update_date/build; source and canonical station; facility level/RV gate; output item and quantity; one input edge per ingredient; formula family/variant parent; execution method; workload/fixed timer/timer type; ability/recommended level; family/species; personality; tonic/meal; environment; module and Recipe Note/Formula Note; season/collaboration; availability/evidence/conflict/confidence; last verification and aliases.

**Critical method rule:** Electric execution is a method/variant linked to the base formula unless inputs or outputs genuinely differ. It must be counted separately for source reconciliation but not automatically treated as a unique formula. Quick, Premium, family-specific, seasonal, collaboration and note-gated records likewise require explicit variant/gate fields.

Latest source recheck: AniimoTools publishes 468 rows/23 stations and an Electric-mode view; Aniimo Camp publishes 385/23 and also displays Electric alternatives. Both expose method alternatives, so the 83-row difference is still unresolved. Do not assume it is solely Electric rows. AniimoTools counters: 24 Quick, 14 family-only, 31 climate-dependent. Aniimo Camp counters: 38 timed crops, 25 meal-accelerated worked, 11 species-specific, 25 environment-dependent. Definitions overlap and are not directly additive.

HPF-1A GitHub milestone: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/hpf-1a-canonical-recipe-catalogue-dependency-graph-milestone.md

Last updated: 2026-12-02.


## Farmland source-count correction — current AniimoTools row list — 2026-12-02

A fresh line-level read of the current AniimoTools recipe table corrects the earlier 23-row Farmland statement. The live page currently labels Farmland **25** and lists 25 rows. Its 25-row list includes Moondew Radish and Waxing Moon Pepper (both marked ended 28 October 2026), but does not list Captain Spud. It includes additional seasonal Formula rows Magic Pumpkin and Memory Lanternfruit. The prior 23 count is stale and must not be used as the current AniimoTools Farmland count.

The current AniimoPlay facility index also lists Farmland at 25 recipes and does not list Captain Spud in its 25-row Farmland facility data; Metabot lists 26 and includes Captain Spud alongside Moondew Radish and Waxing Moon Pepper. Therefore the previously localized 262/263 AniimoPlay/Metabot total difference remains Captain Spud at count level. Aniimo Camp's current recipe page includes Captain Spud, Moondew Radish and Waxing Moon Pepper in its Farmland list; its full station-level row count and exact set should be captured separately rather than assumed identical to AniimoPlay or AniimoTools.

Current source-specific Farmland observations:
- AniimoTools: 25 rows; Moondew Radish and Waxing Moon Pepper included; Captain Spud absent; Magic Pumpkin and Memory Lanternfruit appear as limited-window seasonal Formula rows.
- AniimoPlay: 25 rows; Moondew Radish and Waxing Moon Pepper included; Captain Spud absent in its listed set.
- Metabot: 26 rows; Captain Spud, Moondew Radish and Waxing Moon Pepper included.
- Aniimo Camp: current page includes Captain Spud plus the two Harvest Moon crops; complete row set to be transcribed.

This correction also reinforces the HPF-1A rule: never carry forward an old station count when the current source table exposes a newer row list. Preserve source snapshot dates and compare exact row identities.

Evidence:
- AniimoTools Farmland count and rows (current page updated 20 Nov 2026): https://aniimotools.dev/systems/recipes/
- AniimoPlay facility index: https://aniimoplay.com/homeland/facilities
- Metabot Farmland: https://metabot.gg/en/aniimo/homeland/facilities/farmland
- Aniimo Camp recipes: https://aniimocamp.com/library/system-recipes/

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

Each missing identity has both Normal and Electric execution rows in the source-native method tables. Therefore the five omitted identities account for **10 of the 83 method-row gap** between AniimoTools (468) and AniimoCamp (385). At the time of the Blazing Stove pass, 73 method rows remained. The subsequent Bouncy Brew Keg pass localizes another 6, bringing confirmed progress to 16 of 83. The Phonolfactory Table's three Level 7 identities are visible in AniimoTools/AniimoPlay but absent from the captured Aniimo Camp station text; because this remains a possible incomplete page-section capture rather than a confirmed underlying row omission, those six candidate method rows are excluded from confirmed net progress.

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


## Bouncy Brew Keg — station-level source-native row reconciliation — 2026-12-02

This comparison localizes a further **8 of the 83** AniimoTools/Aniimo Camp method-row difference; the earlier six-row count is superseded.

| Source | Current identities / rows | Interpretation |
|---|---:|---|
| AniimoTools Bouncy Brew Keg | 20 recipe identities | Six facility levels through RV22; three Level 6 formulas plus seasonal Gleam Fruit Nectar are included |
| AniimoPlay Bouncy Brew Keg | 20 recipe identities | Independent build 1.1.3846247 snapshot; same six-level ladder and 20 identities |
| AniimoCamp Home Recipes | 16 identities visible in the captured station section | Captured section ends after Orange Flower Dew and omits Gleam Fruit Nectar plus the three Level 6 identities |

### Four identities absent from the captured AniimoCamp section

1. Gleam Fruit Nectar — Memory Lanternfruit ×8 + Plain Fresh Water ×8; seasonal Magical Night formula. AniimoPlay and Aniiland classify it at Level 2; AniimoTools places it in its Level 1 section.
2. Cocoa Sweet Cone — Sweet Cone ×2 + Cocoa Spread ×1.
3. Red Sorghum Rice Drink — Sorghum Fermented Mash ×1.
4. Sugar Core Sweet Cone — Sweet Cone ×2 + Agave Syrup ×1.

Each identity has a Normal and Electric method in AniimoTools/AniimoPlay. Four identities are absent from the captured Camp section—Gleam Fruit Nectar plus the three Level 6/RV22 recipes—accounting for **8 method rows**, not six.

This is classified as a bounded source-capture coverage gap, not proof that Aniimo Camp's underlying dataset intentionally excludes the recipes. The visible page may be stale, filtered or incompletely rendered; retain the limitation until a refreshed full capture confirms the rows.

Combined with the Blazing Stove checkpoint (5 missing current identities / 10 method rows), 18 of the 83 method-row difference were localized at that early checkpoint; the remaining 65 were unexplained at that time. This is historical progress, superseded by the current 59/83 checkpoint at the top of this file.

Sources:
- AniimoTools Bouncy Brew Keg, checked in-game 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/bouncy-brew-keg/
- AniimoPlay Bouncy Brew Keg, build 1.1.3846247, checked 31 Oct 2026: https://aniimoplay.com/homeland/facilities/bouncy-brew-keg
- Aniimo Camp Home Recipes, captured 2 Dec 2026: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.


## Bouncy Brew Keg — station-level source-native row reconciliation — 2026-12-02

| Source | Current identities / rows | Interpretation |
|---|---:|---|
| AniimoTools Bouncy Brew Keg | 20 recipe identities / 40 method rows | Six facility levels through RV22; Normal and Electric methods |
| AniimoPlay Bouncy Brew Keg | 20 recipe identities | Independent build 1.1.3846247 snapshot; same six-level ladder and 20 identities |
| AniimoCamp Home Recipes | 16 identities visible / 32 method rows | Captured section omits Gleam Fruit Nectar and the three Level 6 identities; 16 visible Normal/Electric pairs |

### Four identities absent from the captured AniimoCamp section

1. **Cocoa Sweet Cone** — Sweet Cone ×2 + Cocoa Spread ×1; Level 6, RV22.
2. **Red Sorghum Rice Drink** — Sorghum Fermented Mash ×1; Level 6, RV22.
3. **Sugar Core Sweet Cone** — Sweet Cone ×2 + Agave Syrup ×1; Level 6, RV22.

AniimoCamp omits four identities from its accessible Keg section: Gleam Fruit Nectar plus the three Level 6/RV22 formulas. Each has Normal and Electric execution rows, accounting for **8 method rows**, not six. AniimoCamp's Blazing Stove and Bouncy Brew Keg sections both stop at a listed top power of 75, while AniimoTools/AniimoPlay show the Level 6 top power of 90; this is consistent with missing RV22-tier data in the captured AniimoCamp view.

This is classified as a bounded source-capture coverage gap, not proof that AniimoCamp's underlying dataset intentionally excludes the recipes. The visible page may be stale, filtered or incompletely rendered; retain the limitation until a refreshed full capture confirms the rows.

Sources:
- AniimoTools Bouncy Brew Keg, checked in-game 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/bouncy-brew-keg/
- AniimoPlay Bouncy Brew Keg, build 1.1.3846247, checked 31 Oct 2026: https://aniimoplay.com/homeland/facilities/bouncy-brew-keg
- AniimoCamp Home Recipes, captured 2 Dec 2026: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.


## Simmering Pot — seasonal identity reconciliation — 2026-12-02

Four-source comparison:

| Source | Identities | Seasonal treatment |
|---|---:|---|
| AniimoTools, in-game checked 27 Nov 2026 | 17 | Golden Lantern Pumpkin Soup included; Umbral Sweet Spicy Sauce absent |
| AniimoPlay, build 1.1.3846247, 31 Oct 2026 | 18 | Both seasonal identities included |
| Aniimo Camp Home Recipes, captured 2 Dec 2026 | 17 visible | Umbral included; Golden Lantern absent |
| Aniiland 3.1.7, updated 31 Oct 2026 | 18 | Both included; Magical Night vs archived Harvest Moon |

The 16 ordinary formulas agree. The canonical union is 18 identities.

- Golden Lantern Pumpkin Soup: Magic Pumpkin ×8 + Memory Lanternfruit ×8 + Plain Fresh Water ×8; 203 work; Fire Lv2; sale 1,830. Tier conflict: AniimoTools lists it under the Level 1 facility section, while AniimoPlay/Aniiland place it at facility Level 3 / Magical Night.
- Umbral Sweet Spicy Sauce: Moondew Radish ×8 + Waxing Moon Pepper ×8 + Sea Salt ×23; 243 work; Fire Lv3; sale 2,390; Recipe Note: Umbral Sweet and Spicy Sauce; limited-window Harvest Moon formula.

Both formulas have Normal and Electric methods where listed. AniimoTools and Camp each show 17 identities / 34 method rows but substitute one seasonal identity for the other. Symmetric identity conflict: 4 method rows; net row-count difference: zero. Do not subtract these from the global 83-row count gap.

## Claw Game Cooker — seasonal identity reconciliation — 2026-12-02

Four-source comparison:

| Source | Identities | Seasonal treatment |
|---|---:|---|
| AniimoTools, in-game checked 27 Nov 2026 | 16 | Sea Salt Roasted Pumpkin included; Roasted Waxing Moon Pepper absent |
| AniimoPlay, build 1.1.3846247, 31 Oct 2026 | 17 | Both seasonal identities included |
| Aniimo Camp Home Recipes, captured 2 Dec 2026 | 16 visible | Roasted Waxing Moon Pepper included; Sea Salt Roasted Pumpkin absent |
| Aniiland 3.1.7, updated 31 Oct 2026 | 17 | Both included; Magical Night vs archived Harvest Moon |

The 15 ordinary formulas agree. The canonical union is 17 identities.

- Roasted Waxing Moon Pepper: Waxing Moon Pepper ×8 + Sea Salt ×23; 162 work; Fire Lv3; sale 1,520; archived/ended Harvest Moon formula.
- Sea Salt Roasted Pumpkin: Magic Pumpkin ×8 + Sea Salt ×23; 135 work; Fire Lv2; sale 1,180; Magical Night formula.

Both formulas have Normal and Electric methods where listed. AniimoTools and Camp each show 16 identities / 32 method rows but substitute one seasonal identity for the other. Symmetric identity conflict: 4 method rows; net row-count difference: zero. Do not subtract these from the global 83-row count gap.

## Reconciliation totals and interpretation — 2026-12-02

- Blazing Stove and Bouncy Brew Keg previously localized 16 net method-row count differences out of the 83-row global count difference; 67 net rows remain unexplained.
- Simmering Pot and Claw Game Cooker add 8 symmetric identity-conflict method rows (4 each) but zero net count difference.
- Preserve both measures: (a) net method-row count reconciliation, and (b) symmetric formula-identity conflicts. A same-sized station capture can still omit one formula and include another.
- HPF-1A Gate B remains open pending full station-by-station row and identity reconciliation.

Sources:
- AniimoTools: https://aniimotools.dev/systems/homeland/stations/simmering-pot/ and https://aniimotools.dev/systems/homeland/stations/claw-game-cooker/
- AniimoPlay: https://aniimoplay.com/homeland/facilities/simmering-pot and https://aniimoplay.com/homeland/facilities/claw-game-cooker
- Aniimo Camp: https://aniimocamp.com/library/system-recipes/
- Aniiland: https://aniiland.pages.dev/field-library/recipes-cooking

Last updated: 2026-12-02.


## Phonolfactory Table — source capture, power ceiling and RV7 unlock — 2026-12-02

The 16-formula set is corroborated by AniimoTools, AniimoPlay and Aniiland. Aniimo Camp's station grouping implies 16 records (7 earlier-tier + 9 later-tier), but the accessible captured station text stops after Premium Mixed Perfume (13 visible identities) and does not expose the final Level 7 trio. Treat this as a capture/render coverage limitation, not a proven underlying dataset omission.

The three Level 7 formulas confirmed by the other sources:
- Coconut Milk Lotion — Coconut Milk ×1 + Aromathyst ×8; 243 work; sale 7,030.
- Orange Flower Skin Balm — Dried Orange Flower ×1 + Aromathyst ×8 + Snowmelt Cold Spring ×6; 243 work; sale 8,130.
- Gold Dust Sachet — Dried Flowers ×1 + Gold Dust ×1; 162 work; sale 6,920.

Additional conflicts:
- Final Level 7 unlock: AniimoTools' 27 Nov 2026 in-game check says RV22; AniimoPlay build 1.1.3846247 and Aniiland 3.1.7 say RV21.
- Level 7 Electric draw: AniimoTools/AniimoPlay list 105; Aniimo Camp's station header says 90. Retain 105 as the better-corroborated value, but leave live-client verification open.

Do not count the incomplete Camp text extraction as a proven three-formula omission or add three rows to the 83-row net difference. This is source-capture / facility-field discrepancy, not net formula-row progress.

Sources:
- AniimoTools: https://aniimotools.dev/systems/homeland/stations/phonolfactory-table/
- AniimoPlay: https://aniimoplay.com/homeland/facilities/phonolfactory-table
- Aniiland: https://aniiland.pages.dev/field-library/recipes-crafting
- Aniimo Camp: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.


## Pickling Jar — current/archived identity reconciliation — 2026-12-02

Four-source comparison:

| Source | Identities | Composition |
|---|---:|---|
| AniimoTools, in-game checked 27 Nov 2026 | 12 current | Candied Lanternfruit + Sorghum Fermented Mash; no archived Umbral Pickle |
| AniimoPlay, build 1.1.3846247, 31 Oct 2026 | 13 | 12 current + archived Umbral Pickle |
| Aniimo Camp Home Recipes, captured 2 Dec 2026 | 11 visible | Umbral Pickle included; Candied Lanternfruit and Sorghum Fermented Mash not visible |
| Aniiland 3.1.7, updated 31 Oct 2026 | 13 | 12 current + archived Umbral Pickle |

Ten ordinary formulas agree between AniimoTools and the captured Camp station section.

- Candied Lanternfruit: Memory Lanternfruit ×8 + Rock Candy ×1; 203 work; Dark Lv2; sale 2,260. Current seasonal Formula Notes recipe; AniimoTools says the window runs through 9 Dec 2026, so it is active on the 2 Dec audit date.
- Sorghum Fermented Mash: Sorghum ×10 + Snowmelt Cold Spring ×6; 162 work; Dark Lv3; sale 6,440. Current Level 6 / RV21 formula.
- Umbral Pickle: Moondew Radish ×8 + Waxing Moon Pepper ×8 + Cider Vinegar ×1; 203 work; Dark Lv3; sale 2,290. Ended Harvest Moon archive; present in AniimoPlay, Aniimo Camp and Aniiland, but excluded from AniimoTools' 12-current count.

Normal and Electric methods are counted separately:
- AniimoTools: 24 rows.
- Captured Aniimo Camp section: 22 visible rows.
- Net difference: 2 rows (the two current formulas absent from the captured Camp section).
- Symmetric identity difference: 6 rows (four Tool-only method rows and two Camp-only archived Umbral Pickle rows).

The visible omissions are capture gaps pending an underlying dataset export, not proof of database absence. The 385/385 page-wide total does not establish completeness of every visible station text extraction.

Power conflict: AniimoTools and AniimoPlay list 90 at Pickling Jar Level 6; Aniimo Camp's section header says 75 at the top level. Preserve 90 as better corroborated; live-client validation remains open.

Dependency edge: Sorghum Fermented Mash is required for the RV22 Blazing Stove Orange Flower Rice Drink. It links Farmland Sorghum and Well Snowmelt Cold Spring into a critical late-game cooking chain.

Updated net count reconciliation: 18 of 83 method-row count differences localized; 65 remain unexplained. Symmetric identity conflicts are separately tracked: Simmering Pot 4 rows, Claw Game Cooker 4 rows, Pickling Jar 6 rows. Do not add these symmetric conflicts to net progress.

Sources:
- AniimoTools: https://aniimotools.dev/systems/homeland/stations/pickling-jar/
- AniimoPlay: https://aniimoplay.com/homeland/facilities/pickling-jar
- Aniimo Camp: https://aniimocamp.com/library/system-recipes/
- Aniiland: https://aniiland.pages.dev/field-library/recipes-cooking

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

Current net method-row count reconciliation:
- Blazing Stove: 10 rows.
- Bouncy Brew Keg: 8 rows.
- Simmering Pot: 6 net rows (three RV21 formulas missing from Camp capture; seasonal identity swap tracked separately).
- Pickling Jar: 2 rows.
- Jukebox Dryer: 4 rows.
- Joy Wheel Loom: 2 rows.
- Tidewhisper Sandcastle: 2 rows.
- Carousel Mill: 8 rows.
- Starfall Hammock: 1 visible station-section row.
- Crafting Table: 18 rows.
- Well: 4 rows.
- **Current total localized: 65 of 83; 18 remain unresolved.**

Phonolfactory Table's three Level 7 rows (six Normal/Electric methods) are a capture/display ambiguity and are deliberately **not** counted in the net total until a complete source export confirms whether the underlying AniimoCamp dataset contains them.

Sources:
- AniimoTools Phonolfactory Table, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/phonolfactory-table/
- AniimoPlay Phonolfactory Table, build 1.1.3846247: https://aniimoplay.com/homeland/facilities/phonolfactory-table
- AniimoCamp Home Recipes, captured 2 Dec 2026: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.


## Jukebox Dryer — Level 8 capture gap and source conflicts — 2026-12-02

Cross-source comparison:
- AniimoTools: 14 formula identities / 28 Normal + Electric method rows.
- AniimoPlay: 14 identities / 28 rows.
- Aniimo Camp accessible station text: 12 identities / 24 visible rows; section stops after Dried Flowers at Level 7.
- AniimoGuide baseline: 14 identities.

The two Level 8 formulas absent from the accessible Camp station text are Agave Fiber (Agave ×6; 81 work; Dark Lv3; sale 2,280) and Dried Orange Flower (Orange Flower ×8; 81 work; Dark Lv3; sale 2,660). Each has Normal and Electric methods. The 12 visible Camp formulas agree with the other sources. Classify this as a station-section capture/truncation gap, not a proven underlying dataset omission.

Power ceiling: AniimoTools and AniimoPlay list 120 at Level 8; Aniimo Camp's header says 105. Retain 120 as better corroborated, with client verification open.

Level 8 direct-purchase anomaly: both AniimoTools and AniimoPlay report 2,658,530 Home Coins. The eight sequential listed upgrade costs total 3,579,540, a 921,010 difference. Keep source purchase value and arithmetic sum separate until checked in the live Furniture Store.

Dependency edges:
- Dried Ginseng → Bouncy Brew Keg Ginseng Water.
- Nuts → Claw Game Cooker Caramel Nut Chips.
- Shredded Coconut → Claw Game Cooker Coconut Cookie.
- Dried Cranberries → Claw Game Cooker Cranberry Chocolate.
- Dried Flowers → Phonolfactory mixed perfumes; Joy Wheel Loom Flowers in a Bottle.
- Dried Orange Flower → Phonolfactory Orange Flower Skin Balm.
- Dried Bean Curd → input Tofu from Carousel Mill.
- Walnut and Chestnut inputs are Woodland tree outputs; Orange Flower is a Woodland output; Agave is a Farmland output. Keep crop/tree environmental requirements on the source production nodes, not on the dryer processing step.

Updated net method-row reconciliation at the time of the Jukebox Dryer pass: 22 of 83 localized; 61 unexplained. Subsequent Joy Wheel Loom and Tidewhisper Sandcastle passes add four more net rows, bringing the current total to 26 of 83 localized and 57 unexplained. Localized: Blazing Stove 10, Bouncy Brew Keg 6, Pickling Jar 2, Jukebox Dryer 4. Simmering Pot and Claw Game Cooker identity swaps remain separately tracked (4 symmetric rows each). Phonolfactory source-capture and field conflicts remain uncounted until net omissions are established.

Sources:
- AniimoTools: https://aniimotools.dev/systems/homeland/stations/jukebox-dryer/
- AniimoPlay: https://aniimoplay.com/homeland/facilities/jukebox-dryer
- Aniimo Camp: https://aniimocamp.com/library/system-recipes/
- AniimoGuide: https://aniimoguide.com/homeland/facilities/jukebox-dryer

Last updated: 2026-12-02.


## Crafting Table — active/archive identity and source-field reconciliation — 2026-12-02

Current working union: 33 named identities = 32 active formulas in AniimoTools' 27 Nov 2026 in-game-checked list + archived Harvest Platter. AniimoPlay lists 33 rows including Harvest Platter. Aniiland Planner 3.1.7 lists 32 rows including the archive but omits Glowfruit Lantern Set. Aniimo Camp's accessible station extraction is shorter than the 32-active list; its page-wide 385/385 count and possible station extraction truncation mean the partial text is not proof of missing database rows.

The three Magical Wonder Night identities are Magic Pumpkin Lantern, Memory Lantern and Glowfruit Lantern Set. Harvest Platter is an ended Harvest Moon archive and must not be counted as currently craftable.

Premium Rose Freshener ability conflict:
- AniimoTools in-game-checked page: Artisanship Lv2.
- AniimoPlay and Aniiland static snapshots: Perfumery Lv2.
Use Artisanship Lv2 provisionally because the direct in-game-checked source is the stronger evidence type; retain Perfumery Lv2 as a source conflict and confirm the live recipe-panel icon before assigning workers.

Seasonal unlock tier conflict:
- AniimoTools' 27 Nov in-game-checked page places Magic Pumpkin Lantern, Memory Lantern and Glowfruit Lantern Set under the Level 1 facility section.
- Earlier AniimoPlay/Aniiland snapshots place them at Level 4.
Preserve source-specific tiers and recheck live unlock/Formula Note behavior.

Module gates: Premium River-Washed Stones (Crafting Module 1); Premium Rose Freshener (2); Advanced Wind Chime (4); Advanced Gemstone Dust (6); Premium Quicksilver Springstone (8). Flowers in a Bottle is Recipe Note gated. Seasonal formulas require Formula Notes and an active event window. Harvest Platter remains archived.

No safe additional net method-row progress is claimed from the partial Aniimo Camp text capture. Global reconciliation remains 22/83 localized, 61 unexplained.

Sources:
- AniimoTools: https://aniimotools.dev/systems/homeland/stations/crafting-table/
- AniimoPlay: https://aniimoplay.com/homeland/facilities/crafting-table and https://aniimoplay.com/homeland/recipes
- Aniiland: https://aniiland.wintira.win/field-library/recipes-crafting
- Aniimo Camp: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.


## Joy Wheel Loom — Level 5 capture gap and downstream dependency — 2026-12-02

Source-native comparison:
- AniimoTools: 7 formula identities / 14 Normal + Electric method rows.
- AniimoPlay: 7 identities / 14 rows.
- Aniiland 3.1.7: 7 identities, including Level 5 Sisal Plush Mat at RV21.
- Aniimo Camp accessible station capture: 6 visible formulas / 12 rows; section ends after Dyed Cotton Fabric at Level 4.

The six visible Camp identities agree with the other sources. The missing Level 5 formula is Sisal Plush Mat — Agave Fiber ×1 + Woolen Yarn ×1; 162 work; Wind Lv3; sale 4,680; RV21 / facility Level 5. Normal and Electric methods are both present in AniimoTools/AniimoPlay but absent from the accessible Camp station section. This localizes 2 net method rows. Treat it as a bounded station-section capture gap, not proof of underlying dataset omission.

Power: AniimoTools/AniimoPlay list Level 5 draw 75; Aniimo Camp lists 60. Retain 75 as better corroborated pending live-client verification.

Dependency chain: Farmland Agave ×6 → Jukebox Dryer Agave Fiber ×1; Nimbus Bed Wool ×4 → Joy Wheel Loom Woolen Yarn ×1; Joy Wheel Loom Level 5 combines Agave Fiber + Woolen Yarn into Sisal Plush Mat; Crafting Table Level 9 / RV22 combines Sisal Plush Mat + Dried Orange Flower into Orange Flower Scented Mat. Stocking Sisal Plush Mat before RV22 can reduce the late-game wait; throughput depends on crop, dryer, Nimbus Bed and Loom capacity.

Updated net method-row reconciliation at the time of the Joy Wheel Loom pass: 24 of 83 localized; 59 unexplained. The subsequent Tidewhisper Sandcastle pass adds two more net rows, bringing the current total to 26 of 83 localized and 57 unexplained. Localized stations: Blazing Stove 10, Bouncy Brew Keg 6, Pickling Jar 2, Jukebox Dryer 4, Joy Wheel Loom 2. Simmering Pot and Claw Game Cooker symmetric identity conflicts remain separately tracked at 4 rows each. Phonolfactory source-capture/field conflicts remain uncounted.

Sources:
- AniimoTools: https://aniimotools.dev/systems/homeland/stations/joy-wheel-loom/
- AniimoPlay: https://aniimoplay.com/homeland/facilities/joy-wheel-loom
- Aniiland: https://aniiland.pages.dev/field-library/recipes-crafting
- Aniimo Camp: https://aniimocamp.com/library/system-recipes/
- Aniiland RV21 roadmap: https://aniiland.wintira.win/field-library/rv-level-roadmap

Last updated: 2026-12-02.


## Tidewhisper Sandcastle — Quick Pearl and Sweet Cone capture gap — 2026-12-02

Source-native comparison:
- AniimoTools: 5 recipe identities.
- AniimoPlay: 5 identities.
- Aniiland 3.1.7: 5 identities.
- Aniimo Camp accessible station capture: 3 visible identities; section ends after Pearl ×2 at Level 3.

The three visible Camp entries agree with the other sources: Sea Salt ×10, Quick Sea Salt ×23 and Pearl ×2. Two current formulas are not exposed in the accessible Camp station section:
- Quick Pearl ×4 — Pearl family (Sherro, Sheldon or Shelly); 2,700 work; Leisure Lv3; Resource Detector Lv9; RV20 / Sandcastle Level 4; sale 1,800 total.
- Sweet Cone ×2 — Sugarfish family (Sugartini, Sugarslime or Sugarfish); 2,700 work; Leisure Lv3; Freeze −2 / Cooling Unit; RV22 / Sandcastle Level 5; sale 2,532 total.

These are separate output-quantity formulas, not Electric variants. The two missing identities localize 2 net recipe rows in the AniimoTools-vs-Aniimo Camp comparison. Treat the omission as a bounded station-section capture gap, not proof of underlying dataset absence.

Dependency significance:
- Sea Salt feeds Pickling Jar and Claw Game Cooker recipes.
- Sweet Cone ×2 is consumed by RV22 Bouncy Brew Keg Cocoa Sweet Cone and Sugar Core Sweet Cone.
- Sweet Cone production requires a Sugarfish-family worker and Cooling Unit Freeze −2 support.
- Quick Pearl requires Pearl-family worker and Resource Detector Lv9; it doubles Pearl output at unchanged workload.

No Electric methods apply to this Leisure facility. The two absent formulas are two net recipe rows.

Updated net reconciliation: 26 of 83 localized; 57 unexplained. Localized: Blazing Stove 10, Bouncy Brew Keg 6, Pickling Jar 2, Jukebox Dryer 4, Joy Wheel Loom 2, Tidewhisper Sandcastle 2. Simmering Pot and Claw Game Cooker symmetric identity conflicts remain separately tracked at 4 rows each. Phonolfactory capture/field conflicts remain uncounted.

Sources:
- AniimoTools: https://aniimotools.dev/systems/homeland/stations/tidewhisper-sandcastle/
- AniimoPlay: https://aniimoplay.com/homeland/facilities/tidewhisper-sandcastle and https://aniimoplay.com/homeland/recipes
- Aniiland: https://aniiland.wintira.win/field-library/recipes-aniimo-materials
- Aniimo Camp: https://aniimocamp.com/library/system-recipes/
- Aniiland RV22 roadmap: https://aniiland.wintira.win/field-library/rv-level-roadmap

Last updated: 2026-12-02.


## Reconciliation accounting correction — Phonolfactory Table capture gap — 2026-12-02

An earlier crosswalk paragraph incorrectly included the Phonolfactory Table's three Level 7 / RV22 formulas (six Normal/Electric rows) in the confirmed localized total. This was a bookkeeping overstatement: the formulas are confirmed in AniimoTools/AniimoPlay, but their absence from the accessible Aniimo Camp station text is not yet proven to be an underlying dataset omission rather than page-section capture truncation. Reclassify those six as candidate capture-gap rows, excluded from confirmed net progress until a complete source-native export is available.

The confirmed net localization is therefore:
- Blazing Stove: 10
- Bouncy Brew Keg: 6
- Pickling Jar: 2
- Jukebox Dryer: 4
- Joy Wheel Loom: 2
- Tidewhisper Sandcastle: 2
- **Confirmed total: 26 of 83; 57 remain unexplained.**

Simmering Pot and Claw Game Cooker each have four symmetric identity-conflict rows; these are not net count progress. Phonolfactory's six candidate rows remain outside the confirmed total.

Last updated: 2026-12-02.


## Carousel Mill — station-level source-native row reconciliation — 2026-12-02

| Source | Recipe identities / method rows | Interpretation |
|---|---:|---|
| AniimoTools facility detail | 14 current recipes / 28 method rows | Seven levels through RV21/Lv7; Normal and Electric variants |
| AniimoPlay facility detail and recipe index | 14 current recipes | Independent build 1.1.3846247 snapshot; seven levels, top power105 |
| AniimoCamp Home Recipes | 10 visible identities / 20 method rows | Captured section ends after Coconut Milk at Level6; top power90 |

### Four current formulas absent from the captured AniimoCamp section

1. **Pearl Powder** — Pearl ×2; Level6.
2. **Bright Silver Powder** — Silver Ore ×2; Level7 / RV21.
3. **Gold Dust** — Gold-Speck Cap ×8; Level7 / RV21.
4. **Sorghum Flour** — Sorghum ×10; Level7 / RV21.

All four are present in AniimoTools and AniimoPlay and absent from the accessible AniimoCamp Carousel Mill section. Each has Normal and Electric execution rows, accounting for **8 method rows**. The 10 visible Camp identities agree with the other sources; no Camp-only Carousel Mill identities were found in the captured section. AniimoCamp's top power is 90 versus 105 in AniimoTools/AniimoPlay, consistent with incomplete Level7/RV21 coverage.

This is a bounded source-section coverage gap and contributes 8 to the 468-vs-385 net method-row reconciliation.

Sources:
- AniimoTools Carousel Mill, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/carousel-mill/
- AniimoPlay Carousel Mill, build 1.1.3846247: https://aniimoplay.com/homeland/facilities/carousel-mill
- AniimoPlay recipe index: https://aniimoplay.com/homeland/recipes
- AniimoCamp Home Recipes: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.


## Leisure facility cross-check — Nimbus Bed, Starfall Hammock and Dewy House — 2026-12-02

### Nimbus Bed — 3 identities, no additional net row gap

Current in-game-checked roster:
- RV10 / Level 1: Wool ×4; 2,250 work; Leisure Lv2; 560 total batch sale.
- RV13 / Level 2: Quick Wool ×6; 2,700 work; Leisure Lv3; 840 total batch sale; Resource Detector Lv5 gate.
- RV16 / Level 3: Petals ×6; 2,700 work; Leisure Lv3; 1,380 total batch sale.
- Storage: 80 at Level 1; 120 at Levels 2–3.
- Placement: one at RV10; two from RV16.
- Matching personality: Judicious +20%.

Family eligibility discrepancy:
- AniimoTools in-game-checked 27 Nov roster: Wool = Turbo, Dreaple, Nimbi families; Petals = Irisal, Irisalis, Iris families.
- Aniimo Camp and AniimoPlay's static recipe records identify the base species Nimbi for Wool and Iris for Petals, without the expanded form-family list.
- Aniiland independently confirms the three recipe identities, RV gates, outputs and sale values but uses a generic skill token rather than naming all variants.
Adopt the newer in-game-checked family roster provisionally; retain base-species-only listings as a documented source-detail conflict. This does not create a recipe-row count difference.

Dependency graph:
- Wool ×4 → Joy Wheel Loom Woolen Yarn ×1.
- Woolen Yarn → Joy Wheel Loom Wool Fabric and Crafting Table Wind Chime, Dream Catcher and Advanced Wind Chime.
- Woolen Yarn → Joy Wheel Loom Sisal Plush Mat together with Jukebox Dryer Agave Fiber.
- Petals ×6 → Jukebox Dryer Dried Flowers ×1 batch (the dryer outputs Dried Flowers ×6 from Petals ×6).
- Petals ×6 also directly feeds Soap/Premium Soap and other Crafting Table recipes; Dye also consumes Petals ×6 plus Scales ×8.
A single Nimbus worker slot must therefore be scheduled between Wool-family and Petals-family production. At RV16, a second Nimbus Bed adds parallel staffing capacity.

### Starfall Hammock — two identities, one visible Camp-section row difference

- RV12 / Level 1: Star ×2; 2,700 work; Leisure Lv3; 780 Home Coins per batch. Family: Celestis or Stellarys. Cool −1 is preferred; without Cooling Unit, speed is 80%.
- RV21 / Level 2: Gold-Speck Cap ×8; 2,700 work; Leisure Lv3; 2,312 Home Coins per batch. Family: Pouchwisp or Coinwisp. Warm +1 is preferred; without Heat Furnace, speed is 80%.
- Matching personality: Faithful +20%.
- Storage: 40 at both levels.
- Placement: one from RV12; two from RV18. The second placement is available three RV levels before the Level 2 recipe unlocks at RV21.
- Level 2 upgrade: 546,000 Home Coins; direct-buy listing 599,000. Preserve the 1,000 coin arithmetic discrepancy between direct-buy and sequential upgrade total for live verification.

Source comparison:
- AniimoTools and AniimoPlay list both recipes.
- Aniiland 3.1.7 lists both recipes and RV12/RV21 unlocks.
- Aniimo Camp's accessible station section lists Star ×2 but does not expose Gold-Speck Cap ×8.
Record one visible station-section row difference (not an Electric pair). Count it in the localized source-row total as an observed omission from the accessible Camp recipe listing, without claiming the underlying database is necessarily missing it.

Gold-Speck Cap dependency:
- Starfall Hammock Gold-Speck Cap ×8 → Carousel Mill Gold Dust ×1.
- Gold Dust then feeds Gold Dust Sachet (with Dried Flowers) and Glitter Powder (with Bright Silver Powder and Scales).
A single Starfall batch supplies exactly one Gold Dust batch. This makes Starfall a direct upstream bottleneck for Carousel Mill's RV21 Gold Dust line.

### Dewy House — 2 identities, no additional net row gap

- RV6 / Level 1: Aromathyst ×4; 2,250 work; Leisure Lv2; 224 total batch sale.
- RV11 / Level 2: Quick Aromathyst ×12; 2,700 work; Leisure Lv3; 672 total batch sale; Resource Detector Lv3 gate.
- Family: Dewy or Fragrancier.
- Matching personality: Instinctive +20%.
- Storage: 80 at Level 1; 240 at Level 2.
- Placement: one at RV6; two from RV17.
- AniimoTools, Aniimo Camp and Aniiland agree on both recipe identities; no new net row difference is credited.

Aromathyst feeds multiple Phonolfactory recipes (incense, Herbal Ginseng Aroma, Orange Flower Incense) and later personal-care products such as Coconut Milk Lotion and Orange Flower Skin Balm. Dewy House output should be treated as a shared production input, not an isolated sale material.

### Updated confirmed reconciliation

- Blazing Stove: 10
- Bouncy Brew Keg: 6
- Pickling Jar: 2
- Jukebox Dryer: 4
- Joy Wheel Loom: 2
- Tidewhisper Sandcastle: 2
- Carousel Mill: 8
- Starfall Hammock: 1
- **Confirmed visible source-row differences: 35 of 83; 48 remain unexplained.**

Phonolfactory's three RV22 / Level 7 identities (six Normal/Electric method rows) remain candidate capture gaps and are excluded from the confirmed total. Simmering Pot and Claw Game Cooker retain four symmetric identity-conflict rows each, separately tracked and not added to the net count.

Sources:
- AniimoTools Nimbus Bed: https://aniimotools.dev/systems/homeland/stations/nimbus-bed/
- AniimoTools Starfall Hammock: https://aniimotools.dev/systems/homeland/stations/starfall-hammock/
- AniimoTools Dewy House: https://aniimotools.dev/systems/homeland/stations/dewy-house/
- AniimoPlay recipes: https://aniimoplay.com/homeland/recipes
- Aniimo Camp Home Recipes: https://aniimocamp.com/library/system-recipes/
- Aniiland materials facilities: https://aniiland.wintira.win/field-library/recipes-aniimo-materials
- Gold Dust downstream uses: https://www.aniimo.gg/item/gold-dust/

Last updated: 2026-12-02.


## Crafting Table — station-level source-native row reconciliation — 2026-12-02

| Source | Recipe identities / method rows | Interpretation |
|---|---:|---|
| AniimoTools facility detail | 32 current recipes / 64 method rows | Nine levels, RV3→RV22; power 15→135 |
| AniimoPlay facility detail | 33 identities | 32 current + 1 archived Harvest Platter; nine levels, power 15→135 |
| AniimoCamp Home Recipes | 24 visible identities / 48 method rows | 23 current + 1 archived Harvest Platter; captured section ends at Doll (Lv8), top power120 |

### Nine current formulas absent from the captured AniimoCamp section

1. **Magic Pumpkin Lantern** — Lv1, Magical Wonder Night seasonal Formula Notes.
2. **Memory Lantern** — Lv1, Magical Wonder Night seasonal Formula Notes.
3. **Glowfruit Lantern Set** — Lv1, Magical Wonder Night seasonal Formula Notes.
4. **Star Diamond** — Lv8.
5. **Pearl Face Cream** — Lv8.
6. **Quicksilver Springstone** — Lv9 / RV22.
7. **Glitter Powder** — Lv9 / RV22.
8. **Orange Flower Scented Mat** — Lv9 / RV22.
9. **Premium Quicksilver Springstone** — Lv9 / RV22, Crafting Module Lv8.

Each missing identity has Normal and Electric execution rows, accounting for **18 method rows**. The 23 current Camp identities visible in the captured section otherwise match the current list; its one archived Harvest Platter row is preserved as historical. The 120-vs-135 top power ceiling independently corroborates the missing Level9 tier.

This is a bounded source-section coverage gap and contributes 18 to the 468-vs-385 net method-row reconciliation.

Sources:
- AniimoTools Crafting Table, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/crafting-table/
- AniimoPlay Crafting Table, build 1.1.3846247, checked 31 Oct 2026: https://aniimoplay.com/homeland/facilities/crafting-table
- AniimoCamp Home Recipes: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.


## Well — ten identities, downstream demand and source-section capture gap — 2026-12-02

### Recipe identity and output table

| RV / Well Lv | Output | Quantity | Workload | Water ability | Sale / item | Gross batch sale | Unlock |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| RV4 / Lv1 | Well Water | 10 | 1,800 | 1 | 12 | 120 | — |
| RV5 / Lv1 | Quick Well Water | 15 | 1,800 | 1 | 12 | 180 | Resource Detector Lv1 |
| RV8 / Lv2 | Plain Fresh Water | 8 | 2,250 | 2 | 46 | 368 | — |
| RV12 / Lv3 | Quick Fresh Water | 17 | 2,700 | 3 | 46 | 782 | Resource Detector Lv4 |
| RV13 / Lv4 | Deep Rock Spring Water | 6 | 2,700 | 3 | 150 | 900 | — |
| RV15 / Lv4 | Quick Deep Rock Spring Water | 9 | 2,700 | 3 | 150 | 1,350 | Resource Detector Lv6 |
| RV17 / Lv5 | Natural Mineral Spring | 6 | 2,700 | 3 | 250 | 1,500 | — |
| RV17 / Lv5 | Quick Natural Mineral Spring | 9 | 2,700 | 3 | 250 | 2,250 | Resource Detector Lv7 |
| RV21 / Lv6 | Snowmelt Cold Spring | 6 | 2,700 | 3 | 385 | 2,310 | — |
| RV21 / Lv6 | Quick Snowmelt Cold Spring | 9 | 2,700 | 3 | 385 | 3,465 | Resource Detector Lv10 |

All ten formulas have no material inputs. The “Water ability” column is the recommended worker ability level, not a water ingredient quantity. The Well is staffed by Water-capable Aniimo (recommended levels 1–3); Faithful is the source-reported matching personality (+20%). AniimoTools lists 50 Water-capable form profiles: 6 at Lv4, 17 at Lv3, 14 at Lv2 and 13 at Lv1. The six named Lv4 forms are Gachapus, Glacy, Jeburst, Panpanta, Sherro and Whirlbite; verify the exact form in the live worker list.

### Facility, storage and powered operation

Six levels unlock at RV4/8/11/13/17/21. Stock caps are 300 at Levels 1–2 and 340 at Levels 3–6. Placement limits are one from RV4, two from RV8, three from RV14 and four from RV19. Electric mode opens at RV12; power draw by level is 30/60/90/120/150/180. The source model gives a 30-minute powered batch at 100% supply and 25 minutes at 120%. These are source-derived values, not live stopwatch measurements. The facility is 2×2 and adds 10 Comfort.

Workloads: 1,800 for Water Lv1, 2,250 for Water Lv2, 2,700 for Water Lv3. Source estimates at the recommended level are 30 minutes; at Water Lv4 they are 12 minutes, 16m40s and 22m30s respectively. Faithful and food-bowl modifiers remain source-model calculations. E-mode does not require a Water worker, but Hauling is still required after production.

### Downstream consumers

- **Well Water:** Wheat Tea, Toasted Rice Green Tea, Bread, Premium Bread, Pottery, River-Washed Stones, Premium River-Washed Stones, Plain Rice Porridge and Rose Concentrate.
- **Plain Fresh Water:** Sweet Rice Drink, Premium Sweet Rice Wine, Potato Kvass, Strawberry Juice, Apple Juice, Gleam Fruit Nectar, Rock Candy, Agave Syrup, Golden Lantern Pumpkin Soup, Creamy Potato Soup, Premium Potato Soup, Umbral Hot Pot and Rice Drink.
- **Deep Rock Spring Water:** Grape Juice, Ginseng Water, Grape Lemon Drink, Walnut Milk, Soap, Premium Soap, Malt Sugar, Jello, Premium Jello and Porcelain.
- **Natural Mineral Spring:** Agave Drink, Hot Cocoa, Cranberry Juice, Orange Flower Dew, Mixed Perfume, Premium Mixed Perfume and Coconut Milk.
- **Snowmelt Cold Spring:** Orange Flower Skin Balm, Potato Starch, Sorghum Porridge, Sorghum Fermented Mash, Quicksilver Springstone and Premium Quicksilver Springstone.

Quick-labelled Well outputs are distinct formula identities. The checked downstream recipe lists consume the base water-grade item names; no downstream use for Quick-labelled output items was found in the checked recipe/item lists. Do not merge the formula identities or invent Quick-output consumers.

### Aniimo Camp accessible-section comparison

AniimoTools, AniimoPlay and Aniiland list ten Well identities. The accessible Aniimo Camp Well section exposes eight identities: both Well Water formulas, both Plain Fresh Water formulas, both Deep Rock Spring Water formulas and both Natural Mineral Spring formulas. It does not expose the two Level 6/RV21 Snowmelt Cold Spring identities (×6 and Quick ×9). Each formula has Normal and Electric execution methods; the two missing identities therefore account for **four visible method-row differences**. This is a bounded accessible station-section capture gap, not proof that the underlying Camp database lacks the formulas.

### Corrected global accounting

The earlier 35/83 checkpoint omitted the later Crafting Table comparison. Before Well, the named contributions sum to 53 (10 + 6 + 2 + 4 + 2 + 2 + 8 + 1 + 18), not 52. Adding Well's four method rows yields **57 of 83 localized; 26 remain unexplained**. This is localization of the 468-row AniimoTools vs 385-row Aniimo Camp source difference, not a deduplicated unique-formula total. Phonolfactory's six Level 7 candidate rows remain excluded; Simmering Pot and Claw Game Cooker symmetric identity conflicts remain separately tracked and are not added to the net total.

Sources:
- AniimoTools Well (in-game checked 27 Nov; page dated 28 Nov): https://aniimotools.dev/systems/homeland/stations/well/
- AniimoPlay Well (build 1.1.3846247; checked 31 Oct): https://aniimoplay.com/homeland/facilities/well
- Aniimo Camp Home Recipes: https://aniimocamp.com/library/system-recipes/
- Aniiland Well table (3.1.7): https://aniiland.pages.dev/field-library/recipes-materials
- Aniimo Pocket recipes: https://www.aniimopocket.com/items/recipes/
- Aniimo Pocket water item references: https://www.aniimopocket.com/items/well-water/ ; https://www.aniimopocket.com/items/plain-fresh-water/ ; https://www.aniimopocket.com/items/deep-rock-spring-water/ ; https://www.aniimopocket.com/items/natural-mineral-spring/ ; https://www.aniimopocket.com/items/snowmelt-cold-spring/

Last updated: 2026-12-02.



## Bouncy Brew Keg — corrected source capture, seasonal tier and power reconciliation — 2026-12-02

The earlier Bouncy Brew Keg comparison incorrectly counted 17 visible AniimoCamp identities and six missing method rows. A fresh recount shows **16 visible identities** in the captured station section: Toasted Rice Green Tea, Wheat Tea, Apple Juice, Potato Kvass, Strawberry Juice, Sugarcane Juice, Ginseng Water, Grape Juice, Grape Lemon Drink, Walnut Milk, Coconut Cooler, Cranberry Juice, Agave Drink, Coconut Cocoa, Hot Cocoa and Orange Flower Dew.

Four identities are absent from the accessible Camp section: **Gleam Fruit Nectar** plus the three Level 6/RV22 formulas **Cocoa Sweet Cone**, **Red Sorghum Rice Drink** and **Sugar Core Sweet Cone**. Each has Normal and Electric execution methods, so Bouncy Brew Keg contributes **8 method rows**, not six. This supersedes the earlier count. It is a bounded accessible-section capture gap, not proof of an underlying database omission.

### Gleam Fruit Nectar tier

Gleam Fruit Nectar consumes Memory Lanternfruit ×8 and Plain Fresh Water ×8. AniimoPlay and Aniiland classify it as Level 2 / Magical Night; AniimoTools places it in its Level 1 section. Use Level 2 as the working tier based on the two-source agreement, while retaining the AniimoTools section placement as an unresolved source-label conflict. Formula Notes are an unlock requirement, not a batch ingredient.

### Electric power ceiling and timer basis

AniimoCamp's captured Keg section lists top power 75; AniimoTools (page dated 28 Nov, in-game checked 27 Nov) and AniimoPlay (build 1.1.3846247) list Level 6 draw 90. Use 90 as the current working value and record 75 as a stale/incomplete capture conflict.

AniimoTools distinguishes grid supply rate in its derived timer table: 135 work = 1m48s at 100% and 1m30s at 120%; 243 work = 2m42s at 100% and 2m15s at 120%; 405 work = 4m30s at 100% and 3m45s at 120%. AniimoPlay's published 1m48s / 2m42s / 4m30s values align with the 100% baseline; its page notes up to 20% faster at full efficiency. AniimoCamp's rounded 2m / 3m / 5m values are also consistent with rounding the 100% baseline. Do not treat the 120%-versus-100% figures as a disagreement. Stopwatch verification remains open.

### Corrected global total

The corrected station contribution is Bouncy Brew Keg 8. Before Well, named station contributions total 55 (Blazing Stove 10 + Bouncy Brew Keg 8 + Pickling Jar 2 + Jukebox Dryer 4 + Joy Wheel Loom 2 + Tidewhisper Sandcastle 2 + Carousel Mill 8 + Starfall Hammock 1 + Crafting Table 18). Adding Well's four missing method rows gives **59 of 83 localized; 24 remain unexplained**. Source counts remain 468 AniimoTools rows versus 385 AniimoCamp rows; this is row-difference localization, not a deduplicated formula total. Phonolfactory's six Level 7 candidate rows remain excluded; symmetric identity conflicts remain separately tracked.

Sources: AniimoTools Bouncy Brew Keg (https://aniimotools.dev/systems/homeland/stations/bouncy-brew-keg/); AniimoPlay Bouncy Brew Keg (https://aniimoplay.com/homeland/facilities/bouncy-brew-keg); AniimoCamp Home Recipes (https://aniimocamp.com/library/system-recipes/); Aniiland cooking and processing recipes, Planner 3.1.7 (https://aniiland.wintira.win/field-library/recipes-cooking).

Last updated: 2026-12-02.


## Simmering Pot — corrected source-native row reconciliation and lifecycle — 2026-12-02

### Source comparison

| Source | Identities / rows | Interpretation |
|---|---:|---|
| AniimoTools, in-game checked 27 Nov / page dated 28 Nov | 17 identities / 34 Normal+Electric rows | Includes Golden Lantern Pumpkin Soup and three Level 7/RV21 formulas; excludes Umbral Sweet Spicy Sauce |
| AniimoPlay, build 1.1.3846247 | 18 identities | Includes both seasonal formulas and all three Level 7 formulas |
| Aniiland Planner 3.1.7 | 18 identities | Includes both seasonal formulas; Umbral is marked archived Harvest Moon |
| Aniimo Camp accessible station section, captured 2 Dec | 14 identities / 28 method rows | Includes Umbral, omits Golden Lantern and all three Level 7/RV21 recipes; captured section ends after Cranberry Jam and top power 90 |

### Four missing identities and one seasonal substitution

The accessible Camp section omits four identities present in AniimoTools: **Golden Lantern Pumpkin Soup**, **Orange Flower Syrup**, **Potato Starch** and **Sorghum Porridge**. Each identity has Normal and Electric execution methods. Camp additionally lists **Umbral Sweet Spicy Sauce**, which AniimoTools does not.

- **Net gap:** the three Level 7/RV21 recipes (Orange Flower Syrup, Potato Starch, Sorghum Porridge) are missing from Camp, accounting for **6 net method rows**.
- **Symmetric seasonal conflict:** Golden Lantern Pumpkin Soup is Tools-only and Umbral Sweet Spicy Sauce is Camp-only; two methods each produce **4 symmetric identity-conflict rows**, tracked separately from the net gap.
- The previous zero-net Simmering Pot claim was incorrect because it counted only the seasonal substitution and missed the three Level 7 formulas. Correct net contribution: **6 rows**.

### Seasonal unlock conflict

Golden Lantern Pumpkin Soup uses Magic Pumpkin ×8 + Memory Lanternfruit ×8 + Plain Fresh Water ×8; 203 work; Fire Lv2; sale 1,830. AniimoTools labels it Level1; AniimoPlay and Aniiland label it Level3 / Magical Night. It requires Formula Notes – Lantern Pumpkin Soup and is limited to its seasonal window. Umbral Sweet Spicy Sauce uses Moondew Radish ×8 + Waxing Moon Pepper ×8 + Sea Salt ×23; 243 work; Fire Lv3; sale 2,390; Recipe Note: Umbral Sweet and Spicy Sauce. AniimoPlay and Camp include it as seasonal; Aniiland marks it archived Harvest Moon. Do not assume it is evergreen.

### Level 7 formulas absent from Camp

- Orange Flower Syrup — Orange Flower ×8 + Agave Syrup ×1; 243 work; Fire Lv3; sale 7,400; RV21/Lv7.
- Potato Starch — Premium Potato ×6 + Snowmelt Cold Spring ×6; 162 work; Fire Lv3; sale 6,280; RV21/Lv7.
- Sorghum Porridge — Sorghum ×10 + Snowmelt Cold Spring ×6; 162 work; Fire Lv3; sale 6,440; RV21/Lv7.

### Facility and worker baseline

Seven levels unlock at RV5/7/9/12/15/18/21. Upgrade costs: 1,200 initial, then 12,300, 16,000, 72,000, 230,000, 910,000 and 2,180,000. Cumulative buy prices: 1,200; 13,500; 29,500; 101,500; 331,500; 1,241,500; 2,510,500. Output capacity is 20 at every level. Power draw is 15/30/45/60/75/90/105. One placement from RV5; two from RV12. The facility has one Fire worker slot, 1.5×1.5 footprint and 10 Habitability.

AniimoTools lists 25 Fire-capable forms (4 Lv4, 10 Lv3, 7 Lv2, 4 Lv1). Recipe requirements are Fire Lv1–3. Tenacious gives +20% work efficiency; an empty bowl applies ×0.2. E-mode unlocks at RV12 and does not require a staffed Fire Aniimo, but still requires power, inputs, output capacity and Hauling. Camp's top power90 is a stale/incomplete capture; current seven-level sources show105.

### Electric timer basis

AniimoTools' derived times distinguish grid supply rate: 68/81 work = 54s at 100%, 45s at 120%; 108/135/162 = 1m48s at 100%, 1m30s at 120%; 203/243 = 2m42s at 100%, 2m15s at 120%; 324 = 3m36s at 100%, 3m at 120%. AniimoPlay's listed E-mode times align with the 100% baseline; Camp rounds to whole minutes. These are not contradictory timer values. Live stopwatch verification remains open.

### Downstream demand map

- Rose Concentrate → Rose Shortbread (Claw Game Cooker; recipe note required).
- Rock Candy → Potato Kvass (Bouncy Brew Keg); Apple Candy/Grape Candy (Claw Game Cooker); Tanghulu, Sugar-Roasted Chestnuts and Moondew Radish Slices (Blazing Stove); Sweet Rice Drink, Premium Sweet Rice Wine and Candied Lanternfruit (Pickling Jar).
- Maple Sugar Chunk → Maple Candy Star (Claw Game Cooker); Jello/Premium Jello (Blazing Stove).
- Malt Sugar → Cocoa Spread/Cranberry Jam (Simmering Pot); Strawberry Candy (Blazing Stove).
- Cocoa Spread → Cranberry Chocolate (Blazing Stove); Berry Chocolate Coconut Pudding and Premium version (Claw Game Cooker); Cocoa Sweet Cone (Bouncy Brew Keg).
- Agave Syrup → Agave Drink (Bouncy Brew Keg); Candied Orange Flower (Pickling Jar); Orange Flower Syrup (Simmering Pot); Sugar Core Sweet Cone (Bouncy Brew Keg).
- Potato Starch → Shredded Coconut Cake and Cranberry Soft Cake (Blazing Stove).
- Dried Ginseng → Ginseng Porridge (Simmering Pot) and Ginseng Water (Bouncy Brew Keg).
- The checked item-use lists show no further recipe consumers for Sorghum Porridge, Orange Flower Syrup, Cranberry Jam, Grape Jam, Strawberry Jam, Maple Candy Apple Jam, Plain Rice Porridge, Chestnut Purée or the two seasonal sauces; treat them as finished outputs until evidence changes.

Upstream sources include Farmland, Woodland, Carousel Mill, Jukebox Dryer, Tidewhisper Sandcastle and Well. The full recipe input ledger remains in the focused Simmering Pot Notion record.

### Current global row reconciliation

Previous checkpoint: 59 of 83 localized. Simmering Pot adds six net missing rows, bringing the current named station comparisons to **65 of 83 localized; 18 remain unexplained**. The four seasonal symmetric identity-conflict rows remain separate. This is localization of the AniimoTools 468-row vs Aniimo Camp 385-row difference, not a deduplicated unique-formula count. Phonolfactory's six Level7 candidate rows remain excluded.

Sources: https://aniimotools.dev/systems/homeland/stations/simmering-pot/ ; https://aniimoplay.com/homeland/facilities/simmering-pot ; https://aniimocamp.com/library/system-recipes/ ; https://aniiland.pages.dev/field-library/recipes-cooking ; https://www.aniimopocket.com/items/rock-candy/ ; https://www.aniimopocket.com/items/agave-syrup/ ; https://www.aniimopocket.com/items/malt-sugar/ ; https://www.aniimopocket.com/items/cocoa-spread/ ; https://www.aniimopocket.com/items/potato-starch/ ; https://www.aniimopocket.com/items/sorghum-porridge/.

Last updated: 2026-12-02.



## Carousel Mill — source-level lifecycle completion and expanded dependency graph — 2026-12-02

Carousel Mill is source-level lifecycle complete. AniimoTools and AniimoPlay list 14 current identities / 28 Normal+Electric methods. The accessible Aniimo Camp station section exposes ten identities through Level6 and omits four Level7 identities: Pearl Powder, Bright Silver Powder, Gold Dust and Sorghum Flour. These four × two methods localize eight net method rows, already included in the global 65/83 checkpoint. No symmetric identity substitution was found among the ten shared formulas.

Facility: RV2; seven levels unlock RV2/5/9/13/16/18/21. Upgrade costs after initial purchase: 1,800/16,000/81,000/320,000/910,000/2,180,000. Published direct-purchase field for Level7 is 3,506,970; sequential arithmetic including initial 170 sums to 3,508,970, a 2,000 discrepancy to verify in the live Furniture Store. Power draw 15/30/45/60/75/90/105; storage 20 at every level; one placement from RV2, two from RV9; E-mode RV12; footprint 5.5×5.5; Habitability +10.

Recipe union:
- Wheatmeal: Wheat×50; 54 work; Wind1; sale70.
- Milled Rice: Rice×18; 54 work; Wind1; sale240.
- Tofu: Soybean×16; 54 work; Wind1; sale230.
- Lavender Powder: Lavender×7; 68 work; Wind2; sale650.
- Ginseng Powder: Ginseng×3; 81 work; Wind3; sale1,160.
- Rice Drink: Milled Rice×2 + Plain Fresh Water×16; 162 work; Wind3; sale1,860.
- Coconut Oil: Coconut×5; 81 work; Wind3; sale1,580.
- Refined Flour: Premium Wheat×15; 81 work; Wind3; sale1,260.
- Cocoa Powder: Cocoa×6; 81 work; Wind3; sale2,470.
- Coconut Milk: Coconut×5 + Natural Mineral Spring×6; 162 work; Wind3; sale3,820.
- Pearl Powder: Pearl×2; 81 work; Wind3; sale1,810.
- Bright Silver Powder: Silver Ore×2; 81 work; Wind3; sale3,140.
- Gold Dust: Gold-Speck Cap×8; 81 work; Wind3; sale3,140.
- Sorghum Flour: Sorghum×10; 81 work; Wind3; sale3,310.

Worker rules: Wind ability; Tenacious +20%; empty bowl ×0.2. AniimoTools lists 47 Wind-capable forms: 4 Wind Lv4, 25 Lv3, 3 Lv2, 15 Lv1. Rates per minute by requested level: asks Lv1 → 60/180/240/300 for worker Lv1–4; asks Lv2 →45/60/180/240; asks Lv3 →30/45/60/180. E-mode nominal timers: 54s for 54/68/81-work recipes and 1m48s for 162-work recipes at 100% supply; derived 120% values 45s and 1m30s. Player assistance adds 120 work/min on supported normal steps. Live stopwatch validation remains open.

Upstream input origins: Farmland supplies Wheat, Rice, Soybean, Lavender, Ginseng, Premium Wheat and Sorghum; Well supplies Plain Fresh Water and Natural Mineral Spring; Woodland supplies Coconut and Cocoa (Warmth +2 / Heat Furnace dependency); Tidewhisper Sandcastle supplies Pearl (Shelly family); Mine supplies Silver Ore; Starfall Hammock supplies Gold-Speck Cap (Celestis family). Lavender has an enforced Light/Sunlamp dependency at its Farmland source. Do not apply crop/tree climate requirements to the Mill.

Direct downstream consumers:
- Wheatmeal → Apple Tart, Bread, Premium Bread, Lavender Cookies, Rose Shortbread.
- Milled Rice → Rice Drink, Soy Sauce Fried Rice, Toasted Rice Green Tea, Ginseng Porridge, Plain Rice Porridge, Premium Sweet Rice Wine, Sweet Rice Drink, Magic Pumpkin Cake, Cherry Blossom Rice Ball.
- Tofu → Dried Bean Curd, Soy Sauce Tofu.
- Lavender Powder → Lavender Cookies, Lavender Sachet.
- Ginseng Powder → Ginseng Chestnut Cake, Herbal Ginseng Aroma.
- Rice Drink → Steamed Vermicelli Roll, Walnut Cake, Rice Vinegar.
- Coconut Oil → Soap, Premium Soap, Lotion, Strawberry Cream Puff.
- Refined Flour → Coconut Cookie, Flower Bread, Strawberry Cream Puff.
- Cocoa Powder → Cocoa Spread, Coconut Cocoa, Hot Cocoa.
- Coconut Milk → Berry Chocolate Coconut Pudding, Premium Berry Chocolate Coconut Pudding, Coconut Milk Lotion.
- Pearl Powder → Pearl Face Cream.
- Bright Silver Powder → Glitter Powder.
- Gold Dust → Glitter Powder, Gold Dust Sachet.
- Sorghum Flour → no further recipe consumer found in the checked index.

Milled Rice is a shared intermediate with nine direct consumers; Wheatmeal feeds five. Bright Silver Powder and Gold Dust converge into Glitter Powder. Gross sale value is not net profit; account for raw-input opportunity cost, upstream station capacity, power, storage and hauling.

Lifecycle: production enters the 20-unit local buffer, then player or Hauling Aniimo transfers output through a Storage Unit to Home warehouse inventory. Full-buffer pause/queue behavior, storage range, carry capacity and hauling round-trip remain live checks. Electric mode removes the Wind worker but not ingredients, power, buffer limits or hauling.

Status: SOURCE-LEVEL LIFECYCLE COMPLETE. Global row checkpoint remains 65/83 localized; 18 unresolved. Carousel Mill's eight rows are already included. Gate B facility scope: 0 material processors + 0 item-production stations remaining. Gate B remains IN PROGRESS; HPF-1C 1/5 fully closed gates; foundation remains 85%.

Sources: https://aniimotools.dev/systems/homeland/stations/carousel-mill/ ; https://aniimoplay.com/homeland/facilities/carousel-mill ; https://aniimocamp.com/library/system-recipes/ ; https://aniimoplay.com/homeland/recipes ; https://www.aniimopocket.com/items/recipes/ ; https://aniimo.gg/homeland/recipes/.

Last updated: 2026-12-02.


## Crafting Table — source-field conflict correction — 2026-12-02

The station-level 18-row capture gap is already present in this crosswalk. This addendum corrects field interpretation without changing that count.

- **Seasonal unlock tiers:** AniimoPlay places Magic Pumpkin Lantern and Memory Lantern at Lv4 and Glowfruit Lantern Set at Lv5. AniimoTools' in-game-checked page groups all three under its Level 1 section. Preserve the source-specific tier labels; the exact current live unlock and Formula Note requirements still need a client check. Do not silently overwrite one source with the other.
- **Premium Rose Freshener ability:** AniimoPlay and Aniiland list Perfumery Lv2; AniimoTools' in-game-checked Crafting Table page labels Artisanship Lv2. Use Artisanship Lv2 provisionally because the latter is explicitly in-game checked, but leave the conflict open until the live recipe panel is inspected.
- **Flowers in a Bottle acquisition:** Recipe Note requirement is supported; the acquisition channel is not settled. AniimoTools says Home Shop bot, while an older snapshot recorded Dream Spark Exchange for 1 Spark. Treat the older exchange listing as unverified.
- **Level 9 purchase arithmetic:** direct-buy field 4,473,320 vs sequential upgrade sum 5,924,320; 1,451,000 difference. Keep separate until live Furniture Store verification.

The global checkpoint remains 65/83 localized, 18 unresolved. Crafting Table's 18 rows are already included; no total change. No live client test is claimed.

Last updated: 2026-12-02.


## Joy Wheel Loom — source-level closure and current foundation status — 2026-12-02

The Joy Wheel Loom is source-level lifecycle complete. AniimoTools (in-game checked 27 Nov), AniimoPlay and Aniiland agree on seven current formulas across five levels (RV7/10/15/19/21). Aniimo Camp's accessible station section exposes six earlier-tier formulas and omits Sisal Plush Mat; its Normal and Electric methods account for **2 net method rows**. Camp's visible power ceiling is 60, while the current five-level sources list 75 at Level5.

Sisal Plush Mat consumes Agave Fiber ×1 + Woolen Yarn ×1, workload 162, Wind Lv3, sale 4,680; it unlocks at RV21 / Loom Lv5. It is an upstream input for Crafting Table Level9 / RV22 Orange Flower Scented Mat, with Dried Orange Flower as the other input. The complete Cotton, Wool, Palm Bark, Dye and Agave Fiber chains and downstream consumers are documented in the focused Joy Wheel Loom record.

The earlier 24/83 checkpoint in the historical Joy Wheel section is superseded. Current global reconciliation remains **65/83 localized; 18 unresolved**. Joy Wheel Loom's two rows are already included. No change to the global total.

**Joy Wheel Loom: SOURCE-LEVEL LIFECYCLE COMPLETE.** Remaining live checks: Level5 direct-buy field 1,200,400 vs 1,559,500 summed upgrade costs; RV14 second placement; E-mode 100%/120% timer; live sale values; full-buffer and hauling measurements.

Gate B remaining: **3 material processors + 2 item-production stations**. Gate B remains IN PROGRESS; HPF-1C remains 1/5 fully closed gates; foundation remains 85%.

Sources: https://aniimotools.dev/systems/homeland/stations/joy-wheel-loom/ ; https://aniimoplay.com/homeland/recipes ; https://aniiland.wintira.win/field-library/recipes-crafting ; https://aniimocamp.com/library/system-recipes/.

Last updated: 2026-12-02.


## Phonolfactory Table — two-path Level 7 unlock and candidate capture gap — 2026-12-02

AniimoTools, AniimoPlay and Aniiland list 16 active Phonolfactory Table formulas. The accessible Aniimo Camp section exposes 13 through Level6 and a 90-power ceiling; it does not expose the Level7 trio: Coconut Milk Lotion, Gold Dust Sachet and Orange Flower Skin Balm. The current seven-level sources list 105 power. Each missing identity has Normal and Electric execution methods (six candidate rows).

Do not add these six rows to confirmed global progress yet: Aniimo Camp's page-wide counter remains 385/385 and the visible section may be stale or partially rendered. The candidate gap remains separately tracked, outside the current **65/83 localized; 18 unresolved** checkpoint.

The Level7 RV threshold is now clarified as two acquisition paths:
- Direct Home Shop purchase: 3,439,500 Home Coins at RV21.
- Upgrade from Level6: 2,850,000 Home Coins at RV22.
AniimoPocket explicitly records both; this reconciles AniimoPlay/Aniiland's RV21 direct-buy figure with AniimoTools' RV22 upgrade threshold.

Phonolfactory Table is source-level lifecycle complete. Its 16-formula catalogue, inputs, workloads, Perfumery roster/rates, Instinctive bonus, module/Recipe Note gates, E-mode, upstream/downstream chains, 20-unit stockpile and hauling lifecycle are documented. Live validation remains for current client prices, Lotion note acquisition, actual Aromathyst throughput, E-mode grid timing and hauling measurements.

Gate B remaining: **2 material processors + 2 item-production stations**. Gate B remains IN PROGRESS; HPF-1C remains 1/5 fully closed gates; foundation remains 85%.

Sources: https://aniimotools.dev/systems/homeland/stations/phonolfactory-table/ ; https://aniimoplay.com/homeland/facilities/phonolfactory-table ; https://aniiland.pages.dev/field-library/recipes-crafting ; https://www.aniimopocket.com/items/phonolfactory-table-level-7/ ; https://aniimocamp.com/library/system-recipes/.

Last updated: 2026-12-02.


## Woodworking Bench — source-level closure and RV wood-chain checkpoint — 2026-12-02

Woodworking Bench is source-level lifecycle complete. AniimoTools (in-game checked 27 Nov), AniimoPlay build 1.1.3846247, Aniimo Camp and Wikily agree on the four current formulas: Rough Lumber (Wood Block ×8, 34 work), Standard Planks (Rough Lumber ×8, 34), Laminated Beams (Standard Planks ×8, 41) and Densified Timber Component (Laminated Beams ×4, 41). Required Artisanship is Lv2 for the first two and Lv3 for the latter two; Energetic adds 20% staffed efficiency.

Facility progression is RV6/10/14/18; upgrade costs 4,200/16,300/75,000/340,000; power 15/30/45/60; 20-item storage; E-mode RV12; placement 1/2/3/4 from RV6/10/14/18. E-mode is 27s at 100% grid supply and 22.5s at 120%. Four Level4 benches draw 240 power.

The full RV6→22 material conversion requirement is 929,470 Rough Lumber, 115,570 Standard Planks, 13,940 Laminated Beams and 2,910 Densified Timber Components: 1,061,890 Bench batches and 7,435,760 Wood Blocks if all inputs are produced from scratch. Level6 Woodland yields 122 Wood Blocks per 40-minute cycle; at 21 plots, theoretical maximum is 2,562 per cycle (64.05/min). This is a theoretical feedstock ceiling, not a guaranteed live rate.

No source-listed Co-op Store sale price was found for the four processed wood products. Do not assume they are unsellable or worth zero; live client verification remains open. Full-buffer behavior, hauling capacity and sustained 120% power with four benches also remain live checks.

The current global reconciliation remains **65/83 localized; 18 unresolved**. Woodworking Bench adds no new Camp source-row difference. Phonolfactory's six Level7 rows remain candidate-only and excluded.

Gate B remaining: **1 material processor + 2 item-production stations**. Gate B remains IN PROGRESS; HPF-1C remains 1/5 fully closed gates; foundation remains 85%.

Sources: https://aniimotools.dev/systems/homeland/stations/woodworking-bench/ ; https://aniimotools.dev/systems/homeland/stations/woodland/ ; https://aniimotools.dev/systems/homeland/rv-levels/ ; https://aniimoplay.com/homeland/facilities ; https://aniimocamp.com/library/system-recipes/ ; https://wikily.gg/aniimo/homeland-furniture/woodworking-bench/.

Last updated: 2026-12-02.


## Chimney Kiln — source-level lifecycle closure and RV ore-chain checkpoint — 2026-12-02

Chimney Kiln is source-level lifecycle complete. AniimoTools (in-game checked 27 Nov), AniimoPlay, Wikily and Aniimo Camp agree on the four current formulas:
- Coarse-Sifted Ore: Mineral Sand ×8 → ×1; 34 work; Fire Lv2.
- Sintered Ore Brick: Coarse-Sifted Ore ×8 → ×1; 34 work; Fire Lv2.
- Refined Ore: Sintered Ore Brick ×8 → ×1; 41 work; Fire Lv3.
- Microcrystalline Ore Plate: Refined Ore ×4 → ×1; 41 work; Fire Lv3.

Facility progression: RV6/10/14/18; upgrade costs 4,200/16,300/75,000/340,000; power 15/30/45/60; storage20; E-mode RV12; placement1/2/3/4; footprint5.5×5.5; Habitability+10. Fire ability with Practical +20%; 25 Fire forms, including four Lv4 forms. E-mode 27s at 100% supply / 22.5s at 120%; four Level4 Kilns draw 240 power.

RV6→22 ore conversion requires 792,440 Kiln batches and 5,548,480 Mineral Sand. Add 1,070 direct Mineral Sand in RV3→6 for 5,549,550 total from scratch. The four-source RV21/RV22 Microcrystalline Ore Plate consensus remains 460 and 1,320; Aniiland/AniimoWiki higher outliers are retained in the errata. Mine and Kiln throughput figures are theoretical steady-state comparisons, not a phased progression ETA.

All four recipes match the accessible Camp listing; no new method-row gap is added. The current global reconciliation remains **65/83 localized; 18 unresolved**. Phonolfactory's six Level7 rows remain candidate-only and excluded.

**Chimney Kiln: SOURCE-LEVEL LIFECYCLE COMPLETE.** Live checks remain for actual RV upgrade counts, Mineral Sand yields, output sellability, full-buffer behavior, hauling and sustained 120% power.

Gate B remaining: **0 material processors + 2 item-production stations**. Gate B remains IN PROGRESS; HPF-1C remains 1/5 fully closed gates; foundation remains 85%.

Sources: https://aniimotools.dev/systems/homeland/stations/chimney-kiln/ ; https://aniimoplay.com/homeland/facilities ; https://aniimocamp.com/library/system-recipes/ ; https://wikily.gg/aniimo/homeland-furniture/chimney-kiln/ ; https://aniimotools.dev/systems/homeland/stations/mine/ ; https://aniimotools.dev/systems/homeland/rv-levels/.

Last updated: 2026-12-02.


## Aniipod Maker — source-level lifecycle closure and capture-resource chain — 2026-12-02

Aniipod Maker is source-level lifecycle complete. AniimoTools (in-game checked 27 Nov), AniimoPlay build 1.1.3846247, Aniimo Camp, AniimoGuide and GameWith agree on the three recipes:
- Aniipod: Rock ×12 → 1 device; 1,800 work; Lightning Lv1.
- Aniipod Pro: Clay ×10 → 1 device; 2,250 work; Lightning Lv2.
- Aniipod Mega: Shell ×6 → 1 device; 2,700 work; Lightning Lv3.

The three-level facility unlocks at RV3/6/9, costs 400/4,200/24,000, draws 30/60/90 power, has a 20-unit buffer, 4.5×4.5 footprint, Habitability +10 and one placement. E-mode from RV12 is 30m at 100% supply / 25m at 120%. No matching personality is listed; 24 Lightning forms are recorded, including four Lv4 forms.

Mine inputs: Rock ×6 per Mine Lv1 batch (two batches per Aniipod), Clay ×10 per Mine Lv2 batch, Shell ×6 per Mine Lv3 batch. Mineral Sand is a Mine byproduct, not a Maker ingredient. No Co-op Store sale values are listed; these are capture resources, not a documented Home Coin chain. Capture multipliers in the existing record remain community-reference values requiring live testing.

No new Camp method-row gap is added. Current global reconciliation remains **65/83 localized; 18 unresolved**.

**Aniipod Maker: SOURCE-LEVEL LIFECYCLE COMPLETE.** Live checks remain for capture multipliers, Co-op Store/inventory behavior, Mine yields, E-mode power supply and hauling.

Gate B remaining: **0 material processors + 1 item-production station**. Gate B remains IN PROGRESS; HPF-1C remains 1/5 fully closed gates; foundation remains 85%.

Sources: https://aniimotools.dev/systems/homeland/stations/aniipod-maker/ ; https://aniimoplay.com/homeland/facilities/aniipod-maker ; https://aniimocamp.com/library/system-recipes/ ; https://aniimoguide.com/homeland/facilities/aniipod-maker ; https://gamewith.ai/aniimo/en/facilities/aniipod-maker ; https://aniimotools.dev/systems/homeland/stations/mine/.

Last updated: 2026-12-02.


## Dance Pad Polisher — source-level lifecycle closure and EXP-resource chain — 2026-12-02

Dance Pad Polisher is source-level lifecycle complete. AniimoTools (in-game checked 19 Nov), AniimoPlay build 1.1.3846247, Aniimo Camp, GameWith, Wikily and Aniiland agree on the three recipes:
- Growth Bud ×3 from Potato ×23; 1,200 work; Lightning Lv1.
- Growth Flower ×2 from Soybean ×16; 3,000 work; Lightning Lv2.
- Growth Fruit ×1 from Rose ×8; 5,400 work; Lightning Lv3.

EXP values: Bud 1,000 each (3,000 per batch), Flower 5,000 each (10,000 per batch), Fruit 25,000 each (25,000 per batch). The item values are supported by Aniimo Pocket and EXP references; they are not Home Coin sale prices.

Facility progression is RV2/5/7; costs 170/2,900/12,000; power 30/60/90; storage20; one placement; E-mode RV12. Lightning Lv4 staffed times are 8m / 22m13s / 45m. E-mode at 100% is 20m/40m/60m and at 120% is 16m40s/33m20s/50m. It frees the worker but is slower than Lightning Lv4 staffed mode for all three formulas.

Raw crop opportunity-cost ratios: Growth Bud 16.30 EXP per raw crop coin; Growth Flower 56.82; Growth Fruit 80.13. These exclude seeds, crop growth/environment, labor, hauling and storage. Potato ×23 is an early bottleneck; Quick Potato at Ecological Module Lv3 yields ×46 per 40-minute cycle. Soybean ×16 and Rose ×8 each match one 40-minute harvest cycle; Growth Fruit's 45-minute Lightning Lv4 Polisher stage can become the slower stage.

The current global method-row reconciliation remains **65/83 localized; 18 unresolved**. Dance Pad Polisher adds no source gap. All five material processors and both item-production facilities now have source-level lifecycle records.

**Dance Pad Polisher: SOURCE-LEVEL LIFECYCLE COMPLETE.** Live checks remain for post-rain patch crop timing, Quick Potato output, current crop prices, EXP values, player assistance, sustained grid efficiency and full-buffer hauling.

Gate B facility scope: **0 material processors + 0 item-production stations remaining**. Gate B is facility-catalog complete; cross-cutting validations and unresolved source-row work remain. HPF-1C remains 1/5 fully closed gates; foundation remains 85%.

Sources: https://aniimotools.dev/systems/homeland/stations/dance-pad-polisher/ ; https://aniimoplay.com/homeland/facilities ; https://aniimocamp.com/library/system-recipes/ ; https://gamewith.ai/aniimo/en/facilities/dance-pad-polisher ; https://wikily.gg/aniimo/homeland-crafting/facilities/dance-pad-polisher/ ; https://aniiland.wintira.win/field-library/recipes-crafting ; https://www.aniimopocket.com/items/recipes/.

Last updated: 2026-12-02.


## Full source-row reconciliation refresh — 2026-12-02

Reopened the current AniimoTools recipe index and the current Aniimo Camp Home Recipes page. The current totals remain 468 Tools method rows and 385 Camp rows across 23 stations: an 83-row net difference. The previous 65/83, 18-unresolved checkpoint is superseded by this refreshed facility comparison: **77/83 localized; 6 candidate/unconfirmed**.

Newly localized current Camp capture gaps:
- **Farmland: +4 net rows.** Tools lists 25; Camp exposes 21. Five Tools-only crop identities are Magic Pumpkin, Memory Lanternfruit, Premium Potato, Quick Agave and Sorghum; Camp-only Captain Spud offsets one, leaving four net rows.
- **Mine: +2 rows.** Tools lists 14 methods; Camp exposes 12. Silver Ore ×2 and its Electric method are absent from the visible Camp Mine section.
- **Pickling Jar: +4 rows.** Tools lists 26 methods; Camp exposes 22. Candied Lanternfruit and Sorghum Fermented Mash are absent, two methods each. This supersedes the older two-row contribution.
- **Simmering Pot: +8 rows.** Tools lists 36 methods; Camp exposes 28. Missing identities are Golden Lantern Pumpkin Soup, Orange Flower Syrup, Potato Starch and Sorghum Porridge, two methods each. This supersedes the older six-row contribution. Umbral Sweet Spicy Sauce remains visible in Camp; the older seasonal identity conflict is separately tracked.
- **Claw Game Cooker: +2 rows.** Tools lists 34 methods; Camp exposes 32. Sea Salt Roasted Pumpkin and its Electric method are absent from the visible Camp section. Preserve the separate historical seasonal identity-conflict record.
- Existing Tidewhisper Sandcastle gap remains two rows: Quick Pearl and Sweet Cone are absent from the visible Camp section.

Updated confirmed ledger:
Blazing Stove 10; Bouncy Brew Keg 8; Simmering Pot 8; Pickling Jar 4; Jukebox Dryer 4; Joy Wheel Loom 2; Tidewhisper Sandcastle 2; Carousel Mill 8; Starfall Hammock 1; Crafting Table 18; Well 4; Farmland 4; Mine 2; Claw Game Cooker 2 = **77**.

The remaining six rows are the three Phonolfactory Table Level7 formulas (Coconut Milk Lotion, Gold Dust Sachet and Orange Flower Skin Balm) × Normal/Electric. Camp's visible section ends at Level6/90 power while the current Tools and AniimoPlay sources list Level7/105 power; Camp's global 385/385 counter prevents treating the visible omission as definitive. Keep those six candidate rows outside the confirmed 77 pending a complete source-native Camp export or live-client evidence.

Gate B facility scope is complete: all five material processors and both item-production facilities have source-level lifecycle records. Gate B acceptance still requires cross-cutting live validation. HPF-1C remains 1/5 fully closed gates; overall foundation remains 85%.

Sources:
- AniimoTools current recipe index: https://aniimotools.dev/systems/recipes/
- Aniimo Camp current Home Recipes: https://aniimocamp.com/library/system-recipes/
- AniimoTools Mine: https://aniimotools.dev/systems/homeland/stations/mine/
- AniimoTools Farmland: https://aniimotools.dev/systems/homeland/stations/farmland/

Last updated: 2026-12-02.


## Final source-row localization — Phonolfactory six confirmed — 2026-12-02

The remaining six rows are now confirmed, not candidate. AniimoTools lists Coconut Milk Lotion, Gold Dust Sachet and Orange Flower Skin Balm at Level7, each with a Normal and Electric method. The accessible Aniimo Camp Phonolfactory section ends at Level6 and 90 power; it does not list the three Level7 identities. Current Tools/Play facility sources show Level7 and 105 power.

The earlier exclusion based on Camp's page-wide 385/385 counter is superseded. That counter describes the Camp catalogue's own count; it does not establish station-by-station parity with the current Tools list. The six methods are now included in the confirmed net difference.

**Final result: 83/83 source-row differences localized; 0 unassigned.** This is not full structured ingestion of the 468 Tools rows or 385 Camp rows (still 0/468 and 0/385 in the master-ingestion ledger), and it is not live-client verification. The 23-station source-row gap is closed; cross-cutting live validation remains open. Gate B facility scope is complete; HPF-1C remains 1/5 fully closed gates; overall foundation remains 85%.

Sources: https://aniimotools.dev/systems/recipes/ ; https://aniimocamp.com/library/system-recipes/ ; https://aniimoplay.com/homeland/facilities/phonolfactory-table/.

Last updated: 2026-12-02.


## Complete 83-row source-gap ledger — 2026-12-02

This ledger enumerates every localized net difference between the current AniimoTools index (468 method rows) and Aniimo Camp (385). A “row” is a method row, not always a formula identity. Most production formulas have Normal + Electric methods; leisure facilities and Farmland have single timed/producer rows.

| Facility | Tools-only identities absent from Camp's visible station section | Camp-only / offset | Net rows |
|---|---|---|---:|
| Blazing Stove | Honey-Glazed Pumpkin Cup; Magic Pumpkin Cake; Cranberry Soft Cake; Orange Flower Rice Drink; Shredded Coconut Cake | — | 10 |
| Bouncy Brew Keg | Gleam Fruit Nectar; Cocoa Sweet Cone; Red Sorghum Rice Drink; Sugar Core Sweet Cone | — | 8 |
| Simmering Pot | Golden Lantern Pumpkin Soup; Orange Flower Syrup; Potato Starch; Sorghum Porridge | — | 8 |
| Pickling Jar | Candied Lanternfruit; Sorghum Fermented Mash | — | 4 |
| Jukebox Dryer | Agave Fiber; Dried Orange Flower | — | 4 |
| Joy Wheel Loom | Sisal Plush Mat | — | 2 |
| Tidewhisper Sandcastle | Quick Pearl; Sweet Cone | — | 2 |
| Carousel Mill | Pearl Powder; Bright Silver Powder; Gold Dust; Sorghum Flour | — | 8 |
| Starfall Hammock | Gold-Speck Cap | — | 1 |
| Crafting Table | Magic Pumpkin Lantern; Memory Lantern; Glowfruit Lantern Set; Star Diamond; Pearl Face Cream; Glitter Powder; Orange Flower Scented Mat; Premium Quicksilver Springstone; Quicksilver Springstone | — | 18 |
| Well | Quick Formula - Snowmelt Cold Spring; Snowmelt Cold Spring | — | 4 |
| Farmland | Magic Pumpkin; Memory Lanternfruit; Premium Potato; Quick Agave; Sorghum | Captain Spud (Camp-only) | 4 |
| Mine | Silver Ore | — | 2 |
| Claw Game Cooker | Sea Salt Roasted Pumpkin | — | 2 |
| Phonolfactory Table | Coconut Milk Lotion; Gold Dust Sachet; Orange Flower Skin Balm | — | 6 |
| **Total** | | | **83** |

Each missing production-station formula contributes Normal + Electric methods. Tidewhisper's two missing producer rows and Starfall's Gold-Speck Cap are single rows. Farmland's five Tools-only timed crop rows are offset by Camp-only Captain Spud, leaving four net rows.

The three Phonolfactory Level7 formulas are confirmed visible-capture gaps: Tools lists them at Level7 with Normal/Electric methods; Camp's station section ends at Level6/90 power. Camp's page-wide 385/385 count is an internal count and does not override the station-specific comparison.

**Result: 83/83 source-row differences localized; 0 unassigned.** This does not mean all 468 Tools rows or 385 Camp rows have been transcribed into the structured master. Formal ingestion remains 0/468 and 0/385; live-client verification remains open. Symmetric identity conflicts (Simmering Pot 4 rows, Pickling Jar 6 rows, Claw Game Cooker 4 rows) remain a separate axis and are not added to the 83.

Last updated: 2026-12-02.


## Build 4047363 item-attribution correction and source-scope audit — 2026-12-02

A separate source-scope audit is now recorded at [Homeland source-scope and build 4047363 attribution audit](../foundations/homeland-source-scope-and-build-4047363-attribution-audit-2026-12-02.md). It preserves the current source-native attribute subtotals without adding overlapping tags, records AniimoVerse's 783 headline / 640 paragraph conflict, and keeps AniimoPlay's 262 facility-index sum vs 264 recipe-page total and 256+6 arithmetic as separate unresolved discrepancies.

The November 26 build 4047363 patch diff corrected four processed-good descriptions: Coconut Milk Lotion (4010204), Gold Dust Sachet (4010206), and Orange Flower Skin Balm (4010205) now identify Phonolfactory Table; Sisal Plush Mat (4010221) now identifies Joy Wheel Loom. The older Joy Wheel Loom/Crafting Table descriptions are superseded historical text, not current attribution. AniiLogs reports the `formula_explict_data` table version changed but its rows read the same, so this is not evidence of 28 formula rebalances. These four attribution corrections do not change the 83-row Tools/Camp gap or the formal ingestion status (0/468 and 0/385).

Last updated: 2026-12-02.
