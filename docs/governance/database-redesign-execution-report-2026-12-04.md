# Aniimo Database Redesign — Execution Report
**Snapshot:** 2026-12-04
**Status:** IN PROGRESS — architecture and inventory established; migration and validation remain open.

## Executive assessment
The redesign is no longer at the concept stage. The repository already contains an 11-domain foundation map, a database placement audit, a path-by-path machine-readable inventory, a cross-domain dataset catalogue, domain registries and a Homeland question-first data model. The next task is controlled implementation: repair the remaining ownership and navigation problems, formalize schemas and references, verify integration, then expose the foundation cleanly through Floot.

This report does not declare the database complete. Existing audit counts are retained as recorded snapshots: GitHub 320 tracked files across 56 directories; Dropbox Research Library 182 files / 208 objects. These counts are not independently recounted in this report.

## Current architecture
- Dropbox Research Library: permanent narrative foundation, source captures, evidence, long-form audits and history.
- GitHub Pheonnes/aniimo-research: canonical structured data, schemas, validation, calculation code and technical indexes.
- Floot: application and user-facing interface; consumes GitHub canonical records and must not become a competing source of truth.
- Notion: retired. Do not access, search, update or synchronize it. Preserved Notion-derived Dropbox snapshots are historical evidence only.

Hierarchy: Project foundation → 11 game foundations → subpages → catalogues → canonical records → linked evidence, calculations, dependencies and history. One canonical home per fact; indexes link rather than duplicate.

## Work already established
1. Eleven game foundations and their navigation entry point are defined.
2. GitHub's 320 tracked files and Dropbox's 182 Research Library files have recorded path-by-path ownership classifications.
3. The placement audit identifies specific relocation candidates rather than recommending indiscriminate moves.
4. A cross-domain catalogue covers the structured JSON data files and distinguishes source captures, canonical candidates, reconciliation, derived outputs, navigation, templates, operational state and governance.
5. Homeland has a question-first lookup guide and separate layers for facilities, items/formulas/dependency edges, resource cycles, RV costs, work-ability eligibility and calculated worker suitability.
6. The current Homeland production graph documents 240 item identities, 198 formula records, 327 consumed-input edges, 198 primary-output edges, 59 resource formula links, 40 downstream-consumer links and 2 byproduct rules. These are different record types and must not be summed as unique entities.
7. Aniimo data separates form transcription, roster/index captures, skill definitions, trait definitions and cross-source reconciliation.
8. The architecture explicitly retires the former uncalibrated 85% overall-completion figure. No new overall percentage should be published until all denominators and acceptance criteria are defined.

## Remaining work — ordered execution plan
### Phase 1 — Navigation and ownership cleanup
- Reconcile the 11 foundation landing pages against the actual catalogue inventory.
- Finish the data/ and docs/ navigation maps so every canonical dataset has a clear entry point.
- Review all placement candidates in data/governance/database-placement-inventory-2026-12-04.json.
- Prepare link-safe moves for Aniimo source captures and reconciliation batches, misfiled research-progress data, schemas, Homeland audit/system references and facility-specific recipe catalogues.
- Update every inbound Markdown link, registry path, schema reference, app import and workflow path before moving any file.
- Preserve original Git history where possible; do not delete source evidence or create duplicate authoritative copies.

### Phase 2 — Canonical data contracts
- Define a consistent metadata envelope: stable record ID, domain, record type, source-native ID/name, aliases, source URL, source publication/capture dates, game build/version, evidence class, verification status, effective period, supersession links and last-reviewed date.
- Add schemas for datasets currently lacking formal validation, prioritizing Aniimo roster, work-ability assignments, RV costs, worker-suitability outputs, facility specifications and cross-domain catalogue metadata.
- Define stable foreign-key relationships and uniqueness rules for species/forms, skills/learners, traits, facilities, items, formulas, inputs/outputs, workers, progression gates and evidence.
- Keep source-reported values, normalized identities, calculated values and recommendations separate. Unknown/null is not zero.

