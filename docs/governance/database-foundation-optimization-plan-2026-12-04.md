# Aniimo Database Foundation Optimization Plan — 2026-12-04

**Record:** DB-FOUNDATION-OPT-2026-12-04  
**Status:** Architecture plan; no source values changed  
**Scope:** Organization, lookup, relationships, maintainability and application-readiness. This is not a factual re-verification exercise.

## 1. Current architecture baseline

The repository already has eleven game foundations, domain-specific JSON datasets, several Aniimo schemas, Homeland navigation registries, a progress register, a static application and calculation code. Dropbox is the narrative/evidence archive; GitHub is canonical for structured data, schemas, validation and calculations; Floot is the application layer; Notion is retired.

The 2026-12-04 placement audit classifies 320 tracked GitHub files and 182 Dropbox Research Library files. The structured-data directory now has a domain ownership index and the schema directory has a schema catalogue. These are inventory counts, not measures of factual completeness.

The foundation should be optimized in place. Do not create a second master database, flatten everything into one spreadsheet, or duplicate canonical facts in navigation pages.

## 2. Main structural issue to solve

The data is organized by domain and research batch, but a user or application still needs to know:
- Which dataset is canonical for a given entity or question.
- Which schema governs each dataset.
- Which stable IDs join records across foundations.
- Which values are source-reported, normalized, calculated, disputed or unknown.
- Which version/build and evidence records support a field.
- Which indexes are navigation-only versus authoritative data.
- Which calculated outputs depend on which input records.

This is a discoverability and relationship-contract problem, not a reason to re-research every fact.

## 3. Target architecture: five layers

### Layer A — Source and evidence
Preserve source-native values and exact provenance. Evidence records identify source, URL or capture, source date, game build/version scope, retrieval date, evidence class and the exact claim/field supported. Historical and superseded evidence remains queryable but is not silently treated as current.

### Layer B — Canonical entities and attributes
Maintain one canonical entity record per Aniimo/form, facility, item/resource, recipe, quest, progression gate, activity, region and other durable subject. Use stable project IDs; retain source-native IDs/names and aliases as attributes. Keep species identity separate from exact form, stage and mutable state.

### Layer C — Relationships and dependencies
Represent many-to-many facts as explicit relationship records rather than copied text or duplicated nested lists. Examples:
- form ↔ work ability ↔ level ↔ source
- recipe ↔ facility ↔ method ↔ input/output item
- resource producer ↔ output/co-output ↔ cycle/yield
- quest ↔ prerequisite ↔ reward ↔ region/NPC
- item ↔ acquisition route ↔ vendor/event/season
- worker instance ↔ personality ↔ assignment slot

Every relationship needs its own stable ID where it has independent provenance, conditions or version scope.

### Layer D — Calculations and scenarios
Keep formulas and derived results separate from source facts. Each calculation declares input record IDs, formula/version, units, scenario conditions, assumptions, and output. If an input is missing or disputed, return BLOCKED_BY_DATA or parallel scenarios; do not fill gaps with estimates. A calculation can be deterministic without claiming its input facts are verified.

### Layer E — Navigation and application views
Generate indexes, search views, dashboards and Floot screens from canonical datasets. These are views, not additional sources of truth. A player’s selected facilities and owned Aniimo are profile inputs layered over the complete game catalogue; they must never filter or overwrite the master reference data.

## 4. Shared record contract

Introduce a reusable metadata contract for canonical structured records. Domain schemas may extend it with their own required fields.

Required common metadata:
- `record_id`: stable project identifier.
- `record_type`: controlled entity or relationship type.
- `canonical_name`: normalized display name.
- `source_native_ids` and `aliases`: source identity preservation.
- `game_version_scope` / `build_scope`: version boundary; null only when genuinely unavailable.
- `record_updated`: last structured-record update date.
- `evidence_class`: controlled evidence classification.
- `verification_status`: explicit state; never inferred from transcription.
- `source_refs`: one or more evidence identifiers.
- `supersedes` / `superseded_by`: lineage when a record is replaced.
- `conflict_status`: none, open, resolved or not_assessed.

Field-level provenance is required when different attributes come from different sources or have different evidence states. Do not force every field to share the record's strongest evidence class.

## 5. Canonical registries and generated indexes

Create/maintain a small number of machine-readable registries:
1. **Dataset registry:** dataset ID, path, owning foundation/subpage/catalogue, schema path/version, primary key, record count, lifecycle state, update date and dependencies.
2. **Entity ID registry:** canonical ID, entity type, canonical name, source-native identifiers and aliases.
3. **Relationship registry:** relationship type, source/target entity types, join keys and condition/version fields.
4. **Evidence registry:** evidence ID, source, capture, date/build, evidence class and linked claim/record IDs.
5. **Calculation registry:** calculation ID, code/formula version, input datasets/fields, units, scenario requirements and output type.

Generate the human-facing navigation and app lookup indexes from these registries. Do not hand-maintain the same counts or paths in multiple places.

## 6. Lookup experience

The database should answer common questions through direct routes:
- “How long does wheat grow?” → Farmland crop record → growth duration by watering condition → evidence.
- “What does this facility produce?” → Facility record → recipe/method relationships → output items.
- “What do I need for this recipe?” → Recipe record → input item edges → quantities and dependencies.
- “Which Aniimo can work here?” → Facility requirement → ability roster → exact form records.
- “What if I do not operate this facility?” → Exclude it from the active plan; retain the full facility catalogue.
- “What should I produce next?” → Calculation view using the player's RV, selected facilities, owned roster and target.

