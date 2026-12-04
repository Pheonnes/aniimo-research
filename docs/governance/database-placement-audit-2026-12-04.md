# Database Placement Audit — 2026-12-04

**Purpose:** Determine what each existing record is for, where it belongs, and which records are in the wrong layer or mixed with unrelated material. This is an ownership/placement audit, not a bulk move operation.

## Inventory scope

- GitHub: **355 tracked files**, 56 directories (411 tree entries total), including this audit and its machine-readable inventory.
- Dropbox Research Library: **182 files**, 208 total file/folder objects.
- Notion: retired; preserved exports are historical evidence only.
- No source records were moved or deleted during this audit. The original 324-file inventory was refreshed after 31 redesign artifacts were added; all 31 were classified as KEEP in their correct current locations.
- Exact path-by-path classifications are in [database-placement-inventory-2026-12-04.json](../../data/governance/database-placement-inventory-2026-12-04.json).

## 1. What belongs where — canonical ownership

| Domain / layer | Canonical home | Put here | Do not put here |
|---|---|---|---|
| Project governance | `docs/governance/`, `data/governance/` | Filing rules, dataset registry, source-of-truth rules, project progress, platform migration audits | Game mechanic values or player progression costs |
| Foundation navigation | `docs/foundations/` | Short domain entry points and cross-foundation architecture | Detailed source tables, recipe rows or duplicate domain content |
| Aniimo entity data | `data/aniimo/` | Canonical species/form records, skill/trait definitions, exact-form attributes | Batch audit prose or unrelated economy records |
| Aniimo references | `docs/aniimo/` | Form identity, evolution, abilities, traits and encyclopedia explanations | Primary machine-readable entity tables duplicated from JSON |
| Combat | `data/combat/`, `docs/combat/` | Matchups, combat mechanics, team optimization | Homeland production/staffing data |
| Homeland facility data | `data/homeland/facilities/` | Facility identity, levels, unlocks, slots, power, storage, environment, placement and upgrades | Recipe ingredient edges or worker roster rows |
| Homeland production | `data/homeland/resources/` and normalized recipe graph | Canonical items, formulas, consumed-input/output edges, resource-cycle rows | Narrative audits as the only source of recipe quantities |
| Homeland recipe references | `docs/homeland/facilities/<facility>/`, `docs/homeland/recipes/` | Facility-specific recipe catalogues and cross-facility dependency chains | General raw-resource source manifests |
| RV/player progression | `data/progression/`, `docs/progression/`; Homeland RV costs under `data/homeland/rv-progression/` | RV costs, quest gates, rewards, progression dependencies | Research project completion status |
| Worker eligibility | `data/homeland/work-abilities/` | Exact Aniimo form + ability + level rows | Calculated best-worker recommendations |
| Staffing calculations | `data/homeland/worker-suitability/` | Worker efficiency mechanics, calculated RV plans, test definitions and derived recommendations | Canonical ability roster rows duplicated as a second roster |
| Items and economy | `data/items-economy/`, `docs/items-economy/` | Item identity, currency, vendor, acquisition, held-item value | Facility recipe mechanics |
| Game systems | `data/systems/`, `docs/systems/` | Weather, world systems and cross-domain mechanics | Version audit history |
| Version history | `data/version-history/`, `docs/version-history/` | Patch/season changes, effective dates and impact audits | Current unversioned canonical values without provenance |
| Research operations | `data/research-monitor/`, `scripts/`, `.github/workflows/` | Source watch, automation state, workflow configuration | Canonical game facts |
| Application | `app/`, `docs/app/` | UI, calculation implementation, app-specific configuration and integration docs | Competing copies of canonical reference data |
| Permanent narrative foundation and evidence archive | Dropbox Research Library domain folders; `09 - Sources and Evidence/`; `08 - Version History and Audits/` | Current narrative foundation, detailed source captures, long-form audits, provenance and historical snapshots | A second competing structured-data store or unreviewed Notion export as current truth |

## 2. Current repository placement findings

### Move/reclassification candidates (review before changing paths)

