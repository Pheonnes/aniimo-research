# Attributes & Elemental Type Taxonomy

**Parent:** Aniimo Encyclopedia  
**Status:** DOCUMENTATION IN PROGRESS

## Scope
Element identity, single/dual typing, base stat schema, combat role labels and form-specific attribute differences.

## Catalogues
- Element catalogue — 9 indexed elements: Fire, Water, Grass, Lightning, Ice, Earth, Wind, Light and Dark.
- Type matchup matrix — canonical record linked from [Combat → Elemental Matchup Matrix](../../combat/elemental-matchup-matrix.md); combat multiplier interpretation belongs to Combat.
- Base stat catalogue — NOT STARTED; requires per-species and per-form source-row ingestion.
- Role taxonomy — DPS, Heal, Support, BREAK and REGEN; labels are classifications, not rankings.
- Dual-type form register — NOT STARTED; record both types at form level.

## Evidence boundary
AniimoVerse's type chart reports 81 attacker/defender pairs, ×1.6 super-effective, ×1.0 neutral and ×0.625 resisted, with no immunities. It also reports 17 dual-type Aniimo and multiplicative combination of both matchups. These are community-source transcriptions, not fresh client damage tests. See the existing combat matrix for detailed evidence.

## Acceptance gate
Do not assign a base species' typing or stats to every alternate form by inheritance. Preserve per-form values and identify missing fields explicitly.


## Official Wiki detail samples — 2026-12-03
Five form-context pages now provide directly observed official-Wiki six-stat blocks and element/role labels: Somniwing Prismana, Blazen Prismana, Grizbo Prismana, Pawney Basic and Fenmane Prismana. These are page-context observations, not a completed full-roster stat catalogue. Preserve the exact source page and form context; do not assume stats inherit across forms. See [structured detail samples](../../../data/aniimo/forms/official-wiki-detail-samples-2026-12-03.json).
