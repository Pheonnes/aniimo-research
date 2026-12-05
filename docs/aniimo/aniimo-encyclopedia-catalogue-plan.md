# ANI-001 — Aniimo Encyclopedia Catalogue Consolidation Plan

**Parent:** Aniimo Foundation → Aniimo Encyclopedia  
**Objective status:** IN PROGRESS  
**Opened:** 2026-12-02  
**Dependency:** GOV-001 completed; repository filing and relative-link audit passed.  
**Overall Aniimo foundation completion:** NOT CALIBRATED.

## Objective

The [Aniimo Identity & Capability Data Model](identity-domain-model.md) is the governing entity and relationship contract for this plan. This plan tracks catalogue ingestion and reconciliation; it does not redefine those entities.

Build canonical, source-aware Aniimo Encyclopedia catalogues that distinguish family identity, numbered roster entries, forms, evolution stages, mutable states, skills, learner associations, traits, attributes and acquisition records. No source counter is accepted as a universal total until its scope and row identities are reconciled.

## Canonical subpage structure

### 1. Species & Forms

**Canonical catalogues**
- Species/family master register — one record per verified evolutionary family/lineage.
- Numbered Aniilog entry register — one record per source-native numbered entry, preserving gaps and source IDs.
- Form master register — one record per separately indexed form.
- Form-to-family crosswalk — source-native ID, family parent, stage, form class and aliases.
- Alias/duplicate identity register.
- Unreleased/client-file discovery register — separate from released/obtainable records.

**Current research cautions**
- AniimoVerse currently displays 124 Aniimo and 277 forms; its list includes ordinary numbered entries, Whisperwake entries and special numbered IDs. The 124 count must not automatically be called 124 evolutionary families.
- Aniimo Play's 2 November 2026 Aniidex describes 124 numbered entries plus 141 regional/Prismana/combat forms, for 265 indexed entries. Row-level identity matching remains necessary.
- AniimoVerse separately lists 16 species and 17 alternate-form compendium portraits without journal records, and four additional Prismana records. These are source-specific client-file/discovery claims, not proof of release or obtainability.
- The source page's visible list and total counters must be captured separately; do not infer missing entries from numeric gaps.

### 2. Attributes & Types

**Canonical catalogues**
- Form-level element/type register, including dual typing.
- Form-level six-stat register with exact UI labels and raw source keys.
- Combat role register, distinct from element and stage.
- Stat/role/element alias dictionary.
- Missing, conflicting and superseded attribute register.

**Rules**
- Never inherit base-form typing or stats without evidence.
- Preserve raw source fields and source-native names.
- Mark missing values UNKNOWN rather than filling them from related forms.

### 3. Abilities, Skills & Traits

**Separate catalogues**
- Skill-definition register: one row per unique skill definition, stable source ID if available, exact name, class, element, type, power, EP cost, scaling, effects, duration, cooldown and source/build.
- Skill-to-Aniimo learner association register: one row per form/skill relationship; do not count these as new skill definitions.
- Skill variant/override register.
- Trait-definition register.
- Trait-to-form association register.
- Trait exclusivity and shared-line register.

**Count conflict to resolve**
- AniimoVerse dedicated Skills page: 355 catalogue records, divided into 282 Combat, 53 Ultimate and 20 Innate.
- AniimoVerse Game Data landing page: 355 skills, rechecked 26 August 2026.
- AniimoVerse Aniilog header: 605 skills. The counting basis is not explained by the visible page and must not be assumed to mean unique definitions or learner associations.
- AniimoVerse Traits page: 72 trait definitions, 44 shared and 28 exclusive.
- AniimoVerse states that each skill record links to the Aniimo that learns it. Preserve definitions and learner associations as separate tables.

### 4. Evolution, Form Changes & Growth

**Canonical catalogues**
- Evolution family graph.
- Stage/lineage register.
- Evolution prerequisite and material register.
- Branching/alternative evolution register.
- Mutable-state register (Potential, Sparkling, Umbral and other state labels).
- Form change and special transformation register.

**Rules**
- Evolution stages are not automatically separate families.
- Mutable states are not automatically distinct forms.
- Portraits, client-file IDs and unused assets do not prove release.

### 5. Acquisition & Cross-Foundation Links

**Canonical catalogues**
- Form-to-habitat and spawn-condition register.
- Capture-method and catch-modifier register.
- Egg source and hatch-condition register.
- Availability/event-window history.
- Mobility/traversal capability register.
- Homeland work-ability crosswalk.

## Source hierarchy and evidence

1. Official publisher notices and official in-client text establish announcements and explicitly stated rules.
2. Official index/wiki and current-client observations establish displayed identity and current availability where captured.
3. Community databases and tools provide structured secondary datasets; preserve their snapshot date, build and scope.
4. Datamines and client-file assets are data-file-derived observations, not proof of release or obtainability.
5. Calculations and inferred family relationships remain derived until validated.

Use the project verification labels exactly: CONFIRMED, OFFICIALLY ANNOUNCED, CORROBORATED, OBSERVED, UNVERIFIED, DISPUTED, OUTDATED, UNKNOWN.

## Source baseline — 2026-12-02

| Source | Current observed scope | Evidence limitation |
|---|---|---|
| AniimoVerse Aniilog | 124 Aniimo; 277 forms; 9 elements; 605 header skills counter | Independent fan database; source states it combines game data, official index and public datamines. 605 counter semantics unresolved. |
| AniimoVerse Skills | 355 unique catalogue entries: 282 Combat, 53 Ultimate, 20 Innate | Dedicated skill index, compiled from Aniimo Wiki dex entries; learner associations are displayed separately. |
| AniimoVerse Traits | 72 traits: 44 shared, 28 exclusive | Dedicated trait catalogue; source transcription, not independent client test in this pass. |
| AniimoVerse Game Data landing page | 124 Aniimo; 355 skills; 5,554 items; 72 traits | Page says rechecked 26 Aug 2026; older snapshot than current Aniilog page. |
| Aniimo Play Aniidex | 124 numbered entries + 141 regional/Prismana/combat forms = 265 indexed entries | Updated 2 Nov 2026; row-level crosswalk not yet captured. |
| Cozy Game Guides | 118 base Aniimo / 252 forms | Updated 30 Oct 2026; source snapshot and inclusion scope differ. |
| Aniimo.run | 98 base Aniimo / 235 all-form records; 277 unique skill records; 56 traits | Stored reference snapshot; page explicitly says these are not live availability counts. |
| AniimoVerse client-file section | 16 species and 17 alternate-form portraits without journal records; additional four Prismana records | Source-reported client-file discoveries; no stats/skills/spawn data for portrait-only records. |

