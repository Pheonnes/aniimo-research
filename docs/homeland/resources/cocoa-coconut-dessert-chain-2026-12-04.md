# Cocoa and Coconut Dessert Chain — Recipe Expansion

**Snapshot:** 2026-12-04  
**Structured graph:** [Canonical items and dependency edges](../../../data/homeland/resources/canonical-items-and-dependency-edges.json)

## Added source-derived formulas

| Facility | Recipe | Inputs per batch | Workload | Ability | RV / level | Sale |
|---|---|---|---:|---|---|---:|
| simmering-pot | Malt Sugar | Premium Wheat ×15; Milled Rice ×2; Deep Rock Spring Water ×6 | 243 | Fire Lv3 | RV15 / Lv5 | 3,440 |
| simmering-pot | Cocoa Spread | Cocoa Powder ×1; Malt Sugar ×1 | 324 | Fire Lv3 | RV18 / Lv6 | 8,350 |
| bouncy-brew-keg | Coconut Cocoa | Coconut ×5; Cocoa Powder ×1 | 162 | Water Lv3 | RV19 / Lv5 | 4,930 |
| bouncy-brew-keg | Hot Cocoa | Cocoa Powder ×1; Natural Mineral Spring ×6 | 162 | Water Lv3 | RV19 / Lv5 | 5,330 |
| claw-game-cooker | Berry Chocolate Coconut Pudding | Cocoa Spread ×1; Strawberry ×16; Coconut Milk ×1 | 567 | Fire Lv3 | RV19 / Lv7 | 17,890 |
| claw-game-cooker | Premium Berry Chocolate Coconut Pudding | Cocoa Spread ×1; Strawberry ×16; Coconut Milk ×1 | 567 | Fire Lv3 | RV19 / Lv7 | 20,270 |

All six outputs are one item per batch. Premium Berry Chocolate Coconut Pudding has a Kitchen Module Level 7 gate and shares the base pudding's ingredients and workload.

## Chain links now represented

- Milled Rice + Premium Wheat + Deep Rock Spring Water → Malt Sugar
- Cocoa Powder + Malt Sugar → Cocoa Spread
- Cocoa Powder + Coconut → Coconut Cocoa
- Cocoa Powder + Natural Mineral Spring → Hot Cocoa
- Cocoa Spread + Strawberry + Coconut Milk → Berry Chocolate Coconut Pudding (base and Premium)

## Source files

- `docs/homeland/facilities/simmering-pot.md`
- `docs/homeland/facilities/bouncy-brew-keg.md`
- `docs/homeland/facilities/claw-game-cooker.md`

## Data boundaries

The facility ledgers state all quantities, workloads, ability levels, tier/RV gates and sale values transcribed above. Workload is not elapsed time. Sale values are gross item sale values, not net profit. Facility E-mode exists from RV12 for these stations, but no Electric timer values were added in this extraction.
