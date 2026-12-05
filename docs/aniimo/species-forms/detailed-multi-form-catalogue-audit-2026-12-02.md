# Detailed Multi-Form Catalogue Audit — 2026-12-02

**Parent:** Aniimo Foundation → Aniimo Encyclopedia → Species & Forms → Catalogue Audits  
**Audit status:** AUDIT IN PROGRESS  
**Evidence class:** OBSERVED audit of the project's own transcribed secondary-source records; not publisher-certified or live-client verified.  
**Audit date:** 2026-12-02  
**Canonical scope:** [Multi-Form Species & Morphology Census](multi-form-species-and-morphology-census.md) and [Detailed Form Record Batches 01–18](README.md).

## 1. Audit scope

Audit the 225 individual form rows transcribed from AniimoVerse individual Aniilog pages for the 74-species multi-form census. Checks performed:

- row count by batch;
- unique species coverage;
- join against the 74-species census;
- expected total forms per species versus transcribed rows;
- duplicate identity key detection using Parent Aniimo + exact form label;
- missing/extra species detection;
- explicit handling of source-omitted stage labels.

This audit does not yet establish publisher accuracy, current-client availability, complete source-native IDs, or equivalence with the separate 224-form collection tracker and 277-form AniimoVerse headline.

## 2. Results

**Audit checkpoint: PASS — census identity/count join.**

| Check | Result | Outcome |
| --- | ---: | --- |
| Individual form rows parsed | 225 | PASS |
| Expected rows in source census | 225 | PASS |
| Unique species represented | 74 | PASS |
| Expected census species | 74 | PASS |
| Species missing from transcription | 0 | PASS |
| Species not in census | 0 | PASS |
| Duplicate Parent Aniimo + exact form label keys | 0 | PASS |
| Species whose transcribed row count differs from census total | 0 | PASS |
| Form rows with non-empty source evidence URL | 225 | PASS |
| Form rows with stage explicitly NOT STATED | 12 | PASS — source omission preserved |

**Interpretation:** all 225 transcribed rows join to the 74 species in the census; every species has exactly the number of rows stated in that census; no duplicate parent/form identity key or missing/extra species was detected in the current 18 batch files.

## 2A. Batch table structural follow-up — 2026-12-04

A follow-up document-quality pass checked the primary form table in each of the 18 batches against its own header:

- All 225 detail rows now have the same cell count as their table header.
- All 225 rows have a non-empty Element(s) cell.
- All 225 rows place their individual-page URL in the Evidence column.
- Batches 14, 15, 16 and 18 previously omitted the Element(s) cell in each data row, shifting descriptions and URLs left. The missing cells were restored using the element notes already recorded in each batch's species-level checks; no new external fact verification was performed.
- The [Individual Form Record Batch Standard](individual-form-record-batch-standard.md) now defines the ten-column layout for new or substantively revised batches. Earlier batches retain their historical layouts.

This is a structural/documentation repair, not a new accuracy audit. The restored element values remain secondary-source observations and retain the existing evidence limitations.

## 3. Batch row counts

| Batch | Rows | Scope |
| --- | ---: | --- |
| 01 | 26 | Iris, Irisal, Scorchhowl, Turbo |
| 02 | 20 | Cornet, Ignitis, Pawney, Thornblade |
| 03 | 16 | Blazen, Budclaw, Flamerion, Flutternym |
| 04 | 16 | Glacy, Gracewing, Hexxin, Luminelle |
| 05 | 16 | Nimbi, Pomawk, Pomegg, Sherro |
| 06 | 15 | Shrubclaw, Sparki, Stellarys, Chirpi |
| 07 | 12 | Emberpup, Flameruff, Glameep, Glynsera |
| 08 | 12 | Helmut, Jabster, Jeburst, Magmarex |
| 09 | 12 | Panpanta, Pranky, Rookey, Skippy |
| 10 | 12 | Tromber, Tubster, Waleetle, Wisptis |
| 11 | 8 | Baleetle, Bolty, Bonesky, Bouldus |
| 12 | 8 | Coraliz, Dewlop, Dewple, Ekrim |
| 13 | 8 | Fenmane, Fenrier, Fulmintis, Gachapus |
| 14 | 8 | Budsquire backfill, Grizbo, Helgon, Helmwhelp |
| 15 | 8 | Hummin, Hypnyto, Infergon, Inferlupa |
| 16 | 8 | Jawling, Jeglid, Melloblum, Piopiota |
| 17 | 8 | Popota, Pouchwisp, Reefish, Royalby |
| 18 | 12 | Scrubbit, Sparkelf, Sugartini, Susuta, Tuckin, Whirlbite |
| **Total** | **225** | **74 species** |