## Immediate execution order

1. **Identity model and source row capture:** establish source-native entry IDs and a numbered-entry register; do not assume every numbered entry is an evolutionary family.
2. **Roster reconciliation:** compare 124 AniimoVerse entries, 124 Aniimo Play numbered entries and 118/98 historical source scopes by ID and label; identify additions, removals, duplicate aliases and different entry types.
3. **Form reconciliation:** enumerate 277 AniimoVerse forms and Aniimo Play's 141 alternate forms; classify base, regional, Prismana, combat/special, state, unreleased and historical records.
4. **Skill count audit:** capture all five pages of the 355-skill catalogue; compare skill IDs/names/classes and inspect the 605 header counter's possible source definition without guessing.
5. **Trait register:** capture 72 traits and learner associations separately; reconcile shared/exclusive counts.
6. **Attribute register:** ingest form-specific elements, roles and stats; compare discrepancies.
7. **Evolution graph:** link stages and branches only when source evidence supports the relation.
8. **Acquisition crosswalk:** habitats, conditions, capture, mobility and Homeland abilities; keep event windows dated.
9. **Quality audit:** duplicates, orphan records, unresolved IDs, broken links, evidence classes and source/build provenance.
10. **Synchronized release:** publish the verified permanent foundation record in Dropbox; retain GitHub only for version-controlled structured data and technical artifacts that belong there. Notion is retired and is not a synchronization target.

## Completion gates

- Every roster entry has a source-native ID, exact label, source date/build and record class.
- Family relationships and form relationships are separately represented.
- No source-specific total is promoted to a universal total without row-level reconciliation.
- Every skill definition is distinct from learner associations and variants.
- Traits and learner links are fully catalogued with provenance.
- Attributes and evolution data are form/family scoped and missing fields remain explicit.
- Acquisition and cross-foundation relationships are linked to the correct foundation.
- All conflicts and unknowns have explicit statuses and next evidence requirements.
- Canonical catalogues have stable IDs and are read back after writes.

## Current progress checkpoint — 2026-12-04

| Catalogue / work unit | Source denominator | Ingested / completed | Status |
|---|---:|---:|---|
| AniimoVerse numbered/index entries | 124 | 124 source-list rows transcribed | DOCUMENTATION IN PROGRESS; family keys unresolved |
| Evolutionary family/lineage crosswalk | 47 main-list families / 118 nodes + 2 supplemental family pairs / 4 nodes + 2 specials | 49 observed regular lineages (47 + 2 supplemental pairs); 122 regular Aniimo assigned provisional family keys; 73/73 directed base edges transcribed; source-internal requirement conflict documented | DOCUMENTATION IN PROGRESS |
| AniimoVerse form records | 277 headline | 225/225 rows in the 74-species multi-form subset; 50 Official Wiki detail records captured separately | PARTIAL; full 277-row source-scope reconciliation remains open |
| AniimoVerse dedicated skill definitions | 355 | 355 source-list definitions transcribed to structured JSON | SOURCE-LIST INGESTED; 273 descriptions truncated; mechanics and learner links incomplete |
| AniimoVerse skill learner associations | Not separately counted | Sample associations captured in 50 Official Wiki form-detail records; full coverage incomplete | IN PROGRESS; do not infer unobserved learners |
| AniimoVerse trait definitions | 72 | 72 source-list definitions transcribed to structured JSON | SOURCE-LIST INGESTED; per-trait classification and complete effects remain incomplete |
| Trait learner associations and overrides | Unknown | Sample trait observations in 50 Official Wiki form-detail records | IN PROGRESS; full form coverage and overrides unresolved |
| Form-level attributes and stat blocks | AniimoVerse 277 headline / AniimoGuide 265 entries; 74 multi-form species / 225 subset rows | 74 species and 20 morphology-type counts transcribed; 225/225 individual form rows ingested for all 74 multi-form census species; row-level audit and full-roster headline reconciliation remain open | DOCUMENTATION IN PROGRESS |
| Evolution prerequisites and branches | 71 base routes + 57 form-specific routes; 2 supplemental individual-page routes | 71/71 guide base rows + 2 supplemental individual-page routes (73 directed base edges total) and 57/57 form-specific rows transcribed; structured IDs and client validation pending | DOCUMENTATION IN PROGRESS |
| Habitat, acquisition and mobility crosswalk | Unknown | 0 | NOT STARTED |

The 124 source-entry transcription is available in [Aniilog Numbered-Entry Register](species-forms/numbered-entry-register.md). It preserves source ID namespace, display name, stage and role labels; family assignments remain provisional pending edge-level reconciliation. The 355 skill definitions and 72 trait definitions are transcribed into [structured skill data](../../data/aniimo/skills/skill-definitions-355.json) and [structured trait data](../../data/aniimo/traits/trait-definitions-72.json). Source-list ingestion is complete for those two definition sets, but descriptions, mechanics and per-form associations remain incomplete.

**Current state:** ANI-001 is active. The 124-entry source transcription is complete; 122 regular Aniimo have provisional family keys with unresolved lineage details retained. The 225/225 form rows across the 74-species multi-form subset are transcribed, but this is not the complete 277-form universe. The 355 skill and 72 trait source-list definitions are ingested into structured datasets; full mechanics, learner associations, trait associations and source-scope reconciliation remain open.

