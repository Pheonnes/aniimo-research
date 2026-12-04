# Canonical Items and Production Dependency Graph

**Structured dataset:** [canonical-items-and-dependency-edges.json](../../../data/homeland/resources/canonical-items-and-dependency-edges.json)  
**Contract:** [Homeland production graph schema](../../../schemas/homeland-production-graph.schema.json)  
**Dataset registry:** [Homeland dataset registry](../../../data/homeland/dataset-registry.json)  
**Snapshot:** 2026-12-04

## Coverage at this snapshot

| Layer | Count | Count semantics |
|---|---:|---|
| Canonical item identities | 240 | `items[]` |
| Source-native resource formula links | 59 | `resource_formula_links[]`; detailed source rows live in the separate resource catalogue |
| Normalized formula records | 198 | `formulas[]`: 14 Carousel Mill + 184 downstream facility formulas |
| Consumed-input edges | 327 | `input_edges[]` |
| Primary-output edges | 198 | `output_edges[]` |
| Named downstream consumer links | 40 | Crosswalk; normalized links include formula IDs |
| Co-output rules | 2 | Mine Mineral Sand and Woodland Wood Block |

**Important count distinction:** the 59 primary resource formulas are represented as links to the source-native resource catalogue. They are not members of `formulas[]`, so `summary.total_formulas = 198` does not include them. The full source-native resource rows retain their own formula IDs and source record IDs.

## What the graph is for

- Resolve item identity once, across all facilities.
- Calculate per-batch ingredient demand from consumed-input edges.
- Trace a product backward to its known inputs and forward to known consumers.
- Distinguish a recipe's output from byproducts and gathering co-outputs.
- Give Floot and future calculators stable IDs to join on rather than display names.

## Identity and relationship rules

1. **Canonical item IDs** are stable project-local IDs, not game-provided IDs.
2. **Quick formulas** are separate formula records that point to the same canonical output item as the standard formula.
3. **Premium outputs** remain separate item identities when the source names a distinct product.
4. **Consumed inputs** belong in `input_edges[]`; each edge points from an item to a formula and carries a per-batch quantity where known.
5. **Primary outputs** belong in `output_edges[]`; each edge points from a formula to an item.
6. **Byproducts** are modeled as co-output rules, not separate timed formulas.
7. **Unlocks and environmental requirements** are formula/facility gates, not ingredient edges.
8. **Electric mode** is execution metadata; it does not create another item identity or duplicate formula unless the source defines a separate recipe.
9. **Null quantity** means the source does not provide a quantity. It must not be interpreted as zero.

## Source-native resource layer

The 59 resource formula links point to detailed records in [resource-production-source-catalogue.json](../../../data/homeland/resources/resource-production-source-catalogue.json), which contains 25 Farmland formulas, 7 Mine outputs, 10 Well formulas and 17 Woodland formulas.

This separation preserves source-native fields and timing/environment notes while allowing the graph to resolve the canonical output item. It avoids copying large resource ledgers into the dependency graph.

## Current limitations

- The graph is not yet a complete model of all 29 facility families or all 23 production facilities.
- Some source-native resource formulas are links only; not all are represented as fully normalized formula records with ingredient edges.
- Some downstream recipe inputs, output quantities, sale values, source disagreements and upstream acquisition routes remain unresolved.
- The 40 named downstream consumer links are a crosswalk; a consumer is fully normalized only when it resolves to a formula ID.
- Facility upgrade costs, power network, staffing roster, environmental infrastructure, storage, hauling and RV progression are maintained in their dedicated sources.
- The graph does not encode a player's selected active facilities or current inventory.

## Update procedure

1. Check the [dataset registry](../../../data/homeland/dataset-registry.json) for ownership and scope.
2. Add or reconcile canonical item identities before adding edges.
3. Add a formula only when source evidence identifies a production/gathering job.
4. Add consumed-input and primary-output edges separately.
5. Preserve source paths and evidence status.
6. Keep unresolved fields null and conflicts explicit.
7. Validate unique IDs and all item/formula references.
8. Update the dataset summary and this coverage page together.

For the full question-first route, see the [Homeland start page](../README.md) and [data model](../data-model.md).
