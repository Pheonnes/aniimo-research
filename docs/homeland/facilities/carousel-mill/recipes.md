# Carousel Mill — Recipes & Processing Chains

| Output | Mill Lv | RV | Inputs/batch | Workload | Ability | Output | Sale each | Source gross/hour |
| --- | ---: | ---: | --- | ---: | --- | ---: | ---: | ---: |
| Wheatmeal | 1 | 2 | 50 Wheat | 54 | Wind 1 | 1 | 70 | 1,333 |
| Milled Rice | 2 | 5 | 18 Rice | 54 | Wind 1 | 1 | 240 | 4,000 |
| Tofu | 2 | 5 | 16 Soybean | 54 | Wind 1 | 1 | 230 | 3,600 |
| Lavender Powder | 3 | 9 | 7 Lavender | 68 | Wind 2 | 1 | 650 | 11,051 |
| Ginseng Powder | 4 | 13 | 3 Ginseng | 81 | Wind 3 | 1 | 1,160 | 21,333 |
| Rice Drink | 4 | 13 | 2 Milled Rice + 16 Plain Fresh Water | 162 | Wind 3 | 1 | 1,860 | 21,467 |
| Coconut Oil | 5 | 16 | 5 Coconut | 81 | Wind 3 | 1 | 1,580 | 32,000 |
| Refined Flour | 5 | 16 | 15 Premium Wheat | 81 | Wind 3 | 1 | 1,260 | 32,000 |
| Cocoa Powder | 6 | 18 | 6 Cocoa | 81 | Wind 3 | 1 | 2,470 | 40,667 |
| Coconut Milk | 6 | 18 | 5 Coconut + 6 Natural Mineral Spring | 162 | Wind 3 | 1 | 3,820 | 40,667 |
| Pearl Powder | 6 | 18 | 2 Pearl | 81 | Wind 3 | 1 | 1,810 | 60,667 |
| Bright Silver Powder | 7 | 21 | 2 Silver Ore | 81 | Wind 3 | 1 | 3,140 | 55,333 |
| Gold Dust | 7 | 21 | 8 Gold-Speck Cap | 81 | Wind 3 | 1 | 3,140 | 55,200 |
| Sorghum Flour | 7 | 21 | 10 Sorghum | 81 | Wind 3 | 1 | 3,310 | 55,333 |

Source gross/hour is not net profit; subtract input opportunity cost and include upstream supply, worker uptime and power. Source batch duration is 54s for 54/68/81 workload rows and 1m48s for 162 workload rows.

Dependency highlights: Wheatmeal from Farmland Wheat; Rice Drink from Milled Rice + Well Plain Fresh Water (Milled Rice itself needs Rice); Coconut Milk from Woodland Coconut + Well Natural Mineral Spring; Pearl Powder from Shelly-specific Leisure production; Gold Dust from Coinwisp-specific Leisure production; Bright Silver Powder from Mine Silver Ore; Sorghum Flour from Farmland Sorghum.

Source: https://aniimoguide.com/homeland/recipes — updated 23 Nov 2026, build 1.1.3846247. Community-maintained.


## 2026-12-02 cross-source reconciliation

The 14 formula inventory, recipe tiers, ingredients, workloads and sale snapshots were cross-checked against AniimoTools (checked 27 Nov 2026), AniimoPlay (build 1.1.3846247 checked 31 Oct 2026) and Aniiland Planner 3.1.7 (updated 31 Oct 2026). The three sources agree on the current 14-formula inventory.

Alias normalization: AniimoTools and AniimoPlay use “Natural Mineral Spring” for the Coconut Milk input; Aniiland uses “Natural Mineral Spring Water.” Map both source labels to the canonical Well resource Natural Mineral Spring Water, retaining the source-native wording in evidence.

The existing “Source gross/hour” values remain attributed to Aniimoguide's 23 Nov 2026 snapshot. The three-source cross-check supports formula inputs, workload, output and sale price, but does not independently validate that gross/hour model. Keep it as source-reported, not a verified or net-profit figure.

Last updated: 2026-12-02.