**Detailed subset progress:** 225/225 individual form rows across 74/74 multi-form species (subset coverage only; not equivalent to the 277-form AniimoVerse headline); [Batch 04](species-forms/detailed-multi-form-records-batch-04.md), [Batch 05](species-forms/detailed-multi-form-records-batch-05.md) and [Batch 06](species-forms/detailed-multi-form-records-batch-06.md) and [Batch 07](species-forms/detailed-multi-form-records-batch-07.md) and [Batch 08](species-forms/detailed-multi-form-records-batch-08.md) and [Batch 09](species-forms/detailed-multi-form-records-batch-09.md) and [Batch 10](species-forms/detailed-multi-form-records-batch-10.md) and [Batch 11](species-forms/detailed-multi-form-records-batch-11.md) and [Batch 12](species-forms/detailed-multi-form-records-batch-12.md) and [Batch 13](species-forms/detailed-multi-form-records-batch-13.md) and [Batch 14](species-forms/detailed-multi-form-records-batch-14.md) and [Batch 15](species-forms/detailed-multi-form-records-batch-15.md) and [Batch 16](species-forms/detailed-multi-form-records-batch-16.md) and [Batch 17](species-forms/detailed-multi-form-records-batch-17.md) and [Batch 18](species-forms/detailed-multi-form-records-batch-18.md) are now indexed.


## Evolutionary family crosswalk checkpoint — 2026-12-02

The AniimoVerse evolution-line guide was transcribed into [Evolutionary Family & Lineage Crosswalk](species-forms/evolutionary-family-lineage-crosswalk.md). Its source-specific baseline is 118 named Aniimo across 47 family headings (23 linear, 19 branching, 5 standalone), plus two out-of-dex special records. The 47 headings and 118 member-name occurrences were captured. Exact display-name matching provisionally assigned all 118 family keys to corresponding rows in the 124-entry numbered register; four no-requirement records remain explicitly unresolved and two out-of-dex specials are separately classified. This is a secondary-source transcription, not publisher certification or independent client verification.

The crosswalk deliberately does not yet assign source-native Aniilog IDs or final directed edges. Four records with no evolution-requirement rows in that source snapshot (Cheekie, Wavwal, Malangel, Malevsera) are kept outside the 47 transcribed family member lists pending explicit tree/ID reconciliation. Lunara and Helion are kept as special out-of-dex temporary-transformation records, not permanent family steps. The 124-row register therefore remains a separate source-entry inventory; no universal 124-family claim is made.

**Next execution:** revalidate the provisional name-to-ID joins against official/client records, then capture the 47 directed family graphs and 57 form-specific routes. Do not mark the crosswalk complete until the acceptance gate in the crosswalk is met.


## Form-specific evolution route checkpoint — 2026-12-02

All 57 form-specific evolution-route rows displayed in the AniimoVerse evolution-line guide were transcribed into [Form-Specific Evolution Route Register](evolution-growth/form-specific-evolution-route-register.md). The source reports 57 routes across 26 species; the register preserves source order, source form, target form and additional condition, plus provisional family keys. This is a secondary-source capture only. Exact form IDs, base prerequisites/material costs, directed edge IDs and independent current-client validation remain outstanding.


## Supplemental family-pair reconciliation — 2026-12-02

The current individual Aniilog pages show Cheekie → Wavwal (level 53; defeat one Cheekie using Cheekie; Freeze Stone ×1) and Malangel → Malevsera (level 53; Freeze Stone ×1). This conflicts with the 19 September evolution-line guide's section 07, which says the client had no requirement rows for these four records. The four are now assigned provisional family keys (FAM-Cheekie and FAM-Malangel) in the numbered-entry register. The 47 main-list families / 118 nodes remain the guide's published aggregate; the two supplemental pairs add four regular Aniimo and two observed family groupings. Thus 49 displayed regular lineages are counted when both sets are included, with the 47 headline preserved as the source's narrower main-list count.

## Base-form evolution route checkpoint — 2026-12-02

The 71 base-form evolution rows in the AniimoVerse Evolution Conditions and Materials guide (updated 2026-11-14) were transcribed into [Base-Form Evolution Requirements Register](evolution-growth/base-form-evolution-requirements-register.md). The two additional individual-page routes above are recorded separately because the 71-row table omits them. The register is a source transcription, not current-client verification. Item ID 540220 remains unresolved to a display name.


## Directed family graph source-capture checkpoint — 2026-12-02

The 71 base-form routes in the AniimoVerse guide plus the two supplemental individual-page routes (Cheekie → Wavwal and Malangel → Malevsera) produce 73 source-transcribed directed base edges. These edges span 49 observed regular lineage groupings (47 main-list + 2 supplemental pairs) and 122 regular Aniimo. The 57 form-specific route rows remain a separate form-scoped layer, not new family nodes. Source capture is complete for these 73 base edges; official/client identity and requirement validation remains open.


## Form census reconciliation checkpoint — 2026-12-02

Added [Form Census & Cross-Source Reconciliation](species-forms/form-census-cross-source-reconciliation.md). It separates AniimoVerse's 277-form headline, its 225-form subset covering 74 multi-form species (74 Basic + 151 alternatives), AniimoGuide's 124 numbered + 141 alternate = 265 Aniidex entries, and historical 252 / 206-implied snapshots. The 12-record difference between the two full-roster headlines remains UNRESOLVED pending row-level matching. Portrait-only client assets (16 species / 17 alternate forms per AniimoVerse) remain a separate unreleased asset category.


## Multi-form species census checkpoint — 2026-12-02

Transcribed AniimoVerse's 74 multi-form species and their per-species form counts into [Multi-Form Species & Morphology Census](species-forms/multi-form-species-and-morphology-census.md). The species counts sum to 225 form records (74 Basic + 151 alternatives). The 20 alternate-form type counts also sum to 151. The guide reports 54 of 74 species change element in at least one form; its distribution (20 zero, 30 one, 13 two, 8 three, 3 four shifts) sums to 74. This is an aggregate source transcription, not the individual 225-row form catalogue.


## Detailed form record ingestion — batch 01 — 2026-12-02