## 4. Source-omitted stage values

The 12 form rows below do not state a stage in the individual source form-row text. They remain NOT STATED; no stage was inherited from the parent species:

- Scorchhowl — Umbrabow
- Turbo — Umbrabow
- Cornet — Umbrabow
- Ignitis — Umbrabow
- Pawney — Umbrabow
- Thornblade — Umbrabow
- Blazen — Umbrabow
- Hexxin — Umbrabow
- Luminelle — Umbrabow
- Sherro — Umbrabow
- Stellarys — Umbrabow
- Magmarex — Umbrabow

## 5. Census backfill and corrections preserved

The row-level join caught Budsquire (census position 45) missing from Batches 01–13. Batch 14 added its Basic and Towerwood rows. The earlier unique-species count of 52/74 was numerically correct but did not imply contiguous census coverage. The missing row is now filled; the current 74/74 join has no missing species.

Batches 12 and 13 were clarified as capture-queue batches rather than consecutive census ranges because the Budsquire gap was discovered later. Historical batches remain preserved; no records were silently overwritten.

## 5A. Structured identity-field coverage review — 2026-12-04

A field-coverage scan of all 225 structured records found:

| Field | Populated | Null | Interpretation |
| --- | ---: | ---: | --- |
| `source_entry_label` | 147 | 78 | Nulls align with legacy batches 01–04, whose earlier table layout did not capture a source-entry label |
| `census_position` | 44 | 181 | Nulls align with batches 01–13, which predate the census-position column |
| `elements` | 225 | 0 | The 36 values omitted from structured data were reconciled from corrected batch 14/15/16/18 tables |
| `stage_as_reported` | 225 | 0 | All rows contain a source-reported stage value |
| `source_url` | 225 | 0 | Every row retains an individual AniimoVerse page URL |

The 78 and 181 nulls are capture-layout coverage gaps, not proof that the source itself omits these identifiers. Do not backfill from parent-family assumptions, nearby rows or guessed numbering. Check each exact source page and preserve the source-native label and locator before populating a field. The 225-row subset's internal identity/count join remains PASS; source-native ID completeness and cross-source reconciliation remain OPEN.

## 6. Outstanding audit items

The census join passes, but the broader catalogue is not yet complete. Remaining work:

1. Join the 225 records against AniimoWiki's 224-entry collection tracker by exact parent/form identity.
2. Join against AniimoPlay/AniimoGuide's 141 alternate-form list, preserving the distinction between alternate forms and other morphology categories.
3. Reconcile the 225-row subset against AniimoVerse's 277-form headline; first resolve the count arithmetic and snapshot scope recorded in the [Form Source Snapshot & Count Matrix](form-source-snapshot-matrix.md).
4. Investigate seven individual Aniilog pages showing /98 navigation while the landing page advertises 124 entries (Sparki, Pranky, Grizbo, Helgon, Helmwhelp, Reefish, Sparkelf).
5. Reconcile the 12 Umbrabow rows and the ten other known tracker gaps (Pouchwisp Prismana; Dewlop/Dewple Waterfall; Budsquire Towerwood; Helgon/Helmwhelp/Hummin Mountain; Scrubbit Rainfall; Sparkelf Prismana; Susuta Nighttime). These are targeted, non-exhaustive AniimoVerse source-only observations; do not infer availability or stage. See [Source-Native Form Identity Crosswalk](source-native-form-identity-crosswalk.md).
6. Resolve known collection-tracker omissions and source-specific naming differences (e.g. Timberline/Mountain Woods, Waterfall forms, Rainfall/Nighttime/Prismana coverage).
7. Assign stable project form keys and record source-native IDs/namespace prefixes where available.
8. Verify elements, stages, form availability and form-change requirements against authoritative primary data or the current game client.
9. Audit all row-level source descriptions for transcription accuracy and publication/update dates.

## 7. Official primary-source evidence added

