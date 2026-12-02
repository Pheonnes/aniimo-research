# Aniimo Species & Form Record Model

**Status:** Foundation created; detailed population in progress  
**Snapshot:** 2026-12-02  
**Priority:** Complete this roster/form/stat/Aniilog foundation before resuming Homeland staffing optimization.

## Notion navigation

The human-readable directory is [Aniimo Species Directory — Individual Expandable Records](https://app.notion.com/p/42a201aef33581f1ac3bdf3c0763dfb6). It contains 124 child pages, one for each row in the 2026-12-02 Aniilog roster snapshot. Each page uses expandable sections for:
- Identity and classification
- Forms and variants
- Typing and elemental matchups
- Base stats and growth
- Skills, traits, passives and mobility
- Aniilog entry and research progression
- Habitats, spawning and acquisition
- Evolution and progression
- Evidence, conflicts and version history

The directory is a navigation layer, not a claim that all 124 pages are complete. Two detailed records currently exist: Coraliz and Emberpup.

## Structured datasets

- `data/aniilog-species-index.json`: the 124 source rows.
- `data/aniimo-species-master.json`: identity-first roster index with unique IDs scoped by original roster section.
- `data/aniimo-form-index.json`: source-specific morphology counts, modifier taxonomy, known form-name conflicts and unreleased asset boundary.
- `data/aniimo-detail-records.json`: detailed record payloads for researched Aniimo.
- `schemas/aniimo-species-master.schema.json`: schema for master records.

## Identity rules

1. The 124 Aniilog rows are not assumed to be 124 base species. The roster contains 86 numbered Idyll entries, 29 Whisperwake entries and 9 special/additional entries.
2. Section-local numbers can repeat; record IDs therefore include a scope prefix.
3. Lumin, Gamma and Nova are evolution-stage labels, not rarity labels. Record the actual Aniimo identity and evolution relationship independently.
4. Basic, regional, Prismana, combat/boss and special forms are explicit form records only where sources establish the parent relationship.
5. Sparkling, Umbral, Shiny/Demonic encounter states and Potential grades are modifiers/individual states, not new species by default.
6. Do not propagate base-form elements, stats, skills, habitat or acquisition rules to variants without evidence.
7. Base stats, observed level projections, Potential, Capability Awakening, gear and buffs remain separate data fields.
8. Store combat, innate and ultimate skills separately, with Might, EP cost, Ultimate cost, Break, cooldown, scaling and descriptions.
9. Aniilog research points, field notes and unlock thresholds must be source-backed; empty means unknown, not zero.
10. Habitat records distinguish region, sub-area, weather, time, special state, map marker, spawn point and encounter count.

## Current count conflicts

- AniimoVerse Aniilog: 124 roster entries, 277 headline forms, 141 morphology variants across 20 categories, 9 elements and 605 skills.
- Aniimoplay Aniidex (2026-11-02): 124 numbered entries, 141 variants and 265 expanded entries; it also displays 261 and 126 collection counters with different scopes.
- AniimoVerse separate game-data landing page: 124 Aniimo and 355 skills in its 2026-08-26 snapshot.
- These counters are preserved by source and definition; do not add them or force a single canonical form/skill total.

## Current detailed pilots

### Emberpup
- Fire; Lumin; DPS.
- Base stats: HP 67, ATK 90, P.DEF 60, REGEN 68, M.DEF 57, BREAK 40 (Aniimoplay's official Aniilog/game-file transcription, partially verified).
- Level-60 projection is stored separately.
- Form-name conflict: AniimoVerse calls the third form Timberline; Aniimoplay calls it Mountain Woods. Preserve both labels until current-client verification.
- Habitat counts conflict: AniimoVerse 237 vs Aniimoplay 300 spawn points across five regions; these are not assumed to count the same unit.

### Coraliz
- Earth/Water; Nova; REGEN.
- No verified base-stat block yet. Level-60 projection is stored as an observed snapshot, not base stats.
- Basic Form and Rainfall Form; Rainfall is Earth.
- Reefish evolution requires level 57 and Loam Stone or Flux Crystal substitution; Rainfall also requires rainy weather. Source status remains partial.

## Research sequence

1. Reconcile the 124 roster identities with Aniimoplay and other catalogues; distinguish base species, evolution stages, forms and special entries.
2. Reconcile every form name, element, stage, acquisition route and availability.
3. Extract all six base stats and keep growth/projections separate.
4. Extract skill sets, traits, passives and mobility per form.
5. Extract Aniilog field notes, research topics, thresholds and rewards.
6. Build evolution families and habitat/acquisition tables with precise environmental conditions.
7. Validate schema and source diffs; update Notion subpages with evidence and unresolved conflicts.
8. Only after this foundation is materially complete, resume Homeland staffing and optimization.

## Sources

- [AniimoVerse Aniilog](https://www.aniimoverse.com/aniilog)
- [Aniimoplay Aniidex](https://aniimoplay.com/aniidex)
- [Official Aniilog guide](https://www.aniimo.gg/guide/aniilog/)
- [AniimoVerse game data](https://www.aniimoverse.com/database)
- [AniimoDex form guide](https://aniimodex.com/en/guide/aniimo-forms-explained/)
