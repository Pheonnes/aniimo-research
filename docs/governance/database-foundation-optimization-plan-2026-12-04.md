# Aniimo Database Foundation — Optimization and Reorganization Plan

**Record:** DB-FOUNDATION-OPT-2026-12-04  
**Snapshot:** 2026-12-04  
**Status:** Active implementation plan  
**Scope:** Database organization, canonical ownership, schemas, identifiers, relationships, provenance, lookup and calculation readiness.

## 1. Objective

Turn the existing Aniimo research collection into a coherent database that is easy to navigate, query, maintain and extend. The goal is not to create another master file or flatten everything into a spreadsheet. The goal is one clear authoritative home for each entity/fact, connected to evidence and related records through stable identifiers.

The architecture and placement rules are defined in the [Database Foundation Architecture](database-foundation-architecture-2026-12-04.md). This plan tracks implementation against those rules.

## 2. Current baseline

The current structured-data catalogue contains **60 JSON datasets**, each with a schema mapping and a passing schema-validation claim. The latest successful automated run passed **2,729 cross-dataset integrity checks** and **318 provenance/source-lineage checks**. These are structural and metadata/link checks, not proof that every game fact is accurate or fully attributed.

The current repository inventory records **374 tracked GitHub files across 58 directories** and **182 Dropbox Research Library files**. These are dated inventory counts, not measures of database completeness.

The foundation already has:
- A cross-domain dataset catalogue and domain-level registries.
- A schema mapping for every registered structured JSON dataset.
- Automated schema, integrity, provenance-presence, JSON parsing and Python syntax checks.
- Aniimo form/skill/trait and Homeland work-ability identity crosswalks.
- A refreshed placement inventory and a documented set of migration candidates.

The foundation is **not complete**. The main remaining problems are source-to-record lineage, uneven normalization, unresolved identities, duplicated or historical captures that are difficult to navigate, incomplete domain-level relationships, and known ownership/placement inconsistencies.

## 3. Canonical architecture

Follow the [Database Foundation Architecture](database-foundation-architecture-2026-12-04.md) as the normative standard.

The core layers are:

1. **Evidence archive** — source pages, captures, excerpts, research narratives and dated audits.
2. **Source captures** — faithful structured records preserving source-native identity and wording.
3. **Normalized records** — stable entities and typed facts for lookup and joins.
4. **Relationships** — explicit links between stable IDs, including inputs, outputs, requirements, ownership and eligibility.
5. **Derived outputs** — calculations with declared inputs, units, conditions and methods.
6. **Governance and navigation** — catalogues, schemas, registries, documentation and validation.

Do not collapse these layers. An audit is not a canonical dataset; a derived result is not evidence for its inputs; a navigation index is not a second record store.

## 4. Implementation workstreams

### DB-O1 — Dataset ownership and navigation

**Goal:** Every dataset has one clear owner, role, authority status, schema, primary key and navigation route.

Tasks:
- Reconcile the cross-domain catalogue against the actual repository tree.
- Check that every domain README routes users to the canonical datasets and distinguishes source captures, normalized records, audits, derived outputs and operational data.
- Identify duplicate-purpose files and historical snapshots; do not delete or merge them until their role and references are understood.
- Correct known misplacements only after a complete inbound-reference scan.
- Keep human-readable counts generated from or checked against the machine-readable catalogue.

**Acceptance:** Every in-scope structured file has a documented role and canonical path; every canonical dataset is reachable from its domain index; no known misplacement is silently treated as correct.

### DB-O2 — Stable identities and relationships

**Goal:** Records connect through durable IDs rather than display-name matching or duplicated prose.

Tasks:
- Establish entity identity contracts for Aniimo species/forms, skills, traits, facilities, items, formulas, quests, resources and progression gates.
- Keep source-native identifiers and aliases separate from internal IDs.
- Expand crosswalks while preserving exact, candidate, ambiguous and unmatched statuses.
- Audit all foreign-key-like fields for resolution, uniqueness and relationship direction.
- Represent recipe ingredients, outputs, byproducts, unlock gates, work eligibility and facility requirements as distinct relationship types.

**Acceptance:** Every declared relationship resolves to the correct entity type or is explicitly marked unresolved; ambiguous candidates remain visible and are not silently selected.

### DB-O3 — Provenance and authority

**Goal:** A maintainer can trace important values to their source and understand whether they are source-reported, normalized, derived, disputed or unknown.

Tasks:
- Extend provenance checks from file-level metadata to record-level and field-level lineage where sources differ by field.
- Row-level links are now present for work-ability assignments, RV costs and Main Story quest rewards; production item lineage is also checked by CI. Prioritize field-specific facility attribution and audits of derived crosswalk lineage.
- Preserve source URL/title, capture date, game/build scope, source-native row/ID, evidence class and verification state as appropriate to each record type.
- Distinguish metadata-presence validation from source-accuracy review.
- Record gaps as explicit unresolved lineage, not as fabricated citations.

**Acceptance:** Each high-value canonical field has a source reference or a specific unresolved-lineage status; derived outputs identify their inputs and method.

### DB-O4 — Domain normalization and safe placement

**Goal:** The folder structure reflects subject ownership and record roles without breaking existing links.

