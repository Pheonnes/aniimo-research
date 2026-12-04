# Aniimo Database Foundation — Architecture and Placement Standard

**Snapshot:** 2026-12-04  
**Status:** Working architecture standard; source records remain unchanged.

## Purpose

Make the repository a coherent database rather than a collection of loosely related research files. Every fact should have one authoritative structured home, stable identity, explicit relationships and traceable evidence. Documentation should explain how to find and interpret records; it should not become a second copy of the database.

## 1. System boundaries

| Layer | Owns | Must not become |
|---|---|---|
| Structured data (`data/`) | Normalized records, source-native structured captures, relationship tables, calculations, registries and operational metadata | Long-form research notes, duplicated evidence narratives or application-specific runtime state |
| Schemas (`schemas/` and domain schema folders) | Formal shape and field contracts | A place to store records |
| Validation and calculation code (`scripts/`) | Repeatable structural checks, relationship checks and deterministic calculations | A source of game facts |
| Documentation (`docs/`, domain READMEs) | Navigation, explanations, definitions, architecture and maintenance instructions | A competing source of truth |
| Dropbox Research Library | Source evidence, long-form research, dated captures, audit narratives and revision history | A second structured database or a place to maintain competing normalized tables |

## 2. Record lifecycle and authority

Use this sequence when adding or maintaining information:

1. **Evidence** — retain the source URL, source title, capture date, game/build scope and relevant raw excerpt or capture in the evidence archive.
2. **Source capture** — transcribe the source faithfully into a source-native structured record. Preserve source-native names, IDs, ordering and wording where meaningful.
3. **Normalized entity/fact** — assign stable internal IDs and normalize names/types without overwriting the source-reported value. Keep aliases and source-native identifiers.
4. **Relationships** — connect entities through explicit typed references (for example, form-to-skill, facility-to-formula, formula-to-input item, and formula-to-output item).
5. **Derived result** — calculate from declared source/normalized inputs and a named method. Store input IDs, method/version and output scope.
6. **Presentation** — document where the record lives and how to interpret it. Do not copy the full record into Markdown.

Not every fact needs every stage. A direct source-backed catalogue may be both the source capture and the current normalized lookup layer, but its authority and limitations must be explicit.

## 3. Required distinctions

Keep these concepts separate in both schemas and documentation:

- Source-reported value vs normalized value vs calculated value.
- Stable internal ID vs display name vs source-native ID.
- Entity vs relationship/edge vs event/history record.
- Consumed input vs primary output vs byproduct vs unlock gate.
- Facility unlock vs facility level vs placement cap vs upgrade cost vs power draw.
- Workload vs processing duration vs fixed timer vs growth duration vs hauling/transfer duration.
- Source fact vs inferred candidate vs disputed value vs unknown.
- Complete game catalogue vs player-selected configuration.
- Current record vs historical snapshot vs superseded record.

Null means unknown/not supplied/not applicable according to the field contract. It must never silently mean zero, false, or absent from the game.

## 4. Domain ownership map

| Domain | Owns | Current structured home |
|---|---|---|
| Aniimo identity | Forms, species/roster entries, aliases and identity joins | `data/aniimo/forms/`, `roster/` |
| Aniimo capabilities | Skill and trait definitions and their links to forms | `data/aniimo/skills/`, `traits/`, form crosswalks |
| Homeland facilities | Facility identity, class, unlock/level/power/slot specifications and documentation coverage | `data/homeland/facilities/` |
| Homeland production | Item identities, formulas, input/output/byproduct/dependency relationships | `data/homeland/resources/` |
| Homeland resource cycles | Source-native crop, mine, well and woodland production records | `data/homeland/resources/resource-production-source-catalogue.json` |
| Homeland work eligibility | Exact-form work-ability assignments and identity joins | `data/homeland/work-abilities/` |
| Homeland staffing | Worker suitability rules, demand crosswalks, calculated capacity and staffing plans | `data/homeland/worker-suitability/` |
| Homeland progression | RV costs and progression requirements | `data/homeland/rv-progression/` |
| Player progression | In-game quest/reward and progression records only | `data/progression/` |
| World systems | Weather-linked spawns and other world-system assignments | `data/systems/` |
| Version history | Version/season changes and their impact on mechanics | `data/version-history/` |
| Research operations | Source-monitor configuration and mutable monitoring state | `data/research-monitor/` |
| Database governance | Dataset inventory, placement inventory and database-level registries | `data/governance/` |

