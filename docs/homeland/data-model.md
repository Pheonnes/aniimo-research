# Homeland Data Model and Lookup Guide

**Purpose:** Define where each fact lives, how records connect, and which dataset an application or calculation should read first.

## Start with the record type, not the document pile

| Question | Canonical record | Start here |
|---|---|---|
| What facilities exist and where are their docs? | Facility identity/navigation | `data/homeland/facilities/facility-navigation-registry.json` |
| What does a facility unlock, cost, require or consume in power? | Facility-specific ledger | `docs/homeland/facilities/<facility>.md` and focused subpages |
| What item is this, and what are its aliases? | Canonical item | `data/homeland/resources/canonical-items-and-dependency-edges.json` → `items[]` |
| What does a production recipe consume and produce? | Formula + input/output edges | Canonical production graph |
| What does a crop, Mine, Well or Woodland batch produce? | Source-native resource formula | `data/homeland/resources/resource-production-source-catalogue.json` |
| What are RV upgrade requirements? | RV progression row | `data/homeland/rv-progression/rv-upgrade-costs-1-22-2026-12-03.json` |
| Which Aniimo forms can perform an ability? | Exact-form roster row | `data/homeland/work-abilities/` |
| How fast is a worker, and which assignment is best? | Mechanics model + derived staffing output | `data/homeland/worker-suitability/` |
| What evidence supports a value or why is it disputed? | Source/audit record | Linked source path, Dropbox evidence archive and unresolved register |

## Facility specification layer

The [facility specification dataset](../../data/homeland/facilities/facility-specifications.json) stores facility-level mechanics and joins to the [29-ID navigation registry](../../data/homeland/facilities/facility-navigation-registry.json). It does not duplicate recipe formulas, exact-form work-ability rosters, RV material costs or calculated staffing outputs. Those remain separate datasets joined by stable facility and record IDs. Null and field-status values preserve unknowns and source conflicts.

## Canonical production graph

File: [canonical-items-and-dependency-edges.json](../../data/homeland/resources/canonical-items-and-dependency-edges.json)  
Contract: [JSON Schema](../../schemas/homeland-production-graph.schema.json)

The graph currently contains:

| Layer | Count | Meaning |
|---|---:|---|
| Canonical item identities | 240 | Stable project-local item IDs |
| Resource formula links | 59 | Farmland, Mine, Well and Woodland source-native formulas |
| Formula records | 198 | Carousel Mill and downstream facility formulas |
| Consumed-input edges | 327 | Item → formula, with quantity where documented |
| Primary-output edges | 198 | Formula → item |
| Named downstream consumer links | 40 | Crosswalk of downstream uses; normalized links point to formula IDs |
| Byproduct rules | 2 | Mine Mineral Sand and Woodland Wood Block co-output rules |

The 59 resource formula links are a separate layer from the 198 records in `formulas[]`. Do not add them together and then compare against `summary.total_formulas`; the summary count applies to `formulas[]` only. Resource formula details live in the source-native resource catalogue and are linked by `source_record_id`.

## Record relationships

```text
facility registry
  └── facility_id ──> facility documentation

canonical item
  ├── input edge ──> formula ──> output edge ──> canonical item
  ├── resource formula link ──> source-native resource row
  └── byproduct rule ──> co-output item

RV progression ──> facility unlock / upgrade requirements
work ability roster ──> worker eligibility
worker mechanics + recipe demand + active facility scope
  └──> calculated staffing recommendation
```

## Formula, method and facility are separate concepts

- **Item:** identity of the thing in inventory.
- **Formula:** transformation or gathering job producing an item.
- **Formula variant:** a distinct source-documented variant such as Quick or Resource Detector.
- **Execution method:** normal worker operation or Electric mode; method changes timing/power but does not create a second item identity or recipe unless the source explicitly says so.
- **Input edge:** a consumed ingredient with a per-batch quantity.
- **Output edge:** primary output quantity. Null means the source did not state it.
- **Byproduct rule:** a co-output of a harvest; not a separate timer or recipe.
- **Unlock gate:** facility level, RV level, module, Recipe Note, event or environmental condition. It is not a consumed ingredient.
- **Staffing eligibility:** ability category/level and any hard family/form restrictions.
- **Staffing modifier:** personality, food, power or other rate modifiers. Keep these separate from eligibility.

## Timing vocabulary

Never collapse these into one generic duration:

1. Workload (abstract work units).
2. Worker processing time (workload divided by the correct facility-specific worker rate).
3. Fixed Electric timer.
4. Crop growth or other unattended timer.
5. Environment wait or interruption.
6. Preparation/harvest time.
7. Hauling and warehouse transfer.
8. Buffer/storage wait.

Whole-chain throughput must include each applicable stage and concurrency. Facility timer alone is not resource-to-inventory time.

## Evidence and unknown-value rules

- Preserve the original source value, source URL/path, source snapshot/build and evidence class.
- Keep source-reported values separate from normalized identities and calculated values.
- Preserve source disagreements as explicit conflict records or unresolved entries; do not overwrite with an unmarked preferred value.
- Null means not supplied, unresolved or not applicable only when the field's semantics say so. It never means zero.
- Do not infer input quantities from sale values, output yields from unrelated rows, or acquisition routes from item names.
- A formula can be catalogued even when the player does not operate that facility. Active scope belongs to the planner configuration.
- Do not mark the entire record unknown because one field is missing. Localize uncertainty to the field.

## Application consumption rules

Floot and other clients should:
1. Load the dataset registry first.
2. Load only the canonical datasets required for the selected screen/calculation.
3. Join records by stable IDs, never by display names.
4. Resolve formula inputs and outputs through edge IDs.
5. Read source provenance and unresolved fields alongside values.
6. Calculate derived outputs without writing them back over source facts.
7. Keep selected facilities, worker roster and inventory as user configuration separate from the canonical catalogue.

## Maintenance sequence

When new evidence arrives:
1. Preserve it in Dropbox's evidence archive and link the exact source.
2. Update the source-native ledger or facility source record.
3. Reconcile identity and scope.
4. Update canonical items/formulas/edges and registry counts.
5. Run ID/reference validation against the schema.
6. Update the relevant catalogue page and navigation link.
7. Recompute dependent staffing/economy outputs; record calculation inputs and version.
