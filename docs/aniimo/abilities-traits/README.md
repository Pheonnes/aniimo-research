# Abilities, Skills & Traits

**Parent:** Aniimo Encyclopedia  
**Status:** DOCUMENTATION IN PROGRESS

## Read this first\n\nFollow the [Aniimo Identity & Capability Data Model](../identity-domain-model.md) for stable IDs, relationship ownership and evidence rules. This page separates reusable definitions from form-level associations; it is not a consolidated list of every skill use or ability assignment.\n\n## Separate catalogues
1. Combat skill definitions
2. Innate / field skill definitions
3. Aniimo-to-skill learning associations
4. Passive trait definitions
5. Aniimo-to-trait associations
6. Form-specific skill and trait overrides
7. Home Abilities and levels (cross-link to Homeland workforce)
8. Mobility / exploration abilities (cross-link to Capture & Collection and Game & World)

## Definition catalogues and relationship data\n\n### Skill definitions
- [Skill Definition Catalogue — Schema & Source Ledger](skill-definition-catalogue-schema.md) — source-list transcription and schema documentation.\n- [Structured skill definitions](../../../data/aniimo/skills/skill-definitions-355.json) — 355 source-list records; definitions only, not learner associations.\n- [Structured trait definitions](../../../data/aniimo/traits/trait-definitions-72.json) — 72 source-list records; definitions only, not form associations.\n- [Form–skill–trait identity crosswalk](../../../data/aniimo/forms/form-skill-trait-identity-crosswalk.json) — derived ID links from the captured form-detail sample; use source detail captures as evidence.

## Source counts and limitations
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


## Official Wiki direct base-form capture — entries 041–050 — 2026-12-03

- Captured Official Wiki Basic Form pages 041–050: Ignitis, Bonesky, Fenrier, Glynsera, Bolty, Blazen, Squarrel, Squashel, Susuta and Popota. Ten records contain 35 named-skill rows, 10 traits and 20 visible Resonance Training rows. All ten six-stat sums recompute exactly to displayed Attributes totals.
- Eight records link to exact Basic Form IDs in the 225-row multi-form subset; Squarrel and Squashel are outside that multi-form subset.
- Paired AniimoVerse comparison: 10/10 identity, element, role and trait agreement; 9/10 base ATK agreement. Blazen differs: Official Wiki ATK 90 vs AniimoVerse Base Magic Attack 100. All 35 named skill descriptions match after normalization. 31 direct power and 31 directly comparable EP-cost values match; four each are not directly comparable.
- Structured data: [Official Wiki details 041–050](../../../data/aniimo/forms/official-wiki-base-form-details-041-050.json); [cross-source audit 041–050](../../../data/aniimo/forms/cross-source-audit-official-wiki-vs-aniimoverse-041-050.json).
- The Blazen discrepancy remains unresolved. No live-client verification claimed.


## Form-to-skill and trait identity links

The [form–skill–trait identity crosswalk](../../../data/aniimo/forms/form-skill-trait-identity-crosswalk.json) links 50 Official Wiki form-detail records to canonical IDs:
- 39 detail records have a `related_form_id` in the 225-form catalogue.
- 11 are explicitly marked OUTSIDE_225_SUBSET and retain null form IDs.
- 253 skill references resolve to the 355-record skill catalogue.
- 50 trait references resolve to the 72-record trait catalogue.

The crosswalk stores IDs and relationship context; the source detail captures remain the evidence for the observed form-page associations. Skill and trait definitions are not duplicated into each form record.
