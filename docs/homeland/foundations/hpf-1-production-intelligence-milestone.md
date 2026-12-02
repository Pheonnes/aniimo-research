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
- Overall Aniimo foundation estimate: 85% qualitative; not a measured fraction of all possible game data.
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