### Phase 3 — Data integrity and calculation readiness
- Run schema validation against the exact declared schema version for each eligible dataset.
- Check duplicate IDs, duplicate natural keys, broken references, missing required provenance, stale summary counts and unregistered data files.
- Validate dependency graph reachability and recipe input/output integrity.
- Ensure timing concepts remain separate: workload, worker processing time, fixed Electric timer, crop growth, environmental wait, preparation/harvest, hauling and storage.
- Calculate only from documented inputs. Do not spend effort testing calculations against the game when underlying source values are absent or known to be inaccurate; flag missing/uncertain inputs and calculate clearly labelled scenarios where useful.

### Phase 4 — Dropbox foundation consolidation
- Make Dropbox's Research Library easier to navigate by foundation and subpage, with concise landing pages and catalogue indexes.
- Separate current canonical narrative documentation from dated audits, source snapshots, migration records and superseded history.
- Ensure each Dropbox document points to its matching GitHub structured dataset/schema where applicable.
- Reconcile Dropbox documents against GitHub without flattening or duplicating the full narrative archive.
- Verify every write by read-back; report any failed destination as UNSYNCED.

### Phase 5 — Floot application integration
- Give Floot read access to the complete canonical GitHub foundation, not a narrow subset of Aniimo or Homeland files.
- Load the dataset catalogue and domain registries first; load only relevant datasets for each screen.
- Join by stable IDs, never display names.
- Expose searchable navigation by foundation, catalogue, entity, mechanic, facility, recipe and item.
- Separate complete game catalogues from a player's selected operating facilities, roster and planner settings.
- Build a source/evidence view for every important value and show unknown, disputed and calculated states explicitly.
- Add calculation modules only after input schemas and references are defined.
- Verify the app against dataset contracts and representative known calculations.

## Completion gates
1. Every in-scope file has one clear owner, role and canonical path.
2. Navigation resolves to the current canonical record without dead or ambiguous links.
3. Every application-consumed dataset is registered and has an appropriate schema or documented validation exception.
4. IDs, references, provenance and generated counts pass automated checks.
5. Source evidence, normalized facts, calculations and recommendations remain distinguishable.
6. Dropbox and GitHub references are reconciled and every synchronization write is read-back verified.
7. Floot can discover and consume the full intended foundation without maintaining a competing data store.
8. A final audit records unresolved issues explicitly; no arbitrary overall completion percentage is used.

## Immediate next objective
Start with the highest-leverage safe implementation: finish the cross-domain dataset/schema contract and prepare a link-safe relocation manifest. Do not bulk-move files until references and consumers are checked. Then implement migrations in small domain batches, validating and reading back after each batch.

## Known limitations in this report
This is an implementation assessment based on the current GitHub README, foundation navigation, placement audit, dataset catalogue guide, Aniimo/Homeland data guides and selected Dropbox governance/evidence documents. It is not a fresh verification of every one of the 502 inventoried files, and it does not claim that relocation, validation or Floot integration has been completed.

## 3. Dataset contract snapshot — 2026-12-04

A direct read of data/dataset-catalogue.json found 55 registered JSON datasets, 13 file-to-schema mappings, zero formal validation claims, and explicit downstream-consumer mappings on 10 datasets; 45 have no consumer mapping yet. The dataset catalogue guide's domain total was corrected from 53 to 55 and its Database governance count from 1 to 2.

The existing GitHub Actions validation workflow checks JSON syntax and Python compilation only. It does not execute JSON Schema validation or foreign-key/reference checks. The presence of 13 schema mappings must therefore not be described as validation success.

The placement inventory records 320 GitHub files and 182 Dropbox files. Earlier 310/317 GitHub counts in the optimization plan were reconciled as stale inventory snapshots and corrected to the 320-file inventory. A later live repository tree may be larger as new records are committed.

