# HPF-1A — Canonical Recipe Catalogue & Dependency Graph Milestone

Last updated: 2026-12-03 — active platform authority corrected
Status: ACTIVE — newly established execution milestone
Parent milestone: HPF-1 — Complete Homeland Production Intelligence Foundation
Ultimate objective: Full Aniimo research, documentation, validation and optimization completion

# Goal

Produce one canonical, source-traceable Homeland production dataset that reconciles every accessible recipe row, distinguishes formulas from execution variants, catalogs all relevant items and unlock conditions, and connects the production network into a usable dependency graph.

This milestone is a measurable step toward full completion, not a declaration that the overall project is finished. HPF-1 remains the parent objective. Completion of HPF-1A should make later timing, staffing, logistics and profitability analysis substantially more efficient.

# Why this milestone exists

The current source collection contains several different totals and definitions:
- AniimoTools: 468 rows across 23 production stations; its interface exposes Electric mode as a separate view and publishes 24 Quick rows, 14 family-only rows and 31 climate-dependent rows.
- Aniimo Camp: 385 rows across 23 stations; its page also displays Electric-mode alternatives and separately reports 38 timed crop rows, 25 meal-accelerated worked rows, 11 species-specific rows and 25 environment-dependent rows.
- Aniimo.gg / Beskor: 615 displayed production records; the underlying inclusion/build definition still needs capture.
- AniimoPlay: 29 facility families, with 23 recipe-producing facilities; its displayed recipe-facility counts sum to 262.
- Metabot: 263 facility recipes plus 39 hand-crafting recipes.
- AniimoVerse: headline 783 and explanatory text 640; preserve as an internal source discrepancy.
- AniimoFR: 240 entries; AniimoHomeland calculator: 208 output records; Wikily: 201 entries.

These counts are not interchangeable. The exact 83-row AniimoTools/Aniimo Camp difference is still unresolved. Different treatment of Electric-mode alternatives, Quick/family/environment rows, source build timing and seasonal/collaboration variants are candidate explanations; none is accepted until the individual rows are matched. The 262/263 AniimoPlay/Metabot facility-row difference was localized to Farmland: Captain Spud is present in Metabot's 26-row Farmland list and absent from AniimoPlay's 25-row list; Moondew Radish and Waxing Moon Pepper are present in both but are seasonal.

# Scope

Included:
1. All 23 recipe-producing Homeland stations/facilities and their source-listed rows.
2. Farmland, Woodland, Mine, Well and special material-producing facilities.
3. Raw inputs, seeds, crop/tree/ore/water outputs, gathered materials, Aniimo-specific materials, processed items, byproducts and aliases.
4. Ordinary, Quick, Premium, family-specific, seasonal, collaboration, Recipe Note/Formula Note-gated, climate-gated and Electric-mode variants.
5. Facility level, RV unlock, station/module gates, environment, staffing requirements, work units, real-time timers and execution methods.
6. Upstream/downstream item relationships and shared bottlenecks.

Out of scope for HPF-1A completion (but retained in the parent HPF-1 plan): complete live-client validation of every record, exhaustive worker roster optimization, final Home Coins/hour rankings, power-grid layouts, hauling/storage optimization, combat, progression and all non-Homeland research domains.

# Canonical data model

Every source row must retain its original identity and be mapped to a normalized record. Minimum fields:

- canonical_formula_id
- source_name, source_url, source_row_id, source_capture_date, source_update_date, source_build
- source_native_station, canonical_station, facility_level, RV_gate
- source_output_name, canonical_output_item_id, output_quantity, output_quality/grade
- input_item_id, input_source_name, input_quantity (one row per input edge)
- formula_family, variant_type, variant_parent_id
- execution_method (staffed / Electric / other), work_units, fixed_timer, timer_type
- required_ability, recommended_level, required_species/family, personality_bonus
- meal_or_tonic_effect, environment_requirement, enforced_or_bonus
- module_gate, Recipe_Note_or_Formula_Note_gate, seasonal_window, collaboration_gate
- availability_status, evidence_class, conflict_status, confidence
- last_verified_date, reviewer_notes, supersedes_or_aliases

