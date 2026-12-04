# Recipe Dependency Expansion — Rice, Drying, Perfumery and Crafting

**Snapshot:** 2026-12-04  
**Canonical graph:** [Canonical items and dependency edges](../../../data/homeland/resources/canonical-items-and-dependency-edges.json)

## Added recipes

| Facility | Recipe | Inputs per batch | Workload | Ability | Facility tier / RV | Sale |
|---|---|---|---:|---|---|---:|
| Pickling Jar | Sweet Rice Drink | Milled Rice ×1; Plain Fresh Water ×8; Rock Candy ×1 | 270 | Dark Lv2 | Lv2 / RV10 | 2,580 |
| Pickling Jar | Premium Sweet Rice Wine | Milled Rice ×1; Plain Fresh Water ×8; Rock Candy ×1 | 270 | Dark Lv2 | Lv2 / RV10 | 2,980 |
| Pickling Jar | Rice Vinegar | Rice Drink ×1 | 162 | Dark Lv3 | Lv3 / RV13 | 2,510 |
| Jukebox Dryer | Dried Bean Curd | Tofu ×1 | 68 | Dark Lv2 | Lv3 / RV7 | 330 |
| Phonolfactory Table | Herbal Ginseng Aroma | Ginseng Powder ×1; Aromathyst ×8 | 162 | Perfumery Lv3 | Lv4 / RV14 | 2,360 |
| Crafting Table | Lavender Sachet | Lavender Powder ×1; Cotton Fabric ×1 | 135 | Artisanship Lv2 | Lv4 / RV9 | 1,580 |
| Crafting Table | Pearl Face Cream | Pearl Powder ×1; Lotion ×1 | 243 | Artisanship Lv3 | Lv8 / RV20 | 11,130 |
| Crafting Table | Glitter Powder | Gold Dust ×1; Bright Silver Powder ×1; Scales ×12 | 243 | Artisanship Lv3 | Lv9 / RV22 | 11,560 |
| Blazing Stove | Ginseng Chestnut Cake | Ginseng Powder ×1; Chestnut ×7 | 162 | Fire Lv3 | Lv3 / RV13 | 2,510 |

All outputs are ×1 per batch. Premium Sweet Rice Wine retains its Kitchen Module Level 4 gate. Workload is not elapsed time.

## Dependency links now connected

- Milled Rice + Plain Fresh Water + Rock Candy → Sweet Rice Drink / Premium Sweet Rice Wine
- Rice Drink → Rice Vinegar
- Tofu → Dried Bean Curd
- Ginseng Powder + Aromathyst → Herbal Ginseng Aroma
- Lavender Powder + Cotton Fabric → Lavender Sachet
- Pearl Powder + Lotion → Pearl Face Cream
- Gold Dust + Bright Silver Powder + Scales → Glitter Powder
- Ginseng Powder + Chestnut → Ginseng Chestnut Cake

The graph now has **36 of 40 named consumer edges normalized**. Four remain: Steamed Vermicelli Roll, Walnut Cake, Coconut Cookie and Flower Bread.

## Data boundaries

All ingredient quantities, workloads, ability levels, facility tiers, RV unlocks and sale values above are transcribed from the corresponding facility recipe ledgers. No new gameplay test or Electric timer inference was used. Ingredient origins are recorded as source-attributed routes, not proof that all upstream formulas have been normalized.

## Current graph totals

- Canonical items: 108
- Formula records: 48
- Consumed-input edges: 92
- Primary-output edges: 48
- Normalized downstream consumers: 36 / 40