**Highest-priority DB-O1 blockers:** complete field-level provenance coverage; declare exact downstream consumers for the 45 unmapped datasets; add/assign missing schemas; implement schema-conformance and reference-integrity validation; and reconcile all record-count summaries from the canonical catalogue rather than hand-maintained prose.


## 4. Floot integration baseline — inspected 2026-12-04

The existing Aniimo Optimization Companion project is present in Floot. Its development knowledge notes include substantial extracted Dropbox and GitHub material, but those notes are not runtime database feeds. The current root page fetches only three JSON feeds: the RV staffing baseline, RV ability-demand crosswalk and Polisher recipe rates. Its 29-facility selection list is hardcoded in the page, and the recipe planner currently wires the Dance Pad Polisher only. The source panel links a limited set of Dropbox documents and the app labels the GitHub feed as connected.

Therefore, Floot has broad development reference context but does **not yet consume the full canonical foundation at runtime**. The next integration step is to make the app read the dataset catalogue and domain registries, then add indexed, searchable access to all relevant foundation datasets and facility/recipe/resource records. Keep the existing local-only roster and active-facility preferences separate from canonical game data; do not upload them implicitly.


## 5. DB-O1 schema validation milestone — 2026-12-04

A JSON Schema validation runner is now committed at `scripts/validate_data_schemas.py` and wired into `.github/workflows/data-validation.yml`. It validates the catalogue itself, checks registered data-file inventory and schema paths, and validates each mapped dataset using an explicit `schema_validation_mode` (`document` or `records`).

Four additional schema contracts were added for Homeland work-ability assignments, RV upgrade costs, main-story quest rewards and weather-linked spawn assignments. The shared work-ability schema covers the consolidated 585-row catalogue and 13 category capture datasets.

**Verified result:** GitHub Actions run 47331731495 completed the schema-validation, JSON-parse and Python syntax steps successfully. All 30 schema-mapped datasets passed. The catalogue now records 30 mappings and 30 formal validation claims. Twenty-five of the 55 registered datasets remain without a formal schema mapping.

A failed intermediate run exposed two contract mismatches in the quest reward metadata; the schema was corrected to reflect the actual source object/string variants, and the subsequent validation step passed. This is a schema/data alignment fix, not a change to the underlying game data.


## 6. DB-O1 schema coverage expansion — 2026-12-04

The schema catalogue has expanded from 30 to 38 mapped datasets. New coverage includes:
- 14 Homeland work-ability datasets using one shared row-shape contract (the 585-row consolidated assignment catalogue plus 13 ability-specific captures).
- RV upgrade cost ledger.
- Main-story quest rewards.
- Weather-linked spawn and Prismana assignments.
- Worker-suitability reference model.
- RV staffing capacity baseline.
- RV ability-demand crosswalk.
- RV production staffing plan.
- Facility navigation registry.
- Resource-production source catalogue.
- Work-ability category census.
- Aniimo roster source-census reconciliation.

The first validation pass surfaced real shape differences: the worker-suitability model stores ability-level rosters as arrays, the staffing baseline's method is structured, and the resource catalogue uses output IDs for Mine rows rather than formula IDs. The schemas were adjusted to preserve those source structures instead of forcing the data into an incorrect normalized shape.

**Verified result:** GitHub Actions run 47332169568 completed the mapped-dataset validation step successfully for all 38 mapped datasets. The catalogue records 38 schema mappings and 38 passing validation claims. **17 of 55 datasets remain unmapped.**


## 7. DB-O1 schema coverage completed — 2026-12-04

The dataset catalogue now maps every one of the 55 registered structured JSON datasets to a formal JSON Schema. The final 17 mappings cover Aniimo cross-source audit batches and summaries, the cross-platform placement inventory, Homeland dataset and facility registries, controlled-test contracts and templates, project foundation progress, research-monitor configuration/state and Season 1 impact history.