Tasks:
- Review Aniimo source-detail batches and reconciliation files for a clearer evidence/canonical separation.
- Review Homeland facilities, production/resource cycles, work abilities, staffing and RV progression for clear ownership boundaries.
- Move project operations out of gameplay domains where safe. The project-progress register under `data/progression/` is a known candidate for governance ownership.
- Scan Markdown, JSON registries, schemas, workflows, scripts and external references before every move.
- Migrate one bounded domain batch at a time; update inbound paths in the same change and run validation immediately afterward.

**Acceptance:** No moved file has broken references; each moved file has a documented destination and retained history; source records are preserved.

### DB-O5 — Calculation-ready contracts

**Goal:** Calculations use clearly defined inputs and cannot confuse unlike mechanics or missing values.

Tasks:
- Declare input datasets, fields, units, conditions and method/version for each calculation.
- Keep workload, processing duration, fixed timers, crop growth, environmental waits, harvesting, hauling and storage transfer separate.
- Keep consumed inputs, primary outputs, byproducts and unlock gates separate.
- Define missing/disputed input behavior: block the calculation or produce clearly labelled parallel scenarios; never silently estimate.
- Keep source values unchanged when producing totals, capacity estimates or recommendations.

**Acceptance:** Every derived value is reproducible from identified inputs and a named method; missing/uncertain inputs are explicit; units and conditions are visible.

### DB-O6 — Validation and maintenance automation

**Goal:** The database stays coherent as records are added or changed.

Tasks:
- Extend automated checks for stable-ID uniqueness, natural-key collisions, foreign-key resolution, schema coverage, catalogue counts and stale navigation.
- Add dataset-specific checks for relationship types and required provenance.
- Detect unregistered structured files and catalogue entries pointing to missing paths.
- Verify generated indexes and derived datasets after their source records change.
- Record validation scope and results without presenting structural checks as factual verification.

**Acceptance:** Every committed migration or schema/data change passes the relevant automated checks; exceptions are explicit and reviewable.

## 5. Current known structural gaps

| Area | Current state | Next action |
|---|---|---|
| Dataset inventory | 60 registered datasets; all schema-mapped and validated | Keep catalogue and navigation synchronized |
| Structural validation | 60 schema validations and 2,729 integrity checks in latest successful run | Expand relationship and uniqueness coverage |
| Provenance | 318 provenance/source-lineage checks; 47/60 datasets remain explicitly unaudited; field-level facility references cover 9/29 facilities (87 fields, 186 links) | Prioritize facility field attribution and derived crosswalk lineage |
| Production graph | 240 item identities now carry 281 source_refs, all checked by CI | Continue reviewing source field attribution; do not confuse linkage with accuracy |
| Resource formulas | 59 source-native rows linked to canonical items and formulas | Continue field-level source review where needed |
| Work abilities | 585 deterministic assignment IDs and exact source-row links; 261 form profiles link all assignment IDs exactly once | Continue resolving candidate/unmatched Aniimo form identities without promoting fuzzy matches |
| Facilities | 29 facility families with source paths and field status labels | Add field-specific source attribution where source differs |
| Placement | 374 GitHub files inventoried; one known project-progress register is under player progression | Complete reference scan before moving it |
| Navigation | Domain guides and catalogues exist but are uneven | Reconcile all domain guides against the current catalogue |

## 6. Execution order

Work in this order to reduce rework:

1. **Architecture and navigation:** establish one consistent placement and authority standard.
2. **Facility field lineage:** extend field-specific references from Farmland, Mine, Well and Woodland to the remaining 20 facility families.
3. **Derived crosswalk lineage:** audit source references for the Aniimo form/skill/trait and work-ability identity crosswalks.
4. **Remaining provenance coverage:** audit the 47 datasets still marked not audited, prioritizing canonical game data over operational metadata.
5. **Aniimo identity relationships:** continue exact stable-ID joins and preserve candidate/unmatched states.
6. **Safe domain migrations:** move only after exhaustive reference scanning and same-change path updates.
7. **Calculation contracts:** formalize inputs, units, conditions and missing-data behavior.
8. **Final structural audit:** rerun catalogue, schema, relationship, provenance and navigation checks.

## 7. Migration safeguards

- Do not move, rename, merge or delete source records before checking every inbound reference.
- Do not create a second authoritative copy to make navigation easier.
- Do not silently promote fuzzy or suffix-normalized identity candidates to exact matches.
- Do not overwrite source-reported values with normalized or calculated values.
- Do not use null as zero or assume an absent record proves an in-game mechanic does not exist.
- Do not spend effort re-testing calculations when the underlying input data is missing or known to be incomplete; expose the missing dependency.
- Preserve historical snapshots and audit trails, but label them as historical rather than current.
- Verify every write by reading the committed file back and running relevant validation.

## 8. Definition of done

The database foundation is ready for routine maintenance when:
- Every dataset has one clear owner, role, schema and canonical path.
- Every domain has a concise start page that routes directly to authoritative records.
- Stable IDs and relationship contracts connect the major domains.
- Source evidence and version/build scope can be traced from important values.
- Derived calculations are reproducible and preserve their source inputs.
- Historical, disputed, candidate and unknown states remain explicit.
- Safe migrations leave no broken paths or duplicate authoritative copies.
- Automated checks cover schema shape, identity, references, provenance metadata and navigation.

Do not publish a single overall completion percentage. Report completion by workstream and acceptance criteria.