Captured 26 individual form rows for Iris (7), Irisal (7), Scorchhowl (6) and Turbo (6) in [Detailed Multi-Form Records — Batch 01](species-forms/detailed-multi-form-records-batch-01.md). Exact form labels, morphology type, displayed stage, element(s), source description and individual Aniilog URL are recorded. “Mountain Woods Form” is preserved exactly and not normalized to “Mountain Form”; Umbrabow rows with no displayed stage are marked NOT STATED. Next batch continues the remaining 70 species in the 74-species multi-form census.


## Detailed form record ingestion — batch 02 — 2026-12-02

Captured 20 additional individual form rows for Cornet (5), Ignitis (5), Pawney (5) and Thornblade (5) in [Detailed Multi-Form Records — Batch 02](species-forms/detailed-multi-form-records-batch-02.md). Combined progress is 46/225 rows across 8/74 species. Exact form labels, morphology type, displayed stage, element(s), source description and source URL are preserved. Umbrabow stage omissions remain NOT STATED rather than inferred.


## Detailed form record ingestion — batch 03 — 2026-12-02

Captured 16 additional individual form rows for Blazen (4), Budclaw (4), Flamerion (4) and Flutternym (4) in [Detailed Multi-Form Records — Batch 03](species-forms/detailed-multi-form-records-batch-03.md). Combined progress is 62/225 rows across 12/74 species. Exact morphology labels, displayed stages, elements and source descriptions are preserved; Blazen Umbrabow stage remains NOT STATED.


## Detailed form record ingestion — batches 04–06 — 2026-12-02

Captured 16 individual form rows for Glacy, Gracewing, Hexxin and Luminelle (Batch 04), 16 for Nimbi, Pomawk, Pomegg and Sherro (Batch 05), and 15 for Shrubclaw, Sparki, Stellarys and Chirpi (Batch 06). The cumulative multi-form subset transcription is 109/225 rows across 24/74 species. Exact labels, stage omissions and element order are preserved. Batch 06 records cross-source scope differences and the Sparki page-specific navigation count anomaly; route details are linked to the canonical evolution registers rather than duplicated. This remains OBSERVED secondary-source work, not a complete full-roster form catalogue or live-client verification.


## Detailed form record ingestion — batch 07 — 2026-12-02

Captured 12 individual form rows for Emberpup, Flameruff, Glameep and Glynsera. Cumulative detailed multi-form subset transcription is 121/225 rows across 28/74 species. Preserved Whisperwake No.010 as a separate source namespace and recorded the Timberline vs Mountain Woods naming difference as UNRESOLVED pending source-ID reconciliation. This is OBSERVED secondary-source transcription, not full-roster completion or current-client validation.


## Detailed form record ingestion — batch 08 — 2026-12-02

Captured 12 individual form rows for Helmut, Jabster, Jeburst and Magmarex. Cumulative detailed multi-form subset transcription is 133/225 rows across 32/74 species. Preserved Whisperwake No.026 and No.028 namespaces and Magmarex Umbrabow's unstated stage. This remains OBSERVED secondary-source transcription; full-roster identity and current-client validation remain open.


## Detailed form record ingestion — batch 09 — 2026-12-02

Captured 12 individual form rows for Panpanta, Pranky, Rookey and Skippy. Cumulative detailed multi-form subset transcription is 145/225 rows across 36/74 species. Preserved Pranky's page-specific 14/98 navigation metadata, and Panpanta's Water-only Prismana element display. This remains OBSERVED secondary-source transcription; full-roster identity and current-client validation remain open.


## Detailed form record ingestion — batch 10 — 2026-12-02

Captured 12 individual form rows for Tromber, Tubster, Waleetle and Wisptis. Cumulative detailed multi-form subset transcription is 157/225 rows across 40/74 species. Preserved Waleetle's Earth/Dark Prismana pair and Wisptis's Dark/Fire Highland pair as displayed. This remains OBSERVED secondary-source transcription; full-roster identity and current-client validation remain open.


## Detailed form record ingestion — batch 11 — 2026-12-02

Captured eight individual form rows for Baleetle, Bolty, Bonesky and Bouldus. Cumulative detailed multi-form subset transcription is 165/225 rows across 44/74 species. Cross-source reconciliation distinguishes the two morphologies on Baleetle/Bolty parent pages from their separate evolution-family branches. This remains OBSERVED secondary-source transcription; full-roster identity and current-client validation remain open.


## Detailed form record ingestion — batch 12 — 2026-12-02

Captured eight individual form rows for Coraliz, Dewlop, Dewple and Ekrim. Cumulative detailed multi-form subset transcription is 173/225 rows across 48/74 species. Preserved Whisperwake source-native identifiers and documented the AniimoWiki collection tracker's omission of Dewlop/Dewple Waterfall rows as a source coverage/version gap. This remains OBSERVED secondary-source transcription; full-roster identity and current-client validation remain open.


## Detailed form record ingestion — batch 13 — 2026-12-02

Captured eight individual form rows for Fenmane, Fenrier, Fulmintis and Gachapus. Cumulative detailed multi-form subset transcription is 181/225 rows across 52/74 species. The AniimoWiki tracker visibly corroborates two morphologies for each species, while all descriptive and element fields remain OBSERVED from AniimoVerse. This is not publisher or current-client verification.


## Detailed form record ingestion — batch 14 — 2026-12-02

Captured eight individual form rows for Budsquire, Grizbo, Helgon and Helmwhelp. This includes a census-gap backfill: Budsquire (position 45) was missing from batches 01–13 and is now captured. Cumulative detailed multi-form subset transcription is 189/225 rows across 56/74 species. The census-to-record join now identifies 18 remaining species; this is a unique-species coverage count, not a claim that all preceding census positions were complete before this backfill. 98/124 page-navigation anomalies and tracker coverage gaps remain unresolved.


## Detailed form record ingestion — batch 15 — 2026-12-02

Captured eight individual form rows for Hummin, Hypnyto, Infergon and Inferlupa. Cumulative detailed multi-form subset transcription is 197/225 rows across 60/74 species. Preserved source IDs No.10006 and No.067 and the distinct Prismana element changes (Hypnyto Wind/Light; Infergon Fire/Wind; Inferlupa Dark/Fire unchanged). This remains OBSERVED secondary-source transcription; full-roster identity and current-client validation remain open.


