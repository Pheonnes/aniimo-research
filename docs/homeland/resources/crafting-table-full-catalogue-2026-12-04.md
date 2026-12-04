# Crafting Table — Complete 32-Recipe Catalogue Normalized

**Snapshot:** 2026-12-04  
**Source ledger:** [Crafting Table recipe ledger](../facilities/crafting-table/recipes.md)  
**Station audit:** [Crafting Table facility index](../facilities/crafting-table.md)  
**Structured graph:** [Canonical items and dependency edges](../../../data/homeland/resources/canonical-items-and-dependency-edges.json)

## Coverage

All **32 current Crafting Table formulas** now have structured formula records, consumed-input edges and ×1 primary-output edges. The three previously normalized recipes were retained; 29 additional formulas were added. The archived Harvest Platter is excluded from the current catalogue and remains documented in the source history.

| Recipe | Tier / RV | Inputs per batch | Workload | Required ability | Sale |
|---|---|---|---:|---|---:|
| Lavender Sachet | Lv4 / RV9 | Lavender Powder ×1; Cotton Fabric ×1 | 135 | Artisanship 2 | 1,580 |
| Pearl Face Cream | Lv8 / RV20 | Pearl Powder ×1; Lotion ×1 | 243 | Artisanship 3 | 11,130 |
| Glitter Powder | Lv9 / RV22 | Gold Dust ×1; Bright Silver Powder ×1; Scales ×12 | 243 | Artisanship 3 | 11,560 |
| Wood Sculpture | Lv1 / RV3 | Willow Wood ×19 | 54 | Artisanship 1 | 90 |
| Bamboo Ware | Lv2 / RV5 | Bamboo ×10 | 54 | Artisanship 1 | 190 |
| Premium River-Washed Stones | Lv2 / RV5 | Rock ×18; Well Water ×5 | 108 | Artisanship 1 | 360 |
| River-Washed Stones | Lv2 / RV5 | Rock ×18; Well Water ×5 | 108 | Artisanship 1 | 300 |
| Pottery | Lv3 / RV7 | Clay ×15; Well Water ×8 | 135 | Artisanship 2 | 630 |
| Premium Rose Freshener | Lv3 / RV7 | Rose Incense ×1; Bamboo ×13 | 203 | Perfumery 2 | 1,420 |
| Rose Freshener | Lv3 / RV7 | Rose Incense ×1; Bamboo ×13 | 203 | Artisanship 2 | 1,270 |
| Bouquet | Lv4 / RV9 | Rose ×8; Lavender ×7 | 135 | Artisanship 2 | 1,120 |
| Shell Ornament | Lv4 / RV9 | Shell ×6; Cotton Thread ×1 | 135 | Artisanship 2 | 1,190 |
| Magic Pumpkin Lantern | Lv4 / Season | Magic Pumpkin ×8 | 68 | Artisanship 2 | 650 |
| Memory Lantern | Lv4 / Season | Memory Lanternfruit ×8; Cotton Thread ×1 | 135 | Artisanship 2 | 1,220 |
| Advanced Wind Chime | Lv5 / RV12 | Copper Ore ×5; Woolen Yarn ×1; Star ×2 | 243 | Artisanship 3 | 3,600 |
| Dream Catcher | Lv5 / RV12 | Cotton Thread ×1; Woolen Yarn ×1 | 162 | Artisanship 3 | 1,730 |
| Star Wish Lantern | Lv5 / RV12 | Copper Ore ×5; Star ×2 | 162 | Artisanship 3 | 2,140 |
| Wind Chime | Lv5 / RV12 | Copper Ore ×5; Woolen Yarn ×1; Star ×2 | 243 | Artisanship 3 | 3,180 |
| Glowfruit Lantern Set | Lv5 / Season | Memory Lantern ×1; Magic Pumpkin Lantern ×1 | 243 | Artisanship 3 | 2,710 |
| Pearl Necklace | Lv6 / RV15 | Pearl ×2; Palm Rope ×1 | 162 | Artisanship 3 | 3,210 |
| Porcelain | Lv6 / RV15 | Quartz Ore ×4; Deep Rock Spring Water ×6 | 162 | Artisanship 3 | 2,960 |
| Rubber Duck | Lv6 / RV15 | Natural Rubber ×3 | 81 | Artisanship 3 | 1,540 |
| Woven Toy | Lv6 / RV15 | Palm Rope ×1 | 81 | Artisanship 3 | 1,580 |
| Advanced Gemstone Dust | Lv7 / RV18 | Gem ×2; Scales ×8 | 162 | Artisanship 3 | 5,210 |
| Dye | Lv7 / RV18 | Petals ×6; Scales ×8 | 162 | Artisanship 3 | 4,280 |
| Flowers in a Bottle | Lv7 / RV18 | Dried Flowers ×1; Porcelain ×1 | 243 | Artisanship 3 | 7,700 |
| Gemstone Dust | Lv7 / RV18 | Gem ×2; Scales ×8 | 162 | Artisanship 3 | 4,600 |
| Doll | Lv8 / RV20 | Dyed Cotton Fabric ×1; Wool Fabric ×1 | 324 | Artisanship 3 | 11,110 |
| Star Diamond | Lv8 / RV20 | Gem ×2; Star ×2 | 162 | Artisanship 3 | 3,990 |
| Orange Flower Scented Mat | Lv9 / RV22 | Dried Orange Flower ×1; Sisal Plush Mat ×1 | 243 | Artisanship 3 | 10,050 |
| Premium Quicksilver Springstone | Lv9 / RV22 | Silver Ore ×2; Snowmelt Cold Spring ×6 | 162 | Artisanship 3 | 7,330 |
| Quicksilver Springstone | Lv9 / RV22 | Silver Ore ×2; Snowmelt Cold Spring ×6 | 162 | Artisanship 3 | 6,430 |

