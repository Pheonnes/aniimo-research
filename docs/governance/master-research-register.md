# Master Research Register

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


## Official index and source-census reconciliation checkpoint — 2026-12-03

- The Official Aniimo Wiki index was transcribed as 130 rendered number/name rows, 120 unique display names and 91 distinct source numbers. Thirty-three source-number groups repeat and ten display names repeat. The extracted index exposes no explicit region/namespace column; do not treat 130 as 130 unique species or use number alone as a key.
- AniimoPlay Aniidex reports a 265-entry headline (124 numbered + 141 alternate forms) while its visible tracker counter is 261. The four-entry gap is unresolved. Its page identifies game build 1.1.3846247 for some game-data-derived values.
- AniimoVerse Aniilog reports 124 Aniimo and 277 forms. Its separate Additional Release Discoveries section displays four matching records, but the extracted page does not establish whether those are included in the 277 headline.
- These counts represent different index, tracker, numbered-entry and form scopes. No subtraction-based reconciliation is accepted. The canonical source-row captures are [official-wiki-index-entries-2026-12-03.json](../../../data/aniimo/roster/official-wiki-index-entries-2026-12-03.json) and [source-census-reconciliation-2026-12-03.json](../../../data/aniimo/roster/source-census-reconciliation-2026-12-03.json), with [index-entry schema](../../../data/aniimo/schemas/official-wiki-index-entry.schema.json).
- Next: map all 130 official index rows to source-native roster namespaces, identify the four AniimoPlay tracker omissions, identify the four AniimoVerse additional discoveries and their overlap, and row-join the 225 multi-form subset against the 141 alternate-form list.


## AniimoPlay live Aniidex browser audit — 2026-12-03

A live browser audit observed the page headline of 265 entries, the 0/261 tracker denominator, and a rendered grid counter of 126/126 after filters were reset. The browser report marked 118 of the 126 visible rows as included in the 261 tracker and eight as outside it. It proposed Lunara, Fennelun, Helion and Soleon as a possible four-entry explanation, but this conflicts with the same report's eight outside-tracker labels and the incomplete 126-row grid. **The four missing records remain UNKNOWN / UNRESOLVED.** See [AniimoPlay Live Browser Audit](aniimoplay-aniidex-live-browser-audit-2026-12-03.md) and the updated [source census JSON](../../../data/aniimo/roster/source-census-reconciliation-2026-12-03.json). Do not promote the four-name hypothesis into canonical records.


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


## Paired source audit summary — Official Wiki and AniimoVerse entries 001–040 — 2026-12-03

Forty Official Wiki page records are now captured and paired with AniimoVerse pages (39 Basic Form pages plus Somniwing Prismana Form 030). Aggregate structured coverage: 168 named-skill rows, 208 skill rows including ATK basic attacks, 40 traits, 80 visible Resonance Training rows; 31 exact links to the 225-row multi-form subset and nine records outside that subset. Cross-source agreement: 40/40 identities, 38/40 element sets, 40/40 roles, 39/40 base ATK values, 40/40 stat-sum calculations and 40/40 trait names. 163/168 skill descriptions match after normalization. Five open conflict groups are preserved: Tornado, Verdant Beam, Arc Strike, Rock/Earth element terminology, and Hexxin ATK. See [aggregate audit JSON](../../../data/aniimo/forms/cross-source-audit-summary-001-040.json) and [aggregate report](../species-forms/cross-source-audit-summary-001-040.md).


## Official Wiki direct base-form capture — entries 041–050 — 2026-12-03

- Captured Official Wiki Basic Form pages 041–050: Ignitis, Bonesky, Fenrier, Glynsera, Bolty, Blazen, Squarrel, Squashel, Susuta and Popota. Ten records contain 35 named-skill rows, 10 traits and 20 visible Resonance Training rows. All ten six-stat sums recompute exactly to displayed Attributes totals.
- Eight records link to exact Basic Form IDs in the 225-row multi-form subset; Squarrel and Squashel are outside that multi-form subset.
- Paired AniimoVerse comparison: 10/10 identity, element, role and trait agreement; 9/10 base ATK agreement. Blazen differs: Official Wiki ATK 90 vs AniimoVerse Base Magic Attack 100. All 35 named skill descriptions match after normalization. 31 direct power and 31 directly comparable EP-cost values match; four each are not directly comparable.
- Structured data: [Official Wiki details 041–050](../../../data/aniimo/forms/official-wiki-base-form-details-041-050.json); [cross-source audit 041–050](../../../data/aniimo/forms/cross-source-audit-official-wiki-vs-aniimoverse-041-050.json).
- The Blazen discrepancy remains unresolved. No live-client verification claimed.


## Paired source audit summary — Official Wiki and AniimoVerse entries 001–050 — 2026-12-03