| Current path | Correct owner / destination | Why |
|---|---|---|
| `data/aniimo/forms/cross-source-audit-official-wiki-vs-aniimoverse-001-010.json` | `data/aniimo/reconciliation/cross-source-audit-official-wiki-vs-aniimoverse-001-010.json` | Audit result is reconciliation, not a canonical form record. |
| `data/aniimo/forms/cross-source-audit-official-wiki-vs-aniimoverse-011-020.json` | `data/aniimo/reconciliation/cross-source-audit-official-wiki-vs-aniimoverse-011-020.json` | Audit result is reconciliation, not a canonical form record. |
| `data/aniimo/forms/cross-source-audit-official-wiki-vs-aniimoverse-021-030.json` | `data/aniimo/reconciliation/cross-source-audit-official-wiki-vs-aniimoverse-021-030.json` | Audit result is reconciliation, not a canonical form record. |
| `data/aniimo/forms/cross-source-audit-official-wiki-vs-aniimoverse-031-040.json` | `data/aniimo/reconciliation/cross-source-audit-official-wiki-vs-aniimoverse-031-040.json` | Audit result is reconciliation, not a canonical form record. |
| `data/aniimo/forms/cross-source-audit-official-wiki-vs-aniimoverse-041-050.json` | `data/aniimo/reconciliation/cross-source-audit-official-wiki-vs-aniimoverse-041-050.json` | Audit result is reconciliation, not a canonical form record. |
| `data/aniimo/forms/cross-source-audit-summary-001-040.json` | `data/aniimo/reconciliation/cross-source-audit-summary-001-040.json` | Audit result is reconciliation, not a canonical form record. |
| `data/aniimo/forms/cross-source-audit-summary-001-050.json` | `data/aniimo/reconciliation/cross-source-audit-summary-001-050.json` | Audit result is reconciliation, not a canonical form record. |
| `data/aniimo/forms/official-wiki-base-form-details-001-010.json` | `data/aniimo/source-records/official-wiki-base-form-details-001-010.json` | Source captures should be separate from normalized canonical form catalogue. |
| `data/aniimo/forms/official-wiki-base-form-details-011-020.json` | `data/aniimo/source-records/official-wiki-base-form-details-011-020.json` | Source captures should be separate from normalized canonical form catalogue. |
| `data/aniimo/forms/official-wiki-base-form-details-031-040.json` | `data/aniimo/source-records/official-wiki-base-form-details-031-040.json` | Source captures should be separate from normalized canonical form catalogue. |
| `data/aniimo/forms/official-wiki-base-form-details-041-050.json` | `data/aniimo/source-records/official-wiki-base-form-details-041-050.json` | Source captures should be separate from normalized canonical form catalogue. |
| `data/aniimo/forms/official-wiki-detail-samples-2026-12-03.json` | `data/aniimo/source-records/official-wiki-detail-samples-2026-12-03.json` | Source captures should be separate from normalized canonical form catalogue. |
| `data/aniimo/forms/official-wiki-form-details-021-030.json` | `data/aniimo/source-records/official-wiki-form-details-021-030.json` | Source captures should be separate from normalized canonical form catalogue. |
| `data/aniimo/roster/source-census-reconciliation-2026-12-03.json` | `data/aniimo/reconciliation/source-census-reconciliation-2026-12-03.json` | Census reconciliation is cross-source evidence, not roster entity data. |
| `data/aniimo/schemas/form-record.schema.json` | `schemas/aniimo/form-record.schema.json` | Schemas should live in shared schema namespace; update schema references before moving. |
| `data/aniimo/schemas/official-wiki-base-form-detail.schema.json` | `schemas/aniimo/official-wiki-base-form-detail.schema.json` | Schemas should live in shared schema namespace; update schema references before moving. |
| `data/aniimo/schemas/official-wiki-detail-record.schema.json` | `schemas/aniimo/official-wiki-detail-record.schema.json` | Schemas should live in shared schema namespace; update schema references before moving. |
| `data/aniimo/schemas/official-wiki-form-detail.schema.json` | `schemas/aniimo/official-wiki-form-detail.schema.json` | Schemas should live in shared schema namespace; update schema references before moving. |
| `data/aniimo/schemas/official-wiki-index-entry.schema.json` | `schemas/aniimo/official-wiki-index-entry.schema.json` | Schemas should live in shared schema namespace; update schema references before moving. |
| `data/aniimo/schemas/skill-definition-source-record.schema.json` | `schemas/aniimo/skill-definition-source-record.schema.json` | Schemas should live in shared schema namespace; update schema references before moving. |
| `data/aniimo/schemas/trait-definition-source-record.schema.json` | `schemas/aniimo/trait-definition-source-record.schema.json` | Schemas should live in shared schema namespace; update schema references before moving. |
| `data/progression/foundation-progress-register.json` | `data/governance/foundation-progress-register.json` | Tracks research completion, not player/game progression. |
| `docs/catalogues/aniimoverse-skills-traits-aniilog-catalogue-baseline-2026-12-03.md` | `docs/aniimo/abilities-traits/aniimoverse-skills-traits-aniilog-catalogue-baseline-2026-12-03.md` | Skills/traits catalogue belongs with Aniimo ability/trait domain, not generic catalogue bucket. |
| `docs/homeland/foundations/aniimax-six-unverified-output-row-register-2026-12-02.md` | `docs/homeland/audits/aniimax-six-unverified-output-row-register-2026-12-02.md` | Unverified source-row register belongs with evidence audits. |
| `docs/homeland/foundations/blazing-stove-formula-lifecycle-audit-2026-12-02.md` | `docs/homeland/audits/blazing-stove-formula-lifecycle-audit-2026-12-02.md` | Dated facility formula audit. |
| `docs/homeland/foundations/chimney-kiln-rv-ore-chain-reconciliation-2026-12-02.md` | `docs/homeland/audits/chimney-kiln-rv-ore-chain-reconciliation-2026-12-02.md` | Cross-source ore-chain reconciliation. |
| `docs/homeland/foundations/economy-logistics.md` | `docs/homeland/systems/economy-logistics.md` | Durable system reference belongs in a systems/foundations area, not mixed with audit records. |
| `docs/homeland/foundations/facility-index.md` | `docs/homeland/facilities/README.md` | Facility navigation belongs with the facility catalogue. |
| `docs/homeland/foundations/farmland-30-vs-40-minute-growth-time-conflict-2026-12-02.md` | `docs/homeland/audits/farmland-30-vs-40-minute-growth-time-conflict-2026-12-02.md` | Explicit source conflict belongs in the audit area. |
| `docs/homeland/foundations/farmland-cross-source-scope-reconciliation-2026-12-02.md` | `docs/homeland/audits/farmland-cross-source-scope-reconciliation-2026-12-02.md` | Source reconciliation belongs in the audit area. |
| `docs/homeland/foundations/growables-raw-materials.md` | `docs/homeland/systems/growables-raw-materials.md` | Durable system reference belongs in a systems/foundations area, not mixed with audit records. |
| `docs/homeland/foundations/homeland-resource-completion-collection-hauling-register-2026-12-02.md` | `docs/homeland/resources/resource-lifecycle.md` | Canonical resource completion, collection, hauling and storage lifecycle reference. |
| `docs/homeland/foundations/homeland-source-scope-and-build-4047363-attribution-audit-2026-12-02.md` | `docs/homeland/audits/homeland-source-scope-and-build-4047363-attribution-audit-2026-12-02.md` | Source-scope/build attribution audit. |
| `docs/homeland/foundations/hpf-1-production-intelligence-milestone.md` | `docs/homeland/audits/hpf-1-production-intelligence-milestone.md` | Dated milestone and acceptance record. |
| `docs/homeland/foundations/hpf-1-source-reconciliation-first-dependency-cluster.md` | `docs/homeland/audits/hpf-1-source-reconciliation-first-dependency-cluster.md` | Source-reconciliation milestone audit. |
| `docs/homeland/foundations/hpf-1a-canonical-recipe-catalogue-dependency-graph-milestone.md` | `docs/homeland/audits/hpf-1a-canonical-recipe-catalogue-dependency-graph-milestone.md` | Dated milestone acceptance record. |
| `docs/homeland/foundations/hpf-1a-notion-migration-reconciliation-2026-12-03.md` | `docs/homeland/audits/hpf-1a-notion-migration-reconciliation-2026-12-03.md` | Historical migration reconciliation. |
| `docs/homeland/foundations/hpf-1b-primary-resource-systems-catalogue-milestone.md` | `docs/homeland/audits/hpf-1b-primary-resource-systems-catalogue-milestone.md` | Dated resource-catalogue milestone record. |
| `docs/homeland/foundations/jukebox-dryer-bouncy-brew-keg-claw-game-cooker-audit-2026-12-02.md` | `docs/homeland/audits/jukebox-dryer-bouncy-brew-keg-claw-game-cooker-audit-2026-12-02.md` | Multi-facility audit. |
| `docs/homeland/foundations/phonolfactory-table-formula-lifecycle-audit-2026-12-02.md` | `docs/homeland/audits/phonolfactory-table-formula-lifecycle-audit-2026-12-02.md` | Facility formula lifecycle audit. |
| `docs/homeland/foundations/primary-resource-aniimoplay-recipe-index-crosswalk-2026-12-02.md` | `docs/homeland/audits/primary-resource-aniimoplay-recipe-index-crosswalk-2026-12-02.md` | Cross-source row crosswalk. |
| `docs/homeland/foundations/primary-resource-co-output-classification-correction-2026-12-02.md` | `docs/homeland/audits/primary-resource-co-output-classification-correction-2026-12-02.md` | Correction record for source-native co-output classification. |
| `docs/homeland/foundations/primary-resource-systems-source-native-manifests-2026-12-02.md` | `docs/homeland/resources/primary-resource-source-manifests.md` | Source-native resource manifests belong beside the structured resource catalogue. |
| `docs/homeland/foundations/README.md` | `docs/homeland/systems/README.md` | Navigation for durable Homeland system references. |
| `docs/homeland/foundations/recipe-scope-production-economics-integration.md` | `docs/homeland/recipes/production-economics.md` | Cross-facility recipe scope and production economics. |
| `docs/homeland/foundations/rv-processing-execution-and-calculator-scope-audit-2026-12-02.md` | `docs/homeland/audits/rv-processing-execution-and-calculator-scope-audit-2026-12-02.md` | Processing execution and calculator scope audit. |
| `docs/homeland/foundations/rv-progression-modules.md` | `docs/homeland/rv-progression/modules.md` | RV module unlock requirements belong with RV progression. |
| `docs/homeland/foundations/rv2-22-phased-resource-supply-upgrade-gate-model-2026-12-02.md` | `docs/homeland/rv-progression/phased-resource-supply-model.md` | RV-gated material supply model belongs with RV progression. |
| `docs/homeland/foundations/rv21-rv22-microcrystalline-ore-plate-cost-conflict-2026-12-02.md` | `docs/homeland/audits/rv21-rv22-microcrystalline-ore-plate-cost-conflict-2026-12-02.md` | Explicit RV material-cost conflict belongs in the audit area. |
| `docs/homeland/foundations/rv6-22-dual-chain-production-model-2026-12-02.md` | `docs/homeland/recipes/rv6-22-dual-chain-production-model-2026-12-02.md` | Cross-facility ore and woodworking production chains. |
| `docs/homeland/foundations/simmering-pot-formula-lifecycle-audit-2026-12-02.md` | `docs/homeland/audits/simmering-pot-formula-lifecycle-audit-2026-12-02.md` | Facility formula lifecycle audit. |
| `docs/homeland/foundations/source-row-gap-localization-and-ingestion-status-2026-12-02.md` | `docs/homeland/audits/source-row-gap-localization-and-ingestion-status-2026-12-02.md` | Source-row gap and ingestion status audit. |
| `docs/homeland/foundations/system-foundations.md` | `docs/homeland/systems/system-foundations.md` | Durable system reference belongs in a systems/foundations area, not mixed with audit records. |
| `docs/homeland/foundations/woodworking-bench-rv-material-chain-errata-2026-12-02.md` | `docs/homeland/audits/woodworking-bench-rv-material-chain-errata-2026-12-02.md` | Errata and source correction record. |
| `docs/homeland/foundations/work-ability-timing.md` | `docs/homeland/work-abilities/timing.md` | Work-rate timing belongs with work-ability and staffing rules. |
| `docs/homeland/resources/aniipod-maker-full-catalogue-2026-12-04.md` | `docs/homeland/facilities/aniipod-maker/recipes.md` | Facility-specific formula catalogue should sit under that facility's own record, not generic resources. |
| `docs/homeland/resources/blazing-stove-full-catalogue-2026-12-04.md` | `docs/homeland/facilities/blazing-stove/recipes.md` | Facility-specific formula catalogue should sit under that facility's own record, not generic resources. |
| `docs/homeland/resources/bouncy-brew-keg-full-catalogue-2026-12-04.md` | `docs/homeland/facilities/bouncy-brew-keg/recipes.md` | Facility-specific formula catalogue should sit under that facility's own record, not generic resources. |
| `docs/homeland/resources/chimney-kiln-full-catalogue-2026-12-04.md` | `docs/homeland/facilities/chimney-kiln/recipes.md` | Facility-specific formula catalogue should sit under that facility's own record, not generic resources. |
| `docs/homeland/resources/claw-game-cooker-full-catalogue-2026-12-04.md` | `docs/homeland/facilities/claw-game-cooker/recipes.md` | Facility-specific formula catalogue should sit under that facility's own record, not generic resources. |
| `docs/homeland/resources/cocoa-coconut-dessert-chain-2026-12-04.md` | `docs/homeland/recipes/cocoa-coconut-dessert-chain-2026-12-04.md` | Cross-facility dependency-chain analysis belongs in recipe/dependency section. |
| `docs/homeland/resources/crafting-table-full-catalogue-2026-12-04.md` | `docs/homeland/facilities/crafting-table/recipes.md` | Facility-specific formula catalogue should sit under that facility's own record, not generic resources. |
| `docs/homeland/resources/dance-pad-polisher-full-catalogue-2026-12-04.md` | `docs/homeland/facilities/dance-pad-polisher/recipes.md` | Facility-specific formula catalogue should sit under that facility's own record, not generic resources. |
| `docs/homeland/resources/downstream-consumer-coverage-complete-2026-12-04.md` | `docs/homeland/recipes/downstream-consumer-coverage-complete-2026-12-04.md` | Cross-facility dependency-chain analysis belongs in recipe/dependency section. |
| `docs/homeland/resources/downstream-recipe-expansion-2026-12-04.md` | `docs/homeland/recipes/downstream-recipe-expansion-2026-12-04.md` | Cross-facility dependency-chain analysis belongs in recipe/dependency section. |
| `docs/homeland/resources/joy-wheel-loom-full-catalogue-2026-12-04.md` | `docs/homeland/facilities/joy-wheel-loom/recipes.md` | Facility-specific formula catalogue should sit under that facility's own record, not generic resources. |
| `docs/homeland/resources/jukebox-dryer-full-catalogue-2026-12-04.md` | `docs/homeland/facilities/jukebox-dryer/recipes.md` | Facility-specific formula catalogue should sit under that facility's own record, not generic resources. |
| `docs/homeland/resources/phonolfactory-dependency-expansion-2026-12-04.md` | `docs/homeland/recipes/phonolfactory-dependency-expansion-2026-12-04.md` | Cross-facility dependency-chain analysis belongs in recipe/dependency section. |
| `docs/homeland/resources/phonolfactory-full-catalogue-2026-12-04.md` | `docs/homeland/facilities/phonolfactory/recipes.md` | Facility-specific formula catalogue should sit under that facility's own record, not generic resources. |
| `docs/homeland/resources/pickling-jar-full-catalogue-2026-12-04.md` | `docs/homeland/facilities/pickling-jar/recipes.md` | Facility-specific formula catalogue should sit under that facility's own record, not generic resources. |
| `docs/homeland/resources/rice-drying-perfumery-crafting-expansion-2026-12-04.md` | `docs/homeland/recipes/rice-drying-perfumery-crafting-expansion-2026-12-04.md` | Cross-facility dependency-chain analysis belongs in recipe/dependency section. |
| `docs/homeland/resources/simmering-pot-full-catalogue-2026-12-04.md` | `docs/homeland/facilities/simmering-pot/recipes.md` | Facility-specific formula catalogue should sit under that facility's own record, not generic resources. |
| `docs/homeland/resources/woodworking-bench-full-catalogue-2026-12-04.md` | `docs/homeland/facilities/woodworking-bench/recipes.md` | Facility-specific formula catalogue should sit under that facility's own record, not generic resources. |
| `docs/progression/full-lifecycle-architecture-notion-migration-audit-2026-12-03.md` | `docs/governance/full-lifecycle-architecture-notion-migration-audit-2026-12-03.md` | Platform migration audit is governance, not player progression. |

