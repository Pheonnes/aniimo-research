# AniimoVerse Skills, Traits and Aniilog — Fresh Source Checkpoint (2026-12-03)

## Purpose

Record a fresh check of the public AniimoVerse catalogue counters and reconcile them with the structured catalogues already present in this repository. This is a source-counter verification checkpoint, not a duplicate transcription project.

## Current visible source counters

| Dataset | Current page count | Source-native split / related counter |
|---|---:|---|
| Skills | 355 | 282 Combat, 53 Ultimate, 20 Innate |
| Traits | 72 | 44 shared, 28 exclusive |
| Aniilog | 124 Aniimo | 277 forms, 9 elements, 605 related skill references |

The visible counters are internally additive where applicable: 282 + 53 + 20 = 355; 44 + 28 = 72.

## Existing canonical structured records — already ingested

This research is not new ingestion. The repository already contains:

- [355 skill source-list records](../../data/aniimo/skills/skill-definitions-355.json)
- [72 trait source-list records](../../data/aniimo/traits/trait-definitions-72.json)
- [Skill source-record schema](../../data/aniimo/schemas/skill-definition-source-record.schema.json)
- [Trait source-record schema](../../data/aniimo/schemas/trait-definition-source-record.schema.json)
- [Master Research Register skill/trait ingestion checkpoint](../governance/master-research-register.md)

The existing skill catalogue preserves 355 unique name keys and source learner counts. It records 273/355 descriptions as visibly truncated and 82/355 as displayed without truncation. The existing trait catalogue preserves all 72 source-list entries. Both catalogues are classified as secondary-source transcriptions and NOT_INDEPENDENTLY_VERIFIED.

## Source links and methodology

- Skills: https://www.aniimoverse.com/skills
- Traits: https://www.aniimoverse.com/traits
- Aniilog: https://www.aniimoverse.com/aniilog
- AniimoVerse describes the catalogues as compiled from the Aniimo wiki's dex entries / game data, and its About page describes a mixture of game data, the official index and public datamines. These are compiled secondary datasets, not direct live-client captures.

## Counter interpretation — preserve distinctions

1. **355 definitions vs 605 Aniilog skill references:** 355 is the number of skill records on the dedicated Skills page. The Aniilog's 605 counter is a separate related-reference count. Do not treat 605 as 605 unique skill definitions.
2. **277 Aniilog forms vs other totals:** 277 is the current Aniilog page's form counter. It is not interchangeable with AniimoGuide's 265 entries, AniimoPlay's 261 tracker slots, or the project's 261 Homeland species-form profiles. Their scope and key rules differ; a row-level join is required.
3. **Shared/exclusive trait split:** the page reports 44 shared and 28 exclusive, but the existing trait JSON does not yet assign those classifications to individual trait records or link every trait to exact Aniimo/form records.
4. **Evidence boundary:** page counters and list entries are observable source content. They do not establish that each effect, learner association, form label or mechanic matches the current game client.

## Remaining work — next non-redundant steps

- [x] Verify current Skills, Traits and Aniilog page counters against the existing structured source-list catalogues.
- [x] Confirm the existing project already contains all 355 skill list rows and 72 trait list rows; do not repeat extraction.
- [ ] Capture skill detail pages to recover full descriptions, damage type, element, power, EP cost, cooldown and exact learner names.
- [ ] Capture trait detail pages to recover full effects and exact users; assign the 44/28 shared/exclusive labels at record level.
- [ ] Build skill-to-Aniimo and trait-to-form relation tables using exact source IDs, not display order.
- [ ] Crosswalk Aniilog's 277 forms against AniimoGuide's entries and the existing 261 Homeland profile census; retain unresolved joins.
- [ ] Verify representative details against the current playable client where practical.

## Normalized target model

Keep definitions and associations separate:

- `skills`: stable source ID, source name, category, full effect, damage type, element, scaling, source URL, verification status.
- `traits`: stable source ID, name, shared/exclusive classification, full effect, source URL, verification status.
- `aniimo_skill_map`: Aniimo/form ID, skill ID, learn/equip context, source evidence.
- `aniimo_trait_map`: Aniimo/form ID, trait ID, source evidence.
- `forms`: species ID, source-native form label, region/weather/condition, Aniilog presence, AniimoGuide presence, client status.

Do not infer missing IDs or mappings from display order. Keep unresolved joins in an explicit discrepancy table.