The answer path should show the value, unit, conditions, version scope, evidence status and link to the canonical record without requiring the user to read the full research archive.

## 7. Optimization sequence

### DB-O1 — Dataset and schema registry
Inventory every structured file; assign owner, primary key, schema, record count, lifecycle state and downstream consumers. Flag unregistered or duplicate-purpose datasets. Do not merge until field semantics and provenance are compared.

### DB-O2 — Stable ID and relationship audit
Identify missing IDs, inconsistent join keys, source-native aliases and relationships currently embedded as prose. Define canonical joins before bulk data movement.

### DB-O3 — Shared metadata contract
Add the common metadata definition and map each existing domain schema to it. Preserve domain-specific fields and existing source evidence. Migrate in small batches with read-back.

### DB-O4 — Generated navigation and lookup
Build indexes from the dataset/entity registries. Remove hand-copied counts and duplicated navigation facts only after generated replacements are validated.

### DB-O5 — Calculation input contracts
For each calculator, declare exact input datasets, units, conditions, missing-data behavior and output status. Separate complete-game catalogues from player-selected operating scenarios.

### DB-O6 — App/Floot integration contract
Publish stable read-only data endpoints or repository paths, field definitions, example queries and update rules. The app consumes canonical structured records; Dropbox remains an archive and is not a runtime dependency.

### DB-O7 — Structural release audit
Run JSON/schema validation, ID uniqueness, foreign-key/reference integrity, duplicate-purpose detection, stale-index checks, provenance coverage and calculation-input completeness. Report results by dataset and foundation.

## 8. Non-goals and safeguards

- Do not re-test game facts merely to prove the database structure.
- Do not overwrite conflicting source values with a preferred guess.
- Do not mark missing app functionality as missing research.
- Do not count a navigation entry as a populated catalogue.
- Do not infer whole-game completion percentages from partial domains.
- Do not delete, bulk-move or merge Dropbox records during structural optimization.
- Do not treat a derived calculation as evidence that its input values are correct.
- Do not expose provisional calculations as verified recommendations.

## 9. Current execution status and immediate next action

### DB-O1 — Inventory and ownership

**Status: first-pass file-level dataset catalogue completed for all 55 structured JSON files; DB-O1 remains in progress for field-level provenance, full downstream-consumer mapping and formal validation.** The current file-by-file placement inventory covers 320 GitHub files and 182 Dropbox files. The [structured-data directory guide](../../data/README.md) routes each data domain, and the [schema catalogue](../../schemas/README.md) identifies current and legacy schema locations. The Homeland-specific [dataset registry](../../data/homeland/dataset-registry.json) defines eleven domain datasets and their update contracts.

The [cross-domain dataset catalogue](../../data/dataset-catalogue.json) now records all 55 structured JSON files, including owner, record role, primary collection/key, record count where meaningful, schema mapping, provenance status and notes. The [catalogue guide](cross-domain-dataset-catalogue-2026-12-04.md) explains the record layers. A formal [dataset catalogue schema](../../schemas/dataset-catalogue.schema.json) now defines its metadata contract; formal validation remains pending. Remaining DB-O1 work is to complete field-level provenance review, exact foreign-key/consumer mapping, and formal schema validation; empty consumer mappings and unmapped schemas remain explicit gaps. Do not mark a dataset schema-validated merely because a schema file exists.

### Immediate next action — finish DB-O1 dataset metadata

Build the cross-domain dataset register from the existing structured files. For each data file, capture its owner, record role, primary collection and key, record count where meaningful, schema mapping, provenance coverage, validation state, consumers and update rule. Keep source captures, audits, canonical records, derived outputs and operational state visibly distinct. Do not infer a schema or claim validation where none exists.

After DB-O1 is complete, proceed to DB-O2 with the Homeland facility specification layer. Keep the 29-facility navigation registry lightweight and add a separate canonical specification dataset with field-level provenance. This creates the stable join point for recipes, RV unlocks, work abilities, staffing, utilities and logistics.

**Acceptance:** every structured data file has a declared owner and role; dataset/schema coverage and validation status are explicit; all facility IDs join to source-backed specifications or localized unknowns; no source facts are duplicated or silently inferred.


## 10. 2026-12-04 reconciliation update

The current machine-readable dataset catalogue contains **55** entries and its summary records 13 schema mappings, zero formal validation claims, and explicit downstream consumers for 10 of 55 datasets (45 remain unmapped or not explicitly declared). The domain summary now totals 55; the human-readable catalogue guide was corrected to match.

The placement audit and machine-readable inventory record 320 GitHub files and 182 Dropbox files. Earlier 310/317 GitHub counts in this plan are stale snapshot figures and are superseded by the 320-file placement inventory. The live repository tree may be larger because new governance artifacts are added after inventory snapshots; do not compare a later live tree count to an earlier inventory without a new dated inventory.

The current GitHub Actions workflow validates that JSON files parse and Python scripts compile. It does **not** validate JSON files against JSON Schema. Therefore, the zero formal schema-validation claims remain correct. Add actual schema-conformance and reference-integrity checks before marking DB-O1 complete.
