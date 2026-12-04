# Phonolfactory Table — Dependency Graph Expansion

**Snapshot:** 2026-12-04  
**Structured graph:** [Canonical items and dependency edges](../../../data/homeland/resources/canonical-items-and-dependency-edges.json)  
**Source ledger:** `docs/homeland/facilities/phonolfactory-table.md`

## Added recipes

| Recipe | Ingredients per batch | Workload | Perfumery | RV / level | Sale |
|---|---|---:|---:|---|---:|
| Soap | Coconut Oil ×1; Petals ×6; Deep Rock Spring Water ×6 | 243 | Lv3 | RV17 / Lv5 | 5,500 |
| Premium Soap | Coconut Oil ×1; Petals ×6; Deep Rock Spring Water ×6 | 243 | Lv3 | RV17 / Lv5 | 6,320 |
| Lotion | Orange Flower ×8; Coconut Oil ×2 | 162 | Lv3 | RV19 / Lv6 | 7,030 |
| Coconut Milk Lotion | Coconut Milk ×1; Aromathyst ×8 | 243 | Lv3 | RV22 / Lv7 | 7,030 |
| Gold Dust Sachet | Dried Flowers ×1; Gold Dust ×1 | 162 | Lv3 | RV22 / Lv7 | 6,920 |
| Orange Flower Skin Balm | Dried Orange Flower ×1; Aromathyst ×8; Snowmelt Cold Spring ×6 | 243 | Lv3 | RV22 / Lv7 | 8,130 |

All six rows produce one item per batch. Premium Soap retains its Crafting Module Level 5 gate. Lotion retains its one-time Recipe Note gate; the note is not treated as an ingredient.

## Attribution and progression notes

The current facility audit attributes all six recipes to Phonolfactory Table. Coconut Milk Lotion and Gold Dust Sachet were corrected in the November 26 build 4047363 item-attribution patch; older facility descriptions are superseded historical text.

Phonolfactory Table unlocks at RV6 and reaches Level 7 at RV22 in the later in-game-checked station record. E-mode is available from RV12. The exact per-recipe Electric timers were not copied into this graph expansion and remain unpopulated.

The station uses Perfumery, with Instinctive matching personality (+20% work efficiency). The current source audit identifies Fragrancier at Perfumery Lv3 and Dewy at Lv1. Recipe-level ability requirements are recorded as Perfumery Lv3 for these six rows.

## Graph coverage after this expansion

- New Phonolfactory formulas: 6
- Total formula records in graph: 33
- Total consumed-input edges: 58
- Total primary-output edges: 33
- Canonical item identities: 92

## Boundaries

Input origins are recorded as source-attributed routes, not proof that every upstream recipe is fully normalized. Electric timer values, ingredient acquisition quantities beyond the captured recipes, and full-chain profit are not inferred.
