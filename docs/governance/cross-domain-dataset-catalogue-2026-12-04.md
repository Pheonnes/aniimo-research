# Cross-Domain Dataset Catalogue

**Snapshot:** 2026-12-04  
**Coverage:** all 57 JSON data files under `data/`  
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
| **Total** | **57** |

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

The register maps **55 file-to-schema relationships** to the existing schemas. This does not mean validation has passed. All 55 registered datasets passed GitHub Actions JSON Schema validation on 2026-12-04. The CI runner validates whole-document datasets and per-record collections according to each dataset's explicit `schema_validation_mode`. All 56 datasets are now mapped to formal schemas and passed the recorded CI validation run.

## Remaining work

1. Complete per-field provenance coverage and source authority mapping for each structured dataset.
2. Maintain explicit consumer declarations and distinguish current runtime wiring from planned consumers. Expand stable foreign-key and semantic joins beyond the automated checks already in place.
3. Keep all 55 schema mappings synchronized as records evolve; expand cross-record foreign-key and semantic validation beyond structural JSON Schema checks.
4. Normalize facility specifications as a separate layer linked to the 29-facility navigation registry.
5. Add automated checks for record IDs, duplicate keys, broken references, schema conformance and stale generated counts.
6. Move misfiled records only after link and history checks; do not bulk-move or delete source evidence.

## Maintenance rule

Update the machine-readable catalogue whenever a JSON data file is added, renamed, split, merged or changes its primary collection/key. A file without an entry is not ready for application ingestion.


## Integrity validation — 2026-12-04

The CI pipeline now runs `scripts/validate_data_integrity.py` after schema validation. The first run exposed stale catalogue counts for the dataset catalogue itself (54 recorded versus 55 actual) and the Homeland domain registry (11 versus 12 actual). Both metadata counts were corrected; no underlying game records were changed.

The corrected run passed **141 integrity checks**, including applicable record-count comparisons, unique primary-key checks, exact facility-navigation/specification ID parity, and production-graph item/formula/facility references. Resource-native formula identifiers intentionally remain separate from normalized graph formula identifiers; only their item and facility joins are checked across those layers.

These checks are now automated in GitHub Actions. They do not yet establish complete field-level provenance or consumer wiring.


## Floot runtime and consumer mapping — 2026-12-04

Every one of the 57 datasets now has a declared downstream-consumer relationship or an explicit no-direct-consumer designation, plus a separate runtime classification. Current distribution:

| Runtime classification | Datasets | Meaning |
|---|---:|---|
| Live runtime feed | 2 | Currently fetched by the Aniimo Optimization Companion |
| Planned runtime feed | 15 | Intended application/search/calculator inputs, not yet all wired |
| Reference only | 32 | Source captures, reconciliation, support and documentation reference |
| Project operations only | 5 | Governance, research monitoring and version history |
| Test capture only | 3 | Controlled trial register, capture contract and blank template |
| **Total** | **57** | |

The two live feeds are the RV staffing baseline and RV ability-demand crosswalk. The other classifications do not imply that Floot currently loads those datasets. The runtime summary and consumer declaration count are machine-checked against the individual catalogue entries in CI.


## Cross-domain identity join — work abilities to Aniimo forms

A derived identity crosswalk is now registered at [aniimo-form-identity-crosswalk.json](../../data/homeland/work-abilities/aniimo-form-identity-crosswalk.json). It groups 585 Homeland assignment rows into 261 unique species-form pairs and compares them with the 225-record Aniimo form catalogue:
- 57 exact label matches.
- 150 suffix-normalized candidates where the source label gains the literal suffix " Form".
- 54 profiles with no current catalogue match.
- 0 ambiguous matches.

Suffix-normalized candidates are not represented as independently verified identities. Unmatched records keep null form IDs. The crosswalk preserves the distinction between source-native work-ability labels and canonical Aniimo form IDs.


## Aniimo form-to-skill/trait identity join

A second derived relationship dataset, [form-skill-trait-identity-crosswalk.json](../../data/aniimo/forms/form-skill-trait-identity-crosswalk.json), links 50 Official Wiki detail records to the canonical form, skill and trait catalogues. It contains 39 resolvable form IDs, 11 detail records outside the 225-form subset, 253 skill links and 50 trait links. All skill and trait names resolve to unique canonical IDs. Detail records remain the evidence; the crosswalk stores IDs and links rather than copying source descriptions.


The work-ability identity crosswalk also joins the 261 species names to the Official Wiki's 130-row index: 235 unique-name matches, 24 ambiguous duplicate-name matches and 2 names absent from the current index. Ambiguous names retain candidate entry IDs and do not select one. This index join is species-level only and does not manufacture form IDs.


## Provenance granularity and audit status — 2026-12-04

The catalogue now separates provenance granularity from provenance audit status. This prevents a file-level source URL from being mistaken for per-record or per-field provenance.

A CI provenance-presence audit currently covers:
- 225 Aniimo form records, 355 skill records and 72 trait records: required record-level source URL/page, evidence class and verification fields present.
- 23 weather spawn and 18 Prismana assignments: record-level source, snapshot and verification fields present.
- 585 work-ability assignment rows: file-level source and capture timestamp present; per-row lineage remains pending.
- 22 RV cost levels and 23 quest rewards: file-level source metadata present; per-row lineage remains pending.
- 21 RV staffing baseline rows: declared source inputs, method and update time present.
- 29 facility specifications: facility source paths and per-field status labels present; field-specific source-path attribution remains pending.
- Production formula and edge rows: source paths present; the 240 item identities still need item-level lineage review.

The audit checks metadata presence, not source accuracy or complete field attribution. At this snapshot, 44 of 57 datasets remain explicitly marked not audited for provenance; do not infer full provenance coverage from the 57/57 schema pass.
