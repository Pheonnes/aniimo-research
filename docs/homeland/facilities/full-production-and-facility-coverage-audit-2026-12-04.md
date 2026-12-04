# Full Homeland Production and Facility Coverage Audit

**Audit date:** 2026-12-04  
**Scope:** All 29 registered Homeland facility families and the linked production/facility documentation in GitHub and Dropbox.  
**Purpose:** Establish what is already documented, what has been normalized into structured data, and what remains missing or patch-sensitive before further calculator integration.  
**Evidence boundary:** This is a documentation and dataset-coverage audit. It does not independently validate every mechanic in the live client.

## 1. Executive findings

- Dropbox Research Library `03 - Homeland Infrastructure` contains 60 files and 6 folders; its recursive listing was exhausted (no further pages).
- The preserved facility index records 29/29 focused facility-family audits. GitHub independently registers 29 stable facility IDs.
- GitHub's 29 overview pages are structurally 4 short indexes (the four primary resource producers), 2 source-reconciliation hubs (Carousel Mill and Crafting Table), and 23 detailed facility audits.
- The four resource-producer overviews are not the detailed records. Their linked subpages and source-native manifests are required for calculations.
- The canonical facility specification dataset covers 29 families, but it is a first normalization pass; several fields remain null/unknown and the narrative audits have not all been normalized into typed records.
- Resource production is stored separately: 59 source-native rows (Farmland 25, Mine 7, Well 10, Woodland 17).
- The canonical item/dependency graph contains 240 item identities, 198 normalized downstream formulas, 327 input edges and 198 primary-output edges. The 59 resource rows are separate and must not be double-counted in the 198.
- The 198 downstream formulas cover 19 facilities. They do not represent a complete operational model for all 29 facility families.
- The HPF-1B source reconciliation records 76 AniimoTools resource rows versus 68 Aniimo Camp rows (8-row difference); the total wider source gap is 468 versus 385 recipe/method rows (83-row difference). Do not treat the current 198 formula graph as complete.

## 2. Facility-by-facility inventory

Formula counts below refer to normalized downstream formulas in `canonical-items-and-dependency-edges.json`. Resource producer counts refer to the separate source-native resource catalogue. A zero in downstream formulas does not mean the facility is undocumented or has no mechanics.

| Facility | Class / role | Formula coverage | Audit/documentation notes |
|---|---|---:|---|
| Farmland | Resource production | 25 resource rows | Three focused subrecords: upgrades/storage/placement; crop recipes/raw outputs; watering/growth/staffing. Patch-sensitive rain-watering change. |
| Mine | Resource production | 7 resource rows | Separate upgrade/storage/power, outputs/byproducts, timing/staffing records. Mineral Sand co-output and Electric/staffed modes. |
| Well | Resource production | 10 resource rows | Separate upgrade/storage/power, outputs/variants, timing/staffing records. Includes multiple water variants and Electric/staffed modes. |
| Woodland | Resource production | 17 resource rows | Separate upgrades/capacity, outputs/Wood Blocks, timing/environment/staffing, full tree lifecycle. |
| Carousel Mill | Materials processing | 14 | Three focused subrecords; source reconciliation hub; formula/method semantics and input quantities need exact joins. |
| Crafting Table | Materials processing | 32 | Three focused subrecords; source reconciliation hub; captured source has 9 formulas absent from AniimoCamp section. |
| Jukebox Dryer | Materials processing | 14 | Complete recipe, staffing, timing and E-mode audit. |
| Claw Game Cooker | Materials processing | 17 | Complete recipe ledger, Fire staffing, timing, E-mode and source-row reconciliation. |
| Simmering Pot | Materials processing | 17 | Complete recipe ledger, Fire staffing, timing and E-mode. |
| Bouncy Brew Keg | Materials processing | 20 | Complete Water staffing, recipe and E-mode audit; placement schedule absent in current structured facility specification despite audit coverage. |
| Phonolfactory Table | Materials processing | 16 | Complete 16-recipe Perfumery audit; module/Recipe Note gates and upstream chain. |
| Woodworking Bench | Materials processing | 4 | Complete Artisanship/E-mode audit; critical Woodland Wood Block to RV material chain. |
| Chimney Kiln | Materials processing | 4 | Complete Fire/E-mode audit; critical Mine Mineral Sand to RV ore chain. |
| Joy Wheel Loom | Materials processing | 7 | Complete Wind/textile-chain audit; five-level current recipe structure. |
| Blazing Stove | Materials processing | 21 | Complete six-level Fire cooking audit; seasonal/archive reconciliation. |
| Pickling Jar | Materials processing | 12 | Complete six-level Dark processing audit; seasonal/archive reconciliation. |
| Aniipod Maker | Item production | 3 | Three-level Lightning capture-device production; Mine input chain. |
| Dance Pad Polisher | Item production | 3 | Three-level Lightning EXP-item production; Farmland input and processing bottlenecks. |
| Crackle Generator | Power infrastructure | 0 | Five-level generation, worker output, grid capacity and E-mode supply audit. |
| Crackle Power Pole | Power infrastructure | 0 | Grid extension, range, placement, cost and connection rules. |
| Heat Furnace | Environment infrastructure | 0 | Fire ability-to-temperature mapping, Warm/Scorching and 9×9 coverage; dependent recipes documented. |
| Cooling Unit | Environment infrastructure | 0 | Ice ability-to-temperature mapping, Cool/Freeze and 9×9 coverage; dependent recipes documented. |
| Sunlamp | Environment infrastructure | 0 | Light staffing, 9×9 coverage and light-gated crop/Leisure outputs. |
| Tidewhisper Sandcastle | Specialized production / Leisure | 5 | Five-level Leisure audit; five outputs, family restrictions, Resource Detector gates and climate dependencies. |
| Nimbus Bed | Specialized production / Leisure | 3 | Three-level Leisure audit; Wool/Petals family restrictions, Quick Wool and Judicious staffing. |
| Dewy House | Specialized production / Leisure | 2 | Two-level Leisure audit; Aromathyst, family restrictions, Resource Detector and Quick formula. |
| Starfall Hammock | Specialized production / Leisure | 2 | Two-level Leisure audit; Star/Gold-Speck Cap, family restrictions, Faithful staffing and climate dependencies. |
| Floral Windmill | Specialized production / Leisure | 2 | Single-level Leisure audit; Scales outputs, family restrictions, Nimble staffing and Light gate. |
| Hatchinator | Aniimo facility | 0 | Incubation/care workflow, Home vs Outpost behavior, placement progression and egg capacity; not an ordinary recipe facility. |

