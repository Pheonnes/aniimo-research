# Aniimo Roster Census & Dataset Reconciliation

**Current review:** 2026-12-04  
**Status:** DOCUMENTATION IN PROGRESS — source scopes recorded; row-level identity reconciliation incomplete.  
**Parent:** Aniimo Encyclopedia → Species & Forms  
**Active objective:** [ANI-001 catalogue plan](aniimo-encyclopedia-catalogue-plan.md)

## Read this first

Use the [Aniimo Identity & Capability Data Model](identity-domain-model.md) for entity and key definitions. This document compares source scopes and counts; it is not the canonical roster itself. Source-native rows live in the structured roster captures, and family/form links remain in the reconciliation layer until reviewed.

## Current interpretation

AniimoVerse's current Aniilog displays **124 Aniimo entries, 277 forms, 9 elements and a 605 skills header counter**. The visible 124-entry listing contains standard numbered IDs, a separate Whisperwake sequence and special IDs. It is therefore not yet a verified count of 124 evolutionary families. The family count remains **UNKNOWN** until the lineage crosswalk is completed.

The AniimoVerse dedicated Skills page separately lists **355 skill definitions** (282 Combat, 53 Ultimate and 20 Innate) over five pages. Its Aniilog's 605 counter has no explained denominator in the visible page. Do not infer that 605 is the number of unique definitions or learner associations.

No source total below is treated as an official universal game total. Preserve each source's date, record type and inclusion rules.

## Source snapshot register

| Source | Snapshot / recheck | Reported scope | Current disposition |
|---|---|---|---|
| AniimoVerse Aniilog | Current crawl 2026-12-02 | 124 Aniimo entries; 277 forms; 9 elements; 605 skills header counter | OBSERVED page counters. 124 is an entry count, not a verified family count. 605 denominator UNKNOWN. |
| AniimoVerse dedicated Skills | Checked 2026-12-02 | 355 definitions over 5 pages: 282 Combat, 53 Ultimate, 20 Innate | OBSERVED dedicated definition catalogue; use as the 355-row ingestion baseline, not as an official universal total. |
| AniimoVerse dedicated Traits | Checked 2026-12-02 | 72 definitions: 44 shared, 28 exclusive | OBSERVED dedicated trait catalogue; row-level ingestion remains open. |
| AniimoVerse Game Data landing page | Rechecked 2026-08-26 | 124 Aniimo; 355 skills; 5,554 items; 72 traits | Older provider snapshot; same 355 skill headline as dedicated Skills page. |
| Aniimo Play Aniidex | Updated 2026-11-02 | 124 numbered entries +141 alternate forms =265 indexed entries | Source-specific inclusion model; row-level crosswalk pending. |
| Cozy Game Guides | Updated 2026-10-30 | 118 base Aniimo; 252 forms (104 regional +30 Prismana) | Earlier snapshot; retain as historical comparison. |
| Aniimo Database | Verified 2026-09-16 | 86 base entries; 120 alternate forms; 1,092 skills (source-reported) | Historical limited snapshot; skill denominator and coverage need verification. |
| Aniimo.run | Current indexed page; stored snapshot | 98 base; 235 all-form records; 277 unique skill names; 56 traits | Stored reference snapshot; page states counts are not live availability counts. |
| Aniimo Index | Current indexed page; date not stated | 227 Aniimo; 338 skills; 2,543 items | Broad index count; inclusion scope and snapshot date unresolved. |
| Beskor | Current crawl 2026-12-02 | 122 Aniimo; 4,664 items; 1,727 quests; 206 talents | Secondary database count; inclusion rules not stated in landing summary. |

## Why source totals differ

Test these explanations against row identities; do not assume them:
- Different snapshot dates and patch/build coverage.
- Numbered entry versus evolutionary family versus form record.
- Evolution stages counted separately in one dataset and grouped as a family in another.
- Regional, Prismana, Sparkling, Shadow/Umbral, Alpha/Omega, combat, boss, special and temporary forms included differently.
- Unreleased, inaccessible, historical, placeholder or client-file records included differently.
- Skills counted as unique definitions, learner associations, form variants, innate skills, Ultimate skills, passive traits or duplicate aliases.
- Different source data import methods and source-native identifiers.