The first full-inventory CI pass exposed five contract mismatches. The schemas were corrected to match the actual stored data types: source-system inventory metadata is an object; optional dataset-registry exclusions are not mandatory; controlled-test field contracts and maintenance rules are objects; and the season checklist status accepts the source's string representation. All corrections preserve source data without forcing a false shape.

**Verified result:** GitHub Actions run 47332602887 completed successfully. It reports **55 schema-mapped datasets, 55 passing datasets, and 55 registered datasets**. The workflow also completed JSON parsing and Python syntax checks successfully.

The catalogue now records 55 schema mappings and 55 passing validation claims for the 2026-12-04 CI run. This closes the structural schema-mapping portion of DB-O1. It does **not** close semantic integrity: stable cross-file foreign keys, duplicate natural-key checks, source-field provenance completeness and consumer/runtime mappings remain separate work.


## 8. DB-O1 integrity milestone — 2026-12-04

Added `scripts/validate_data_integrity.py` to check catalogue record counts where the primary collection is unambiguous, applicable primary-key uniqueness, facility registry/specification parity, and production graph references across items, formulas, facilities, inputs, outputs, resource links, byproducts and downstream-consumer edges.

The first run exposed two stale metadata counts: the cross-domain dataset catalogue listed 54 records instead of 55, and the Homeland dataset registry listed 11 instead of 12. Both catalogue counts were corrected; the source datasets were not modified.

**Verified result:** GitHub Actions run 47333103339 passed schema validation for 55/55 datasets and all 141 cross-dataset integrity checks. JSON parsing and Python syntax checks also passed.

The current pipeline now checks structural schemas and a defined subset of semantic relationships. Remaining DB-O1 work includes field-level provenance coverage, explicit current-versus-planned consumer mappings, broader natural-key uniqueness and relationship coverage for the remaining domains.


## 9. DB-O1 consumer and runtime mapping — 2026-12-04

The cross-domain catalogue now declares consumer relationships for all 55 datasets. Every entry also has a `floot_runtime_status` that separates actual runtime use from planned use and non-runtime material. The resulting distribution is: 2 live runtime feeds, 13 planned runtime feeds, 32 reference-only datasets, 5 project-operations datasets and 3 test-capture datasets.

The two current Floot feeds are the RV staffing baseline and RV ability-demand crosswalk. The other 13 planned runtime datasets are not claimed to be connected yet. The catalogue schema now requires the runtime classification and summary counts; the CI schema runner checks that the summary matches the 55 individual entries.

**Verified result:** GitHub Actions run 47333505717 passed all 55 schema validations, the 141 cross-dataset integrity checks, JSON parsing and Python syntax checks.

DB-O1 now has complete file ownership/catalogue coverage, formal schema coverage, a defined runtime-consumer map and automated structural/reference checks. Remaining foundation work moves to deeper field-level provenance, source-authority reconciliation and expanding semantic joins to more domains.


## 10. DB-O2 initial identity join — 2026-12-04

Created `data/homeland/work-abilities/aniimo-form-identity-crosswalk.json` to connect Homeland's exact-form work-ability assignments to the Aniimo form catalogue without altering either source dataset.

The 585 assignment rows resolve to 261 unique species-form pairs. The crosswalk records 57 exact matches, 150 suffix-normalized candidates (the source label plus the literal suffix " Form"), 54 unmatched profiles and zero ambiguous matches. Every matched record points to a stable `form_id`; unmatched and ambiguous records retain null IDs. The 150 suffix-normalized candidates are explicitly not claimed as independently verified identities.

The new dataset has a formal schema, is registered in the cross-domain catalogue and Homeland dataset registry, and is linked from the Homeland/work-abilities navigation pages.

**Verified result:** GitHub Actions run 47334273195 passed schema validation for all 56 datasets and 154 integrity checks, including crosswalk assignment totals, status counts and form-ID resolution. The CI run also passed JSON parsing and Python syntax checks.

