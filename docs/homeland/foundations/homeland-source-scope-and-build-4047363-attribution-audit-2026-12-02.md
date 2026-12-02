# Homeland source-scope and build-4047363 attribution audit — 2026-12-02

Status: SOURCE-SCOPE DISCREPANCIES PRESERVED; NOVEMBER 26 ATTRIBUTION CORRECTIONS DOCUMENTED
Evidence cutoff: 2026-12-02
Parent: HPF-1 / HPF-1A — Canonical Recipe Catalogue & Dependency Graph

## Executive findings

This pass adds four controls to the foundation:

1. The public recipe catalogues use different row and attribute scopes. AniimoTools currently publishes 468 entries across 23 stations; Aniimo Camp publishes 385 across the same 23 stations. Their headline difference is 83, now fully localized by the existing row ledger, but neither is a deduplicated canonical formula denominator.
2. Attribute subtotals differ and are not additive. Tools reports 14 family-only, 42 timed, 34 worked and 31 environment-associated rows. Camp reports 11 species-only, 38 timed, 25 worked and 25 environment-associated rows. These are source-defined categories and may overlap. The figures are not evidence that one source is wrong without a row-level attribute crosswalk.
3. AniimoVerse's current Homeland page still displays 783 production formulas in its headline but says 640 production formulas in its explanatory paragraph. This is an internal page conflict; do not select either number as canonical.
4. The November 26 build 4047363 update corrected four processed-good facility descriptions. Three items are now attributed to Phonolfactory Table, and Sisal Plush Mat is now attributed to Joy Wheel Loom. AniiLogs reports that the underlying `formula_explict_data` table's rows read the same despite a table version change. Therefore Beskor's “28 Homeland Recipes changed” count must not be interpreted as 28 recipe formula rebalances.

## Source-native snapshot matrix

| Source | Published count | Scope/attributes visible | Evidence limitations |
| --- | ---: | --- | --- |
| AniimoTools Home Recipes | 468 | 23 stations; 14 family-only; 42 timed; 34 worked; 31 environment-associated | Fan-maintained manual database; updated 20 Nov 2026; method rows and formula identities are not necessarily one-to-one |
| Aniimo Camp Home Recipes | 385 | 23 stations; 11 species-only; 38 timed; 25 worked; 25 environment-associated | Fan-maintained database; visible station-section coverage can differ from page-wide counter |
| AniimoPlay Facilities | 262 when summing facility recipe counts | 29 facilities, including 23 recipe-producing facilities; per-facility counts | Build 1.1.3846247 data, checked 31 Oct 2026; facility index sum differs from its recipe page |
| AniimoPlay Recipes | 264 | Recipe index; page says 256 rows match game data files and “other 6” are noted as game values | 256 + 6 = 262, leaving two rows unexplained by that statement; separate unresolved discrepancy |
| AniimoVerse Homeland | 783 headline / 640 paragraph | 22 RV levels, 13 work abilities; database also describes 1,414 furniture/facility entries and 414 handbook items | Internal 783/640 conflict; source's current public page does not explain the mismatch |
| Beskor Homeland Recipes | 49 records changed in build 4047363 summary | Client-data-derived recipe records and links | Record-change count is not a count of formula transformations changed; inspect underlying fields |
| AniiLogs build 4047363 report | Formula table version changed, rows read the same | Reports build-file comparison and item-description updates | Independent community extraction, not an official developer statement |

## Attribute scope rules

Do not sum 14 + 42 + 34 + 31 or 11 + 38 + 25 + 25. A recipe may be timed and environment-gated, or species-restricted and environment-gated. The categories are overlapping tags, not partitions.

Do not subtract the attribute counts across sources and call the difference missing recipes. The sources use different labels (family-only vs species-only), different counts for worked/timed recipes, and may treat methods/variants differently. Only compare like-for-like identities and attributes after matching each row.

The 83-row source-gap ledger remains the controlling station-level comparison for the 468 vs 385 headline count. It localizes the net count difference; it does not resolve all symmetric identity conflicts or establish 853 distinct canonical formulas.

## Build 4047363: processed-good attribution correction

AniiLogs reports that three former Joy Wheel Loom product descriptions now name Phonolfactory Table, and one former Crafting Table product description now names Joy Wheel Loom. The Beskor build-diff item records identify:

