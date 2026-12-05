# Structured Data — Start Here

This directory contains machine-readable records for the Aniimo research foundation. It is not the home for long-form research narratives, application code or unprocessed source archives.

## Start with the database map

- [Database foundation architecture](../docs/governance/database-foundation-architecture-2026-12-04.md) — what belongs where, record authority, lifecycle, relationships, migration rules and naming standards.
- [Dataset catalogue](dataset-catalogue.json) — file-by-file owner, record role, collection, key, schema mapping, provenance status and downstream consumers.
- [Dataset catalogue guide](../docs/governance/cross-domain-dataset-catalogue-2026-12-04.md) — how to interpret and maintain the register.
- [Database redesign execution report](../docs/governance/database-redesign-execution-report-2026-12-04.md) — dated implementation history, completed checks and remaining work.
- [Research Operations](../docs/research-operations/README.md) — how source changes and research gaps become evidence-backed, reviewed database updates.

## Choose a domain

| If you need… | Open… | Structured home |
|---|---|---|
| Aniimo forms, species/roster identities, skills and traits | [Aniimo data guide](aniimo/README.md) | `data/aniimo/` |
| Homeland facilities, production, resources, work abilities and staffing | [Homeland data guide](homeland/README.md) | `data/homeland/` |
| Player quest rewards and in-game progression | [Progression data guide](progression/README.md) | `data/progression/` |
| Weather and world-system assignments | [Systems data guide](systems/README.md) | `data/systems/` |
| Patch and season impact records | [Version-history data guide](version-history/README.md) | `data/version-history/` |
| Database ownership, placement and governance | [Governance data guide](governance/README.md) | `data/governance/` |
| Source-change monitoring configuration and state | [Research monitor guide](research-monitor/README.md) | `data/research-monitor/` |

## Record layers

1. **Evidence archive** — source pages, captures, excerpts, dated research and audit narratives.
2. **Source captures** — faithful structured transcriptions retaining source-native IDs, wording and ordering where meaningful.
3. **Normalized records** — stable internal identities and consistently typed facts for lookup and joins.
4. **Relationships** — explicit typed links between stable IDs; relationships are not duplicated entity records.
5. **Derived outputs** — calculations generated from declared inputs and methods; never evidence for their own inputs.
6. **Governance and operations** — catalogues, schemas, validation, placement metadata, templates and monitor state.

A source capture is not automatically canonical. An audit is not a replacement for the records it compares. A derived output must not overwrite its source inputs.

## Shared data rules

- One authoritative structured home per entity/fact; indexes route to it rather than copy it.
- Use stable IDs for joins. Display names are labels, not keys.
- Preserve source-native identifiers and aliases.
- Keep source-reported, normalized and calculated values distinct.
- Keep entity records, relationship edges, history and operational state separate.
- Record source/build/date scope at the narrowest practical level.
- Null means unknown or not supplied under the field contract; it is never zero.
- Keep complete game catalogues separate from player-specific selections or plans.
- Do not delete source records after normalization; preserve links to their evidence.

## Related navigation

- [Documentation foundation entry point](../docs/foundations/00-start-here.md)
- [Schema catalogue](../schemas/README.md)
- [File-by-file placement audit](../docs/governance/database-placement-audit-2026-12-04.md)
- [Machine-readable placement inventory](governance/database-placement-inventory-2026-12-04.json)

**Ownership boundary:** GitHub is the canonical home for structured records, schemas and validation code. Markdown explains and routes. Dropbox preserves the revisioned evidence and long-form research archive. Other consumers should read the canonical records rather than maintain competing copies.

**Current repository inventory:** 374 tracked files across 58 directories; 60 registered structured JSON datasets and 60 passing schema mappings. See the [placement inventory](governance/database-placement-inventory-2026-12-04.json) for file-by-file ownership and disposition.
