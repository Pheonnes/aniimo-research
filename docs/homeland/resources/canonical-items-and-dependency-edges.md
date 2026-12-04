# Canonical Items and First Dependency Edges

**Structured record:** [`canonical-items-and-dependency-edges.json`](../../../data/homeland/resources/canonical-items-and-dependency-edges.json)  
**Snapshot:** 2026-12-04  
**Scope:** four primary resource systems plus the Carousel Mill production cluster.

## What this adds

- Stable project-local item IDs for resource outputs and Mill inputs/outputs
- Explicit Quick formula-to-base-item identity links
- Distinct Premium item identities where source output names differ
- Mineral Sand and Wood Block represented as co-output items, not independent timed recipes
- Fourteen Carousel Mill formula records with source-reported inputs, workloads, Wind requirements and sale values
- Input and output edges for every Mill formula
- Named downstream consumer edges for Mill processed outputs

## Coverage

| Record type | Count |
| --- | ---: |
| Canonical item identities | 63 |
| Primary resource formula links | 59 |
| Carousel Mill formulas | 14 |
| Mill input edges | 16 |
| Mill output edges | 14 |
| Named downstream consumer links | 40 |

## Identity rules

A Quick formula is a different formula but produces the same canonical item as its normal counterpart. For example, Quick Wheat points to the Wheat item, not a separate “Quick Wheat” item. Premium Wheat remains a separate item because it is a separately named output and a separate Mill input. This prevents false item duplication while preserving formula variants.

Mineral Sand and Wood Block are secondary outputs attached to their Mine/Woodland harvest. They do not receive separate timers or separate production batches.

## Carousel Mill dependency cluster

The fourteen formulas are Wheatmeal, Milled Rice, Tofu, Lavender Powder, Ginseng Powder, Rice Drink, Coconut Oil, Refined Flour, Cocoa Powder, Coconut Milk, Pearl Powder, Bright Silver Powder, Gold Dust and Sorghum Flour.

The graph captures their known raw inputs. It also records named downstream consumers from the crosswalk. Those consumer links are explicitly marked as not yet normalized to formula IDs; they are navigation edges, not complete downstream recipe records.

## Data quality boundaries

- Output quantity is null where the source crosswalk does not state it.
- Workload remains distinct from elapsed time.
- Electric timers are source-reported/modelled execution metadata.
- Source-reported sale values are not net profit.
- Raw origins such as Pearl and Gold-Speck Cap are retained as named facility routes, but their upstream facility formulas are not yet structured here.
- No missing recipe formula or item quantity has been inferred.

## Next extraction

Normalize the Mill's downstream consumer formulas, then extend the same item/formula/edge structure across the next high-dependency facility cluster. Keep all source-native row manifests and conflict records intact.