**Totals:** 29 facility families; 4 resource producers; 12 materials-processing facilities; 2 item-production facilities; 5 auxiliary facilities; 5 specialized producers; 1 Aniimo facility. The 198 downstream formulas comprise 178 formulas across the 12 materials-processing facilities, 6 across the 2 item-production facilities, and 14 across the 5 specialized producers. The 59 source-native resource rows are stored separately. Ten facilities do not have ordinary downstream recipe formulas in that graph: the four resource producers are represented separately in the 59-row resource catalogue, while the five auxiliary facilities and Hatchinator have no ordinary recipe rows.

## 3. Facility classes and dependencies

### Primary resource production
Farmland, Mine, Well and Woodland feed the rest of the network. Their clocks and execution models differ:
- Farmland and Woodland use real-time growth/harvest cycles, with crop watering, climate, seed and byproduct rules.
- Mine and Well use worked jobs or Electric fixed timers, with ability-level, personality, workload and power modifiers.
- Mine Mineral Sand and Woodland Wood Block are co-outputs of primary harvests, not separate timed jobs.

### Processing and crafting
The 12 materials-processing facilities are not interchangeable. Recipe eligibility, worker ability level, matching personality, facility level, Recipe Notes, seasonal gates, module unlocks, E-mode and output storage all need to be joined per formula. A generic "facility speed" field is insufficient.

### Infrastructure and special production
Crackle Generator and Crackle Power Pole determine the power network; Heat Furnace, Cooling Unit and Sunlamp alter local environment/lighting; Leisure producers have family restrictions and sometimes climate or Light requirements; Hatchinator has incubation capacity and care workflow rather than a recipe queue.

## 4. Cross-cutting gaps discovered

