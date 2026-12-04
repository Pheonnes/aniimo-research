# Cross-Domain Dataset Catalogue

**Snapshot:** 2026-12-04  
**Coverage:** all 55 JSON data files under `data/`  
**Canonical machine-readable register:** [`data/dataset-catalogue.json`](../../data/dataset-catalogue.json)

## Purpose

This catalogue answers four questions before anyone uses a data file:

1. What is this file for?
2. Which domain owns it?
3. Is it a source capture, canonical candidate, audit, derived output, index, template or operational record?
4. What record collection, key, schema mapping and known downstream consumers does it have?

It prevents source evidence, reconciliations, canonical records and calculations from being treated as interchangeable.

## Coverage by domain

| Domain | Files |
|---|---:|
| Aniimo forms | 14 |
| Aniimo roster | 2 |
| Aniimo skills | 1 |
| Aniimo traits | 1 |
| Database governance | 2 |
| Homeland | 1 |
| Homeland facilities | 3 |
| Homeland production | 1 |
| Homeland resources | 1 |
| Homeland RV progression | 1 |
| Homeland work abilities | 15 |
| Homeland staffing | 7 |
| Project governance | 1 |
| Player progression | 1 |
| Research operations | 2 |
| World systems | 1 |
| Version history | 1 |
| **Total** | **55** |

## Record-layer model

| Layer | Meaning | Use |
|---|---|---|
| Source capture/catalogue | Transcribes a named source and preserves provenance | Evidence and source-backed lookup |
| Canonical candidate | Normalized identity or facts intended for stable joins | Querying and calculation after authority rules are resolved |
| Reconciliation/audit | Compares sources and records disagreements | Decide what needs resolution; never substitute for source rows |
| Derived output | Calculated from declared source inputs | Planning and analysis; never proof that inputs are correct |
| Navigation/profile | Stable IDs, paths or documentation status | Routing and completeness management, not game mechanics |
| Template/test contract | Defines how future observations should be recorded | Data capture only; not completed results |
| Operational state | Mutable monitor configuration or last-seen state | Automation only; not gameplay evidence |
| Governance | Tracks the database and research project itself | Maintenance and ownership |

## Important distinctions found

- The 225-row multi-form catalogue and the 130-row official-wiki index capture are different datasets with different row identities and purposes.
- The five cross-source audit batches and two aggregate audit summaries are reconciliation records, not Aniimo form records.
- The 585-row consolidated work-ability assignment file is a combined lookup catalogue; the 13 category files remain source-specific evidence.
- The facility navigation registry and documentation profiles describe identity and documentation readiness only. The 29-record facility specifications dataset adds source-backed mechanics where available, while retaining missing fields and conflicts.
- The canonical production graph has separate item, formula, input, output, resource-link, byproduct and downstream-consumer collections. Its heterogeneous record counts must not be added and presented as unique game entities.
- The RV staffing baseline, demand crosswalk and staffing plan are derived planning layers, not source evidence or recipe-specific worker recommendations.
- `data/progression/foundation-progress-register.json` is a project research-progress record misfiled in player progression; retain its current path until a link-safe migration is prepared.
- `data/research-monitor/state.json` is operational state and must never be treated as source evidence.

## Schema and validation status

The register maps **30 file-to-schema relationships** to the existing schemas. This does not mean validation has passed. The 30 mapped datasets passed GitHub Actions JSON Schema validation on 2026-12-04. The CI runner validates whole-document datasets and per-record collections according to each dataset's explicit `schema_validation_mode`. The remaining 25 datasets are not yet schema-mapped; do not treat them as validated.

## Remaining work

1. Complete per-field provenance coverage and source authority mapping for each structured dataset.
2. Declare exact downstream consumers and stable foreign-key joins, distinguishing existing use from intended future use.
3. Add formal schemas for the remaining 25 datasets that need machine validation, prioritizing worker-suitability outputs, facility navigation, source formula catalogues, Aniimo roster reconciliation and operational/governance contracts.
4. Normalize facility specifications as a separate layer linked to the 29-facility navigation registry.
5. Add automated checks for record IDs, duplicate keys, broken references, schema conformance and stale generated counts.
6. Move misfiled records only after link and history checks; do not bulk-move or delete source evidence.

## Maintenance rule

Update the machine-readable catalogue whenever a JSON data file is added, renamed, split, merged or changes its primary collection/key. A file without an entry is not ready for application ingestion.
