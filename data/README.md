# Structured Data — Start Here

This directory contains machine-readable project records. It is not the place for long-form research narratives, application code or unprocessed source archives.

## Cross-domain dataset register

- [Dataset catalogue](dataset-catalogue.json) — file-by-file owner, record role, collection, key, schema mapping, provenance status and consumers. Current snapshot: 57 datasets; 57 schema mappings; 57 passed automated schema validation; 691 automated integrity checks passed; 22 core provenance-presence checks passed; 57 consumer/runtime classifications declared. Provenance field-level audit remains open for 44 datasets.
- [Dataset catalogue guide](../docs/governance/cross-domain-dataset-catalogue-2026-12-04.md) — how to interpret and maintain the register.

## Choose a domain

| If you need… | Open… | Canonical structured layer |
|---|---|---|
| Aniimo forms, skills, traits and exact source records | [Aniimo data guide](aniimo/README.md) | `data/aniimo/` |
| Homeland facilities, recipes, resources and staffing | [Homeland data guide](homeland/README.md) | [Homeland dataset registry](homeland/dataset-registry.json) |
| Player progression and quest rewards | [Progression data guide](progression/README.md) | `data/progression/` |
| Weather and world-system assignments | [Systems data guide](systems/README.md) | `data/systems/` |
| Patch/season impact records | [Version-history data guide](version-history/README.md) | `data/version-history/` |
| Project-wide filing and platform governance | [Governance data guide](governance/README.md) | `data/governance/` |
| Source-change monitoring state | [Research monitor guide](research-monitor/README.md) | `data/research-monitor/` |

## Record layers — do not mix these roles

1. **Canonical records** — normalized entities or facts intended for lookup and joins.
2. **Source captures** — faithful source-native transcriptions with source URL, date/build and evidence class.
3. **Reconciliation/audit records** — comparisons, conflicts, gaps and decisions; they do not replace the source records.
4. **Derived records** — calculations or recommendations generated from declared inputs.
5. **Operational records** — monitor state, templates, validation and project governance.

A file can contain more than one supporting collection, but its owner and primary purpose must be explicit. When a file is a source capture or audit, do not treat it as the canonical game record.

## Shared rules

- Use stable IDs for joins; display names are labels.
- Preserve source-native identifiers and aliases.
- Keep source values, normalized values and calculations distinct.
- Record provenance and version/build scope at the narrowest practical field or record level.
- Null is not zero; unknown is not a license to estimate.
- Keep complete game catalogues separate from player-selected planner configuration.
- Do not delete source records after normalization. Link back to them.

## Related layers

- [Documentation navigation](../docs/foundations/00-start-here.md)
- [Schema catalogue](../schemas/README.md)
- [File-by-file placement audit](../docs/governance/database-placement-audit-2026-12-04.md)
- [Machine-readable placement inventory](governance/database-placement-inventory-2026-12-04.json)

**Ownership boundary:** GitHub structured data is canonical for machine-readable records; Markdown explains and routes; Dropbox preserves the narrative foundation and evidence archive; Floot consumes the canonical records.


**Current repository inventory:** 355 GitHub files across 56 directories; 57 registered data datasets; 57 schema mappings. See the [placement inventory](governance/database-placement-inventory-2026-12-04.json) for file-by-file ownership and disposition.