All output quantities are one per batch. Workload is not elapsed time. Source gross/hour figures are intentionally not used as net profit or verified throughput.

## Source conflicts and unlock handling

- **Magic Pumpkin Lantern, Memory Lantern, Glowfruit Lantern Set:** seasonal Magical Wonder Night Formula Note recipes. AniimoPlay/Aniiland place the first two at Crafting Table Lv4 and Glowfruit Lantern Set at Lv5; AniimoTools places all three in its Level 1 section. The provisional table tiers are retained, but RV unlocks are null because the source row says Season. Live-client confirmation remains outstanding.
- **Premium Rose Freshener:** Perfumery Lv2 is provisionally used because AniimoPlay and Aniiland agree; AniimoTools lists Artisanship Lv2. The conflict is stored on the formula record.
- **Flowers in a Bottle:** requires its Recipe Note. Acquisition channel remains unresolved between the Home Shop bot listing and a previously captured Dream Spark Exchange catalogue entry.
- **Premium Quicksilver Springstone:** Crafting Module Lv8 is a separate gate from Crafting Table Lv9 / RV22.
- **Premium River-Washed Stones:** preserved as a distinct premium output/formula from River-Washed Stones despite identical input quantities and workload.

## Source-scope boundaries

The 32 active formulas are the current AniimoTools working inventory and are reconciled against AniimoPlay/Aniiland. AniimoPlay's 33 displayed identities include the archived Harvest Platter. Aniiland's 32 displayed identities include the archive but omit Glowfruit Lantern Set. The AniimoCamp capture has a bounded coverage gap: it ends at Doll (Lv8), omitting nine current formulas from the captured section.

## Operational and dependency implications

The station audit reports Artisanship as its normal work category, Judicious as the matching personality (+20% speed), one worker slot, 20 output storage, E-mode from RV12, and a 4×4 footprint. Premium Rose Freshener's Perfumery requirement remains the notable exception/conflict. Upstream inputs include resource outputs, Carousel Mill products, Jukebox Dryer products, Phonolfactory Table products and other facility goods. Their routes are only assigned where independently represented in the graph; unknown routes remain unassigned.

## Graph snapshot

- Crafting Table formulas: 32 / 32
- Total formulas: 112
- Canonical item identities: 176
- Consumed-input edges: 203
- Primary-output edges: 112
- Named downstream consumer links normalized: 40 / 40

No new gameplay tests were performed. Seasonal tiers, recipe-note acquisition and the Premium Rose Freshener ability remain explicitly qualified.
