# Homeland Data Model

**Purpose:** A single navigation and relationship guide for Homeland records. Use the dataset registry for exact ownership and update rules; use this page to identify the correct record type and join path.

## 1. Start with the question

| Question | Canonical record | Start here |
|---|---|---|
| Which facilities exist and what are their IDs? | Facility navigation registry | `data/homeland/facilities/facility-navigation-registry.json` |
| What does a facility unlock, require, cost or draw in power? | Facility specification | `data/homeland/facilities/facility-specifications.json` |
| Which operating gates or modifiers apply? | Facility operating constraints | `data/homeland/facilities/facility-operating-constraints.json` |
| What item is this, and what are its aliases? | Canonical item identity | `data/homeland/resources/canonical-items-and-dependency-edges.json` → `items[]` |
| What does a recipe consume or produce? | Formula and typed input/output edges | Canonical production graph |
| What does a Farmland, Mine, Well or Woodland source row produce? | Source-native resource formula | `data/homeland/resources/resource-production-source-catalogue.json` |
| How does a resource facility operate through its lifecycle? | Resource facility operating model | `data/homeland/facilities/resource-production-operating-models.json` |
| Which Aniimo forms can perform an ability? | Consolidated work-ability assignment | `data/homeland/work-abilities/all-assignments-585-2026-12-03.json` |
| What RV materials and costs are required? | RV progression row | `data/homeland/rv-progression/rv-upgrade-costs-1-22-2026-12-03.json` |
| How fast is a worker, and what staffing is needed? | Worker mechanics and derived staffing output | `data/homeland/worker-suitability/` |
| What supports a value or explains a conflict? | Source reference and audit record | Linked source path and Dropbox evidence archive |

## 2. Canonical data layers

| Layer | Owns | Does not own |
|---|---|---|
| Facility identity | Stable facility IDs, display names and navigation | Facility costs, recipes or staffing calculations |
| Facility specifications | Unlocks, levels, costs, slots, power and documented attributes | Recipe inputs/outputs or player-selected scope |
| Operating constraints | Power, environment, formula gates, detector variants and non-recipe workflows | Canonical formula yields or item identities |
| Item catalogue | Stable item IDs, canonical names and aliases | Recipes or source evidence narratives |
| Production graph | Normalized formulas, input/output edges, byproducts and downstream-use links | Source-native resource rows |
| Resource source catalogue | Source-native Farmland/Mine/Well/Woodland formula rows | Normalized downstream dependency graph |
| Resource operating models | Facility operating stages, lifecycle parameters and source-row references | Canonical item identities and formula yields |
| Work-ability assignments | Exact-form work eligibility and assignment levels | Worker speed or staffing recommendations |
| Worker suitability | Work rates, modifiers, demand and derived staffing baselines | The complete facility or item catalogue |
| RV progression | RV upgrade costs and material requirements | Player quest rewards |

## 3. Production graph contract

File: [canonical-items-and-dependency-edges.json](../../data/homeland/resources/canonical-items-and-dependency-edges.json)  
Schema: [homeland-production-graph.schema.json](../../schemas/homeland-production-graph.schema.json)

| Record layer | Count | Meaning |
|---|---:|---|
| Canonical item identities | 240 | Stable project-local item IDs |
| Item source references | 281 | Source links across all 240 item records |
| Resource formula links | 59 | Source-native Farmland, Mine, Well and Woodland rows |
| Normalized formula records | 198 | Processing and production transformations |
| Consumed-input edges | 327 | Item → formula, with quantity where documented |
| Primary-output edges | 198 | Formula → item |
| Downstream-use links | 40 | Typed links from produced items to downstream use |
| Byproduct rules | 2 | Mine Mineral Sand and Woodland Wood Block co-output rules |

The 281 item `source_refs` link identities to normalized formula outputs, source-native resource rows and source-native byproduct fields. CI verifies that these references resolve. This is traceability, not independent source-accuracy verification.

The 59 resource formula links are separate from the 198 records in `formulas[]`. Do not add them together when interpreting `summary.total_formulas`. Source-native resource IDs and normalized graph formula IDs are different identifiers; join them through `resource_formula_links`.

