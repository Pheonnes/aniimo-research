# Unresolved Form Catalogue Conflicts & Reconciliation Register

**Parent:** Aniimo Encyclopedia → Species & Forms → Cross-Source Reconciliation  
**Status:** OPEN — reconciliation register, not a canonical roster  
**Reviewed:** 2026-12-04  
**Governing model:** [Aniimo Identity & Capability Data Model](../identity-domain-model.md)

## Purpose and interpretation

This register consolidates known differences between AniimoVerse, AniimoPlay/AniimoGuide, the AniimoWiki collection tracker, the Official Aniimo Wiki and historical community indexes. A difference is not automatically an error: each source may use a different snapshot, population, taxonomy or inclusion rule.

The 225-row / 74-species AniimoVerse multi-form subset passes its internal census identity/count join. That pass does not settle cross-source identity, publisher accuracy, current-client availability or full-roster totals. Keep unmatched rows and their evidence; never resolve a mismatch by subtraction alone.

## Conflict register

| ID | Topic | Observed evidence | What remains unresolved | Current handling |
| --- | --- | --- | --- | --- |
| FORM-001 | Full-roster headline: 277 vs 265 | AniimoVerse reports 124 Aniimo / 277 forms. AniimoPlay Aniidex reports 124 numbered entries + 141 alternate forms = 265 entries. | Which exact 12 records account for the difference, whether the sources count the same record types, and whether the AniimoVerse additional-release discoveries are included in its 277 headline. | UNRESOLVED. No 277-to-265 subtraction mapping accepted. |
| FORM-002 | AniimoPlay counter: 261 vs 265 | The same Aniidex page shows a 0/261 collection counter while its headline/FAQ reports 265. | Four-entry internal discrepancy; affected identities and counter inclusion rules are not exposed. | UNRESOLVED source-internal inconsistency. |
| FORM-003 | Prismana counts: 27 / 34 / 35 / 37 | AniimoPlay Forms Explained: 27; AniimoVerse Prismana guide: 34; AniimoVerse 225-form census: 35; AniimoPlay Aniidex: 37. | Exact row overlap and snapshot/version effects. Irisalis and Somniwing are credible candidates for two records beyond the 35-row subset, but their inclusion in the 141 alternate count is not proven. | Keep source-specific counts; candidate mapping only. |
| FORM-004 | Umbrabow: 12 forms absent from other taxonomies | AniimoVerse has 12 individual Umbrabow rows. Exact-name searches did not find them in the 224-entry tracker; official Wiki searches did not surface dedicated pages. AniimoPlay describes Umbral as a catch roll, not a page-form. | Whether Umbrabow is a separate form category, legacy/retained form, source-specific classification, or related to—but distinct from—Umbral catch rolls. Availability and stage are not established. | OBSERVED / SOURCE-ONLY. Keep all 12; do not equate Umbrabow with Umbral or mark unavailable. |
| FORM-005 | Known AniimoWiki tracker omissions | Ten targeted non-Umbrabow gaps: Pouchwisp Prismana; Dewlop Waterfall; Dewple Waterfall; Budsquire Towerwood; Helgon Mountain; Helmwhelp Mountain; Hummin Mountain; Scrubbit Rainfall; Sparkelf Prismana; Susuta Nighttime. Pouchwisp Prismana has an official Wiki page and official notice support. | Whether each omission reflects tracker scope, update timing, category treatment or a missing tracker record. Spot-check list is non-exhaustive. | Maintain SOURCE-ONLY flags. Do not infer unavailable or invalid. |
| FORM-006 | Tracker comparison population | 224 tracker entries vs the 225-row multi-form subset. | The populations are not yet joined row by row; the one-record numeric difference does not identify a missing/extra form. The 22 known gaps above are not an exhaustive reconciliation. | Full 225-to-224 exact parent/form join required. |
| FORM-007 | Morphology category aliases/splits | Timberline 12 vs Mountain Woods 12; Flowerfield 9 vs Sea of Flowers 9; Rainfall 8 vs Rainfall 2 + Rainstorm 6. | Whether these are true aliases/splits or coincidentally equal count groupings; exact row identities are not fully matched. | PROVISIONAL only. Preserve original source labels and separate normalized category candidates. |
| FORM-008 | Prismana-only species outside the 74-species subset | Irisalis and Somniwing have official Wiki Prismana pages; AniimoPlay labels each as having Prismana Form and no other forms. Neither is in the 74-species/225-form subset. Source-native IDs differ across sources. | Whether these are the exact two additional entries behind 35 vs 37, how they are counted in the 141 alternate forms, and how IDs map between namespaces. | Official form existence CONFIRMED; count mapping CORROBORATED CANDIDATE, not proven. |
| FORM-009 | Seven /98 page-navigation anomalies | Sparki, Pranky, Grizbo, Helgon, Helmwhelp, Reefish and Sparkelf individual Aniilog pages show navigation denominators of 98 while the landing page advertises 124 entries. | Why page navigation uses a different denominator and whether it reflects a subset, stale index or pagination bug. | DISPUTED source metadata. Do not infer a 98-entry roster. |
| FORM-010 | AniimoVerse individual source omits stage on 12 Umbrabow rows | The 12 Umbrabow rows do not state a stage in their individual form-row text. | Whether another source establishes stage, or stage is intentionally not applicable/omitted. | Keep stage NOT STATED; never inherit from Basic/parent. |
| FORM-011 | Official Wiki index row/name/ID ambiguity | Captured index has 130 rendered number/name rows, 120 unique display names and 91 distinct source numbers; 33 number groups repeat and ten display names repeat. No explicit region/namespace column was exposed. | How repeated IDs and names map to region, form, namespace or duplicate index rendering; 130 rows are not 130 unique Aniimo identities. | Retain source-row identity and page URL; do not key by number or display name alone. |
| FORM-012 | Source-native numeric IDs disagree | Example: Irisalis AniimoVerse/Official Wiki No.10001 vs AniimoPlay No.013; Somniwing No.030 vs AniimoPlay No.031. Official index also repeats numbers across rows. | Namespace-specific mapping and whether IDs identify a base family, form, region or index entry. | Never merge IDs across sources without explicit namespace and evidence. |
| FORM-013 | Element values restored in four batch tables | Batches 14, 15, 16 and 18 contained 36 detail rows whose Element(s) cells were restored from existing species-level notes. The structured 225-row JSON had retained null for those same 36 parent/form rows. A direct parent + exact form-label join has now populated all 36 structured element arrays from the corrected batch tables; `missing_element_rows` is now 0. | Whether each secondary-source element assignment is independently correct against official form pages or a current client build. | STRUCTURAL RECONCILIATION COMPLETE: narrative and structured records now agree for the 36 rows. Values remain OBSERVED secondary-source transcriptions, not independently verified game facts. Keep official/client validation open. |
| FORM-014 | 225-row census subset vs full roster | 225 = 74 Basic + 151 alternatives for the 74 multi-form species; it is not the full roster. Other sources report 265 or 277 entries and different scopes. | Exact row mapping from subset to each full index and which base-only/special/release records sit outside the subset. | Subset census join PASS; full-roster join OPEN. |
| FORM-015 | Structured source-identity metadata coverage | The 225-row JSON has 78 null `source_entry_label` values and 181 null `census_position` values. The missing fields cluster in legacy batch layouts: batches 01–04 predate the source-label column; batches 01–13 predate the census-position column. | Whether the source pages expose these values for every affected row, and whether historical captures can be safely backfilled without inventing or inheriting identifiers. | COVERAGE GAP, not evidence of missing game identities. Preserve null until each source row is checked; backfill only with exact source evidence and field-level provenance. |