1. **Recipe-method completeness:** 198 normalized downstream formulas are only a subset of the 468/385 source-native row comparison. The source reconciliation gap is 83 rows; current normalized coverage must not be called complete.
2. **Resource source reconciliation:** 76 AniimoTools vs 68 Aniimo Camp rows across Farmland/Mine/Well/Woodland. Farmland has +4 AniimoTools rows; Well has +4; Mine and Woodland row counts match. Equal row counts do not guarantee equal formula semantics.
3. **Farmland post-patch timing:** pre-26-Nov crop rows assume watering twice; official patch added automatic rain watering. Exact post-patch formula Ability Distribution, tending requirements and timers remain patch-sensitive.
4. **Woodland lifecycle:** growth, harvest, byproduct, climate, staffing, hauling and RV storage stages must be represented separately. Do not treat tree growth timer as the complete delivery time.
5. **Mine/Well execution modes:** staffed workload and Electric fixed timers/power draw must remain separate methods. Do not apply worker personality or ability speed to Electric mode unless documented.
6. **Facility specification nulls:** the structured facility specification is incomplete for some level unlock schedules, worker slots, placement schedules, power draw, footprints and habitability. Null means unknown/not stated, never zero.
7. **Upgrade costs:** facility upgrade costs remain in source pages; there is not yet a fully normalized upgrade-level dataset for every facility.
8. **Storage and logistics:** production output storage, collection cadence, RV warehouse capacity and hauling/transfer delays are distinct. Current recipe graph is not a complete logistics simulator.
9. **Power and environment:** facility range, ability level, temperature state, lighting state, worker assignment and power coverage must be modeled as constraints, not as recipe ingredients.
10. **Seasonal and event formulas:** ended or time-limited recipes must be kept separate from current permanent recipes and gated by version/season.
11. **Source version drift:** snapshots span 23–28 November and 1–3 December. The 26-Nov rain patch and subsequent hotfixes require change-specific review; old rows should retain their original snapshot dates.
12. **Facility coverage vs validation:** 29/29 audit coverage is not proof of live-client verification or complete data extraction.

## 5. Correct data architecture

Keep these as separate linked layers:
- Facility identity/navigation: `facility-navigation-registry.json`.
- Facility mechanics: `facility-specifications.json`.
- Resource formula source rows: `resource-production-source-catalogue.json`.
- Processed item recipes and dependencies: `canonical-items-and-dependency-edges.json`.
- Exact Aniimo form/ability levels: worker ability roster datasets.
- RV upgrade material costs: RV upgrade cost ledger.
- Facility upgrade costs: facility-specific upgrade records until normalized.
- Production stages, collection, hauling and RV storage: resource lifecycle and logistics model.
- Power, environment and family eligibility: capability/constraint records linked to facility IDs.
- Calculated staffing/production plans: derived outputs referencing dataset versions and assumptions.

Never duplicate recipe rows into narrative facility pages if they already have canonical formula IDs. Narrative audits should link to structured records and retain evidence, exceptions and interpretation.

## 6. Recommended next execution sequence

1. Complete the HPF-1B four-resource source-row reconciliation, starting with Farmland and Well because their AniimoTools/Aniimo Camp row counts differ.
2. Extract all Farmland, Mine, Well and Woodland detail subpages into typed production-stage records, retaining source snapshots and patch dates.
3. Reconcile every processing-facility recipe/method row against the canonical 198-formula graph and the 468/385 source manifests; import missing rows with provenance rather than copying tables.
4. Normalize per-facility upgrade ladders, worker requirements, E-mode, power draw, storage and placement schedules.
5. Normalize auxiliary coverage and facility constraint rules (climate, light, power, family eligibility).
6. Integrate collection/hauling/storage stages into end-to-end production timing.
7. Only then rerun OPIEST benchmarks and generate recipe-specific staffing recommendations at each RV checkpoint.

## 7. Sources inspected

- Dropbox `/Aniimo Research/Research Library/03 - Homeland Infrastructure`: exhaustive recursive listing, 60 files and 6 folders.
- Dropbox preserved source snapshots: Homeland Facilities Catalog, Homeland Master Database, Homeland Complete Facility Index, HPF-1B Primary Resource Systems Catalogue & Yield Baselines.
- Dropbox facility audits: all current per-family audit records present in the Research Library, including Farmland, Mine, Well, Woodland, Carousel Mill, Crafting Table, Jukebox Dryer, Claw Game Cooker, Simmering Pot, Bouncy Brew Keg, Phonolfactory Table, Woodworking Bench, Chimney Kiln, Joy Wheel Loom, Blazing Stove, Pickling Jar, Aniipod Maker, Dance Pad Polisher, Crackle Generator, Crackle Power Pole, Heat Furnace, Cooling Unit, Sunlamp, Tidewhisper Sandcastle, Nimbus Bed, Dewy House, Starfall Hammock, Floral Windmill and Hatchinator.
- GitHub `docs/homeland/facilities/README.md`, `registry.md`, `documentation-readiness.md`, `specifications.md`.
- GitHub `data/homeland/facilities/facility-specifications.json`.
- GitHub `data/homeland/resources/resource-production-source-catalogue.json`.
- GitHub `data/homeland/resources/canonical-items-and-dependency-edges.json`.
- GitHub HPF-1B milestone: `docs/homeland/foundations/...` and linked resource reconciliation.

## 8. Status

This audit confirms that the detailed facility research already exists and is broad. The immediate problem is not a lack of narrative documentation; it is incomplete normalization, incomplete formula/method ingestion, source-row reconciliation, and cross-system production-stage integration. No production values were changed as part of this coverage audit.