### Structural issues to fix before expanding the data

1. **Facility recipe catalogues are filed under `docs/homeland/resources/`.** Those documents are recipe/facility records, not raw-resource catalogues. The long-term home should be each facility's own recipe subpage; cross-facility chain expansions belong under `docs/homeland/recipes/`.
2. **`docs/homeland/foundations/` mixes durable system references with dated audits and milestone reports.** Separate the evergreen mechanics references into a systems/foundations area and move audits, source reconciliations, migration records and milestone history into a dedicated audit/history area. Keep links during transition.
3. **Aniimo form source captures and cross-source audits share `data/aniimo/forms/` with the normalized 225-row catalogue.** Separate canonical form records, source-native captures and reconciliation outputs so app consumers cannot mistake an audit batch for a canonical entity record.
4. **`data/progression/foundation-progress-register.json` is project research progress, not game progression.** Its ownership is governance/research management, not player progression.
5. **`docs/catalogues/aniimoverse-skills-traits-aniilog-catalogue-baseline-2026-12-03.md` belongs with Aniimo abilities/traits.** The generic catalogue directory currently has only this domain-specific record.
6. **Schema placement is inconsistent.** Homeland schema is in root `schemas/`, while Aniimo schemas are nested under `data/aniimo/schemas/`. Consolidate under `schemas/<domain>/` after updating references.
7. **The current facility navigation registry and documentation profiles are not a unified facility specification.** Keep the identity registry as navigation, but create a separate structured facility mechanics dataset for unlocks, levels, slots, power, storage, environment and upgrade costs.
8. **Some Markdown catalogues repeat values held in JSON.** Treat JSON as canonical structured facts; Markdown should be a readable view/explanation with source notes and links, not a competing manually maintained table.