Official Aniimo Wiki individual form pages now confirm ten Prismana forms in the initial crosswalk sample. The official Aniimo update notice dated 2026-10-27 (for the 2026-10-29 update) names the same ten Prismana form releases/categories relevant to the transcribed subset: Jeburst, Glameep, Pouchwisp, Royalby, Gachapus, Sugartini, Jabster, Whirlbite, Hypnyto and Ekrim. It also announces the Prismana Orb eligibility expansion, retention of Acquired Potential/Mutation/Personality, and the new Whisperwake Isles Orb. These release-category/system claims are OFFICIALLY ANNOUNCED. The ten dedicated official Aniimo Wiki pages CONFIRM the exact Prismana form labels and unordered element sets as official reference data; current-client availability/unlockability remains untested. The complete mapping is in [Source-Native Form Identity Crosswalk](source-native-form-identity-crosswalk.md) and [Prismana Form-Change System](../evolution-growth/prismana-form-change-system.md). Official sources: https://wiki.aniimo.com/ and https://www.aniimo.com/pt/newslist/detail/100244. The unordered element set matches AniimoVerse for all ten; nine dual-element pages use opposite display order.

## 8. Morphology taxonomy and count-level reconciliation hypothesis

AniimoVerse reports 151 alternate forms across 20 categories; AniimoPlay reports 141 across 20 categories. Category totals show:
- Umbrabow: AniimoVerse 12; AniimoPlay no corresponding category.
- Prismana: AniimoVerse 35; AniimoPlay 37 (+2).
- Timberline 12 vs Mountain Woods 12 (provisional alias).
- Flowerfield 9 vs Sea of Flowers 9 (provisional alias).
- Rainfall 8 vs Rainfall 2 + Rainstorm 6 (provisional split).
- Other category counts match.

This yields **151 − 12 Umbrabow + 2 Prismana = 141**. The full-roster difference **277 − 265 = 12** also equals the Umbrabow count. This is an arithmetic observation, not a proven reconciliation. AniimoPlay's separate Forms Explained guide defines Umbral as a catch roll, not a form with its own page; it does not mention Umbrabow. Do not equate the labels. The 12 Umbrabow rows remain OBSERVED / SOURCE-ONLY in AniimoVerse pending authoritative validation.

AniimoPlay also displays a collection progress counter of 0/261 while its headline/FAQ state 265 entries, creating a separate four-entry internal discrepancy. No explanation is established.

See [Form Source Snapshot & Count Matrix](form-source-snapshot-matrix.md) for exact category counts and source definitions.

## 9. Prismana source-count discrepancy — 27 / 34 / 35 / 37

Prismana counts differ across four source pages:
- AniimoPlay's older Forms Explained guide: 27 Prismana forms; it separately reports 77 regional and 18 weather/time forms, and 185 Umbral roll-bearing entries. Its itemized regional counts sum to 79, two above its 77 headline.
- AniimoVerse 225-form regional census: 35 Prismana forms.
- AniimoVerse dedicated Prismana guide, updated 2026-09-23: 34 forms; its named list omits Sparkelf.
- AniimoPlay Aniidex, updated 2026-11-02: 37 Prismana forms.

The official Aniimo Wiki has dedicated Prismana pages for Irisalis (No.10001) and Somniwing (No.030). AniimoPlay labels each species' only form as Prismana Form, and neither is in the 74-species/225-form census. They are the two leading candidates for the 35-to-37 Prismana difference; exact inclusion in the 141 variant total and base-entry counting treatment remain UNVERIFIED. AniimoPlay IDs differ (Irisalis No.013; Somniwing No.031). The 27-to-37 difference may reflect version/scope changes around the official 2026-10-29 update, which names ten Prismana releases/categories, but exact row overlap is not demonstrated. The source matrix and [Source-Native Form Identity Crosswalk](source-native-form-identity-crosswalk.md) preserve this as an unresolved row-identity question.

## 10. Status and next objective

**Subtask — 225-row source-census transcription:** DOCUMENTATION COMPLETE; census join PASS.

**Subtask — cross-source identity reconciliation:** AUDIT IN PROGRESS. Initial official Prismana sample: 9/10 tracker exact matches, Pouchwisp Prismana absent from tracker, AniimoPlay exposes parent identities but not exact variant rows in the captured list. See [Source-Native Form Identity Crosswalk](source-native-form-identity-crosswalk.md).

**Overall ANI-001 — Aniimo Encyclopedia canonical catalogues:** IN PROGRESS.

The next objective is a source-native identity crosswalk that joins each parent/form pair to the 224 tracker, AniimoPlay's 141 alternate-form list and the full 277-form inventory. Use the [Form Source Snapshot & Count Matrix](form-source-snapshot-matrix.md) to preserve the different source populations and count arithmetic before matching rows. Only after this join and discrepancy review can the 225-row subset be considered fully audited.
