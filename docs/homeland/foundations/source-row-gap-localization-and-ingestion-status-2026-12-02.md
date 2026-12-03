# Source-row gap localization and formal ingestion status — 2026-12-02

Last updated: 2026-12-02
Status: SOURCE-ROW DIFFERENCE LOCALIZED; FORMAL INGESTION NOT STARTED
Parent: HPF-1 / HPF-1A — Canonical Recipe Catalogue & Dependency Graph

## Executive result

The current AniimoTools and Aniimo Camp source headline counts are 468 and 385 method rows respectively, a net difference of 83. The station-by-station ledger now assigns all 83 net rows to named source-scope differences: 83/83 localized, zero unassigned.

This closes the *localization* question only. It does not mean the 468 AniimoTools rows or 385 Aniimo Camp rows have been transcribed, normalized, ingested, or verified. The structured master still records formal ingestion as 0/468 and 0/385. The unique canonical formula denominator is still unknown because a method row is not necessarily a unique formula.

## Current source-row ledger

| Facility | Net method rows localized | Disposition |
| --- | ---: | --- |
| Blazing Stove | 10 | Five Tools-only formula identities, each with Normal/Electric methods |
| Bouncy Brew Keg | 8 | Four Tools-only identities, each with Normal/Electric methods |
| Simmering Pot | 8 | Four Tools-only identities, each with Normal/Electric methods |
| Pickling Jar | 4 | Two Tools-only identities, each with Normal/Electric methods |
| Jukebox Dryer | 4 | Two Tools-only identities, each with Normal/Electric methods |
| Joy Wheel Loom | 2 | One Tools-only identity, two methods |
| Tidewhisper Sandcastle | 2 | Two producer rows absent from Camp visible station section |
| Carousel Mill | 8 | Four Tools-only identities, each with Normal/Electric methods |
| Starfall Hammock | 1 | One Tools-only producer row |
| Crafting Table | 18 | Nine Tools-only formula identities, each with Normal/Electric methods |
| Well | 4 | Snowmelt Cold Spring and Quick variant, Normal/Electric |
| Farmland | 4 | Five Tools-only timed crop rows offset by Camp-only Captain Spud |
| Mine | 2 | Silver Ore, Normal/Electric |
| Claw Game Cooker | 2 | Sea Salt Roasted Pumpkin, Normal/Electric |
| Phonolfactory Table | 6 | Three RV22/Level7 formula identities, each with Normal/Electric methods |
| **Total** | **83** | **83/83 localized; zero unassigned** |

The table is a net row-count reconciliation, not a statement that every source identity has a one-to-one match. Symmetric identity conflicts remain separate: Simmering Pot 4 method rows, Pickling Jar 6, and Claw Game Cooker 4. These are not added to the net 83.

## What is now resolved

- The 468-versus-385 difference is no longer an unexplained global arithmetic gap.
- All 15 contributing facility groups have a named row-level disposition.
- The Phonolfactory Level7 gap is treated as a source capture omission in the visible Aniimo Camp station section, not proof that the recipes are absent from the game. Current AniimoTools and AniimoPlay sources list 16 formula identities; Aniimo Camp's visible captured section exposes 13 through Level6.
- The Farmland net difference is +4 Tools: five Tools-only identities (Magic Pumpkin, Memory Lanternfruit, Premium Potato, Quick Agave, Sorghum) offset by Camp-only Captain Spud.
- Mine contributes two rows for Silver Ore's Normal and Electric methods.
- The separate AniimoPlay 262 facility-index sum versus 264 recipe-index total and its 256+6=262 arithmetic remain independent unresolved source discrepancies. Do not collapse them into this 83-row reconciliation.

## What is not resolved

1. **Formal ingestion:** 0/468 AniimoTools method rows and 0/385 Aniimo Camp method rows formally ingested into the structured master.
2. **Canonical identities:** stable item IDs, aliases, variant parentage and unique formula denominator remain incomplete.
3. **Symmetric conflicts:** the source sets contain identity-level differences that cancel in net counts; these need individual row matching.
4. **Dependency graph:** the complete 23-station item → formula → output graph is incomplete.
5. **Verification:** community-source rows are not equivalent to official or live-client validation. Five Farmland timers remain in a 30-vs-40-minute conflict; RV21/RV22 processed-plate requirements and other high-impact values still require client evidence.
6. **Operational model:** complete worker, environment, module, storage, hauling, power, queue and full-cycle timing crosswalk remains unfinished.

## Completion reporting

- AniimoTools/Camp net difference localization: **83/83 (100%)**.
- Formal method-row ingestion: **0/468 Tools; 0/385 Camp**.
- HPF-1A fully closed exit gates: **0/7** (milestone-wide acceptance is stricter than count localization).
- HPF-1B fully closed gates: **2/5** (bounded four-system source manifests and reconciliation).
- Homeland facility-family audits: **29/29** focused facility records complete; this is facility coverage, not formula ingestion.
- Overall Aniimo foundation: **NOT CALIBRATED**. The former 85% qualitative figure is a historical estimate and must not be reported as a current completion measure.

## Next execution order

1. Convert the existing source-native row ledger into a structured master table with one record per source method row, preserving source-native names and IDs/synthetic keys.
2. Import all AniimoTools rows and Aniimo Camp rows, retaining source provenance and method/formula linkage.
3. Resolve the symmetric identity conflicts and the separate 262/264 and 256+6/264 AniimoPlay arithmetic gaps.
4. Assign canonical item IDs and aliases; build dependency edges across all 23 producer/processor facilities.
5. Reconcile unlock, Recipe Note/Formula Note, module, environment, season and collaboration gates.
6. Verify high-impact timer/yield conflicts in-client and then complete throughput, economics and logistics.
7. Recompute milestone scores only from acceptance gates, not document count.

## Evidence and source boundaries

This checkpoint uses the preserved Dropbox HPF-1A source snapshot together with the repository's source-native manifests and recipe-method crosswalk. Notion is retired and is not an active research dependency. The underlying sources are community-maintained databases unless explicitly identified otherwise. No claim of live-client validation is made.

Key source pages:
- AniimoTools recipes: https://aniimotools.dev/systems/recipes/
- Aniimo Camp recipes: https://aniimocamp.com/library/system-recipes/
- AniimoPlay facilities: https://aniimoplay.com/homeland/facilities
- AniimoPlay recipes: https://aniimoplay.com/homeland/recipes
- Aniimo.gg/Beskor recipes: https://aniimo.gg/homeland/recipes/
- Aniimax six-row unverified register: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/aniimax-six-unverified-output-row-register-2026-12-02.md