Use a stable formula key based on station + output + normalized input signature + relevant tier/unlock + variant identity. Do not use output name alone as a unique key. Keep Electric execution as a method/variant linked to the underlying formula unless the inputs or output genuinely differ. Preserve every source row even when classified as duplicate, alternate method, stale, archived or unresolved.

# Work packages and exit gates

## A — Source capture and row inventory
- Capture the full accessible row lists for AniimoTools, Aniimo Camp, Aniimo.gg/Beskor, AniimoPlay and Metabot.
- Record each source's native count, definition, update/build date and any known exclusions.
- Create source-native row manifests before normalization.
- If a source does not permit complete export, record the exact accessible coverage and mark the inaccessible remainder; do not imply 100% capture.

Exit gate: every source has a reproducible row manifest or an explicit documented access limitation.

## B — Row-level reconciliation
- Match rows by station, output, inputs, quantities, tier, timer/workload and gate.
- Explain the 83-row AniimoTools/Aniimo Camp difference row by row.
- Count Electric-mode alternatives separately and determine whether each source includes them in its headline total.
- Resolve the 262/263 facility discrepancy and reconcile special/seasonal/collaboration rows.
- Classify every unmatched row as unique formula, execution variant, duplicate, renamed/aliased, archived, stale, source error or unresolved.

Exit gate: zero unexplained count differences among the accessible captured rows. Every mismatch has a named disposition and evidence.

## C — Canonical item catalogue
- Normalize all inputs and outputs, including seeds, crop and woodland products, mine/well outputs, special Aniimo products, intermediate goods, final goods and byproducts.
- Maintain source aliases and exact naming differences.
- Connect raw and processed forms without conflating item identity, quality or quantity.

Exit gate: every formula input/output points to a canonical item or an explicit unresolved-item record.

## D — Formula and variant catalogue
- Import all accessible formula rows.
- Preserve facility/tier/RV gates and note, module, season, collaboration, family and environment requirements.
- Separate unique formulas from Quick/Premium/family/seasonal variants and Electric execution.
- Keep unavailable or archived rows catalogued with availability status rather than deleting them.

Exit gate: 100% of accessible source rows are represented and classified; no unexplained dropped rows.

## E — Dependency graph
- Create directed item → formula → output edges.
- Connect raw production to all processing consumers and final products to downstream recipes.
- Identify shared input bottlenecks, multi-source ingredients, dead ends, byproducts and loops if any.
- Include source/evidence metadata on every edge.

Exit gate: every normalized formula has complete known input and output edges; missing upstream or downstream links are explicitly flagged.

## F — Timing, staffing and unlock crosswalk
- Preserve workload separately from elapsed time.
- Add worker rate, ability level, personality, food status and applicable buffs.
- Separate crop growth, gathering, staffed processing, Electric clock, queue time, preparation and logistics.
- Record unlock and environmental gates.
- Do not infer a fixed duration where a source gives only work units.

Exit gate: every formula has its known execution method, timing model and gating metadata, or a clear unresolved field with the next verification action.

## G — Verification and synchronized release
- Recheck high-impact conflicts against at least two independent sources and the client where possible.
- Maintain a short test queue for source disagreements, especially timers, E-mode behavior, recipe unlocks and yields.
- Update source dates and document Last updated dates on every substantive change.
- Synchronize the canonical Dropbox foundation record and relevant GitHub structured/technical artifacts; verify each write by read-back. Notion is retired and must never be used as a synchronization destination.

Exit gate: all milestone artefacts agree on status, counts, dates, links and unresolved issues. Any failed store write is marked UNSYNCED.

# Priority order

