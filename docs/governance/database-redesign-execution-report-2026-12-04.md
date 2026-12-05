# Aniimo Database Redesign — Execution Report

**Snapshot:** 2026-12-04  
**Status:** IN PROGRESS — database architecture, catalogue coverage and core structural validation established; provenance expansion and safe migrations remain open.  
**Active scope:** Database foundation organization, normalization, traceability and maintenance.

## Executive assessment

The foundation now has a platform-neutral architecture standard, a current cross-domain catalogue, domain registries, formal schema coverage, automated relationship checks, provenance checks and clearer navigation. The immediate objective is no longer to add more disconnected information. It is to improve ownership, stable identities, traceability and the route from a question to its canonical record.

Current baseline:
- **60 structured JSON datasets** registered under `data/`.
- **60/60 schema validations** passed.
- **2,729 cross-dataset integrity checks** passed.
- **319 provenance/source-lineage checks** passed.
- **374 tracked GitHub files across 58 directories** in the latest placement inventory.
- **182 Dropbox Research Library files** remain in the evidence and narrative archive.

These checks validate structure, references and declared metadata. They do not certify source accuracy or complete field-level provenance.

## Architecture and ownership

The [Database Foundation Architecture](database-foundation-architecture-2026-12-04.md) is the normative standard. It defines:
1. Evidence archive.
2. Source captures.
3. Normalized records.
4. Typed relationships.
5. Derived outputs.
6. Governance and navigation.

GitHub is the canonical home for structured records, schemas and validation code. Markdown explains and routes. Dropbox preserves revisioned source evidence, long-form research and audit history. One authoritative structured home per fact; indexes link rather than duplicate.

## Work completed

### 1. Database organization standard

- Added a database architecture and placement standard covering record authority, lifecycle, IDs, relationships, schema rules, domain ownership and migration safeguards.
- Reworked the active optimization plan into six database workstreams with acceptance criteria.
- Rebuilt the `data/` entry page and governance index around the architecture.
- Simplified the Aniimo structured-data landing page so canonical catalogues are separated from detailed source-capture navigation.
- Rewrote the Homeland data-model guide around lookup contracts, stable IDs, record boundaries and relationship paths.
- Added an external-source crosswalk landing page and updated Homeland navigation.

### 2. Dataset inventory and schema coverage

- Expanded the catalogue from 57 to **60 datasets** after the validation workflow exposed three existing but unregistered JSON files.
- Registered the external-source crosswalk, facility operating constraints and resource-production operating models.
- Added formal JSON Schemas for all three.
- Updated the cross-domain catalogue, Homeland registry, schema index and placement inventory.
- The live repository inventory now records 374 files and 58 directories; all 18 files added since the previous 355-file inventory were assigned an owner, type, destination and KEEP disposition.
- No source data was moved or deleted.

### 3. RV and Main Story provenance

Added explicit source references to all 22 RV level records and all 23 Main Story quest reward records. Each row now retains the source URL, source locator/ID, capture date, evidence class and verification status. RV15's reward conflict links its alternate source; RV21/RV22 link to the dispute evidence record. The schema and provenance validator enforce these relationships.

This improves traceability only; it does not independently verify the secondary-source values or resolve the recorded conflicts.

### 4. Resource-facility field provenance

Added field-specific source references for 87 populated specification fields across nine facility families: Farmland, Mine, Well, Woodland, Carousel Mill, Crafting Table, Jukebox Dryer, Claw Game Cooker and Simmering Pot. The 186 source links identify supporting facility documents, source URLs, source snapshots, evidence classes and verification statuses. The four resource-facility placement schedules retain 11 cross-source references, including documented Aniiland/Aniimo Database or AniimoTools cross-checks.

The schema supports field-level source references, and CI checks that every source-reported field in these four facility records has a complete reference to a declared source path. This covers nine of the 29 facility families; the other 20 remain pending. The references preserve source-reported status and do not imply live-client verification.

### 5. Platform-neutral consumer metadata

Removed application-specific runtime classifications from the canonical dataset catalogue. Dataset entries now describe functional downstream use cases only, with a generic declaration status. The catalogue schema and validator no longer require or count application runtime states, and the Homeland registry uses functional consumer roles rather than application names.

This keeps application integration state outside the canonical data model and prevents the database foundation from becoming coupled to one interface.

### 6. Production graph item lineage

The canonical production graph contains 240 item identities. Previously, item records had no direct source-reference field even though formulas and edges had source paths.

Added `source_refs` to every item:
- 198 links to normalized formula output records.
- 59 links to source-native Farmland, Mine, Well and Woodland resource rows.
- 24 links to source-native byproduct fields.
- **281 source references across all 240 item records.**