## Detailed form record ingestion — batch 16 — 2026-12-02

Captured eight individual form rows for Jawling, Jeglid, Melloblum and Piopiota. Cumulative detailed multi-form subset transcription is 205/225 rows across 64/74 species. Jawling and Jeglid form names/counts have independent secondary-source corroboration; Jeglid's Whisperwake No.027 identifier is preserved. This remains OBSERVED secondary-source transcription; full-roster identity and current-client validation remain open.


## Detailed form record ingestion — batch 17 — 2026-12-02

Captured eight individual form rows for Popota, Pouchwisp, Reefish and Royalby. Cumulative detailed multi-form subset transcription is 213/225 rows across 68/74 species. Preserved Pouchwisp/Royalby Whisperwake IDs and Reefish's page-level 83/98 navigation metadata. This remains OBSERVED secondary-source transcription; full-roster identity and current-client validation remain open.


## Detailed form record ingestion — batch 18 — 2026-12-02

Captured the final 12 individual form rows for Scrubbit, Sparkelf, Sugartini, Susuta, Tuckin and Whirlbite. The source-defined multi-form subset now has 225/225 individual form rows transcribed across 74/74 species. Status for this subtask advances to AUDIT IN PROGRESS: row-level joins, duplicate checks, exact source labels, parent assignment, element pairs and discrepancies must be audited before the subset can be marked COMPLETED. This does not reconcile the full 277 AniimoVerse forms or certify current-client availability.


## Detailed multi-form subset audit — 2026-12-02

The 225/225 transcription across 74/74 census species has passed the internal census identity/count join: 225 rows parsed, 74 species represented, zero duplicate Parent Aniimo + exact form label keys, zero missing/extra species and zero per-species row-count mismatches. Twelve Umbrabow stage values remain NOT STATED because the individual source rows omit them. See [Detailed Multi-Form Catalogue Audit](species-forms/detailed-multi-form-catalogue-audit-2026-12-02.md). Subtask status: census transcription DOCUMENTATION COMPLETE; cross-source identity reconciliation AUDIT IN PROGRESS. Overall ANI-001 remains IN PROGRESS.


## Official Prismana primary-source capture — 2026-12-02

Captured the official Aniimo update notice published 2026-10-27 for the 2026-10-29 update. It names four season-exclusive Prismana forms (Jeburst, Glameep, Pouchwisp, Royalby), four regional Prismana forms (Gachapus, Sugartini, Jabster, Whirlbite), Hypnyto and its Prismana Form through the Companion Handbook, and Prismana Ekrim as a Season Achievement exclusive. It also announces the general Prismana Orb eligibility expansion, retention of Acquired Potential/Mutation/Personality and the Whisperwake Isles-specific Orb. See [Prismana Form-Change System](evolution-growth/prismana-form-change-system.md). Classification: OFFICIALLY ANNOUNCED; current-client validation and item details remain open.


## Cross-source count scope baseline — 2026-12-02

Added [Form Source Snapshot & Count Matrix](species-forms/form-source-snapshot-matrix.md), preserving dated counts from AniimoVerse (74/225 subset; 124/277 full Aniilog), AniimoPlay (124 +141 =265, updated 2026-11-02), CozyGameGuides (118 +134 =252, updated 2026-10-30), AniimoWiki dated snapshots, AniimoGG, AniimoGame.wiki and Aniimo FR's regional-only index. Count-level hypothesis: 225 subset +50 remaining Basic forms +2 additional Prismana forms may explain the 277 headline; AniimoPlay's 265 vs AniimoVerse's 277 differs by12, matching the 12 Umbrabow forms omitted from AniimoPlay's morphology list. Exact row identities remain unverified. Next subtask: row-level source-native identity crosswalk.


## Initial source-native identity crosswalk — 2026-12-02

Created [Source-Native Form Identity Crosswalk](species-forms/source-native-form-identity-crosswalk.md) for ten Prismana forms named in the official 2026-10-27 update notice. Initial result against the AniimoWiki 224-entry tracker: nine exact Prismana rows present; Pouchwisp Prismana absent while Pouchwisp Basic is present. AniimoPlay's 2026-11-02 Aniidex shows the parent species entries but the captured list does not expose exact Prismana variant rows; classify as BASE-IDENTITY-ONLY, not exact form match. Cross-source identity reconciliation is now AUDIT IN PROGRESS.


## Official wiki Prismana sample validation — 2026-12-02

The official Aniimo Wiki exposes dedicated pages for the ten Prismana forms named in the 2026-10-27 official update notice. Their unordered element sets match the AniimoVerse transcription; nine dual-element forms use opposite display order (official wiki added element first, AniimoVerse base element first). The Pouchwisp Prismana page exists officially but is absent from the AniimoWiki 224 tracker snapshot. See [Source-Native Form Identity Crosswalk](species-forms/source-native-form-identity-crosswalk.md). Cross-source identity reconciliation remains AUDIT IN PROGRESS.


## Known tracker coverage gaps — 2026-12-02

Targeted crosswalk checks have identified 22 AniimoVerse form rows without exact matches in the AniimoWiki 224-entry tracker: ten non-Umbrabow variants (Pouchwisp Prismana; Dewlop/Dewple Waterfall; Budsquire Towerwood; Helgon/Helmwhelp/Hummin Mountain; Scrubbit Rainfall; Sparkelf Prismana; Susuta Nighttime) plus 12 Umbrabow forms. This list is non-exhaustive and does not establish unavailability. See [Source-Native Form Identity Crosswalk](species-forms/source-native-form-identity-crosswalk.md). Full 225-row source reconciliation remains AUDIT IN PROGRESS.


## Morphology count-level reconciliation — 2026-12-02

