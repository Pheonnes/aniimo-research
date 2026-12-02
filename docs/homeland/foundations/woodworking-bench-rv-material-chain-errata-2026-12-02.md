# Woodworking Bench & RV Material-Chain Errata — 2026-12-02

**Last updated:** 2026-12-02  
**Status:** Calculation corrected; RV ore-chain source conflict documented; live-client confirmation open  
**Parent audit:** [Woodworking Bench complete facility audit](../facilities/woodworking-bench.md)

## 1. Corrected Woodland supply calculation

The complete RV7–22 Woodworking Bench material schedule requires 7,435,760 raw Wood Blocks when all processed wood products and intermediates are manufactured from scratch and no stock is owned.

At the RV22 maximum Woodland layout:
- 21 Woodland plots
- 122 Wood Blocks per Level 6 batch
- 40-minute growth cycle
- 21 × 122 = 2,562 Wood Blocks per 40-minute cycle
- 2,562 ÷ 40 = 64.05 Wood Blocks/minute
- 7,435,760 ÷ 64.05 = **116,093.05 minutes**
- Equivalent to **1,934.88 hours / 80.62 continuous days**

The prior main audit expressed 1,934.9 hours as 1,934,885 minutes. That was a factor-of-16.67 conversion error. The corrected value is 116,093 minutes.

This is an idealized maximum-cap steady-state supply model, not a literal RV6-to-RV22 progression ETA. The 21-plot cap is not available until RV22, and Woodland Level 6 is unlocked at RV18. Earlier progression has fewer plots and lower Woodland levels. The model also assumes every plot completes every 40-minute cycle without downtime, all climate/work requirements are met, all Wood Blocks are hauled and retained, and no output is diverted elsewhere.

## 2. Woodworking Bench material schedule

| RV progression | Upgrade output demand | Direct input | Raw Wood Block equivalent |
| --- | ---: | --- | ---: |
| RV6→RV10 | Rough Lumber ×4,910 | Wood Block ×8 each | 39,280 |
| RV10→RV14 | Standard Planks ×4,050 | Rough Lumber ×8 each | 259,200 |
| RV14→RV18 | Laminated Beams ×2,300 | Standard Planks ×8 each | 1,177,600 |
| RV18→RV22 | Densified Timber Component ×2,910 | Laminated Beams ×4 each | 5,959,680 |
| **Total** | **1,061,890 Bench batches across all stages** | Full recursive conversion | **7,435,760 Wood Blocks** |

Derived production batches from scratch:
- Rough Lumber: 929,470
- Standard Planks: 115,570
- Laminated Beams: 13,940
- Densified Timber Component: 2,910
- Total: 1,061,890 batches

E-mode baseline is 27 seconds per batch at 100% supply and 22.5 seconds at 120%. For all batches this is 7,964.18 machine-hours on one bench at 100%, or 6,636.81 machine-hours at 120%. Four simultaneously running fully upgraded benches reduce the theoretical machine-time floor to 82.96 days at 100% or 69.13 days at 120%, assuming 240 power and uninterrupted inputs. This is a machine-time floor, not an end-to-end ETA.

## 3. Parallel Chimney Kiln ore-chain discrepancy

The Woodworking Bench demand of 2,910 Densified Timber Components is stable in the current source set. The corresponding Microcrystalline Ore Plate demand is not:

| RV upgrade | AniimoTools | AniimoPlay | Metabot | Aniimo.th.gl | Aniiland Planner 3.1.7 | AniimoWiki |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| RV19 | 220 | 220 | 220 | 220 | 220 | 220 |
| RV20 | 270 | 270 | 270 | 270 | 270 | 270 |
| RV21 | 460 | 460 | 460 | 460 | 3,720 | 3,720 |
| RV22 | 1,320 | 1,320 | 1,320 | 1,320 | 10,500 | 10,580 |

The four-source convergent working values are 460 at RV21 and 1,320 at RV22. Aniiland and AniimoWiki outliers are retained; do not silently erase them. The convergent RV19–22 total is 2,270 plates. Aniiland's table totals 14,710, a 12,440-plate difference; AniimoWiki totals 14,790, a 12,520-plate difference.

At four Refined Ore per Microcrystalline Ore Plate, the convergent total implies 9,080 Refined Ore; the Aniiland total implies 58,840; the AniimoWiki total implies 59,160. These are derived recipe-chain requirements, not independently measured throughput. Live RV upgrade screen verification is still required.

This discrepancy belongs to the Chimney Kiln/ore chain, not the Woodworking Bench. It materially changes late-RV material planning, so the consolidated RV progression calculator must retain source-native values and an explicit selected working scenario.

## 4. Source register

- AniimoTools Woodworking Bench, in-game checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/woodworking-bench/
- AniimoTools RV levels, in-game checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/rv-levels/
- AniimoPlay RV levels, build 1.1.3846247 checked 31 Oct 2026: https://aniimoplay.com/homeland/rv-levels
- Metabot Woodworking Bench and RV upgrade items, build 1.0.3857679 checked 5 Nov 2026: https://metabot.gg/en/aniimo/homeland/facilities/woodworking-bench
- Aniimo.th.gl RV21 and RV22 records: https://aniimo.th.gl/db/rv_levels/rv_level_21 and https://aniimo.th.gl/db/rv_levels/rv_level_22
- Aniiland RV upgrade costs, Planner 3.1.7 updated 31 Oct 2026: https://aniiland.wintira.win/field-library/rv-upgrade-costs
- Aniiland RV roadmap: https://aniiland.pages.dev/field-library/rv-level-roadmap
- AniimoWiki RV planner: https://aniimowiki.dev/homeland/
- Aniimo Camp Home Recipes: https://aniimocamp.com/library/system-recipes/

## 5. Open validation

1. Confirm actual Woodland Level 6 Wood Block yield and 40-minute cycle in the live client.
2. Record Woodland plot caps at each RV stage and calculate a phased supply curve rather than assuming 21 plots throughout.
3. Confirm exact RV21 and RV22 Microcrystalline Ore Plate costs from the live RV upgrade panels.
4. Measure whether the Woodworking Bench's 20 output-cap statistic counts items, batches or stack slots.
5. Measure actual hauler capacity, trip count and transfer time for 20-unit Woodworking Bench output buffers.
6. Test sustained 120% power efficiency while the full Homeland grid is active.

**Cross-store rule:** Any future change to these figures must refresh the current Last updated date and synchronize GitHub, Notion and Dropbox in the same pass.
