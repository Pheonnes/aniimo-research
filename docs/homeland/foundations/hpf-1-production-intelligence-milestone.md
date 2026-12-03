Last updated: 2026-12-02
Status: ACTIVE — source reconciliation and first dependency cluster underway
Parent objective: Full Aniimo research and optimization foundation completion

# Purpose and operating rule
Full completion is the total goal. HPF-1 is an intermediate, measurable milestone designed to prevent fragmented research, repeated cataloguing and low-value polishing. Work should move from raw source collection to a normalized, linked, decision-useful dataset. Do not declare progress merely because a page exists or a source count is copied.

# HPF-1 — Complete Homeland Production Intelligence Foundation
Goal: Build a complete, reconciled and traceable model of Homeland inputs, outputs, formulas, execution methods, facility gates, timing, workers, logistics and economics.

## Acceptance criteria
1. Source inventory: identify every relevant source dataset and retain source name, URL, capture/update date, native scope, row count, build/version and limitations.
2. Canonical items: normalize raw resources, seeds, crops, tree outputs, ores, water, Aniimo materials, processed goods, byproducts and aliases. Preserve source labels and unresolved aliases.
3. Formula coverage: import every accessible formula row from the chosen source baselines; each row has stable source ID, canonical output, facility, inputs/quantities, yield, variant and evidence state. No unexplained dropped rows.
4. Variant handling: distinguish unique formula, quick/premium/family/seasonal variants, quality variants and Electric-mode execution. Electric mode is a method/alternative, not an extra unique formula unless its inputs or output genuinely differ.
5. Unlock coverage: facility and tier, RV gate, module, Recipe Note/Formula Note, season window, environment/light/heat/cooling and special Aniimo family requirements.
6. Timing: store workload and worker rate separately from elapsed duration. Separate growth, watering/preparation, gathering, processing, E-mode clock, hauling, storage transfer, queue delay and offline behavior.
7. Worker model: ability/form, required level, effective level, personality, meal/buff, assignment exclusivity and concurrent-job constraints. Mark formulas not verified in the client as provisional.
8. Economics: record raw and processed sell values, ingredient opportunity cost, seeds, byproducts, power and complete cycle time. Calculate gross and net Home Coins per hour only where all required inputs are supported; label estimates and exclusions.
9. Dependency graph: link each ingredient to its upstream source and each output to all known downstream consumers. Identify shared bottlenecks and stock draw.
10. Validation: client-test representative and high-impact conflicts; retain unresolved conflicts with next test, not an invented resolution.
11. Reproducibility: every derived result shows its equation, assumptions, input source/version and verification date.
12. Cross-store sync: GitHub, Notion and Dropbox contain matching current milestone status, dates and links. Any failed write is explicitly UNSYNCED.

## Dataset scope and count policy
Do not force different catalogues into one total. The 2026-12-02 research snapshot currently includes:
- AniimoTools: 468 rows, 23 stations; 24 quick rows, 14 family-only rows, 31 climate-dependent rows.
- AniimoVerse Homeland: page headline 783 formulas while descriptive text says 640 production formulas; retain both as a source-internal discrepancy until its underlying rows are enumerated.
- AniimoVerse guide: separate 615 recipe figure in an earlier navigation snapshot; its scope/date differs.
- Metabot: 263 facility + 39 hand-crafting rows.
- AniimoFR: 240 recipe entries.
- AniimoHomeland calculator: 208 source outputs; six upstream rows flagged unverified in its explanatory notes.
- Wikily: 201 entries.
These counts are not directly comparable. Each source's own rows and definition must be preserved; deduplication occurs only after row-level comparison.

## Work packages and exit gates
A. Source acquisition and schema lock — complete when all source baselines are captured and column definitions are fixed.
B. Canonical item catalogue — complete when all source input/output names map to canonical IDs or explicit unresolved aliases.
C. Formula ingestion — complete when all baseline rows are imported, source IDs retained, duplicates/variants classified and row reconciliation reports zero unexplained omissions.
D. Facility and unlock crosswalk — complete when every formula maps to facility level, RV/module/note/season/environment/worker gates or explicit unknown.
E. Timing and staffing — complete when each operation type has its own rate model and full-cycle timing fields; representative client checks are recorded.
F. Economics and bottlenecks — complete when supported raw-versus-processed net returns and shared-capacity constraints can be calculated without double-counting stock or facilities.
G. Validation and release — complete when high-impact conflicts have been tested or explicitly retained as unresolved, automated/manual integrity checks pass, and all three stores are synchronized.