1. P0: acquire row-level source data and settle the 468/385 scope difference.
2. P0: reconcile AniimoPlay/Metabot facility rows and special Farmland rows.
3. P0: establish canonical formula and item schemas before mass ingestion.
4. P1: capture all formula rows and source aliases.
5. P1: build the dependency graph, prioritizing high-centrality inputs and multi-stage chains.
6. P1: map Recipe Notes, Formula Notes, module, RV, season and environment gates.
7. P2: complete workload, Electric, worker and fixed-timer normalization.
8. P2: client-verify high-impact conflicts and release synchronized dataset.

# Efficiency and quality controls

- Research by facility batches and dependency clusters; avoid repeatedly re-reading unrelated pages.
- Capture the full row inventory first, then normalize and reconcile; do not polish isolated records while the source denominator is unknown.
- Prioritize shared inputs used by many downstream formulas, bottlenecks and high-value outputs.
- Reuse one canonical item record across all chains; never duplicate the same item under each facility.
- Do not infer ×1 output, missing prices, work units or timers.
- Use screenshots only when the client is the only source or the mechanic is visually demonstrated; do not require screenshots for information reliably published elsewhere.
- Keep evidence classes separate: official/client-observed, data-file-derived, community-reported, calculated, inferred and unverified.
- Recompute progress from completed acceptance gates, not the number of pages or rows copied.

# Completion scorecard

| Deliverable | Starting state on 2026-12-02 | HPF-1A target |
| --- | --- | --- |
| Source definitions catalogued | 9 identified | All relevant accessible sources documented |
| AniimoTools row ingestion | 0/468 formally validated | 468/468 captured and dispositioned, subject to source accessibility |
| Aniimo Camp row ingestion | 0/385 formally validated | 385/385 captured and dispositioned, subject to source accessibility |
| Aniimo.gg row ingestion | 615 displayed, no row manifest | Full manifest or explicit access limitation |
| AniimoPlay/Metabot facility comparison | Count difference localized to Farmland | Every row matched or dispositioned |
| Canonical item catalogue | Partial/sample | All formula inputs/outputs normalized |
| Dependency graph | 26 sample formula rows | All accessible formula chains linked |
| Unlock/variant crosswalk | Partial | All known gates and execution variants classified |
| Timing/staffing model | Public work-rate tables captured; not client-validated | Every formula's known timer/work model represented |
| Synchronized release | Existing records synchronized | HPF-1A artefacts verified in their appropriate active destinations (Dropbox foundation and GitHub structured/technical records) |

# Definition of milestone completion

HPF-1A is complete only when the exit gates A–G are satisfied, all accessible source rows are represented, every count mismatch is explained or explicitly documented as an inaccessible-source limitation, the canonical item/formula catalogue and dependency graph are usable, and the appropriate active destinations (Dropbox and GitHub where applicable) have been read-back verified. Notion is excluded.

A source that cannot be fully accessed does not block honest progress forever, but its coverage must be bounded and marked. It cannot be counted as fully ingested.

# Current status and first actions

- Status: ACTIVE.
- Overall Aniimo foundation status remains INCOMPLETE; no overall completion percentage is asserted. HPF-1A progress does not establish whole-foundation completion.
- First action: create source-native row manifests and reconcile AniimoTools 468 against Aniimo Camp 385 by station, with explicit accounting for Electric-mode variants.
- Second action: reconcile Aniimo.gg 615 against the canonical station/formula list.
- Third action: normalize the 23 recipe-producing facility families and all upstream raw-material outputs.
- Full completion of Aniimo research remains the ultimate goal beyond HPF-1A.

Last updated: 2026-12-02.


## Execution checkpoint — 2026-12-02

