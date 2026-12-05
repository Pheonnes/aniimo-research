# Aniimo Structured Data

This directory contains the structured Aniimo identity and capability records. Use the [Aniimo Encyclopedia index](../../docs/aniimo/README.md) for research navigation, source comparisons and open questions. This page is the short route to canonical datasets.

## Read this first

The [Identity & Capability Data Model](../../docs/aniimo/identity-domain-model.md) defines entity boundaries and relationship rules. This README is a dataset directory, not an independent catalogue. Use the research documentation for interpretation and the JSON files below for structured records.

## Canonical lookup datasets

| Domain | Dataset | What it represents |
|---|---|---|
| Forms | [225-form catalogue](forms/multi-form-catalogue-225.json) | 225 source-defined form records across 74 multi-form species; not the complete Aniimo universe |
| Roster | [Official Wiki index](roster/official-wiki-index-entries-2026-12-03.json) | 130 rendered number/name entries; source numbers and display names are not unique keys |
| Skills | [355 skill definitions](skills/skill-definitions-355.json) | Source-listed skill definitions and reported learner counts |
| Traits | [72 trait definitions](traits/trait-definitions-72.json) | Source-listed trait definitions and reported user counts |
| Cross-domain identity | [Form–skill–trait crosswalk](forms/form-skill-trait-identity-crosswalk.json) | Links 50 Official Wiki form-detail records to form, skill and trait IDs |
| Roster reconciliation | [Source census reconciliation](roster/source-census-reconciliation-2026-12-03.json) | Preserves source-specific index and catalogue scope differences |

## Source captures and audits

- `forms/` contains source-native form captures, the 18 detailed multi-form batches, Official Wiki detail records and cross-source audit batches.
- `roster/` contains source-native roster/index captures and count reconciliations.
- `schemas/` defines the validation contract for structured Aniimo records; schemas validate shape, not factual accuracy.
- Crosswalks are derived relationship datasets. Follow their source IDs back to the underlying capture before treating a match as confirmed.
- The [Species & Forms research page](../../docs/aniimo/species-forms/README.md) is the navigation point for detailed form batches, source comparisons and unresolved taxonomy.
- The [Aniimo Encyclopedia index](../../docs/aniimo/README.md) routes to the wider identity, attributes, abilities, evolution and acquisition foundations.

Do not duplicate source narratives in this README. Preserve source captures in their owning folders and use the research pages for detailed interpretation.

## Record boundaries

- Species/family, roster entry and form are different identities.
- A display name or source number is not a stable internal key.
- Skills and traits are separate catalogues linked to forms through explicit crosswalks.
- Do not infer inherited stats, elements, skills, traits, habitats or Home Abilities.
- Keep source-reported values, normalized values, candidate matches and unknowns distinct.
- Secondary-source transcriptions remain source-backed transcriptions, not independently verified game facts.

## Current coverage and known limits

- The 225-form dataset covers a 74-species multi-form subset; 36 form rows retain unknown elements because the source tables omit them.
- The Official Wiki index contains 130 rendered rows with duplicate display names and repeated source-number groups; number alone is not a key.
- The skill and trait catalogues contain 355 and 72 definitions respectively; some source descriptions are truncated excerpts.
- The 50-record form–skill–trait crosswalk links 39 form IDs; 11 detail records are outside the 225-form subset.

## Schemas and maintenance

- Form records: [form schema](schemas/form-record.schema.json).
- Official Wiki index rows: [index-entry schema](schemas/official-wiki-index-entry.schema.json).
- Skill records: [skill schema](schemas/skill-definition-source-record.schema.json).
- Trait records: [trait schema](schemas/trait-definition-source-record.schema.json).

When adding or changing data, preserve source-native IDs, capture dates, evidence class and verification status; update the owning schema, dataset catalogue and relevant crosswalks together. Do not create a second canonical copy for navigation.
