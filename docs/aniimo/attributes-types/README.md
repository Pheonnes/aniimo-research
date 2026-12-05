# Attributes & Elemental Type Taxonomy

**Parent:** Aniimo Encyclopedia  
**Status:** DOCUMENTATION IN PROGRESS

## Read this first

Follow the [Aniimo Identity & Capability Data Model](../identity-domain-model.md) for family/form identity and evidence rules. This domain owns form-scoped elements, stat blocks and role labels; combat matchup calculations remain in Combat.

## Scope
Element identity, single/dual typing, base stat schema, combat role labels and form-specific attribute differences.

## Catalogues
- Element catalogue — 9 indexed elements: Fire, Water, Grass, Lightning, Ice, Earth, Wind, Light and Dark.
- Type matchup matrix — canonical record linked from [Combat → Elemental Matchup Matrix](../../combat/elemental-matchup-matrix.md); combat multiplier interpretation belongs to Combat.
- Base stat catalogue — PARTIAL SOURCE CAPTURE; 50 Official Wiki form-page records are captured with six-stat blocks, but full-roster ingestion and cross-source reconciliation remain incomplete.
- Role taxonomy — DPS, Heal, Support, BREAK and REGEN; labels are classifications, not rankings.
- Dual-type form register — NOT STARTED; record both types at form level and retain source-native labels before normalization.

## Evidence boundary
AniimoVerse's type chart reports 81 attacker/defender pairs, ×1.6 super-effective, ×1.0 neutral and ×0.625 resisted, with no immunities. It also reports 17 dual-type Aniimo and multiplicative combination of both matchups. These are community-source transcriptions, not fresh client damage tests. See the existing combat matrix for detailed evidence.

## Record boundaries

- Store element(s), six displayed attributes and role against the exact form record, not only the family.
- Preserve raw UI labels and source fields alongside normalized numeric/stat keys.
- A displayed total is a source field; a recomputed sum is a separate calculated check with its inputs.
- Keep matchup multipliers and damage interpretation in Combat; this page owns type identity and form-level typing only.
- Keep source disagreements (including Rock/Earth terminology and base-ATK mismatches) in the audit layer rather than silently selecting a preferred value.

## Acceptance gate
Do not assign a base species' typing or stats to every alternate form by inheritance. Preserve per-form values and identify missing fields explicitly.


## Official Wiki detail samples — 2026-12-03
Five form-context pages now provide directly observed official-Wiki six-stat blocks and element/role labels: Somniwing Prismana, Blazen Prismana, Grizbo Prismana, Pawney Basic and Fenmane Prismana. These are page-context observations, not a completed full-roster stat catalogue. Preserve the exact source page and form context; do not assume stats inherit across forms. See [structured detail samples](../../../data/aniimo/forms/official-wiki-detail-samples-2026-12-03.json).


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
