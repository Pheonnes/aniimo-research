# Bouncy Brew Keg — Complete 20-Recipe Catalogue Normalized

**Snapshot:** 2026-12-04  
**Source ledger:** [Bouncy Brew Keg facility audit](../facilities/bouncy-brew-keg.md)  
**Structured graph:** [Canonical items and dependency edges](../../../data/homeland/resources/canonical-items-and-dependency-edges.json)

## Coverage

All **20 recipes** listed in the current Bouncy Brew Keg source ledger now have formula records, consumed-input edges and ×1 primary-output edges. Three records were already present; 17 were added in this pass.

| Recipe | Keg tier / RV | Inputs per batch | Workload | Recommended Water | Sale |
|---|---|---|---:|---:|---:|
| Toasted Rice Green Tea | Lvundefined / RVundefined | Milled Rice ×2; Well Water ×8 | 135 | Lv2 | 740 |
| Wheat Tea | Lv1 / RV6 | Wheat ×50; Well Water ×10 | 135 | Lv2 | 330 |
| Apple Juice | Lv2 / RV9 | Apple ×8; plain fresh water ×8 | 135 | Lv2 | 1,000 |
| Gleam Fruit Nectar | Lv2 / seasonal | Memory Lanternfruit ×8; plain fresh water ×8 | 135 | Lv2 | 1,180 |
| Potato Kvass | Lv2 / RV9 | Potato ×15; Rock Candy ×1; plain fresh water ×8 | 270 | Lv2 | 2,640 |
| Strawberry Juice | Lv2 / RV9 | Strawberry ×8; plain fresh water ×8 | 135 | Lv2 | 1,180 |
| Sugarcane Juice | Lv2 / RV9 | Sugarcane ×6 | 68 | Lv2 | 650 |
| Ginseng Water | Lv3 / RV13 | Dried Ginseng ×1; Deep Rock Spring Water ×6 | 162 | Lv3 | 2,670 |
| Grape Juice | Lv3 / RV13 | Grapes ×9; Deep Rock Spring Water ×6 | 162 | Lv3 | 2,390 |
| Grape Lemon Drink | Lv3 / RV13 | Grapes ×9; Lemon ×16; Deep Rock Spring Water ×6 | 243 | Lv3 | 2,970 |
| Walnut Milk | Lv3 / RV13 | Walnut ×6; Deep Rock Spring Water ×6 | 162 | Lv3 | 2,270 |
| Coconut Cooler | Lv4 / RV17 | Coconut ×5 | 81 | Lv3 | 1,650 |
| Cranberry Juice | Lv4 / RV17 | Cranberry ×7; Natural Mineral Spring ×6 | 162 | Lv3 | 4,060 |
| Agave Drink | Lv5 / RV19 | Agave Syrup ×1; Natural Mineral Spring ×6 | 243 | Lv3 | 6,610 |
| Coconut Cocoa | Lv5 / RV19 | Coconut ×5; Cocoa Powder ×1 | 162 | Lv3 | 4,930 |
| Hot Cocoa | Lv5 / RV19 | Cocoa Powder ×1; Natural Mineral Spring ×6 | 162 | Lv3 | 5,330 |
| Orange Flower Dew | Lv5 / RV19 | Orange Flower ×8; Natural Mineral Spring ×6 | 162 | Lv3 | 4,700 |
| Cocoa Sweet Cone | Lv6 / RV22 | Sweet Cone ×2; Cocoa Spread ×1 | 405 | Lv3 | 15,380 |
| Red Sorghum Rice Drink | Lv6 / RV22 | Sorghum Fermented Mash ×1 | 162 | Lv3 | 8,250 |
| Sugar Core Sweet Cone | Lv6 / RV22 | Sweet Cone ×2; Agave Syrup ×1 | 243 | Lv3 | 8,340 |

All outputs are ×1 per batch. The source's Water level column is labelled **Recommended Water**, so the structured records preserve it as a recommendation, not a hard eligibility requirement. Workload is not elapsed time.

## Seasonal and facility handling

Gleam Fruit Nectar remains a seasonal formula at Keg Lv2 with no numeric RV unlock assigned because the source row only says seasonal. The other 19 recipes use their listed facility tier and RV unlock.

## Operational implications

The source audit identifies Water as the work ability, Energetic as the matching personality (+20% work efficiency), one worker slot, 20 output storage, and a six-level progression from RV6 through RV22. The facility is therefore a potential shared staffing demand for Aniimo that may also be needed by other Water-ability facilities; the roster-level allocation remains a separate calculation.

## Graph snapshot

- Bouncy Brew Keg formulas: 20 / 20
- Total formula records: 129
- Canonical item identities: 194
- Consumed-input edges: 236
- Primary-output edges: 129
- Named downstream consumer links normalized: 40 / 40

No new gameplay tests, timer assumptions or net-profit claims were added.