## Efficiency controls
- Work by dependency cluster, not by repeatedly switching between unrelated facilities.
- Capture once, normalize once, link everywhere; do not duplicate large tables across documents.
- Prioritize high-throughput, high-value, shared-input and progression-critical chains first.
- Batch low-impact records; defer cosmetic edits and already-covered prose.
- Stop searching when the row-level evidence is sufficient or the conflict is clearly documented with a concrete test.
- Never spend time re-proving a stable fact without a patch, contradiction or client observation that changes it.
- Maintain a single open-issues queue with impact, confidence, owner/action and next evidence needed.
- Report completed rows, total rows, unresolved rows and source coverage separately. Never use a percentage without its denominator and definition.

## Current starting point — 2026-12-02
- Overall Aniimo foundation completion: NOT CALIBRATED. The former 85% figure is a historical qualitative checkpoint only and must not be reported as current completion.
- Homeland focused facility audits: 29/29 complete. This measures facility-family coverage only.
- Recipe method normalization and dependency crosswalk: schema established; source A (AniimoTools 468) and source B (Aniimo Camp 385) identified; 83-row difference unresolved.
- First dependency cluster: 26 formula rows sampled across Farmland, Carousel Mill, Jukebox Dryer and Blazing Stove; not counted as full ingestion.
- Direct processing economics: five batch-level value-uplift examples calculated; net Home Coins/hour remains pending.
- Full row-level transcription: pending for both 468-row and 385-row source baselines; neither is a final unique-formula denominator.
- Complete dependency graph: pending.
- Complete-cycle timing and profitability model: pending.
- Live-client validation of disputed rates, aliases, unlocks and event timers: pending.

## Immediate execution order
1. Acquire/export the available row-level source data, beginning with AniimoTools 468-row catalogue and AniimoVerse 640/783 dataset discrepancy.
2. Build a machine-checkable source manifest and row reconciliation ledger.
3. Normalize item names and formula rows; preserve exact source text.
4. Import formulas by dependency cluster: raw production → basic processing → intermediate processing → final goods.
5. Add unlock, worker, environment and method metadata.
6. Build timing/economics only after input/output rows are reconciled.
7. Run targeted client checks on the highest-impact unresolved items.
8. Publish a release snapshot and synchronized cross-store status.

## Definition of full completion
HPF-1 is complete only when every accessible baseline row is accounted for, every canonical output and formula has a traceable source, all dependencies and execution requirements are linked, all supported calculations are reproducible, high-impact conflicts are validated or explicitly bounded, and the release passes cross-store synchronization and integrity checks. Any inaccessible or undisclosed game data remains a documented limitation, not a fabricated completion claim.

## Source register
- AniimoTools Home Recipes, updated 2026-11-20: https://aniimotools.dev/systems/recipes/
- AniimoVerse Homeland Database: https://www.aniimoverse.com/homeland
- AniimoVerse Homeland guide: https://www.aniimoverse.com/guides/homeland
- AniimoVerse production optimizer: https://www.aniimoverse.com/homeland-optimizer
- AniimoHomeland recipe/materials calculator: https://aniimohomeland.com/recipes/
- Daily Aniimo crafting calculator: https://dailyaniimo.com/homeland/calculator
- Aniimo France recipe index: https://aniimofr.com/
- Metabot database: https://metaforge.app/aniimo/
- Wikily Aniimo database: https://wikily.gg/aniimo/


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


## HPF-1A submilestone launched — 2026-12-02

HPF-1A — Canonical Recipe Catalogue & Dependency Graph is now the measurable execution goal beneath HPF-1. Its exit gates cover source manifests, row-level reconciliation, canonical items, formula/variant catalogue, dependency graph, timing/unlock crosswalk and synchronized release. HPF-1 remains the parent foundation objective; full Aniimo research remains the ultimate goal. Overall Aniimo foundation completion remains NOT CALIBRATED; the former 85% figure is historical only.

The 468 AniimoTools vs 385 Aniimo Camp gap remains unresolved. Both current pages display Electric alternatives; count treatment and row inclusion must be checked station by station. Aniimo.gg displays 615 records with underlying row definition still open.

HPF-1A specification: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/hpf-1a-canonical-recipe-catalogue-dependency-graph-milestone.md

Last updated: 2026-12-02.