## 3. Dropbox placement findings

Dropbox's eleven numbered subject folders are broadly coherent and should remain the permanent narrative foundation and evidence archive. GitHub remains the version-controlled home for structured data, schemas and code; Floot consumes those structured records. Notion is retired. The main cleanup is to segregate retired Notion exports from current source audits and canonical evidence.

| Dropbox area | Intended contents | Placement assessment |
|---|---|---|
| `00 - Project Governance` | Project architecture, filing rules, roadmaps and migration governance. | 10 files classified; 3 retired snapshot candidates identified for archive segregation. |
| `01 - Game Mechanics` | Cross-domain gameplay mechanics and player efficiency. | 3 files classified; 0 retired snapshot candidates identified for archive segregation. |
| `02 - Aniimo Encyclopedia` | Aniimo form, evolution, held-item and ability evidence. | 53 files classified; 30 retired snapshot candidates identified for archive segregation. |
| `03 - Homeland Infrastructure` | Facility audits, resource lifecycle and Homeland infrastructure. | 60 files classified; 23 retired snapshot candidates identified for archive segregation. |
| `04 - Recipes and Production` | Recipe audits, formulas, methods and dependency chains. | 11 files classified; 1 retired snapshot candidates identified for archive segregation. |
| `05 - Workers and Staffing` | Work-ability and staffing source evidence. | 2 files classified; 0 retired snapshot candidates identified for archive segregation. |
| `06 - Economy and Optimization` | Currency, acquisition and economic optimization evidence. | 4 files classified; 3 retired snapshot candidates identified for archive segregation. |
| `07 - Events and Collectibles` | Seasonal/event content and collectible evidence. | 2 files classified; 1 retired snapshot candidates identified for archive segregation. |
| `08 - Version History and Audits` | Historical snapshots, Notion migration exports, previous versions and recovery copies. | 32 files classified; 12 retired snapshot candidates identified for archive segregation. |
| `09 - Sources and Evidence` | Source-native manifests and cross-source reconciliation evidence. | 3 files classified; 0 retired snapshot candidates identified for archive segregation. |
| `10 - Currentness Review` | Currentness checks and source freshness triage. | 2 files classified; 0 retired snapshot candidates identified for archive segregation. |