AniimoVerse's 151 alternate forms vs AniimoPlay's 141 produce the numerical equality 151 −12 +2 =141, and the 277 vs265 headline gap also equals 12. These are not a proven reconciliation: AniimoPlay's separate Forms Explained guide defines Umbral as a dark catch roll, not a form with its own page, and does not mention AniimoVerse's Umbrabow. Keep the labels separate. Timberline/Mountain Woods and Flowerfield/Sea of Flowers are provisional aliases; Rainfall8 vs Rainfall2+Rainstorm6 is a provisional split. AniimoPlay's own 0/261 collection counter vs 265 headline is a separate four-entry internal discrepancy. Exact identities and source scope remain AUDIT IN PROGRESS. See [Form Source Snapshot & Count Matrix](species-forms/form-source-snapshot-matrix.md).


## Prismana count discrepancy — 2026-12-02

The AniimoPlay Forms Explained guide lists 27 Prismana forms (older launch-client snapshot); the dedicated AniimoVerse Prismana guide (updated 2026-09-23) lists 34 and omits Sparkelf; the AniimoVerse 225-form census lists 35; AniimoPlay's 2026-11-02 Aniidex lists 37. The official Aniimo Wiki has dedicated Prismana pages for Irisalis (No.10001) and Somniwing (No.030); AniimoPlay labels each as Prismana Form with no other forms, and neither is in the 74-species/225-form census. They are the two leading candidates for the 35-to-37 Prismana difference. Their inclusion in the 141 variant total and their base-entry counting treatment remain unverified; AniimoPlay uses different IDs (Irisalis No.013; Somniwing No.031). Resolve this alongside the source-scope differences and the Umbral/Umbrabow distinction; do not treat the count arithmetic as proof. See [Form Source Snapshot & Count Matrix](species-forms/form-source-snapshot-matrix.md) and [Source-Native Form Identity Crosswalk](species-forms/source-native-form-identity-crosswalk.md).


## Structured form catalogue ingestion checkpoint — 2026-12-03

- Created canonical structured dataset at [data/aniimo/forms/multi-form-catalogue-225.json](../../../data/aniimo/forms/multi-form-catalogue-225.json), using the 18 existing detailed-form Markdown batches as the input source.
- Extracted 225 records across the 74-species source-defined multi-form subset. All 225 parent/form keys are unique; no duplicate keys or missing parent/form/source URL fields were found in the extraction.
- 36 records have no element value in their source table. Those values remain null and are listed in `field_gaps`; no elements were inferred.
- Every record retains source URL, batch number, source batch blob SHA, raw source row, OBSERVED_SECONDARY_SOURCE_TRANSCRIPTION evidence class and NOT_INDEPENDENTLY_VERIFIED status.
- Added the common record schema at [data/aniimo/schemas/form-record.schema.json](../../../data/aniimo/schemas/form-record.schema.json) and the structured-data directory guide at [data/aniimo/README.md](../../../data/aniimo/README.md).
- This milestone is source transcription and structured normalization only. It does not complete the 265 AniimoPlay entries, reconcile the 277 AniimoVerse headline, verify the 225 rows against the official Wiki/current client, or populate all stats, skills, traits, habitats and acquisition fields.
- Next gate: audit all 225 records against official Wiki IDs and the 141 alternate-form Aniidex list, then add separately keyed full-roster, attribute, skill-definition, learner-association and trait records.


## Official Wiki detail-sample checkpoint — 2026-12-03

- Captured five official Wiki form-context pages: Somniwing Prismana, Blazen Prismana, Grizbo Prismana, Pawney Basic and Fenmane Prismana. Records include displayed elements, role, six-stat block, listed skills with type/cost/power, traits, mobility/Home abilities and visible Resonance Training levels.
- Four pages match exact parent/form keys in the 225-row secondary-source subset. Somniwing is preserved as an additional official page sample outside that subset.
- Blazen and Fenmane element sets match after order normalization; source display order differs. Pawney's Dark element matches. Grizbo's official page supplies Dark/Rock elements where the secondary table row omitted elements.
- All page observations remain OBSERVED_OFFICIAL_WIKI; no live-client verification is claimed. The displayed stat block is recorded in its selected form-page context; whether each stat block is unique to that form is not independently established.
- Detail file: [official-wiki-detail-samples-2026-12-03.json](../../../data/aniimo/forms/official-wiki-detail-samples-2026-12-03.json). Full roster reconciliation and the remaining form-level attributes/skills/traits/acquisition records remain open.


## Skill and trait source-list ingestion checkpoint — 2026-12-03

- Transcribed all five AniimoVerse Skills list pages into [skill-definitions-355.json](../../../data/aniimo/skills/skill-definitions-355.json): 355 unique skill-name keys, split 282 Combat, 53 Ultimate and 20 Innate. The source list reports learner counts but does not expose learner names or detailed power/cost/cooldown fields.
- 273/355 skill descriptions are visibly truncated with ellipses; those excerpts are marked TRUNCATED and must not be treated as full effect definitions. Remaining 82 are preserved AS_DISPLAYED, not independently validated.
- Transcribed all 72 AniimoVerse trait list entries into [trait-definitions-72.json](../../../data/aniimo/traits/trait-definitions-72.json): 72 unique trait-name keys. The page reports 44 shared and 28 exclusive; per-trait classification and learner associations remain unassigned pending detail-page capture.
- Both catalogues preserve source page URLs and use NOT_INDEPENDENTLY_VERIFIED status. Skill definitions remain separate from skill-to-Aniimo learner associations; trait definitions remain separate from trait-to-form associations.
- Added record schemas: [skill source-record schema](../../../data/aniimo/schemas/skill-definition-source-record.schema.json) and [trait source-record schema](../../../data/aniimo/schemas/trait-definition-source-record.schema.json).
- Next gate: collect detail pages to recover complete effect text, element/type, power, EP cost, cooldown and exact learner names; reconcile source counters and trait shared/exclusive membership.


## Official index and source-census reconciliation checkpoint — 2026-12-03