- HPF-1A status: ACTIVE.
- Exit gates A–G fully closed: 0/7. Several gates have partial source evidence, but none is complete because full row manifests, row-level reconciliation and the canonical item/dependency catalogue are not yet complete.
- Source inventory: 9 source definitions previously identified; current live recheck confirms AniimoTools 468/23, Aniimo Camp 385/23, Aniimo.gg/Beskor 615 displayed, AniimoPlay 29 facility families/262 derived facility rows, Metabot 263 facility + 39 hand-crafting, AniimoVerse 783/640, AniimoFR 240, calculator 208 outputs and Wikily 201.
- Row-level sample: 26 formula rows; direct processing-value sample: 5 comparisons. These do not count as full ingestion.
- 468 vs 385 remains unresolved. Both AniimoTools and Aniimo Camp display Electric alternatives; exact count semantics and unmatched rows still require station-by-station matching.
- Farmland correction: current AniimoTools list is 25 rows (not the stale 23 count); AniimoPlay 25; Metabot 26. Captain Spud is absent from AniimoTools/AniimoPlay lists and present in Metabot; Aniimo Camp's current list includes Captain Spud and the two Harvest Moon crops.
- Overall foundation status: INCOMPLETE. No overall completion percentage is asserted; HPF-1A progress is not a whole-foundation completion measure.
- Next concrete action: build source-native station manifests, beginning with Farmland, Woodland, Mine and Well, then reconcile each production station and Electric method separately.

Last updated: 2026-12-02.


## New child milestone — HPF-1B — 2026-12-02

HPF-1B — Primary Resource Systems Catalogue & Yield Baselines — has been created as a focused measurable submilestone beneath HPF-1A. It covers Farmland, Woodland, Mine and Well source manifests, row reconciliation, canonical items, yield/timing baselines and downstream dependency edges.

- GitHub milestone: [HPF-1B](hpf-1b-primary-resource-systems-catalogue-milestone.md)
- GitHub source-native manifests: [Farmland, Woodland, Mine and Well](primary-resource-systems-source-native-manifests-2026-12-02.md)
- Historical Notion source reference (retired; do not access): https://app.notion.com/p/42a201aef33581a79c27da623df38ec1
- Historical Notion source-manifest reference (retired; do not access): https://app.notion.com/p/42a201aef33581b983ecd12033b78f06
- Dropbox milestone: https://www.dropbox.com/scl/fi/uhcis1kboaers82w5rgle/Aniimo-HPF-1B-Primary-Resource-Systems-Catalogue-Yield-Baselines-2026-12-02.paper?rlkey=c6tkr78zutod93kdsfusql2su&dl=0
- Dropbox source-native manifests: https://www.dropbox.com/scl/fi/rz3mcwb9qdpsnmk96re23/Aniimo-Primary-Resource-Systems-Source-Native-Manifests-2026-12-02.paper?rlkey=1bfq0tj3c2goz48q9yjzngkwk&dl=0

HPF-1B status: ACTIVE, 2/5 gates complete (bounded to AniimoTools and Aniimo Camp for the four systems). HPF-1A remains ACTIVE with 0/7 fully closed exit gates. Overall foundation status remains INCOMPLETE; no overall completion percentage is asserted.

Last updated: 2026-12-02.


## Source-row reconciliation checkpoint — Blazing Stove — 2026-12-02

A full station-level comparison now localizes 10 of the 83 method-row difference between AniimoTools (468) and AniimoCamp (385). AniimoTools has 46 Blazing Stove method rows (23 identities × Normal/Electric), AniimoPlay and Aniiland list 23 identities (21 current + 2 archived), while AniimoCamp exposes 18 identities (16 current + 2 archived), omitting five current formulas and their five Electric variants: Honey-Glazed Pumpkin Cup, Magic Pumpkin Cake, Cranberry Soft Cake, Orange Flower Rice Drink and Shredded Coconut Cake. AniimoCamp also stops at 75 listed power versus 90 in AniimoTools/AniimoPlay and omits the RV22/Lv6 tier. The remaining 73 method rows are unresolved across the other stations.

This is measurable partial progress for source-row reconciliation, not a closed exit gate. HPF-1A remains ACTIVE; no A–G gate is promoted to COMPLETE. Full detail is in the Recipe Method Normalization & Dependency Crosswalk and Blazing Stove Formula Lifecycle Audit.

Last updated: 2026-12-02.


## Bouncy Brew Keg source-reconciliation checkpoint — 2026-12-02