**Placement warning:** `data/progression/foundation-progress-register.json` is currently classified in the dataset catalogue as a project-progress register, not player progression. Treat it as a known misplacement and move it only after all links, schemas, workflows and consumers have been checked and updated.

## 5. Canonical dataset pattern

For each domain, prefer a small set of clearly differentiated records:

- **Entity catalogue:** one record per stable entity, with stable primary key.
- **Source capture:** source-native observations retained independently when source structure differs from normalized entities.
- **Relationship catalogue:** typed links between stable IDs; do not duplicate linked entity descriptions.
- **Derived dataset:** generated output with declared inputs, method, scope and generation date.
- **Audit/history:** conflicts, changes and unresolved decisions; never silently overwrite canonical facts.
- **Registry/index:** routing, ownership and dataset metadata only; not a duplicate of domain records.

A dataset's file name, primary key, record role, authority status, schema and functional consumer-role contract must agree. The catalogue records use cases, not application-specific integration status. If the metadata do not agree, correct the catalogue and schema before adding more records.

## 6. Naming, identifiers and schema rules

- Use stable, opaque IDs for internal entities; never use a display name as a foreign key.
- Keep source-native IDs in separate fields and preserve aliases as arrays with source context.
- Use singular, domain-specific names for entity types and explicit names for relationship types.
- Use ISO 8601 dates and timestamps with timezone where time-of-day matters.
- Use explicit units in field names or metadata (for example, `duration_seconds`, `power_watts`, `quantity` plus `unit`).
- Represent repeated relationships as arrays or dedicated edge records, not comma-separated strings.
- Give every derived record a reproducible input set and method identifier.
- Keep schemas permissive enough to preserve real source variation, but require stable IDs, declared types and provenance where the record role needs them.
- Never force two unlike concepts into one field merely to make files look uniform.

## 7. Where new information goes

| New information | Destination |
|---|---|
| A new source page or source-native capture | Dropbox evidence archive; structured source capture in the owning `data/<domain>/` folder when useful for querying |
| A new normalized entity | The owning entity catalogue; update its schema and dataset catalogue entry |
| A relationship between existing entities | The owning relationship/crosswalk dataset; reference stable IDs |
| A recipe, resource formula or dependency | Homeland production/resource datasets; preserve source-native formula row separately from normalized graph relationships |
| A calculation or recommendation | Derived dataset plus reproducible calculation script; never overwrite source values |
| A conflict or unresolved identity | Reconciliation/audit record with candidate links and explicit unresolved status |
| A project task, audit milestone or filing decision | Governance documentation/registry, not a gameplay domain |
| A player-specific selection or plan | Separate configuration layer, never inside the complete game catalogue |

## 8. Migration safety

No file is moved, renamed or deleted until all of the following have been checked:

1. Markdown links and relative paths.
2. JSON registry/catalogue paths.
3. Schema mappings and validation workflow references.
4. Python scripts, build scripts and automated jobs.
5. External imports and consumer references.
6. Dropbox cross-links and any documented canonical path.
7. Git history and rollback route.

Move one bounded domain batch at a time. Update all inbound references in the same change, run schema and integrity checks, then read back the final paths. Keep source evidence; archive or supersede rather than destroy.

## 9. Current structural priorities

1. Complete the safe ownership migration for the misfiled project-progress register after exhaustive inbound-reference scanning.
2. Extend provenance audits for RV costs, quest rewards and field-level facility specifications; 47 of 60 datasets remain unaudited.
3. Reconcile Aniimo form and roster identities, keeping the 150 suffix-normalized candidates and 54 unmatched profiles explicit.
4. Expand stable-ID relationship checks across the remaining domains; production items and work-ability assignment rows now have record-level links.
5. Reconcile all foundation landing pages and domain READMEs against the 60-dataset catalogue; the Aniimo data entry page has been simplified.
6. Define calculation-ready contracts for units, inputs, timing modes, dependencies and missing-data behavior.
7. Reduce redundant indexes and snapshots only after canonical authority and inbound references are proven; validate after each bounded migration batch.

## 10. Completion standard

The foundation is coherent when a maintainer can answer, without searching through unrelated notes:

- What is the canonical record for this entity or mechanic?
- What source supports it, and what build/date does it describe?
- What stable ID links it to related records?
- Is it source-reported, normalized, derived, disputed or unknown?
- Which schema and integrity checks govern it?
- Where is its history, and what would need updating if it changes?

Do not publish an overall completion percentage until each domain has explicit acceptance criteria and a measured denominator.
