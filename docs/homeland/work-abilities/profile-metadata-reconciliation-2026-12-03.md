# Homeland Work-Ability Profile Metadata Reconciliation — 222 vs 261 — 2026-12-03

**Last updated:** 2026-12-03
**Status:** CLOSED — metadata defect corrected; row data unchanged
**Parent:** Homeland → Work Abilities
**Related:** [13-category census and source reconciliation](category-census-and-source-reconciliation-2026-12-03.md) · [Consolidated 585-row catalogue](../../../data/homeland/work-abilities/all-assignments-585-2026-12-03.json)

## 1. Issue

The consolidated 585-row work-ability catalogue carried a metadata field, `unique_species_form_pairs_in_partial_batch: 222`, that conflicted with the catalogue's own `unique_species_form_profile_count: 261` and with the census. The [foundation progress register](../../../data/progression/foundation-progress-register.json) listed this as an open F06 gap ("585-row catalogue metadata says 222 unique pairs while census says 261") and the root README repeated it as an unresolved mismatch between the consolidated JSON and the census.

The concern was that downstream joins might use 222 as the profile denominator, understating the roster by 39 profiles.

## 2. Method

A full recount was run directly against the `rows` array of the consolidated file, without trusting any stored aggregate:

1. Count rows.
2. Deduplicate on the exact `(species, form)` pair.
3. Count distinct `species` values.
4. Recompute the per-level distribution.
5. Recompute per-ability assignment counts.
6. Reconcile each of the 13 category files against the consolidated rows, by ability and by level.

## 3. Result

| Check | Recomputed value | Stored value | Verdict |
| --- | ---: | ---: | --- |
| Assignment rows | 585 | 585 | PASS |
| Unique species-form pairs | **261** | 261 (`unique_species_form_profile_count`) | PASS |
| Unique species names | 122 | 122 | PASS |
| Level distribution | L1 168 / L2 84 / L3 265 / L4 68 = 585 | L1 168 / L2 84 / L3 265 / L4 68 | PASS |
| Per-ability counts | matches all 13 | matches | PASS |

The **222 figure is not a competing count**. It is a stale interim value recorded while the 13-category capture was still partial. Once all 13 categories were captured and consolidated, the same deduplication rule yields 261 — exactly the figure the census and the AniimoVerse staffing guide report. No rows were added or removed by this audit.

Two secondary findings support the 261 figure being the correct structured count:

- **Within-category uniqueness:** each of the 13 category files has as many unique pairs as rows, so no duplicate pair exists inside a single ability page. All 39 additional unique pairs therefore come from forms that hold two or more abilities, which is the intended counting behaviour.
- **Cross-ability overlap:** 112 of the 122 species names appear in more than one ability, with a maximum of five abilities for a single species. This is why 585 assignments collapse to 261 profiles rather than to a species count.

## 4. Category-level reconciliation

| Ability | Rows | Unique pairs | Level distribution |
| --- | ---: | ---: | --- |
| Artisanship | 56 | 56 | L1 15, L2 4, L3 25, L4 12 |
| Dark | 50 | 50 | L1 12, L2 6, L3 25, L4 7 |
| Earth | 35 | 35 | L1 15, L2 5, L3 13, L4 2 |
| Fire | 34 | 34 | L1 5, L2 11, L3 14, L4 4 |
| Grass | 56 | 56 | L1 23, L2 6, L3 21, L4 6 |
| Hauling | 108 | 108 | L1 29, L2 12, L3 56, L4 11 |
| Ice | 32 | 32 | L1 9, L2 11, L3 9, L4 3 |
| Leisure | 61 | 61 | L1 22, L2 3, L3 27, L4 9 |
| Light | 13 | 13 | L3 13 |
| Lightning | 26 | 26 | L1 5, L2 6, L3 11, L4 4 |
| Perfumery | 2 | 2 | L1 1, L3 1 |
| Water | 60 | 60 | L1 15, L2 16, L3 23, L4 6 |
| Wind | 52 | 52 | L1 17, L2 4, L3 27, L4 4 |
| **Total** | **585** | **585 within categories → 261 across categories** | **168 / 84 / 265 / 68** |

The category files sum to 585 rows and match the consolidated per-ability counts exactly. The Fire file stores its level breakdown in a free-text audit block rather than a `level_counts` object, and the Perfumery file zero-fills absent levels; both are formatting differences, not data differences.

## 5. Correction applied

The consolidated JSON was edited as follows, with no change to any row:

- Added `unique_species_form_pairs: 261`.
- Renamed the stale field to `unique_species_form_pairs_partial_batch_historical: 222`.
- Added a `partial_batch_metadata_status` block recording that 222 is RETIRED, the reason, the audit date, a link to this record, and the verified arithmetic.

Git history preserves the prior state, per the project's change-control policy.

## 6. Completion impact

- F06 open gap "585-row catalogue metadata says 222 unique pairs while census says 261": **CLOSED**.
- Work-ability rows changed: **0**.
- Profile denominator now single-valued at **261** across JSON, census, register and README.
- Remaining F06 work: nine row-level category crosswalks (Dark, Earth, Grass, Hauling, Ice, Light, Lightning, Water, Wind), full formula ingestion, canonical recipe denominator, and live-client validation.

## 7. Crosswalk feasibility note

A check of AniimoTools' [Aniimo at work](https://aniimotools.dev/systems/homeland/aniimo-at-work/) page (page date 28 November 2026) shows that it does not publish complete row-level rosters for the nine open categories. It gives headline totals and form counts, names all 11 Hauling Lv.4 forms and 16 Lv.1 Hauling names, but shows no names for Artisanship, and only partial name lists for Leisure and Perfumery. Its stated totals also differ in scope from AniimoVerse:

| Ability | AniimoTools (28 Nov 2026) | AniimoVerse catalogue |
| --- | ---: | ---: |
| Hauling | 56 Aniimo, 11 forms | 108 assignment rows |
| Artisanship | 26 Aniimo, 12 forms | 56 assignment rows |
| Leisure | 25 Aniimo, 7 forms | 61 assignment rows |
| Perfumery | 2 Aniimo | 2 assignment rows |

This is a source-scope difference (species-level roster versus exact-form assignments), not a contradiction. Row-level crosswalks for the nine categories therefore remain blocked on a source that publishes exact species-form assignments per ability; AniimoTools cannot supply them at row level.

## 8. Sources

- AniimoVerse work-abilities directory — 13 category pages, captured 2026-12-03 (consolidated rows)
- AniimoVerse staffing guide, updated 14 November 2026: https://www.aniimoverse.com/guides/homeland-staffing
- AniimoTools — Aniimo at work, page date 28 November 2026: https://aniimotools.dev/systems/homeland/aniimo-at-work/

Last updated: 2026-12-03.