The crosswalk is an identity-join aid. Its 54 unmatched profiles are not automatically errors: the 225-record form catalogue and 585-row work-ability source have different coverage. These gaps are now visible and preserved for deliberate reconciliation rather than silently discarded.


## 11. DB-O2 Aniimo skill/trait identity join — 2026-12-04

Created `data/aniimo/forms/form-skill-trait-identity-crosswalk.json` to connect Official Wiki form-detail captures with the canonical Aniimo form, skill and trait catalogues.

The crosswalk covers 50 detail records, 39 related form IDs in the 225-form subset, 11 records explicitly outside that subset, 253 skill links and 50 trait links. All 253 skill references resolve to unique skill IDs and all 50 trait references resolve to unique trait IDs. The source detail captures remain the evidence; the new dataset stores stable IDs and relationship context rather than duplicating descriptions.

The crosswalk is schema-mapped, registered in the dataset catalogue and linked from the Aniimo data and encyclopedia navigation. Its integrity checks confirm form, skill and trait IDs resolve to the canonical catalogues.

**Verified result:** GitHub Actions run 47334868968 passed schema validation for all 57 datasets and 166 integrity checks, including both cross-domain identity crosswalks. JSON parsing and Python syntax checks also passed.


## 12. DB-O2 Official Wiki roster identity join — 2026-12-04

Extended the Homeland work-ability identity crosswalk with Official Wiki roster-entry references. Exact normalized species-name joins link 235 of 261 unique species-form profiles to one roster entry. Twenty-four profiles have duplicate Official Wiki names and retain all candidate entry IDs without selecting one; two species names (Fennelun and Soleon) are absent from the current 130-entry index and remain unlinked.

This is a species-level index join, not a form-level match. It does not convert an ambiguous source number into a unique species identity or create form IDs where the 225-form catalogue has no record.

**Verified result:** GitHub Actions run 47335171350 passed all 57 schema validations and 691 integrity checks. The expanded integrity runner confirms every selected/candidate roster entry ID resolves, unique/ambiguous/missing counts match the crosswalk summary, and all prior form, skill, trait, facility and production graph references remain valid.


## 13. DB-O1 core provenance metadata audit — 2026-12-04

Added `scripts/validate_provenance_coverage.py` to GitHub Actions. The audit checks required record-level source metadata for 225 Aniimo form records, 355 skill records, 72 trait records, 23 weather spawn assignments and 18 Prismana assignments. It checks file-level source/capture metadata for the 585-row work-ability catalogue, 22 RV cost levels, 23 quest rewards and 21 RV staffing baseline rows. It also checks source paths and per-field status labels across 29 facility specifications, plus source paths on production formulas and dependency edges.

**Verified result:** GitHub Actions run 47335972455 passed 57/57 schema validations, 691 integrity checks and 22 core provenance-presence checks. JSON parsing and Python syntax checks also passed.

This is deliberately a metadata-presence audit, not a source-accuracy audit or full field-by-field lineage proof. The catalogue records 44 of 57 datasets as not yet audited for provenance. Specific remaining gaps include row-level lineage for work abilities, RV costs and quest rewards; field-specific source attribution in facility specifications; and item-level source lineage for the 240 production-graph item identities.


## 14. DB-O3 placement inventory refresh — 2026-12-04

Refreshed `data/governance/database-placement-inventory-2026-12-04.json` against the live GitHub repository tree. The prior 324-file inventory was missing 31 redesign artifacts added during this work: two identity crosswalks, 26 shared schemas and three validation scripts. All 31 new paths were classified with an explicit owner, type, current path, recommended path and KEEP disposition.

**Current inventory:** 355 GitHub files, 56 directories (411 tree entries), plus 182 Dropbox Research Library files. No source records were moved or deleted. Existing relocation candidates remain open until all inbound links, schema references, workflow consumers and app imports can be exhaustively checked. The refresh is inventory reconciliation, not completion of the migration phase.