## Important non-conflicts

- **Prismana element display order:** in the ten-form official sample, the unordered element sets match. The official Wiki displays the added element first on nine dual-element forms, while AniimoVerse displays the base element first. Preserve source order; this is a display convention, not currently an element-membership conflict.
- **225-row census arithmetic:** the 74 species' expected form counts sum to 225 and the detailed rows join to all 74 with no duplicate parent/form keys. This is internally consistent within the AniimoVerse census scope.
- **Source-only does not mean unavailable:** absence from a community tracker is a coverage observation, not proof a form does not exist or cannot be obtained.

## Resolution order

1. Build exact source-row captures for all 225 AniimoVerse subset forms and the 224 tracker entries, preserving page URLs, exact labels, namespaces and snapshot dates.
2. Complete a row-level join and classify every unmatched row as source-only, tracker-only, alias candidate, duplicate candidate or unresolved.
3. Obtain a row-level list/export of AniimoPlay's 141 alternate forms; its parent-only listing is insufficient for exact variant matching.
4. Map the 130 Official Aniimo Wiki index rows to source-native namespaces and official item pages before using their numbers as keys.
5. Resolve the 277/265 and 261/265 headline/counter differences by record identities, including the four AniimoVerse additional-release discoveries.
6. Confirm category alias/split candidates with exact rows, not equal totals.
7. Verify all remaining form attributes, stage, availability and taxonomy against official pages or a dated client build.

## Related canonical evidence

- [Detailed Multi-Form Catalogue Audit](detailed-multi-form-catalogue-audit-2026-12-02.md)
- [Form Source Snapshot & Count Matrix](form-source-snapshot-matrix.md)
- [Source-Native Form Identity Crosswalk](source-native-form-identity-crosswalk.md)
- [Multi-Form Species & Morphology Census](multi-form-species-and-morphology-census.md)
- [Official index entry capture](../../../data/aniimo/roster/official-wiki-index-entries-2026-12-03.json)
- [Source census reconciliation capture](../../../data/aniimo/roster/source-census-reconciliation-2026-12-03.json)
