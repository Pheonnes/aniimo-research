# Aniimo Form Records — Data Schema & Reconciliation

**Parent:** Aniimo Encyclopedia → Species & Forms  
**Status:** DOCUMENTATION IN PROGRESS  
**Reviewed:** 2026-12-04

## Read this first

The [Aniimo Identity & Capability Data Model](identity-domain-model.md) is the governing definition of source entries, families, forms, stages, mutable states and linked capabilities. This page specifies the form-record field contract; it does not define a second identity taxonomy.

## Identity model

- **Source entry:** one source-native Aniilog/list entry, identified by its exact number or ID namespace and canonical label.
- **Evolution family:** a linked lineage and branching evolution requirements. Lumin, Gamma and Nova are stage labels; they are not automatically separate evolutionary families.
- **Form record:** an exact named or source-indexed form, classified as basic, regional, Prismana, special/combat/boss, or another explicitly evidenced category.
- **Individual state:** Potential, Sparkling, Umbral and other mutable states are not new species by default; record separately unless a source indexes them as forms.
- **Unreleased/client-file portrait:** separate discovery record. Do not invent stats, skills, spawn data, release or availability.
- **Learner association:** a form-to-skill link, not a separate skill definition.

## Required source-entry fields

Source-native ID and namespace, exact source label, source group, source stage/role labels, aliases, source URL, snapshot date, relevant game build, evidence class, and unresolved questions.

## Required evolutionary family fields

Project family key, family display label, lineage members, stage order, branching relationships, source-native IDs, exact evidence for each edge, confidence/evidence class, and conflicts.

Do not assign family membership from visual similarity, name similarity or assumed evolution stage alone.

## Required form fields

Keep source-native values and normalized values separately addressable. Each field should carry field-level provenance where sources can disagree; a record-level source URL alone is insufficient for mixed-source forms.

Form key, parent family key, exact form label, form classification, region/environment, elements, stats, combat skills, traits/passive changes, Home Abilities and levels, mobility abilities, habitat/spawn conditions, acquisition method, availability window, source/build, last checked and confidence.

## Required state fields

State key, parent entry/form key, state label, trigger/requirement, effects on stats/skills/traits/appearance, duration or persistence, source/build and evidence class.

## Source hierarchy

1. Current in-game Aniilog and direct client observation.
2. Official publisher patch notes and official index/wiki where available.
3. Public game-data extracts with explicit build/version.
4. Community databases with source date and documented method.
5. Community discussion as a lead, not confirmation.
6. Datamined portraits/configuration as file-derived observations, not proof of release or availability.

## Count reconciliation snapshot — 2026-12-02

- AniimoVerse Aniilog: 124 source-listed entries, 277 forms, 9 elements and 605 skills header counter. The 124 is not a verified family count; 605 counter semantics are UNKNOWN.
- AniimoVerse dedicated Skills page: 355 definitions (282 Combat, 53 Ultimate, 20 Innate).
- AniimoVerse dedicated Traits page: 72 definitions (44 shared, 28 exclusive).
- Aniimo Play Aniidex (2 Nov 2026): 124 numbered entries +141 alternate forms =265 indexed entries.
- Cozy Game Guides (30 Oct 2026): 118 base entries /252 forms.
- Aniimo.run: 98 base /235 all-form stored records.

Do not force these source-specific totals to match. Compare row identities, inclusion rules and source versions.

## Update routing

A patch affecting one form updates that form and linked family/entry indexes only. Stats and skill changes route to Combat and build records. Home Ability changes route to Homeland workforce and facility records. Habitat/spawn changes route to maps and acquisition guides. Preserve previous values and source version.

## Sources

- https://www.aniimoverse.com/aniilog
- https://www.aniimoverse.com/database
- https://www.aniimoverse.com/skills
- https://www.aniimoverse.com/traits
- https://aniimoplay.com/aniidex
- https://cozygameguides.com/aniimo/aniilog/
- https://aniimo.run/aniimo
- https://www.aniimo.gg/guide/aniilog/

**Acceptance:** Every form and source-entry row must preserve source identity and be linked to a family only when lineage evidence supports that relationship.