| Item | Item ID | Previous displayed facility | Current displayed facility | Treatment |
| --- | ---: | --- | --- | --- |
| Coconut Milk Lotion | 4010204 | Joy Wheel Loom | Phonolfactory Table | Correct attribution; preserve historical text as superseded |
| Gold Dust Sachet | 4010206 | Joy Wheel Loom | Phonolfactory Table | Correct attribution; preserve historical text as superseded |
| Orange Flower Skin Balm | 4010205 | Joy Wheel Loom | Phonolfactory Table | Current item page identifies Phonolfactory Table |
| Sisal Plush Mat | 4010221 | Crafting Table | Joy Wheel Loom | Correct attribution; preserve historical text as superseded |

The three Level7 Phonolfactory outputs are already part of the source-row localization: Coconut Milk Lotion, Gold Dust Sachet and Orange Flower Skin Balm, each with Normal and Electric execution methods in the Tools/Play source scope. Their attribution correction is not a new formula count and should not be added to the 83.

**Version evidence:** AniiLogs says the `formula_explict_data` table changed version stamp but its rows read the same in the build comparison. This supports “item description / source attribution correction” rather than “recipe formula rebalanced.” The exact production inputs/workloads should continue to be sourced from the current recipe records, not inferred from description text alone.

## Source-specific count conflicts that remain open

- AniimoPlay facility index sum 262 vs recipe index 264.
- AniimoPlay statement 256 rows matching game data + “other 6” = 262, not 264.
- AniimoVerse 783 headline vs 640 detailed paragraph.
- AniimoTools vs Camp attribute subtotals: 42 vs 38 timed; 34 vs 25 worked; 14 vs 11 family/species; 31 vs 25 environment. These need identity-level comparison, not arithmetic reconciliation.
- Symmetric identity conflicts remain separate from the net 83: Simmering Pot 4 method rows, Pickling Jar 6, Claw Game Cooker 4.
- Formal ingestion remains 0/468 Tools and 0/385 Camp in the structured master.

## Data model implications

For each canonical formula retain:
- stable formula ID and output item ID (including the client item ID when known)
- source-native row ID and source-native displayed name
- station and station level
- inputs, outputs, quantities, workload or timed duration
- Normal / Electric as execution-method records linked to one formula unless inputs/output differ
- unlock gates and eligibility attributes
- item description source text with build/version and validity interval
- provenance status: client-data-derived, source-reported, client-observed, calculated, or unverified
- supersedes/superseded-by link for corrected descriptions and old attribution

Do not overwrite the former item descriptions. Store them as superseded values with build 3973445 → 4047363 provenance so the audit trail can explain why older community pages disagreed.

## Completion impact

- Source count localization (Tools vs Camp): **83/83 complete**.
- Formal ingestion: **0/468 Tools; 0/385 Camp**.
- Attribute-level crosswalk: **not complete**.
- AniimoPlay 262/264 and 256+6/264 reconciliation: **open**.
- AniimoVerse 783/640 reconciliation: **open**.
- Build 4047363 item-attribution correction register: **4/4 captured**.
- HPF-1A full acceptance gates: **0/7**.
- HPF-1B: **2/5**.
- Overall foundation: **85% qualitative**, unchanged. This pass improves source provenance and correction tracking but does not complete row ingestion or live validation.

## Next actions

1. Export or transcribe all 468 Tools and 385 Camp method rows into a structured source-native staging table before normalization.
2. Add a separate attribute-tag crosswalk for timed, worked, species/family, environment, Quick, seasonal and Electric flags.
3. Resolve the symmetric identity conflicts independently of net-count reconciliation.
4. Reconcile AniimoPlay's 262/264 and 256+6/264 figures with the exact recipe page records.
5. Ask AniimoVerse or inspect its page data/API for the 783/640 internal count discrepancy; retain both until explained.
6. Continue client-data build diffs and live checks before promoting any source-reported value to verified.

## Sources

- AniimoTools Home Recipes: https://aniimotools.dev/systems/recipes/
- Aniimo Camp Home Recipes: https://aniimocamp.com/library/system-recipes/
- AniimoPlay Facilities: https://aniimoplay.com/homeland/facilities
- AniimoPlay Recipes: https://aniimoplay.com/homeland/recipes
- AniimoVerse Homeland database: https://www.aniimoverse.com/homeland
- Beskor build 4047363 patch diff: https://aniimo.gg/patches/3973445_4047363/
- Beskor Coconut Milk Lotion recipe: https://www.aniimo.gg/homeland/recipe/coconut-milk-lotion/
- Beskor Phonolfactory Table Level7: https://www.aniimo.gg/homeland/object/phonolfactory-table-level-7/
- Beskor Orange Flower Skin Balm: https://www.aniimo.gg/item/orange-flower-skin-balm/
- AniiLogs build 4047363: https://aniilogs.app/updates/4047363/

Last updated: 2026-12-02.