AniimoTools and AniimoPlay list 20 Bouncy Brew Keg formula identities through RV22/Level 6. The captured AniimoCamp section shows 17 identities through Level 5 and omits three Level 6 recipes: Cocoa Sweet Cone, Red Sorghum Rice Drink and Sugar Core Sweet Cone. Each missing identity has Normal and Electric methods, localizing another 6 method rows. Combined with Blazing Stove's 10, the comparison now localizes 16 of the 83 method-row gap; 67 remain unresolved.

AniimoCamp also lists top power75 for both Bouncy Brew Keg and Blazing Stove, while current six-level AniimoTools/AniimoPlay data lists90. Treat the captured Camp sections as incomplete for RV22 tier coverage, not as evidence the formulas are not in game.

HPF-1A remains ACTIVE; no A–G gate is promoted to COMPLETE.

Last updated: 2026-12-02.


## Phonolfactory Table source-reconciliation checkpoint — 2026-12-02

AniimoTools and AniimoPlay list 16 current Phonolfactory Table recipe identities through RV22/Level 7. The captured AniimoCamp section exposes 13 identities through Level 6 and omits three RV22 recipes: Coconut Milk Lotion, Gold Dust Sachet and Orange Flower Skin Balm. Each has Normal and Electric execution rows, localizing another 6 method rows. AniimoCamp's top power is 90, while the seven-level current sources reach 105.

Combined station-level method-row gap localization is now 22 of 83 (Blazing Stove 10 + Bouncy Brew Keg 6 + Phonolfactory Table 6); 61 remain unresolved. HPF-1A remains ACTIVE and no A–G exit gate is promoted to COMPLETE.

Last updated: 2026-12-02.


## Current HPF-1A source-row reconciliation checkpoint — 2026-12-02

Net method-row difference localized: **26 of 83**; **57 remain unresolved**. Station contributions:
- Blazing Stove: 10
- Bouncy Brew Keg: 6
- Pickling Jar: 2
- Jukebox Dryer: 4
- Joy Wheel Loom: 2
- Tidewhisper Sandcastle: 2

Separate from net count differences, symmetric identity conflicts remain: Simmering Pot 4 method rows, Claw Game Cooker 4, Pickling Jar 6. Phonolfactory Table's three Level 7 formulas are not counted as net omissions because AniimoCamp's station grouping implies 16 records but its captured text exposes only 13; a complete source export is needed. Crafting Table's partial station text is also not counted without a full row manifest.

HPF-1A remains ACTIVE with 0/7 fully closed exit gates. Gate B remains open; this is measurable partial reconciliation, not completion.

Last updated: 2026-12-02.


## Carousel Mill source-reconciliation checkpoint — 2026-12-02

AniimoTools and AniimoPlay list 14 Carousel Mill recipes through RV21/Level 7. The captured AniimoCamp section exposes 10 identities through Level 6 and omits four current formulas: Pearl Powder, Bright Silver Powder, Gold Dust and Sorghum Flour. Each has Normal and Electric methods, localizing another 8 method rows. AniimoCamp's top power is 90, while the seven-level current sources reach 105.

The current confirmed net method-row gap localization is **34 of 83**, leaving **49 unresolved**. Station contributions: Blazing Stove10, Bouncy Brew Keg6, Pickling Jar2, Jukebox Dryer4, Joy Wheel Loom2, Tidewhisper Sandcastle2, Carousel Mill8. Phonolfactory's three Level7 rows remain an uncounted capture ambiguity. Symmetric identity conflicts remain separately tracked.

HPF-1A remains ACTIVE with 0/7 fully closed gates.

Last updated: 2026-12-02.


## Crafting Table source-reconciliation checkpoint — 2026-12-02