## 4. Work-ability identity contract

The consolidated assignment catalogue contains **585 assignments** across 13 source-category captures. Every assignment has:
- A deterministic `assignment_id`.
- The exact species, form, ability and level tuple.
- A `source_ref` to its category file, source record ID, row index, source URL and capture metadata.

The 261-profile Aniimo form identity crosswalk links all 585 assignment IDs exactly once. Its form joins retain separate statuses for exact matches, suffix-normalized candidates, ambiguous identities and unmatched profiles. Do not promote candidate matches to exact matches without evidence.

## 5. Relationship map

```text
facility registry
  ├── facility_id ──> facility specifications
  ├── facility_id ──> operating constraints
  └── facility_id ──> resource operating models

canonical item
  ├── source_refs ──> source-native resource row / normalized formula output / byproduct field
  ├── input edge ──> formula ──> output edge ──> canonical item
  └── downstream-use link ──> consuming formula or use

source-native resource row
  └── resource_formula_links ──> normalized formula and canonical output item

Aniimo species-form profile
  └── assignment_ids ──> exact-form work-ability assignment
       └── source_ref ──> original category capture row

worker mechanics + recipe demand + facility scope
  └──> derived staffing baseline
```

## 6. Keep these concepts separate

| Concept | Meaning |
|---|---|
| Item | Identity of an inventory thing |
| Formula | Transformation or gathering job that produces an item |
| Formula variant | A source-documented variant such as Quick or Resource Detector |
| Execution method | Normal worker operation or Electric mode; affects timing/power without creating a new item identity |
| Input edge | Consumed ingredient and per-batch quantity |
| Output edge | Primary output and quantity; null means the source did not state it |
| Byproduct rule | Co-output of a harvest, not a separate recipe or timer |
| Unlock gate | Facility level, RV level, module, Recipe Note, event or environmental condition |
| Staffing eligibility | Ability category/level and hard family/form restrictions |
| Staffing modifier | Personality, food, power or rate modifiers; separate from eligibility |

## 7. Timing vocabulary

Never collapse these into one generic duration:

1. Workload (abstract work units).
2. Worker processing time (workload divided by the correct facility-specific rate).
3. Fixed Electric timer.
4. Crop growth or other unattended timer.
5. Environment wait or interruption.
6. Preparation and harvest time.
7. Hauling and warehouse transfer.
8. Buffer or storage wait.

Whole-chain throughput includes each applicable stage and concurrency. A facility timer alone is not resource-to-inventory time.

## 8. Evidence and unknown-value rules

Field-level source references are now implemented for 87 populated specification fields across nine facility families. The remaining 20 families still need the same treatment; a facility-wide source list alone does not satisfy field-level attribution.

- Preserve source-reported values separately from normalized identities and calculated values.
- Attach `source_refs` to the narrowest practical record or specification field when different values rely on different sources. Each reference should identify the source path/URL, source section or record locator, snapshot/capture scope, evidence class and verification status.
- Keep source URL/path, capture date, game/build scope and evidence class with the narrowest practical record.
- Preserve source disagreements as explicit conflicts; do not overwrite with an unmarked preferred value.
- Null means unknown, not supplied or not applicable only as defined by the field contract. It never means zero.
- Do not infer input quantities from sale values, yields from unrelated rows or acquisition routes from item names.
- A formula can exist in the complete catalogue even when a player does not operate that facility. Active scope belongs in a separate player configuration.
- Localize uncertainty to the affected field rather than marking an entire record unknown.

## 9. Maintenance workflow

When new evidence arrives:

1. Preserve the source and capture metadata in the evidence archive.
2. Update the source-native capture in its owning domain.
3. Reconcile source identity and scope.
4. Update normalized entities and typed relationships using stable IDs.
5. Update the schema, dataset catalogue and domain registry when the record contract changes.
6. Run schema, integrity and provenance validation.
7. Recompute dependent outputs from declared inputs and methods; never write calculations over source facts.
8. Update the domain README only when navigation or ownership changes.