- The Official Aniimo Wiki index was transcribed as 130 rendered number/name rows, 120 unique display names and 91 distinct source numbers. Thirty-three source-number groups repeat and ten display names repeat. The extracted index exposes no explicit region/namespace column; do not treat 130 as 130 unique species or use number alone as a key.
- AniimoPlay Aniidex reports a 265-entry headline (124 numbered + 141 alternate forms) while its visible tracker counter is 261. The four-entry gap is unresolved. Its page identifies game build 1.1.3846247 for some game-data-derived values.
- AniimoVerse Aniilog reports 124 Aniimo and 277 forms. Its separate Additional Release Discoveries section displays four matching records, but the extracted page does not establish whether those are included in the 277 headline.
- These counts represent different index, tracker, numbered-entry and form scopes. No subtraction-based reconciliation is accepted. The canonical source-row captures are [official-wiki-index-entries-2026-12-03.json](../../../data/aniimo/roster/official-wiki-index-entries-2026-12-03.json) and [source-census-reconciliation-2026-12-03.json](../../../data/aniimo/roster/source-census-reconciliation-2026-12-03.json), with [index-entry schema](../../../data/aniimo/schemas/official-wiki-index-entry.schema.json).
- Next: map all 130 official index rows to source-native roster namespaces, identify the four AniimoPlay tracker omissions, identify the four AniimoVerse additional discoveries and their overlap, and row-join the 225 multi-form subset against the 141 alternate-form list.


## AniimoPlay live Aniidex browser audit — 2026-12-03

A live browser audit observed the page headline of 265 entries, the 0/261 tracker denominator, and a rendered grid counter of 126/126 after filters were reset. The browser report marked 118 of the 126 visible rows as included in the 261 tracker and eight as outside it. It proposed Lunara, Fennelun, Helion and Soleon as a possible four-entry explanation, but this conflicts with the same report's eight outside-tracker labels and the incomplete 126-row grid. **The four missing records remain UNKNOWN / UNRESOLVED.** See [AniimoPlay Live Browser Audit](aniimoplay-aniidex-live-browser-audit-2026-12-03.md) and the updated [source census JSON](../../../data/aniimo/roster/source-census-reconciliation-2026-12-03.json). Do not promote the four-name hypothesis into canonical records.


## Official Wiki direct base-form capture — entries 001–010 — 2026-12-03

- Directly fetched ten numbered Official Wiki Basic Form pages (Emberpup through Tubster) with TinyFish and transcribed page-native source number, identity, elements, combat role, overview, displayed six-stat block and total, habitat/Home Ability raw strings, mobility, trait, skill rows (including separate ATK basic-attack row), and visible Resonance Training rows.
- The ten pages contain 59 skill rows including ATK basic attacks, 49 named-skill rows across 33 unique skill names, 10 trait rows and 20 visible Resonance Training rows. Each page currently exposes LV6 and LV7 requirements in this extraction.
- Nine records match exact parent/Basic Form IDs in the 225-row secondary-source catalogue. Celestis has no matching row in that subset and is retained as OUTSIDE_225_SUBSET. All nine matching element sets agree; one match (Inferlupa) has null elements in the secondary table, so its comparison is not evaluated.
- Exact habitat and Home Ability text is retained raw because the Markdown extraction concatenates adjacent names and labels; no speculative splitting has been performed.
- Data: [Official Wiki base-form details 001–010](../../../data/aniimo/forms/official-wiki-base-form-details-001-010.json); schema: [base-form detail schema](../../../data/aniimo/schemas/official-wiki-base-form-detail.schema.json).
- Evidence class is OBSERVED_OFFICIAL_WIKI; verification status is DIRECT_PAGE_CAPTURE_NOT_GAME_CLIENT_VERIFIED. This ten-entry capture does not establish current client truth or complete the full 124/265/277 roster.


## Cross-source verification — Official Wiki vs AniimoVerse, entries 001–010 — 2026-12-03

- Completed direct TinyFish capture of ten AniimoVerse Aniilog pages and joined them to ten Official Wiki Basic Form records.
- Agreement: 10/10 identities, element sets, combat roles, trait names and base Magic Attack values. Official Wiki ATK equals AniimoVerse Base Magic Attack on all ten entries. All ten Official Wiki six-stat sums recompute exactly to the displayed Attributes total.
- Mobility: six directly comparable labels match; four records are not scored because the Official Wiki page exposes Pathfinding/Home ability information rather than a separate Mobility label.
- Skills: all 49 named skill rows found in AniimoVerse; 46 descriptions match exactly after normalization. Three Tornado rows disagree: Official Wiki = air vortex / Power 59; AniimoVerse = leaf vortex / Might 45 for Chirpi, Tromber and Tubster. Both sources list EP cost 20. This remains an OPEN SOURCE CONFLICT, not a resolved fact.
- Power: 40 direct matches, three Tornado mismatches, six segmented/multi-stage values not directly comparable. Preserve the latter as such.
- Structured record: [cross-source audit JSON](../../../data/aniimo/forms/cross-source-audit-official-wiki-vs-aniimoverse-001-010.json); narrative report: [Cross-Source Audit](cross-source-audit-official-wiki-vs-aniimoverse-001-010.md).
- Neither source is a live-client capture. Current in-game Tornado behaviour/power remains unverified.


## Official Wiki direct base-form capture — entries 011–020 — 2026-12-03

- Directly captured ten numbered Official Wiki Basic Form pages (Iris through Hummin), including six-stat blocks, displayed totals, elements, combat role, overview, raw habitats/Home Abilities, mobility, traits, skill rows and visible Resonance Training.
- Ten entries contain 38 named-skill rows, 10 traits and 20 visible Resonance Training rows. All ten six-stat sums recompute exactly to the displayed Attributes total.
- Eight records link to exact Basic Form IDs in the 225-row secondary-source subset. Leafy and Dreaple are retained as Official Wiki records outside that subset.
- Paired AniimoVerse cross-check: 10/10 identity, element, role, trait and base-ATK agreements; all 38 skill descriptions match after normalization. 35 power rows match directly and 3 are segmented/multi-stage; 33 directly comparable EP costs match.
- Structured data: [Official Wiki details 011–020](../../../data/aniimo/forms/official-wiki-base-form-details-011-020.json); cross-source audit: [011–020 audit](../../../data/aniimo/forms/cross-source-audit-official-wiki-vs-aniimoverse-011-020.json).
- Evidence status: Official Wiki page observation cross-checked with secondary AniimoVerse. No live-client verification claimed.