### Dropbox-specific candidates

- Notion source snapshots/batches still stored in active Aniimo, Homeland, Recipes, Economy or Events folders should be grouped under `08 - Version History and Audits/Notion Historical Exports/` after confirming the exact files and links. Preserve originals; do not delete.
- `08 - Version History and Audits/Aniimo Research — Current Dropbox Sync Index — 2026-12-02.paper` is an active platform-authority and sync index, not historical change evidence. Its proposed home is `00 - Project Governance/`.
- Keep actual source-native form batches and complete facility audits in their subject folders; they are evidence, not obsolete Notion pages merely because their names contain a date.
- The `(1)` duplicate-looking Aniimo individual snapshot batch needs content/hash comparison before deciding whether it is a duplicate. Do not remove based on filename.
- Files already under `Previous Snapshots`, `Recovery Copies` and `Superseded Placeholders` are correctly segregated; retain them as historical evidence.

## 4. Recommended target directory structure

```text
data/
  governance/                 # dataset registry, research progress, ownership maps
  aniimo/
    forms/                    # normalized canonical form catalogue
    source-records/            # source-native form/page captures
    reconciliation/            # cross-source audits and census conflicts
    skills/ traits/ roster/    # canonical domain datasets
  homeland/
    facilities/                # facility specification records
    resources/                  # raw resource-cycle and item identity data
    recipes/                    # formula and dependency graph (or existing graph path)
    rv-progression/
    work-abilities/
    worker-suitability/
  progression/                 # player progression only
  items-economy/
  systems/
  version-history/
  research-monitor/
schemas/
  aniimo/
  homeland/
docs/
  foundations/                 # short project-wide navigation
  governance/                   # project-level audits and filing rules
  aniimo/                       # entity and form explanations
  homeland/
    facilities/<facility>/      # one facility overview + recipes/upgrades/timing
    recipes/                    # cross-facility chains and method rules
    systems/                    # durable Homeland mechanics
    audits/                     # source conflicts, milestones and reconciliations
    rv-progression/
    work-abilities/
  combat/ progression/ items-economy/ systems/ version-history/
app/                            # UI and calculation implementation only
```

