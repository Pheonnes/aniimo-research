# Schema Catalogue

Schemas define the shape and validation contract for structured records. They are not game-data records and should not be stored beside canonical data unless a legacy reference requires otherwise.

## Shared schema location

- [Homeland facility specifications schema](facility-specifications.schema.json) — facility unlocks, levels, staffing slots, storage, power, environment and placement metadata.
- [Cross-domain dataset catalogue schema](dataset-catalogue.schema.json) — metadata contract for all structured JSON data files under `data/`.
- [Homeland production graph schema](homeland-production-graph.schema.json) — canonical item, formula, input/output edge, resource link, byproduct and downstream-consumer graph.
- [Research monitor event schema](research-monitor-event.schema.json) — validates append-only page-change events; event validity does not establish that a game fact changed.

## Legacy Aniimo schemas

The current Aniimo schemas remain under `data/aniimo/schemas/`:
- `form-record.schema.json`
- `official-wiki-base-form-detail.schema.json`
- `official-wiki-detail-record.schema.json`
- `official-wiki-form-detail.schema.json`
- `official-wiki-index-entry.schema.json`
- `skill-definition-source-record.schema.json`
- `trait-definition-source-record.schema.json`

These are identified for controlled consolidation under `schemas/aniimo/`. Do not move them until all dataset references, documentation links and validation workflows are updated and checked.

## Validation status

- A schema file being present does not prove that every associated dataset has been validated against it.
- The Homeland graph schema has been parsed as JSON; formal JSON Schema conformance validation remains to be run.
- Dataset-to-schema mapping must be explicit in the dataset registry. Do not infer validation coverage from filenames.
- The research monitor event schema defines the current event contract; automated validation of every JSONL event is a follow-up task.

## Rules

- Use JSON Schema Draft 2020-12 for new schemas unless a documented compatibility constraint requires otherwise.
- Keep schema version and dataset version separate.
- Make required fields, controlled values, nullability and relationship constraints explicit.
- Prefer shared definitions for provenance and evidence metadata; domain schemas may extend them.
- Record schema validation results in automation and report failures by file and record.

## Recently added Homeland contracts

- `homeland-opiest-crosswalk.schema.json` — supporting external item/facility identity crosswalk.
- `homeland-facility-operating-constraints.schema.json` — cross-facility gates and operating modifiers.
- `homeland-resource-production-operating-models.schema.json` — resource facility lifecycle and operating stages.
- `homeland-work-ability-assignment-catalogue.schema.json` — consolidated 585-row assignment catalogue with stable IDs and exact source-row references.
