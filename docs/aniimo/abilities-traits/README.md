# Abilities, Skills & Traits

**Parent:** Aniimo Encyclopedia  
**Status:** DOCUMENTATION IN PROGRESS

## Separate catalogues
1. Combat skill definitions
2. Innate / field skill definitions
3. Aniimo-to-skill learning associations
4. Passive trait definitions
5. Aniimo-to-trait associations
6. Form-specific skill and trait overrides
7. Home Abilities and levels (cross-link to Homeland workforce)
8. Mobility / exploration abilities (cross-link to Capture & Collection and Game & World)

## Canonical skill-definition register
- [Skill Definition Catalogue — Schema & Source Ledger](skill-definition-catalogue-schema.md) — 355 dedicated catalogue records across five pages; row-level ingestion currently 0/355.

## Count reconciliation
AniimoVerse's dedicated Skills page lists 355 records: 282 Combat, 53 Ultimate and 20 Innate. The Aniilog page separately displays a 605 skills header counter without exposing its denominator. The Game Data landing page also lists 355 skills and is marked rechecked 26 Aug 2026. Treat 355 as the dedicated definition-catalogue ingestion baseline, not an official universal total. The meaning of 605 remains UNKNOWN; do not assume it counts learner associations.

AniimoVerse's Traits page lists 72 definitions, 44 shared and 28 exclusive. These are provider-published catalogue counts, not an independently completed census.

## Required skill fields
Stable source ID, exact name, skill class, element, might/power, cooldown, EP cost, targeting/range, scaling, effect text, duration, stack rules, status interactions, learners, form-specific variation, source/build and verification class.

## Required trait fields
Stable source ID, exact name, exact effect, trigger, scope, stacking, affected stats, associated families/forms, exclusivity status, source/build and verification class.

## Acceptance gate
Do not treat a learner association as a new skill definition. Do not add skill definitions, per-form associations, passive traits and skill variants into one total.


## Official Wiki detail samples — 2026-12-03
Five form-context pages were transcribed for skill definitions/learner-context review, traits, mobility/Home abilities and visible Resonance Training rows. The sample contains 29 listed skill rows across five pages (including ATK entries), five traits, and form-page mobility/Home-ability observations. This is a sample, not the 355-definition or 72-trait catalogue. See [official Wiki detail samples](../../../data/aniimo/forms/official-wiki-detail-samples-2026-12-03.json).


## Skill and trait source-list ingestion checkpoint — 2026-12-03

- Transcribed all five AniimoVerse Skills list pages into [skill-definitions-355.json](../../../data/aniimo/skills/skill-definitions-355.json): 355 unique skill-name keys, split 282 Combat, 53 Ultimate and 20 Innate. The source list reports learner counts but does not expose learner names or detailed power/cost/cooldown fields.
- 273/355 skill descriptions are visibly truncated with ellipses; those excerpts are marked TRUNCATED and must not be treated as full effect definitions. Remaining 82 are preserved AS_DISPLAYED, not independently validated.
- Transcribed all 72 AniimoVerse trait list entries into [trait-definitions-72.json](../../../data/aniimo/traits/trait-definitions-72.json): 72 unique trait-name keys. The page reports 44 shared and 28 exclusive; per-trait classification and learner associations remain unassigned pending detail-page capture.
- Both catalogues preserve source page URLs and use NOT_INDEPENDENTLY_VERIFIED status. Skill definitions remain separate from skill-to-Aniimo learner associations; trait definitions remain separate from trait-to-form associations.
- Added record schemas: [skill source-record schema](../../../data/aniimo/schemas/skill-definition-source-record.schema.json) and [trait source-record schema](../../../data/aniimo/schemas/trait-definition-source-record.schema.json).
- Next gate: collect detail pages to recover complete effect text, element/type, power, EP cost, cooldown and exact learner names; reconcile source counters and trait shared/exclusive membership.