## Official Wiki form detail capture — entries 021–030 — 2026-12-03

- Captured Official Wiki pages for Hexxin, Tuckin, Budclaw, Shrubclaw, Geoclaw, Sparki, Flamerion, Flutternym, Gracewing and Somniwing. Entries 021–029 are Basic Form; entry 030 is specifically Prismana Form.
- Ten records contain 45 named-skill rows, 10 traits and 20 visible Resonance Training rows. All ten six-stat sums recompute to the displayed Attributes total.
- Eight records match exact form IDs in the 225-row catalogue. Geoclaw and Somniwing remain outside that subset.
- Paired AniimoVerse comparison: all ten identities, roles and traits agree; 8/10 element sets agree; 9/10 base ATK values agree. Source conflicts: Rock vs Earth for Budclaw/Shrubclaw; Hexxin ATK 100 vs Base Magic Attack 88; Verdant Beam Power 67 vs Might 80 for Budclaw/Shrubclaw. All 45 named skill descriptions match after punctuation/whitespace normalization.
- Structured records: [Official Wiki details 021–030](../../../data/aniimo/forms/official-wiki-form-details-021-030.json); [cross-source audit 021–030](../../../data/aniimo/forms/cross-source-audit-official-wiki-vs-aniimoverse-021-030.json).
- Source conflicts remain open. Somniwing secondary page is species-level and not a form-specific Prismana page. No live-client verification claimed.


## Official Wiki direct base-form capture — entries 031–040 — 2026-12-03

- Captured Official Wiki Basic Form pages 031–040: Eko, Eklue, Budsquire, Thornblade, Melloblum, Pomegg, Pomawk, Dewy, Fragrancier and Wisptis. Ten records include six-stat blocks, totals, elements, roles, raw habitats/Home Abilities, traits, skill rows and visible Resonance Training.
- Ten records contain 36 named-skill rows, 10 traits and 20 visible Resonance Training rows. All ten six-stat sums recompute exactly to displayed Attributes totals.
- Six records link to exact Basic Form IDs in the 225-row multi-form subset. Eko, Eklue, Dewy and Fragrancier are outside that subset, which is not a complete roster.
- Paired AniimoVerse comparison: 10/10 identity, element, role, base ATK and trait agreement; all 36 named skill rows found. 34 descriptions match after normalization. Eko and Eklue Arc Strike differ: Official Wiki describes a stun; AniimoVerse adds Ice damage and Frozen. Power 20 and EP cost 10 match. This remains an open source conflict.
- Structured data: [Official Wiki details 031–040](../../../data/aniimo/forms/official-wiki-base-form-details-031-040.json); [cross-source audit 031–040](../../../data/aniimo/forms/cross-source-audit-official-wiki-vs-aniimoverse-031-040.json).
- No live-client verification claimed.


## Paired source audit summary — Official Wiki and AniimoVerse entries 001–040 — 2026-12-03

Forty Official Wiki page records are now captured and paired with AniimoVerse pages (39 Basic Form pages plus Somniwing Prismana Form 030). Aggregate structured coverage: 168 named-skill rows, 208 skill rows including ATK basic attacks, 40 traits, 80 visible Resonance Training rows; 31 exact links to the 225-row multi-form subset and nine records outside that subset. Cross-source agreement: 40/40 identities, 38/40 element sets, 40/40 roles, 39/40 base ATK values, 40/40 stat-sum calculations and 40/40 trait names. 163/168 skill descriptions match after normalization. Five open conflict groups are preserved: Tornado, Verdant Beam, Arc Strike, Rock/Earth element terminology, and Hexxin ATK. See [aggregate audit JSON](../../../data/aniimo/forms/cross-source-audit-summary-001-040.json) and [aggregate report](../species-forms/cross-source-audit-summary-001-040.md).


## Official Wiki direct base-form capture — entries 041–050 — 2026-12-03

- Captured Official Wiki Basic Form pages 041–050: Ignitis, Bonesky, Fenrier, Glynsera, Bolty, Blazen, Squarrel, Squashel, Susuta and Popota. Ten records contain 35 named-skill rows, 10 traits and 20 visible Resonance Training rows. All ten six-stat sums recompute exactly to displayed Attributes totals.
- Eight records link to exact Basic Form IDs in the 225-row multi-form subset; Squarrel and Squashel are outside that multi-form subset.
- Paired AniimoVerse comparison: 10/10 identity, element, role and trait agreement; 9/10 base ATK agreement. Blazen differs: Official Wiki ATK 90 vs AniimoVerse Base Magic Attack 100. All 35 named skill descriptions match after normalization. 31 direct power and 31 directly comparable EP-cost values match; four each are not directly comparable.
- Structured data: [Official Wiki details 041–050](../../../data/aniimo/forms/official-wiki-base-form-details-041-050.json); [cross-source audit 041–050](../../../data/aniimo/forms/cross-source-audit-official-wiki-vs-aniimoverse-041-050.json).
- The Blazen discrepancy remains unresolved. No live-client verification claimed.


## Paired source audit summary — Official Wiki and AniimoVerse entries 001–050 — 2026-12-03

Fifty Official Wiki page records are captured and paired with AniimoVerse pages: 49 Basic Form pages plus Somniwing Prismana Form 030. The structured foundation contains 203 named-skill rows, 253 skill rows including ATK basic attacks, 50 traits and 100 visible Resonance Training rows. Thirty-nine records link to the 225-row multi-form subset; eleven are outside that subset. Cross-source agreement: 50/50 identities, 48/50 element sets, 50/50 roles, 48/50 base ATK values, 50/50 stat-sum checks and 50/50 trait names. 198/203 skill descriptions match after normalization. Six unresolved conflict groups are preserved: Tornado, Verdant Beam, Arc Strike, Rock/Earth element terminology, Hexxin ATK and Blazen ATK. See [aggregate audit JSON](../../../data/aniimo/forms/cross-source-audit-summary-001-050.json) and [aggregate report](../species-forms/cross-source-audit-summary-001-050.md).
