# Jukebox Dryer — Full 14-Recipe Catalogue Normalized

**Snapshot:** 2026-12-04  
**Source ledger:** [Jukebox Dryer facility audit](../facilities/jukebox-dryer.md)  
**Structured graph:** [Canonical items and dependency edges](../../../data/homeland/resources/canonical-items-and-dependency-edges.json)

## Coverage

All **14 Jukebox Dryer recipes** now have formula records, consumed-input edges and ×1 primary-output edges.

| Recipe | Input per batch | Workload | Dark | Tier / RV | Sale |
|---|---|---:|---:|---|---:|
| Potato Chips | Potato ×8 | 54 | Lv1 | Lv1 / RV4 | 110 |
| Dried Lemon Slices | Lemon ×8 | 54 | Lv1 | Lv2 / RV5 | 190 |
| Dried Cherry Blossom | Cherry Blossom ×7 | 68 | Lv2 | Lv3 / RV7 | 410 |
| Dried Bean Curd | Tofu ×1 | 68 | Lv2 | Lv3 / RV7 | 330 |
| Dried Apple Slices | Apple ×8 | 68 | Lv2 | Lv4 / RV10 | 510 |
| Dried Strawberries | Strawberry ×8 | 68 | Lv2 | Lv4 / RV10 | 690 |
| Dried Ginseng | Ginseng ×3 | 81 | Lv3 | Lv5 / RV12 | 1,120 |
| Nuts | Chestnut ×7; Walnut ×6 | 162 | Lv3 | Lv5 / RV12 | 1,980 |
| Dried Grapes | Grapes ×9 | 81 | Lv3 | Lv6 / RV14 | 1,210 |
| Shredded Coconut | Coconut ×5 | 81 | Lv3 | Lv6 / RV14 | 1,470 |
| Dried Cranberries | Cranberry ×7 | 81 | Lv3 | Lv7 / RV18 | 2,080 |
| Dried Flowers | Petals ×6 | 81 | Lv3 | Lv7 / RV18 | 1,990 |
| Agave Fiber | Agave ×6 | 81 | Lv3 | Lv8 / RV21 | 2,280 |
| Dried Orange Flower | Orange Flower ×8 | 81 | Lv3 | Lv8 / RV21 | 2,660 |

## Operational notes retained

The source audit reports one worker slot, 20 output storage, E-mode from RV12, and two placements from RV11. Nimble is the matching personality (+20% work efficiency). Workload is not elapsed time.

Dried Bean Curd's Tofu input is a processed Carousel Mill output, so its full-chain throughput depends on Tofu production and Mill capacity. Dried Flowers consumes Petals; this catalogue does not assign an unsupported Petal acquisition route.

## Graph snapshot

- Jukebox Dryer formulas: 14 / 14
- Total formulas: 83
- Canonical item identities: 140
- Consumed-input edges: 148
- Primary-output edges: 83
- Named downstream consumer links normalized: 40 / 40

No Electric timer values or net profit figures are inferred in this normalization.
