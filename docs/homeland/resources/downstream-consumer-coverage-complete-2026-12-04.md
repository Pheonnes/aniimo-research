# Completion of the 40 Named Downstream Consumer Links

**Snapshot:** 2026-12-04  
**Canonical graph:** [Canonical items and dependency edges](../../../data/homeland/resources/canonical-items-and-dependency-edges.json)

## Final four recipe rows normalized

| Facility | Recipe | Inputs per batch | Workload | Ability | Facility tier / RV | Sale |
|---|---|---|---:|---|---|---:|
| Blazing Stove | Walnut Cake | Walnut ×6; Rice Drink ×1 | 243 | Fire Lv3 | Lv3 / RV13 | 3,550 |
| Blazing Stove | Steamed Vermicelli Roll | Rice Drink ×1 | 162 | Fire Lv3 | Lv3 / RV13 | 2,510 |
| Claw Game Cooker | Coconut Cookie | Shredded Coconut ×1; Refined Flour ×1 | 162 | Fire Lv3 | Lv6 / RV16 | 3,700 |
| Claw Game Cooker | Flower Bread | Refined Flour ×1; Dried Flowers ×1 | 162 | Fire Lv3 | Lv7 / RV19 | 4,610 |

Each output is ×1 per batch. Values are transcribed from the facility recipe ledgers. Workload is not elapsed time.

## Coverage milestone

All **40 of 40** named downstream consumer links now resolve to normalized formula records. The 14 Carousel Mill formulas remain represented separately from downstream facilities.

## Validation contract

The final graph was checked for unique canonical item IDs, unique formula IDs, all consumed-input references resolving, all primary-output references resolving, and no remaining unnormalized entries in the original 40 named consumer links.

This completes the original named-consumer crosswalk scope. It does **not** mean every recipe across every Homeland facility is now catalogued; full facility-ledger ingestion and deeper upstream route normalization remain separate work.

## Current graph totals

- Canonical items: 113
- Formula records: 52
- Consumed-input edges: 99
- Primary-output edges: 52
- Named downstream consumer links normalized: 40 / 40