Fifty Official Wiki page records are captured and paired with AniimoVerse pages: 49 Basic Form pages plus Somniwing Prismana Form 030. The structured foundation contains 203 named-skill rows, 253 skill rows including ATK basic attacks, 50 traits and 100 visible Resonance Training rows. Thirty-nine records link to the 225-row multi-form subset; eleven are outside that subset. Cross-source agreement: 50/50 identities, 48/50 element sets, 50/50 roles, 48/50 base ATK values, 50/50 stat-sum checks and 50/50 trait names. 198/203 skill descriptions match after normalization. Six unresolved conflict groups are preserved: Tornado, Verdant Beam, Arc Strike, Rock/Earth element terminology, Hexxin ATK and Blazen ATK. See [aggregate audit JSON](../../../data/aniimo/forms/cross-source-audit-summary-001-050.json) and [aggregate report](../species-forms/cross-source-audit-summary-001-050.md).


## Homeland work-ability catalogue and source reconciliation — 2026-12-03

- Captured all 13 AniimoVerse Homeland work-ability category pages and transcribed 585 species-form ability assignments into 13 structured JSON rosters plus a consolidated 585-row assignment catalogue. Deduplicating species + form yields 261 unique form profiles across 122 species names, exactly matching the AniimoVerse staffing guide's 261-profile headline. Aggregate level totals reconcile: Lv4 68, Lv3 265, Lv2 84, Lv1 168.
- Completed row-level cross-source joins for Artisanship (38/38 shared AniimoTools assignments), Fire (21/21), Leisure (32/32) and Perfumery (2/2). Nine category joins remain open: Dark, Earth, Grass, Hauling, Ice, Light, Lightning, Water and Wind.
- Species coverage comparison: 122 distinct species across AniimoVerse categories versus 96 in the older AniimoGuide roster; 92 shared, 30 AniimoVerse-only and four AniimoGuide-only. Treat as unresolved source-scope difference, not proof of new or deleted species.
- Artisanship and Ice toggles added no rows; Hauling was captured with the checkbox enabled at 108 rows, but a before/after comparison was not performed. Ten category filters remain untested.
- Artisanship label issue: Jabster Level 3 visibly reads “Rainfall Form”; its detail URL slug is “rainstorm-form”. Preserve visible label and record slug mismatch separately.
- Canonical catalogue: [Homeland work-abilities index](../../docs/homeland/work-abilities/README.md); [13-category census and reconciliation report](../../docs/homeland/work-abilities/category-census-and-source-reconciliation-2026-12-03.md); [structured data directory](../../data/homeland/work-abilities/).
- Verification boundary: secondary-source comparison only; no live-client verification claimed.


## Main Story reward row-sum checkpoint — 2026-12-03

- Transcribed and summed the 23 Main Story reward rows from AniimoGuide's current-build quest index (build 1.1.3846247; page updated 2026-12-01).
- Derived totals: 818,000 Credits; 27,800 Safaris; 142,227 Aniimo EXP; 30 Growth Flower; 160 Growth Fruit; 12 Irisalis Petals; 7 Echoes of the Sea; 40 Aniipod; 50 Aniipod Pro; 120 Aniipod Mega; 3 Tumblers; 300 Voxel Coin; 1 Irisalis Armlet.
- Independent AniimoVerse aggregate agrees on Credits, Safaris, Aniimo EXP, Irisalis Petals, Echoes of the Sea, Growth Fruit, Aniipod Mega and Aniipod Pro. The extra item totals are derived from AniimoGuide's individual rows.
- Data: [main-story-quest-rewards-23-2026-12-03.json](../../../data/progression/main-story-quest-rewards-23-2026-12-03.json). Narrative audit: [main-story-quest-reward-audit-2026-12-03.md](../progression/main-story-quest-reward-audit-2026-12-03.md).
- Evidence class: OBSERVED_SECONDARY_SOURCE_TRANSCRIPTION; no live-client reward-screen verification claimed. Keep reward totals separate from Growth Story and optional Journey rewards.


## Season 1 closure official-notice impact audit — 2026-12-03

- Completed a source-linked interpretation of all 25 Season 1 closure checklist items against the official December 3 notice. This resolves publisher-stated behavior, not canonical item IDs or live-client post-transition state.
- Europe ends December 9 at 23:00 UTC; Egg Heist settlement is 22:30 UTC. Americas/APAC use their published regional times.
- Important distinctions: Windchaser Stamps convert to Credits at 1:2000; Interlink unclaimed rewards are mailed while Holo-Battle Sim unclaimed rewards are lost; Prismatic Energy, uncaught spawned Prismana and Elite Training/Journey Journal progress carry over.
- Homeland seed/confection conversion rates, some mail expiry categories and final exchange details remain OPEN. All 25 checklist rows remain open for canonical joins/client verification.
- Audit: [Season 1 closure official-notice impact audit](../version-history/season-1-closure-official-notice-impact-audit-2026-12-03.md); [structured transition data](../../data/version-history/season-1-closure-impact-2026-12-03.json).
- Evidence: official primary notice https://www.aniimo.com/newslist/detail/100359.