## 5. Safe reorganization order

1. **Freeze ownership:** approve this placement map and make it the current filing contract.
2. **Fix navigation first:** add links from each domain README/index to the exact canonical records and audit folders.
3. **Move only clear misplacements:** research progress register, Aniimo skills/traits baseline, recipe catalogues, and clearly identified audit/migration files. Update all links and registry paths in the same change.
4. **Separate source evidence from canonical data:** Aniimo source captures and reconciliation batches; do not merge them into the canonical 225-row form catalogue.
5. **Unify schemas:** relocate schema files only after checking all `$schema` and Markdown references.
6. **Build the facility specification dataset:** extract each facility's own mechanics from existing ledgers; no invented values and no new tests for already documented facts.
7. **Generate navigation from the registry:** avoid manually maintaining duplicate counts and lists.
8. **Validate:** every moved path has a replacement, no broken relative links, all JSON references resolve, and all source/evidence links remain intact.

## 5A. Standard facility record layout

The facility catalogue should use one predictable pattern. Keep the existing flat overview pages as link-preserving entry points during migration; do not strand existing links.

```text
docs/homeland/facilities/<facility-id>/
  README.md             # purpose, facility class, unlock/upgrade summary
  recipes.md            # complete formula list, gates and inputs/outputs
  upgrades.md           # RV unlocks, levels, placement caps, upgrade costs
  timing.md             # workload, worker rates and Electric execution
  staffing.md           # ability levels, family restrictions, personality
  environment.md        # Light/Warm/Cool/Freeze and required infrastructure
  storage-logistics.md  # buffers, hauling, collection and warehouse transfer
```

