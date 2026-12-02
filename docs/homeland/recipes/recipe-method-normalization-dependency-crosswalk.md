# Aniimo Homeland Recipe Method Normalization & Dependency Crosswalk — 2026-12-02

Last updated: 2026-12-02
Evidence cutoff: public source snapshots checked 2026-12-02
Status: normalization framework and first-pass source crosswalk; not a complete 468-row transcription and not live-client verification.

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
