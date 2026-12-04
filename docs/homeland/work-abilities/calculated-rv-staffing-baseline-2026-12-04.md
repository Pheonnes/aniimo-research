# Calculated RV Staffing Baseline — 2026-12-04

**Record:** HWA-RV-CALC-2026-12-04  
**Status:** E4 calculated baseline; not client-verified

## 1. Model boundary

This calculation layer uses existing recipe, worker-rate, RV-capacity and production-chain records. It separates Aniimo capacity, potential workshop-slot demand, recipe-justified staffing, field work, logistics, and staffed versus Electric operation.

The older staffing report's fixed hauling counts (2–8) and blanket “haul first” sequence are not accepted as optimized recommendations. They remain historical E4 heuristics. Every hauler also carries another production ability (108/108 forms in the current census), so a hauler has an opportunity cost. The correct model is marginal: add or remove one hauler and compare net station throughput, buffer blockage and delivered resources over the same observation window.

## 2. Capacity arithmetic across RV2–22

The structured companion JSON records all 21 RV levels. Production slots if all staffed is the sum of unlocked workshop slots, not a recommendation to fill them. The residual capacity is before field crews, hauling, leisure and utility duties.

| RV | Aniimo capacity | Workshop slots if all staffed | Residual before field/logistics |
|---:|---:|---:|---:|
| 2 | 8 | 2 | 6 |
| 3 | 11 | 4 | 7 |
| 4 | 14 | 6 | 8 |
| 5 | 17 | 8 | 9 |
| 6 | 20 | 13 | 7 |
| 7 | 22 | 14 | 8 |
| 8 | 24 | 16 | 8 |
| 9 | 26 | 16 | 10 |
| 10 | 28 | 20 | 8 |
| 11 | 30 | 22 | 8 |
| 12 | 32 | 25 | 7 |
| 13 | 34 | 27 | 7 |
| 14 | 36 | 31 | 5 |
| 15 | 38 | 34 | 4 |
| 16 | 40 | 35 | 5 |
| 17 | 42 | 36 | 6 |
| 18 | 43 | 41 | 2 |
| 19 | 44 | 41 | 3 |
| 20 | 45 | 41 | 4 |
| 21 | 46 | 41 | 5 |
| 22 | 47 | 41 | 6 |

The sharp RV18 squeeze means a full staffed workshop layout leaves only two Aniimo before field production and logistics. A fixed “staff everything” roster is structurally unsound.

## 3. Recipe-driven worked calculations

### RV2 — Wheatmeal

Source recipe: Carousel Mill Lv1, 50 Wheat → 1 Wheatmeal, workload 54, Wind Lv1. Farmland Wheat is listed as 5 per 4-minute growth cycle.

- Wheat harvests required: 50 / 5 = 10.
- One plot's growth-only supply time: 10 × 4 = **40 minutes**.
- Growth-only rate: 5 / 4 × 60 = **75 Wheat/hour per plot**.
- This excludes planting, tending, harvest, storage and hauling.

**Source conflict:** the Mill table lists workload 54 and a 54-second batch duration, but source gross/hour is 1,333 coins at 70 coins per batch. At 54 seconds, the gross rate would be 4,666.7 coins/hour; 1,333 coins/hour implies about 189 seconds per batch. Do not use the gross/hour or 54-second timer to forecast throughput until reconciled. Keep workload and inputs as source facts; capture the actual current-client timer later.

### RV2 — Growth Bud

Source recipe: Dance Pad Polisher Lv1, Potato ×23 → Growth Bud ×3, workload 1,200, Lightning Lv1. Each Bud grants 1,000 EXP.

- Standard Potato yield: 2 per 10m40s growth cycle.
- 23 Potato requires 12 harvests (24 output), or **128 minutes / 2h08m growth-only** on one sequential plot.
- Batch output: 3,000 Aniimo EXP.
- For a Lv1 recipe, Lightning Lv1/2/3/4 rates are 60/90/120/150 work per minute.
- Derived staffed times: **20m / 13m20s / 10m / 8m**, before food modifiers or player assistance.
- Quick Potato at Farmland Lv4 + Ecological Module Lv3 yields 46 per 40 minutes, enough for two Bud batches. It is not an RV2 option.