Only create subpages that have supported content. A facility with no documented Electric mode should not get invented timing values; mark the field unknown in its structured record.

The structured facility mechanics should live separately from the navigation registry:
- `data/homeland/facilities/facility-navigation-registry.json` remains identity and document routing only.
- Proposed `data/homeland/facilities/facility-specifications.json` owns RV unlocks, facility levels, placement caps, slots, power, storage, environment and upgrade costs, with source references and field-level evidence.
- Formula-specific requirements remain in the production graph; worker eligibility remains in work-ability rosters; calculated assignments remain in worker-suitability outputs. The facility specification links these records by stable IDs rather than copying them.

## 5B. Content classification boundary

The path inventory classifies all files, but it does not claim that every file body was read line-by-line. The classification used the current GitHub tree, Dropbox recursive listing, filenames/paths, and targeted reads of key governance, recipe, milestone, migration and sync-index documents. Every proposed move requires a full-content/provenance check and link update first. Mixed-content documents may need to be split into a canonical reference and a dated audit instead of moved wholesale.

## 6. Important distinction: placement versus completeness

A file can be in the correct folder and still be incomplete. A catalogue can be complete for its stated scope while not being a full game database. Every record must retain its evidence class, source/version scope and field-level unknowns. This audit assigns ownership; it does not upgrade evidence or fill missing facts.

