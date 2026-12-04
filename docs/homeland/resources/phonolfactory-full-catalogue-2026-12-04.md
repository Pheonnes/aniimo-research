# Phonolfactory Table — Full Recipe Catalogue Normalized

**Snapshot:** 2026-12-04  
**Source ledger:** [Phonolfactory Table facility audit](../facilities/phonolfactory-table.md)  
**Structured graph:** [Canonical items and dependency edges](../../../data/homeland/resources/canonical-items-and-dependency-edges.json)

## Coverage

All **16 named Phonolfactory Table recipes** in the source ledger now have formula records, input edges and one-item primary output edges.

| Recipe | Inputs per batch | Workload | Perfumery | Tier / RV | Sale | Additional gate |
|---|---|---:|---:|---|---:|---|
| Bamboo Joss Stick | Bamboo ×15; Aromathyst ×2 | 135 | Lv2 | Lv1 / RV6 | 470 | — |
| Rose Incense | Rose ×12; Aromathyst ×2 | 135 | Lv2 | Lv2 / RV7 | 790 | — |
| Cherry Incense | Dried Cherry Blossom ×1; Aromathyst ×4 | 135 | Lv2 | Lv2 / RV7 | 840 | — |
| Lavender Incense | Lavender ×11; Aromathyst ×2 | 135 | Lv2 | Lv3 / RV10 | 1,270 | — |
| Lemon Incense | Lemon ×12; Aromathyst ×2 | 135 | Lv2 | Lv3 / RV10 | 700 | — |
| Advanced Lemon Incense | Lemon ×12; Aromathyst ×2 | 135 | Lv2 | Lv3 / RV10 | 900 | Crafting Module Lv3 |
| Herbal Ginseng Aroma | Ginseng Powder ×1; Aromathyst ×8 | 162 | Lv3 | Lv4 / RV14 | 2,360 | — |
| Soap | Coconut Oil ×1; Petals ×6; Deep Rock Spring Water ×6 | 243 | Lv3 | Lv5 / RV17 | 5,500 | — |
| Premium Soap | Coconut Oil ×1; Petals ×6; Deep Rock Spring Water ×6 | 243 | Lv3 | Lv5 / RV17 | 6,320 | Crafting Module Lv5 |
| Mixed Perfume | Dried Flowers ×1; Natural Mineral Spring ×6 | 162 | Lv3 | Lv6 / RV19 | 4,850 | — |
| Orange Flower Incense | Orange Flower ×8; Aromathyst ×8 | 162 | Lv3 | Lv6 / RV19 | 3,640 | — |
| Lotion | Orange Flower ×8; Coconut Oil ×2 | 162 | Lv3 | Lv6 / RV19 | 7,030 | Recipe Note: Lotion |
| Premium Mixed Perfume | Dried Flowers ×1; Natural Mineral Spring ×6 | 162 | Lv3 | Lv6 / RV19 | 5,520 | Crafting Module Lv7 |
| Coconut Milk Lotion | Coconut Milk ×1; Aromathyst ×8 | 243 | Lv3 | Lv7 / RV22 | 7,030 | — |
| Gold Dust Sachet | Dried Flowers ×1; Gold Dust ×1 | 162 | Lv3 | Lv7 / RV22 | 6,920 | — |
| Orange Flower Skin Balm | Dried Orange Flower ×1; Aromathyst ×8; Snowmelt Cold Spring ×6 | 243 | Lv3 | Lv7 / RV22 | 8,130 | — |

## Staffing implications retained from source

The facility audit identifies Fragrancier (Perfumery Lv3) as the only listed Aniimo at the recommended level for every recipe. Dewy has Perfumery Lv1 and is also the unique Aromathyst producer at Dewy House. This creates a staffing trade-off between operating the Phonolfactory Table and maintaining Aromathyst supply. Instinctive is the source-reported matching personality (+20% work efficiency).

## Recipe gate handling

Advanced Lemon Incense, Premium Soap and Premium Mixed Perfume retain their Crafting Module level requirements. Lotion's one-time Recipe Note is represented as an unlock gate, not a batch ingredient. Premium variants remain separate formula records even where their input quantities and workload match the base recipe.

## Graph snapshot

- Phonolfactory Table formulas: 16 / 16
- Total formula records: 61
- Canonical item identities: 123
- Consumed-input edges: 117
- Primary-output edges: 61

Workload is not elapsed time. No Electric timers or profit rates have been inferred in this normalization.
