# Cross-Domain Dataset Catalogue

**Snapshot:** 2026-12-04  
**Coverage:** all 60 registered JSON datasets under `data/`  
**Canonical machine-readable register:** [`data/dataset-catalogue.json`](../../data/dataset-catalogue.json)  
**Architecture standard:** [Database Foundation Architecture](database-foundation-architecture-2026-12-04.md)

## Purpose

Use this guide to identify the owner, role, authority, primary collection, key, schema, provenance scope, functional consumer roles and relationships for each structured dataset. The machine-readable catalogue is the source for file-level metadata; this page explains how to interpret it.

The `downstream_consumers` field describes functional use cases, not named applications. `consumer_mapping_status: declared` means those use cases are documented; it does not claim that an integration is active. Application-specific runtime state is deliberately excluded from the canonical dataset catalogue.

## Coverage by domain

| Domain | Datasets |
|---|---:|
| Aniimo forms | 15 |
| Aniimo roster | 2 |
| Aniimo skills | 1 |
| Aniimo traits | 1 |
| Database governance | 2 |
| Homeland | 1 |
| Homeland external sources | 1 |
| Homeland facilities | 5 |
| Homeland production | 1 |
| Homeland resources | 1 |
| Homeland RV progression | 1 |
| Homeland work abilities | 16 |
| Homeland staffing | 7 |
| Player progression | 1 |
| Project governance | 1 |
| Research operations | 2 |
| Version history | 1 |
| World systems | 1 |
| **Total** | **60** |

## Record-layer model

| Layer | Meaning | Use |
|---|---|---|
| Evidence archive | Source pages, captures, excerpts, research narratives and dated audits | Traceability and historical context |
| Source capture | Faithful structured transcription preserving source-native identity and wording | Source-backed lookup |
| Normalized record | Stable entity/fact identity for consistent lookup and joins | Canonical querying |
| Relationship | Typed link between stable IDs | Cross-domain joins and dependency traversal |
| Derived output | Calculation generated from declared inputs and method | Reproducible analysis |
| Reconciliation/audit | Comparison, conflict, gap or decision record | Resolution and history |
| Navigation/registry | Stable IDs, paths, ownership and routing metadata | Discovery, not game mechanics |
| Operational record | Monitor state, templates, validation and project governance | Maintenance only |

A source capture is not automatically canonical. An audit does not replace the records it compares. A derived output is not evidence for its own inputs. A registry should route to records, not duplicate them.

## Current structural validation

The latest successful GitHub Actions run is [47453765007](https://github.com/Pheonnes/aniimo-research/actions/runs/47453765007).

- **60/60** registered datasets passed their declared JSON Schema validation.
- **2,729** cross-dataset integrity checks passed.
- **319** provenance and source-lineage checks passed.
- JSON parsing and Python syntax checks passed.
- The 60-dataset catalogue and 16-entry Homeland registry counts match their stored collections.
- The 373-file placement inventory matches the live repository tree at the latest refresh.

These are structural and metadata/link checks. They do not prove that every source claim is accurate, current or independently verified.

## Important domain relationships

### Aniimo identity and capabilities

- The 225-record form catalogue and 130-record Official Wiki roster index have different identities and coverage.
- The form-to-skill/trait crosswalk links 50 detail records, 39 form IDs, 253 skill references and 50 trait references.
- The work-ability identity crosswalk groups 585 assignment rows into 261 species-form profiles. Exact, suffix-normalized, ambiguous and unmatched statuses remain distinct.

### Homeland production and resources

- The canonical production graph contains 240 item identities, 198 normalized formulas, 327 consumed-input edges, 198 primary-output edges, 59 source-native resource formula links, two byproduct rules and 40 downstream-consumer links.
- Each of the 240 item records now contains at least one explicit `source_refs` entry: **281 item-source links** in total across formula outputs, source-native resource rows and byproduct fields.
- The 59 source-native resource formula rows are linked to canonical item identities. Source-native formula IDs remain distinct from normalized graph formula IDs.
- The facility operating-constraints dataset references formula IDs through the normalized graph and resource formula links.
- The resource-production operating models cover Farmland, Mine, Well and Woodland and join through stable facility IDs.

### External source crosswalks

- The OPIEST crosswalk contains 27 named item examples, 26 exact canonical item-ID matches and nine facility mappings.
- All exact item IDs resolve to the canonical production graph; all nine facility IDs resolve to the facility registry.
- Unmatched external names retain null IDs. External claims remain supporting evidence, not replacements for canonical records.

## Provenance status

The catalogue distinguishes provenance granularity from provenance audit status. A file-level source URL is not equivalent to record-level or field-level attribution.

Current audit-status distribution:

| Status | Datasets |
|---|---:|
| Not yet audited | 47 |
| Record-level required fields verified | 3 |
| Metadata scope only | 1 |
| Partial field-level source provenance verified for nine of 29 facility families | 1 |
| File-level source metadata verified; row-level lineage pending | 0 |
| Derived inputs and method declared; source-lineage audit pending | 1 |
| Record-level source fields verified | 5 |
| Source lineage declared; audit pending | 2 |
| **Total** | **60** |

Specific remaining lineage work includes:
- Field-specific source references now cover 87 populated specification fields across Farmland, Mine, Well, Woodland, Carousel Mill, Crafting Table, Jukebox Dryer, Claw Game Cooker and Simmering Pot; 20 facility families remain to be audited.
- Record-level source-lineage audits for the two derived identity crosswalks.
- Field-level provenance review across the 47 datasets still marked not audited.
- Review of unresolved source identities and conflicting records.

The production graph's 240 item identities are no longer unlinked: their 281 source references are now checked by CI. The 585 work-ability assignments have exact row-level links to the 13 source category captures, all 261 species-form profiles link back to those assignment IDs exactly once, and all 22 RV levels and 23 Main Story quest rows now carry individual source references. These are lineage-link milestones, not source-accuracy verification.

## Maintenance rules

1. Register every new JSON dataset before considering it part of the foundation.
2. Give each dataset one owner, role, authority status, primary collection/key where applicable, schema and update rule.
3. Keep source captures, normalized records, relationships, derived outputs and audits distinct.
4. Use stable IDs for joins; names are labels or source aliases.
5. Keep null, disputed, candidate and unmatched states explicit.
6. Update counts from the machine-readable catalogue; do not hand-maintain conflicting totals.
7. Move or rename files only after inbound references, schemas, scripts and workflows have been checked.