## Canonical counting rules

Maintain these as separate totals:
1. Source-listed Aniimo entries.
2. Verified evolutionary families/lineages.
3. Form records, separated by form class.
4. Mutable states that are not independently indexed forms.
5. Unique skill definitions by class.
6. Per-form skill learner associations.
7. Skill variants and overrides.
8. Trait definitions.
9. Per-form trait associations.
10. Unreleased/client-file discoveries.

Never add these categories into one headline total unless a source explicitly defines that aggregate.

## Canonical record model

- **Entry record:** source-native ID/namespace, exact source label, source group, stage/role labels, source URL/date and evidence class.
- **Family record:** project family key, evidenced lineage members, branching and source evidence.
- **Form record:** form key, parent family key, form class, region, element(s), stats, skills, traits, habitat, acquisition, availability and build.
- **State record:** mutable state, trigger/requirements, affected attributes and relation to form record.
- **Skill definition:** unique skill key and exact effect/parameter record.
- **Learner association:** form key + skill key, stored separately from skill definitions.

The 124-entry AniimoVerse source transcription is in [Aniilog Numbered-Entry Register](species-forms/numbered-entry-register.md). Family keys are intentionally unresolved there.

## Cross-foundation links

- Combat damage, role and matchup interpretation: [Combat → Elemental Matchup Matrix](../combat/elemental-matchup-matrix.md).
- Homeland work abilities: Homeland workforce and facility records; do not duplicate those records here.
- Mobility, traversal and capture: Acquisition & Cross-Foundation Links subpage.
- Held Items: Items & Economy → Held Items; no species catalogue duplication.

## Outstanding reconciliation work

- Match all source-native roster entries by ID, namespace and exact label.
- Build the evolutionary family/lineage crosswalk; determine which source entries are stages of the same lineage.
- Match all 277 AniimoVerse form records against Aniimo Play's 141 alternate records and the historical 252/235 scopes.
- Classify released, regional, Prismana, special/combat/boss, mutable state, unreleased portrait-only and historical records.
- The 355 skill definitions and 72 trait definitions have been transcribed into structured source-list datasets; remaining work is to complete descriptions/mechanics and build evidence-backed form-to-skill and form-to-trait associations.
- Determine the 605 Aniilog counter's meaning from a documented schema or row-level export.
- Reconcile trait classifications and per-form trait associations; the 72 source-list definitions are already transcribed.
- Verify current availability and patch-sensitive values in the current client.

## Sources

- [Form Source Snapshot & Count Matrix — 2026-12-02](species-forms/form-source-snapshot-count-matrix-2026-12-02.md) — preserves source-specific roster/form totals, taxonomy scopes and unresolved count differences.

- [AniimoVerse Aniilog](https://www.aniimoverse.com/aniilog) — current 124 /277 /9 /605 page counters.
- [AniimoVerse Game Data](https://www.aniimoverse.com/database) — 124 /355 /5,554; 72 traits; rechecked 2026-08-26.
- [AniimoVerse Skills](https://www.aniimoverse.com/skills) — 355 dedicated definitions; five pages.
- [AniimoVerse Traits](https://www.aniimoverse.com/traits) — 72 definitions; 44 shared /28 exclusive.
- [AniimoVerse About](https://www.aniimoverse.com/about) — source provenance and independent fan-project status.
- [Aniimo Play Aniidex](https://aniimoplay.com/aniidex) — 124 numbered +141 alternate entries; updated 2026-11-02.
- [Cozy Game Guides Aniilog](https://cozygameguides.com/aniimo/aniilog/) — 118 /252; updated 2026-10-30.
- [Aniimo.run](https://aniimo.run/aniimo) — 98 /235 stored reference snapshot.
- [Aniimo Database](https://aniimodatabase.com/) — 86 /120 historical snapshot, verified 2026-09-16.
- [Beskor Aniilog](https://www.aniimo.gg/aniilog/) — current secondary database index.

**Completion rule:** Do not mark the census complete until row-level identities, lineage links, form classes and source-specific counting rules have been reconciled.