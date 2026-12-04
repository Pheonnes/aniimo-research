# Skill Definition Catalogue — Schema & Source Ledger

**Parent:** Aniimo Encyclopedia → Abilities, Skills & Traits  
**Status:** DOCUMENTATION IN PROGRESS  
**Current source baseline:** AniimoVerse dedicated Skills page, 355 catalogue entries; 5 pages; checked 2026-12-02.  
**Source:** https://www.aniimoverse.com/skills

## Canonical data separation

1. **Skill definition:** unique ability record, identified by source-native ID where available. One definition is counted once.
2. **Learner association:** one link between a specific Aniimo form and a skill definition. This is not a new skill definition.
3. **Skill variant/override:** a distinct source-recorded form or evolution variation. Do not merge unless source evidence identifies it as the same skill.
4. **Trait definition and trait association:** maintained in separate trait registers; passive traits are not skill definitions.

## Source count reconciliation

| Source surface | Displayed count | Scope | Disposition |
|---|---:|---|---|
| AniimoVerse dedicated Skills page | 355 | 282 Combat + 53 Ultimate + 20 Innate | Current dedicated definition catalogue baseline; row-level ingestion pending. |
| AniimoVerse Game Data landing page | 355 | Skills count; page rechecked 2026-08-26 | Older provider snapshot, same headline total. |
| AniimoVerse Aniilog page header | 605 | “Skills” headline counter; counting basis not explained in visible page | UNVERIFIED meaning; do not use as unique definition count. |
| Aniimo.run database landing page | 277 | Describes unique skill names across its 235-form stored snapshot | Different snapshot and scope; not interchangeable with 355. |

The dedicated AniimoVerse Skills page explicitly states that each skill record shows its numbers and every Aniimo that learns it. The source therefore supports keeping definition rows and learner links separate. It does not explain the 605 counter's denominator.

## Required fields — definition register

- Canonical skill key (project-assigned stable key)
- Source-native skill ID (if exposed)
- Exact display name and aliases
- Skill class: Combat / Ultimate / Innate
- Element, damage type, power/Might, EP cost, cooldown
- Targeting, range, hit count, duration
- Scaling field(s), exact effect text, status applications and interactions
- Form-specific variation / override
- Learner associations in a separate linked table
- Source URL, page number or record URL, snapshot date and game build
- Evidence class, confidence, unresolved fields and revision history

## Required fields — learner association register

- Aniimo source ID
- Form source ID
- Skill definition key
- Source-listed learner name
- Association type (base / form-specific / override / unknown)
- Source URL, snapshot date/build and evidence class

## Ingestion ledger

| Source page | Page range | Displayed records | Ingested | Status |
|---|---|---:|---:|---|
| AniimoVerse Skills | 1 of 5 | 72 | 0 | QUEUED |
| AniimoVerse Skills | 2 of 5 | 72 | 0 | QUEUED |
| AniimoVerse Skills | 3 of 5 | 72 | 0 | QUEUED |
| AniimoVerse Skills | 4 of 5 | 72 | 0 | QUEUED |
| AniimoVerse Skills | 5 of 5 | 67 | 0 | QUEUED |
| **Total** | **5 pages** | **355** | **0** | **DOCUMENTATION IN PROGRESS** |

## Evidence boundaries

AniimoVerse states its database is compiled from game data, the official index and public datamines; it is an unofficial fan resource. Its dedicated Skills page says it is compiled from Aniimo Wiki dex entries. Treat this as a source-attributed structured transcription. Do not describe it as an official publisher dataset or fresh client verification.

## Immediate next steps

1. Capture all 355 unique definition rows and source-native detail URLs.
2. Extract and normalize learner associations separately.
3. Compare skill names/IDs against the Aniilog entries and other independent sources.
4. Investigate the 605 Aniilog header counter without assuming it represents definitions or associations.
5. Record all unresolved duplicates, aliases, variants and missing values.

**Completion rule:** The 355-row source baseline is not a completed catalogue until every source row has been captured, normalized, assigned a stable project key, cross-linked to learner associations and audited for duplicates/conflicts.


## Source-list transcription status — 2026-12-03
The 355 skill-name/class/learner-count rows are now transcribed into the structured source-list catalogue. This does not complete the detailed skill-definition acceptance gate: 273 list descriptions are truncated, and element, power, cost, cooldown, scaling, full effects and learner identities remain to be captured from individual detail pages. Learner associations remain a separate dataset.