The graph schema now requires at least one source reference per item. CI verifies that formula IDs, source-row IDs, facility IDs, source paths and byproduct fields resolve. This is a lineage-link check, not an accuracy review.

### 7. Additional Homeland relationships

- The OPIEST external crosswalk has 27 named item examples, 26 exact canonical item matches and nine facility mappings. All exact item IDs and facility IDs resolve; unmatched names remain null.
- The facility operating-constraints dataset contains cross-facility power, environment, formula-gate and workflow constraints. Its formula references resolve through the normalized production graph or resource formula links.
- The resource-production operating models cover Farmland, Mine, Well and Woodland. Their facility IDs and formula/source-record references resolve to their owning datasets.

### 8. Work-ability assignment lineage

The consolidated assignment catalogue now contains 585 deterministic assignment IDs. Every row points to its exact source category capture, source record ID and zero-based row index. All 585 rows matched one-to-one against the 13 category source files, with no missing or duplicate source-row joins. The category files remain source captures; the consolidated catalogue is the normalized lookup layer.

A dedicated schema requires the stable ID and source reference. CI validates each join. The 261-profile form identity crosswalk now stores `assignment_ids` for every profile; all 585 assignment IDs are linked exactly once and every link resolves to the matching species-form pair.

### 9. Automated validation

Latest successful run: [GitHub Actions 47453765007](https://github.com/Pheonnes/aniimo-research/actions/runs/47453765007).

| Validation | Result |
|---|---:|
| Registered JSON datasets | 60 |
| Schema mappings passed | 60/60 |
| Cross-dataset integrity checks | 2,729 |
| Provenance/source-lineage checks | 319 |
| JSON parsing | Passed |
| Python syntax | Passed |

The provenance checks confirm required fields and declared links. They do not establish that all sources are accurate, current or independently verified.

## Remaining work

### DB-O1 — Ownership and navigation
- Reconcile all 11 foundation landing pages against the 60-dataset catalogue.
- Review duplicate-purpose files, historical snapshots and source batches.
- Complete link-safe placement review for known relocation candidates.
- Move project-progress records out of gameplay domains only after all inbound references are checked.

### DB-O2 — Stable IDs and cross-domain relationships
- Continue exact stable-ID joins across forms, roster entries, skills, traits and work abilities.
- Preserve ambiguous and unmatched identity cases without selecting or inventing IDs.
- Extend relationship checks to remaining domains and natural-key collisions.

### DB-O3 — Provenance and authority
- **47 of 60 datasets remain not yet audited for provenance.**
- RV cost lineage is complete at the row-link level: all 22 levels link to their source; RV15 and RV21/RV22 retain explicit conflict/dispute links.
- Main Story reward lineage is complete at the row-link level: all 23 quest rows link to the source index and stated build.
- Work-ability assignment lineage is complete at the row-link level: 585/585 records resolve to the 13 source category captures.
- Extend field-specific source attribution from the four resource-production facilities to the remaining 25 facility families.
- Review field-level provenance across the remaining datasets.

### DB-O4 — Domain normalization and safe migration
- Separate source batches, normalized catalogues, audits and derived records more clearly where the current folder structure obscures their role.
- Do not bulk-move records. Scan Markdown links, registries, schemas, workflows, scripts and external references first.

- Added `scripts/validate_repository_references.py` and wired it into GitHub Actions. It checks repository-local Markdown links and selected repository-root path references in JSON records. It intentionally ignores external URLs, globs and non-path identifiers; it does not yet scan arbitrary code strings or validate Markdown heading anchors.
- The workflow now includes a dedicated **Check repository-local references** step. Its first run is under evaluation; do not mark this control complete until that run reports success.
- Migrate one bounded domain at a time and validate after each move.

### DB-O5 — Calculation-ready contracts
- Formalize input datasets, fields, units, conditions and calculation methods.
- Keep workload, processing time, fixed timers, crop growth, environmental waits, harvesting, hauling and storage transfer distinct.
- Make missing/disputed input behavior explicit; do not silently estimate or overwrite source values.

### DB-O6 — Maintenance automation
- Expand checks for natural-key uniqueness, broken references, provenance coverage and stale navigation.
- Keep machine-readable counts and human-readable indexes synchronized.
- Record exceptions explicitly rather than weakening validation.

## Current placement issue

`data/progression/foundation-progress-register.json` is a project-governance progress register filed under player progression. It remains in place until a full inbound-reference scan and link-safe migration plan are complete.

## Completion standard

The foundation is ready for routine maintenance when every dataset has one clear owner, role, schema and canonical path; major entities and relationships use stable IDs; important values trace to source evidence; calculations are reproducible from declared inputs; and migrations leave no broken references or competing authoritative copies.

Do not publish an overall completion percentage. Report progress by workstream and acceptance criteria.
