# Aniimo Form Records — Data Schema & Reconciliation

## Identity model
- Canonical roster row: source-specific Aniilog number/ID and canonical name.
- Evolution family: linked line and branching evolution requirements; Lumin, Gamma and Nova are stages, not automatically separate species.
- Form record: exact named form, classification (basic, regional, Prismana, special/combat/boss), region/habitat, elements, stats, skills, traits and availability/version.
- Individual state: Potential, Sparkling, Umbral and other mutable states are not new species by default; record separately unless indexed as forms.
- Unreleased/client-file portrait: separate unreleased record; do not invent stats, skills, spawn data or availability.

## Required canonical Aniimo fields
Aniilog ID, name, family, evolution stage, elements, combat role, base stats, skills, traits/passives, evolution prerequisites/materials, field notes/topics, habitats, spawn conditions, acquisition methods, exploration/mobility abilities, source version, last verified date, confidence and unresolved conflicts.

## Required form fields
Parent Aniimo ID, exact form label, form classification, region/environment, elements, stats, combat skills, traits/passive changes, Home Abilities and levels, mobility abilities, habitat/spawn conditions, availability window, source/build, last checked and confidence.

## Source hierarchy
1. Current in-game Aniilog and client observation.
2. Official patch notes and official wiki where available.
3. Public game-data extracts with explicit build/version.
4. Community databases with source date and documented method.
5. Community discussion as a lead, not confirmation.

## Update routing
A patch affecting one form updates that form and linked species/family indexes only. Stats/skills route to builds and team recommendations. Home Ability changes route to worker suitability and facility staffing. Habitat/spawn changes route to maps and acquisition guides. Preserve previous values and source version.

## Count reconciliation snapshot
- AniimoVerse: 124 numbered Aniimo, 277 forms, 9 elements, 605 skills.
- AniimoGuide Aniidex (2 Nov 2026): 124 numbered + 141 alternate forms = 265 entries.
- Cozy Game Guides (30 Oct 2026): 118 Aniimo / 252 forms.
- Beskor current crawl: 122 Aniimo.

These totals have different dates and inclusion rules for special, secret, regional, Prismana and combat forms. Do not force them to match; compare individual IDs and schema definitions.

## Sources
- https://www.aniimoverse.com/aniilog
- https://www.aniimoverse.com/database
- https://aniimoguide.com/aniidex
- https://cozygameguides.com/aniimo/aniilog/
- https://www.aniimo.gg/aniilog/
- https://www.aniimo.gg/guide/aniilog/
