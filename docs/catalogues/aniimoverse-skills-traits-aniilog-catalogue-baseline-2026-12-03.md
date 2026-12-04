# AniimoVerse Skills, Traits and Aniilog Catalogue Baseline — 2026-12-03

## Purpose

Record the visible catalogue scope and source-native counters for the AniimoVerse Skills, Traits and Aniilog pages. This is an inventory baseline, not a transcription of every record and not proof of live-client verification.

## Source-native catalogue counts

| Dataset | Visible count | Subdivision / related counter | Scope note |
|---|---:|---|---|
| Aniimo Skills | 355 skill records | 282 Combat, 53 Ultimate, 20 Innate | The category counts sum to 355. The page is paginated (72 records per page; five pages). |
| Aniimo Traits | 72 trait records | 44 shared, 28 exclusive | The shared/exclusive counts sum to 72. |
| Aniilog | 124 Aniimo | 277 forms, 9 elements, 605 skills | 605 is the Aniilog page's related skill counter; do not treat it as 605 unique skill definitions. |

## Source and evidence classification

- Skills: https://www.aniimoverse.com/skills
- Traits: https://www.aniimoverse.com/traits
- Aniilog: https://www.aniimoverse.com/aniilog
- AniimoVerse describes its data as compiled from the Aniimo wiki's dex entries / game data and says it uses game data, the official index and public datamines. This remains a secondary compiled source, not a direct live-client capture.
- The public page counters and visible entries are directly observable on the cited pages; individual mechanics and values still require record-level checking and, where possible, client verification.

## Important scope distinctions

1. **Unique skill definitions vs Aniilog skill references:** the Skills page lists 355 definitions (282 Combat + 53 Ultimate + 20 Innate). The Aniilog page separately displays 605 skills as a related counter. These are different measures and must not be added or substituted for one another.
2. **Aniilog forms vs other catalogue totals:** the current Aniilog page reports 277 forms. This is not directly interchangeable with AniimoGuide's 265 entries, its 261 collection slots, or the 261 Homeland species-form profiles in the existing project census. Preserve each source's native terminology and count until a row-level crosswalk establishes equivalence.
3. **Trait distribution:** 44 shared + 28 exclusive = 72. This is a source-level split; the actual trait-to-Aniimo mapping still needs extraction and deduplication.
4. **No automatic canonical promotion:** these counts are source baselines only. They do not independently establish that every listed record is current, correctly localized, or client-verified.

## Research status

- [x] Capture the Skills page total and category split.
- [x] Capture the Traits page total and shared/exclusive split.
- [x] Capture the Aniilog total and its forms/elements/skills counters.
- [x] Record source methodology and avoid conflating counters.
- [ ] Extract all 355 skill definitions, descriptions, scaling fields and Aniimo mappings.
- [ ] Extract all 72 traits, full effects and Aniimo mappings.
- [ ] Crosswalk the 277 Aniilog forms against AniimoGuide's entries and the existing Homeland species-form census.
- [ ] Identify records changed by the current live build and verify a representative sample in-client.
- [ ] Add source-page fingerprints to the monitor baseline when the rotating monitor reaches the Skills and Traits URLs.

## Research priority

Build normalized tables with separate entities and relations:
- `skills`: stable source ID, source name, category, description, damage type, element, scaling, source URL, verification status.
- `traits`: stable source ID, name, shared/exclusive classification, full effect, source URL, verification status.
- `aniimo_skill_map`: Aniimo/form ID, skill ID, learn/equip context, source evidence.
- `aniimo_trait_map`: Aniimo/form ID, trait ID, source evidence.
- `forms`: species ID, source-native form label, region/weather/condition, Aniilog presence, AniimoGuide presence, client status.

Do not infer missing IDs or mappings from display order. Keep unresolved joins in an explicit discrepancy table.
