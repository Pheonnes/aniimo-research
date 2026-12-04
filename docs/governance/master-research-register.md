[object Object]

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