At RV2, the Polisher has one worker slot. Choose the highest Lightning level actually available without pulling a scarce worker away from a more constrained station. No matching personality bonus is listed. Catalogue Lv1 candidates include Bolty, Bulbly, Fentuft and Nimbi Rainfall; higher-level Lightning forms are available in the broader roster, but the player's exact form inventory is not assumed.

### RV2 — Farmland tending

The pre-patch crop table lists Wheat tending as Grass Lv1 + Dark Lv1, and Potato as Earth Lv1 + Grass Lv1 + Dark Lv1. The 26-November patch added automatic rain watering, but does not establish whether current formula panels still show the same ability distribution or how tending workload changed. Crop yield and growth arithmetic can be calculated; exact post-patch tending headcount remains provisional. No Water removal or worker reduction is assumed.

## 4. Recipe-level worker selection

1. Match the recipe's required ability step before optimizing anything else.
2. On processing steps, use the processing efficiency table. A Lv4 worker on a Lv3 processing step has no speed advantage over Lv3; Lv3 with the matching facility personality gets +20% and beats Lv4 without it.
3. On field/leisure work, use the separate field efficiency table; do not reuse processing rates.
4. Apply the empty-food-bowl ×0.2 multiplier before comparing workers.
5. A multi-suitability form can only perform one post at a time. Count it once and model task sharing explicitly.
6. Compare staffed production against Electric mode at RV12+. E-mode can free a worker but consumes grid power and does not remove input, output-buffer or hauling constraints.
7. For hauling, test 0/1/2… haulers and stop at the smallest count that prevents sustained buffer blockage without reducing net production throughput. This is a measured operating point, not a fixed target.

## 5. RV phase implications

- **RV2–5:** Capacity is ample relative to unlocked processing slots. Support core production plus a small field/logistics crew, but select assignments from the active recipe queue. Do not staff optional facilities merely because slots exist.
- **RV6–9:** Woodworking Bench and Chimney Kiln unlock and become the long-chain processors. Staff them when raw Woodland/Mine inputs and upgrade-gate demand justify it. Leisure and low-value single-slot stations are lower priority.
- **RV10–13:** Production slots grow faster than Aniimo capacity. Use recipe queue demand and input buffers to staff only constrained stations. Electric mode opens at RV12 and must be evaluated against the power budget.
- **RV14–17:** Capacity pressure persists as placement caps rise. Reserve workers for the active woodworking/ore chain and critical crop/field supply; treat other stations as demand-driven.
- **RV18–22:** There are 41 potential workshop slots against 43–47 Aniimo capacity. Filling every station leaves only 2–6 workers for field production and logistics. Use a mixture of staffed and Electric stations and measured hauling.

These are allocation constraints, not a claim that one fixed team is optimal for every player inventory or recipe queue.

## 6. Conflicts and uncertainty retained

- Farmland tending: recipe table is a 23-November pre-patch snapshot; current formula ability distributions and post-rain behavior remain unverified.
- Carousel Mill Wheatmeal: 54 workload / 54-second source timer conflicts with 1,333 source gross coins/hour at 70 coins per batch.
- RV21/RV22 ore plate cost: current working four-source scenario is 460 / 1,320; Aniiland/AniimoWiki higher scenarios remain documented.
- Prismana Lv4 forms exist in roster rows, but acquisition/availability for a player's team is not established.
- Fixed hauling targets in the older model are unverified heuristics, not recommendations.
- No controlled staffing trials are populated. No calculated result is marked VERIFIED_FOR_BUILD.

## 7. Source records

- [Worker suitability and production staffing by RV](worker-suitability-and-production-staffing-2026-12-03.md)
- [Farmland crop recipes](../facilities/farmland/recipes.md)
- [Farmland watering and timing](../facilities/farmland/watering-timing.md)
- [Carousel Mill recipes](../facilities/carousel-mill/recipes.md)
- [Dance Pad Polisher audit](../facilities/dance-pad-polisher.md)
- [RV2–22 phased resource supply model](../foundations/rv2-22-phased-resource-supply-upgrade-gate-model-2026-12-02.md)

**Evidence class:** E3 source-derived facts; E4 calculations and staffing implications. No E1 client trial is claimed.

Last updated: 2026-12-04.