## 7. Existing inventory records that are now historical

- [Research record filing map](research-record-filing-map.md) was a 139-file snapshot and should be treated as a historical checkpoint, not the current path inventory.
- [Database foundation optimization plan](database-foundation-optimization-plan-2026-12-04.md) describes the target architecture; this audit adds the path-level placement decisions.
- [Cross-platform foundation inventory](cross-platform-foundation-inventory-2026-12-04.md) and [canonical subject map](canonical-subject-map-github-dropbox-2026-12-04.md) remain useful overview documents, but use this path-level inventory for exact current placement.

Last audited: 2026-12-04.

## Inventory refresh after redesign work

The machine-readable inventory now covers **355 GitHub files** and **182 Dropbox Research Library files**. The GitHub tree contains 411 entries across 56 directories. The original 324-file inventory was refreshed with 31 redesign additions: two cross-domain identity crosswalks, 26 shared JSON Schemas and three validation scripts. All 31 were classified as KEEP in their current correct locations; the existing relocation candidates remain pending reference-safe migration.


## 2026-12-04 live-tree reconciliation — second refresh

A second live-tree comparison found 18 tracked files added since the previous 355-file inventory: three previously unregistered Homeland JSON datasets, three matching JSON Schemas, the new database architecture standard, an external-source navigation page and crosswalk, four external-source/facility coverage audits, and one research-monitor change log.

**Current repository tree:** 373 blob files, 58 directories and 431 total tree entries. The machine-readable placement inventory now includes all 373 GitHub paths and retains the 182-file Dropbox Research Library count. All 18 new paths are classified KEEP in their current locations with an explicit owner, file type and reason. No source records were moved or deleted.

The three newly registered structured datasets bring the cross-domain catalogue to 60 datasets. Their schema mappings are in place; the latest schema-validation run is being followed by integrity and provenance validation. This inventory refresh is about path ownership and file coverage, not a claim that all records are complete or fully source-attributed.


## 2026-12-04 work-ability lineage refresh

The consolidated work-ability assignment catalogue now has 585 deterministic assignment IDs and 585 exact source-row references to the 13 category capture files. The dedicated assignment schema was added and the placement inventory was refreshed to include it.

**Current repository tree:** 374 blob files, 58 directories and 432 total tree entries. All tracked paths are inventoried. No source captures were moved or deleted.