AniimoTools lists 32 current Crafting Table recipes and AniimoPlay lists 33 identities including archived Harvest Platter. The captured AniimoCamp section exposes 24 identities (23 current + 1 archived), ending at Level8 and omitting nine current formulas: Magic Pumpkin Lantern, Memory Lantern, Glowfruit Lantern Set, Star Diamond, Pearl Face Cream, Quicksilver Springstone, Glitter Powder, Orange Flower Scented Mat and Premium Quicksilver Springstone. Their Normal/Electric variants localize another 18 method rows. AniimoCamp's top power is120 vs135 in the nine-level current sources.

Confirmed net method-row gap localization is now **52 of 83**, leaving **31 unresolved**. HPF-1A remains ACTIVE with 0/7 fully closed gates. Phonolfactory's three Level7 identities remain an uncounted capture ambiguity.

Last updated: 2026-12-02.


## AniimoPlay recipe-index and AniimoHomeland calculator scope update — 2026-12-02

AniimoPlay's current recipe index states 264 rows, while its facility index exposes 23 recipe-producing families whose displayed counts sum to 262. The recipe-index methodology sentence says 256/264 rows match build 1.1.3846247 data files and “the other 6” note the game's value; 256 + 6 = 262, leaving two rows unaccounted for by that summary wording. The two-row facility-index/page-total difference and the two-row methodology arithmetic gap are separate unresolved source metadata questions; do not assume they are the same records.

AniimoHomeland's calculator now explicitly reports 208 source outputs, of which 202 are calculable and six upstream unverified rows are searchable but blocked from numeric calculation. Its calculator subtracts stock, rounds to whole batches and expands through one recipe per item; it does not calculate full-chain speed or profit and is not a live feed. These counts are output records / calculable recipes / unverified rows, not equivalent to AniimoPlay's 264 recipe rows or AniimoTools' 468 expanded formula rows.

Detailed audit:
https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/rv-processing-execution-and-calculator-scope-audit-2026-12-02.md

Last updated: 2026-12-02.


## Aniimax unverified output-row disposition — 2026-12-02

The six upstream-unverified AniimoHomeland calculator rows have been individually identified from Aniimax commit 25857d170881c1792b32c6d9cded298c1d883345: Nimbus Bed (Wool, Quick Wool, Petals), Starfall Hammock (Star), Floral Windmill (Scales, Quick Scales). Their source-native yields, workloads, facility levels and stated module/environment gates are captured in the dedicated register. Aniimax's README states these three facility families have not been checked in game; all six remain UNVERIFIED and excluded from numeric planning. Do not conflate them with missing or unavailable in-game recipes.

Register: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/aniimax-six-unverified-output-row-register-2026-12-02.md

Last updated: 2026-12-02.


## Final source-row reconciliation update — 2026-12-03

The 23-station source-row comparison is now fully localized: **83/83 method-row differences; 0 unassigned**. The baseline remains AniimoTools 468 method rows versus Aniimo Camp 385, a net difference of 83. The complete station ledger and row identities are preserved in the [Dropbox Recipe Method Normalization & Dependency Crosswalk](https://www.dropbox.com/scl/fi/2aol06ychrk7wvlg2wqxa/Aniimo-Homeland-Recipe-Method-Normalization-Dependency-Crosswalk-2026-12-02.paper?dl=0) and the [HPF-1A Notion migration reconciliation audit](hpf-1a-notion-migration-reconciliation-2026-12-03.md).

This closes source-row gap localization only. Formal structured ingestion remains **0/468 AniimoTools rows and 0/385 Aniimo Camp rows**. Live-client validation remains open. Symmetric identity conflicts (Simmering Pot 4 method rows, Pickling Jar 6, Claw Game Cooker 4) remain a separate axis and are not included in the 83. Gate B facility scope is complete, but cross-cutting Gate B acceptance remains open; HPF-1C remains 1/5 fully closed gates.

The former 26/83, 52/83, 65/83 and 77/83 checkpoints remain historical intermediate states and are superseded by 83/83. The former 85% overall-foundation estimate is historical only; the current Master Research Register sets overall foundation completion to **NOT CALIBRATED**. Do not use 85% as a current project-completion figure.

Last updated: 2026-12-03.
