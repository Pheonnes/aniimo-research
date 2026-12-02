# RV6–22 Dual-Chain Production Model — Woodworking & Ore Processing — 2026-12-02

**Last updated:** 2026-12-02  
**Status:** Secondary-source model complete; source disagreement preserved; live-client and phased-progression validation open  
**Parent milestones:** HPF-1 Production Intelligence Foundation · HPF-1A Canonical Recipe Catalogue & Dependency Graph · HPF-1B Primary Resource Systems Catalogue & Yield Baselines

## 1. Purpose and boundary

This model combines the two material-processing chains that gate the RV7–22 upgrade path:
- Woodland → Wood Block → Woodworking Bench → Rough Lumber → Standard Planks → Laminated Beams → Densified Timber Component.
- Mine → Mineral Sand → Chimney Kiln → Coarse-Sifted Ore → Sintered Ore Brick → Refined Ore → Microcrystalline Ore Plate.

It is a source-reconciled production requirement model, not a live-client validated progression timer. It assumes no starting inventory, no purchased/exchanged materials, and that every required intermediate is made through its listed production chain. It does not include Home Coins, habitability, plot prerequisites, quests, module requirements, direct item purchases, hauling delays, output caps, or worker availability in the headline batch totals.

## 2. RV-stage demand

| RV progression block | Wood product required | Quantity | Ore product required | Quantity |
| --- | --- | ---: | --- | ---: |
| RV6→RV10 | Rough Lumber | 4,910 | Coarse-Sifted Ore | 4,200 |
| RV10→RV14 | Standard Planks | 4,050 | Sintered Ore Brick | 2,650 |
| RV14→RV18 | Laminated Beams | 2,300 | Refined Ore | 1,360 |
| RV18→RV22 | Densified Timber Component | 2,910 | Microcrystalline Ore Plate | source-dependent |

The wood demand is stable in the current cross-source set. RV19–22 Microcrystalline Ore Plate demand is not stable:
- Four-source convergent: RV21 460 + RV22 1,320; total RV19–22 = 2,270.
- Aniiland Planner 3.1.7: RV21 3,720 + RV22 10,500; total = 14,710.
- AniimoWiki: RV21 3,720 + RV22 10,580; total = 14,790.

AniimoTools, AniimoPlay, Metabot and Aniimo.th.gl converge on 460/1,320. Aniiland and AniimoWiki are preserved as outliers pending live RV panel confirmation. Do not treat the working scenario as a verified in-game fact.

## 3. Woodworking chain

Recipes:
- Wood Block ×8 → Rough Lumber ×1.
- Rough Lumber ×8 → Standard Planks ×1.
- Standard Planks ×8 → Laminated Beams ×1.
- Laminated Beams ×4 → Densified Timber Component ×1.

Recursive from-scratch requirements:
- Rough Lumber batches: 929,470.
- Standard Planks batches: 115,570.
- Laminated Beams batches: 13,940.
- Densified Timber Component batches: 2,910.
- Total Woodworking Bench batches: **1,061,890**.
- Raw Wood Blocks: **7,435,760**.

Stage-specific Wood Block equivalents:
- RV6→10 Rough Lumber: 39,280.
- RV10→14 Standard Planks: 259,200.
- RV14→18 Laminated Beams: 1,177,600.
- RV18→22 Densified Timber Components: 5,959,680.

The Woodland Level 6 byproduct baseline is 122 Wood Blocks per completed batch, with a 40-minute growth cycle. At the RV22 maximum of 21 plots this is 2,562 per 40-minute cycle = 64.05/minute. 7,435,760 ÷ 64.05 = **116,093 minutes / 1,934.9 hours / 80.62 continuous days**.

This is an RV22 maximum-cap steady-state supply model, not a literal RV6→22 ETA. Woodland Level 6 unlocks at RV18 and the 21-plot cap at RV22; earlier progression has lower levels and fewer plots. It assumes uninterrupted cycles, all climate/work conditions met, all byproduct hauled and retained, and no competing Wood Block use.

Woodworking Bench E-mode baseline is 27 seconds/batch at 100% and 22.5 seconds at 120%. For all 1,061,890 batches, one-Bench-equivalent machine time is 7,964.18 hours at 100% and 6,636.81 hours at 120%. Four continuously running fully upgraded Benches reduce the theoretical elapsed floor to **82.96 days at 100% / 69.13 days at 120%**, assuming 240 power and uninterrupted inputs. Four benches are only available at RV18; this is not a progression ETA.

## 4. Ore chain — three scenarios

Recipes:
- Mineral Sand ×8 → Coarse-Sifted Ore ×1.
- Coarse-Sifted Ore ×8 → Sintered Ore Brick ×1.
- Sintered Ore Brick ×8 → Refined Ore ×1.
- Refined Ore ×4 → Microcrystalline Ore Plate ×1.

The following totals recursively manufacture all intermediates from scratch.

| Metric | Four-source convergent | Aniiland | AniimoWiki |
| --- | ---: | ---: | ---: |
| RV19–22 Microcrystalline Ore Plates | 2,270 | 14,710 | 14,790 |
| Refined Ore batches | 10,440 | 60,200 | 60,520 |
| Sintered Ore Brick batches | 86,170 | 484,250 | 486,810 |
| Coarse-Sifted Ore batches | 693,560 | 3,878,200 | 3,898,680 |
| Total Chimney Kiln batches | **792,440** | **4,437,360** | **4,460,800** |
| Mineral Sand for Kiln chain | 5,548,480 | 31,025,600 | 31,189,440 |
| Direct RV3–6 Mineral Sand | 1,070 | 1,070 | 1,070 |
| **Total Mineral Sand, RV3–22** | **5,549,550** | **31,026,670** | **31,190,510** |

The Aniiland scenario increases total Mineral Sand demand by 25,477,120 over the four-source convergent scenario (about 5.59×). The AniimoWiki scenario increases it by 25,640,960 (about 5.62×). This is why RV21/RV22 live-screen confirmation is a high-priority acceptance gate.

## 5. Endgame steady-state capacity comparison

### Mineral Sand supply

Mine Level 7 Silver Ore yields 165 Mineral Sand per batch at 2,700 workload. The Mine matching personality is Playful (+20%), not Practical. Mine placement reaches 10 from RV19; Mine Level 7 unlocks at RV21.

Ten continuously producing Level 7 Mines:
- Earth Lv3, no Playful bonus: 30m/batch; 55 Mineral Sand/min across ten Mines.
- Earth Lv4, no Playful bonus: 22m30s/batch; 73.33/min.
- Earth Lv4 + Playful: 18m45s/batch; 88/min.
- Mine E-mode at 120% supply: 25m/batch; 66/min.

### Chimney Kiln processing

At four Level 4 Kilns, each batch takes 27 seconds at 100% supply or 22.5 seconds at 120%. Total machine-hours are divided by four to obtain elapsed time across four continuously running Kilns.

| Scenario | Mineral Sand demand | Mine days: Earth Lv3 | Mine days: Earth Lv4 | Mine days: Earth Lv4 + Playful | Mine days: E-mode 120% | Four Kilns days: 100% | Four Kilns days: 120% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Four-source convergent | 5,549,550 | 70.1 | 52.6 | 43.8 | 58.4 | 61.9 | 51.6 |
| Aniiland | 31,026,670 | 391.8 | 293.8 | 244.8 | 326.5 | 346.7 | 288.9 |
| AniimoWiki | 31,190,510 | 393.8 | 295.4 | 246.1 | 328.2 | 348.5 | 290.4 |

**Interpretation:** With Earth Lv4 Playful staffing, the four-Kiln stage is slightly slower than the Mine supply stage in all three scenarios. With Mine E-mode at 120%, the Mine supply stage is slower than the Kiln stage. The bottleneck therefore changes with staffing and the selected RV plate source scenario.

These are idealized endgame steady-state ceilings, not sequential RV progression ETAs. Ten Mine placements unlock from RV19; Mine Level 7 unlocks at RV21; four Level 4 Kilns unlock at RV18; four Level 4 Woodworking Benches unlock at RV18; 21 Level 6 Woodland plots are only available at RV22. The model assumes continuous inputs, no downtime, no output congestion and sufficient power.

## 6. Combined bottleneck reading

Under the four-source convergent ore scenario and the maximum endgame configuration:
- Woodland raw Wood Block supply: about 80.62 days.
- Four Woodworking Benches at 120%: about 69.13 days.
- Ten Earth Lv4 Playful Mines supplying Mineral Sand: about 43.8 days.
- Four Chimney Kilns at 120%: about 51.6 days.

The raw Woodland supply is the slowest modeled wood-chain stage; the Kiln is the slowest staffed ore-chain stage. This comparison is not a single total completion ETA because the chains can overlap, unlock at different RV stages, compete for power/worker time and depend on stockpiles/hauling. Under the Aniiland or AniimoWiki plate scenarios, ore-chain capacity expands to roughly 289–290 days of Kiln processing at 120%, dramatically changing the overall planning result.

## 7. Acceptance gates

1. Confirm RV21 and RV22 Microcrystalline Ore Plate requirements from live RV upgrade panels.
2. Verify Woodland Level 6 Wood Block yield (122) and 40-minute cycle in the live client.
3. Record Woodland plot caps and facility levels at each RV stage; replace maximum-cap model with a phased supply curve.
4. Verify Mine Silver Ore output and 165 Mineral Sand byproduct in the live client.
5. Verify Playful Mine staffing speed and sustained Mine E-mode behavior.
6. Measure 20-item output storage semantics, hauling capacity, trips and transfer time for Woodland, Mines, Woodworking Benches and Kilns.
7. Verify 120% power efficiency with four Level 4 Woodworking Benches and four Level 4 Kilns running alongside other facilities.
8. Integrate current player inventory and pre-existing intermediate stocks into a stage-by-stage RV progression calculator.

## 8. Source register

- AniimoTools RV levels (28 Nov 2026): https://aniimotools.dev/systems/homeland/rv-levels/
- AniimoPlay RV levels (build 1.1.3846247 checked 31 Oct 2026): https://aniimoplay.com/homeland/rv-levels
- Metabot Microcrystalline Ore Plate (build 1.0.3857679 checked 5 Nov 2026): https://metabot.gg/en/aniimo/items/microcrystalline-ore-plate
- Aniimo.th.gl RV21: https://aniimo.th.gl/db/rv_levels/rv_level_21
- Aniimo.th.gl RV22: https://aniimo.th.gl/db/rv_levels/rv_level_22
- Aniiland RV upgrade costs, Planner 3.1.7: https://aniiland.wintira.win/field-library/rv-upgrade-costs
- Aniiland RV roadmap: https://aniiland.pages.dev/field-library/rv-level-roadmap
- AniimoWiki RV planner: https://aniimowiki.dev/homeland/
- AniimoTools Mine: https://aniimotools.dev/systems/homeland/stations/mine/
- AniimoTools Woodland: https://aniimotools.dev/systems/homeland/stations/woodland/
- AniimoTools Woodworking Bench: https://aniimotools.dev/systems/homeland/stations/woodworking-bench/
- AniimoTools Chimney Kiln: https://aniimotools.dev/systems/homeland/stations/chimney-kiln/

Last updated: 2026-12-02.


### Version-history context — RV21/RV22 material correction

AniimoTools' official patch timeline records a **29 October 2026 fix to the materials required for RV Levels 21 and 22**. The public fix summary does not state the before/after quantities. The four-source 460/1,320 values are present in post-fix source snapshots (AniimoTools 28 Nov; AniimoPlay build 1.1.3846247 checked 31 Oct; Metabot checked 5 Nov; Aniimo.th.gl RV pages crawled in late November). Aniiland's planner data is checked 31 Oct and AniimoWiki retains the higher values. This makes the higher 3,720/10,500–10,580 figures plausible legacy/stale values, but the patch summary alone does not prove the exact delta. Keep both scenarios in the model until the live RV21/RV22 upgrade panels are checked.


## Phased RV2–22 progression model — current controlling interpretation (2026-12-02)

The earlier 80.62-day Woodland figure is retained only as a maximum-cap steady-state comparison. It assumes 21 Level 6 Woodland plots, a configuration that becomes available only after RV22. It cannot be used as the resource-production time needed to reach RV22.

The controlling progression analysis is now the [RV2–22 Phased Resource Supply & Upgrade-Gate Model](rv2-22-phased-resource-supply-upgrade-gate-model-2026-12-02.md). It uses the placement caps and facility tiers available before each target RV upgrade, and it credits plot-clearance refunds only after the plot is unlocked. Its four-source working scenario gives a 114.60-day sequential JIT material-gate floor with full Woodland climate support and recommended-level Playful Mine staffing / 120% E-mode. This remains a theoretical floor, not a player ETA. The RV2 Wood Block ×3 bootstrap is resolved by the Prologue: The Wondrous RV quest reward ×5 (×3 spent on RV2, ×2 remain). The separate Clear the Plot Home Quest can award ×1,000 Wood Blocks and ×500 Mineral Sand, but is excluded from the baseline until its availability timing and player completion are verified. Live-client logistics remain unresolved.

The phased model supersedes the earlier max-cap figure for progression planning. The 80.62-day result is not deleted; it remains a clearly bounded post-RV22 steady-state comparison.

Last updated: 2026-12-02.


## Bootstrap and optional quest-reward correction — 2026-12-02

The RV2 bootstrap is now resolved. **Prologue: The Wondrous RV** awards Wood Block ×5 at the “Collect your RV” step, before the RV2 upgrade. RV2 consumes ×3 and leaves ×2. After RV2, Plot 2 returns ×40; RV3 consumes ×25 and Plot 3 then returns ×80. This leaves ×97 before RV4, so the RV4 Wood Block ×100 gate has a residual deficit of **×3**, not ×5. The phased table and Wood chain duration were corrected; the combined four-source JIT floor remains 114.60 days to two decimals.

A separate Home Quest, **Clear the Plot** (festival-ground debris step in “Moonlight, Harvest, and Gathering”), awards Wood Block ×1,000 and Mineral Sand ×500. This is not the numbered Plot 2–16 clearance refund. It is a conditional one-time quest reward, and its availability timing is not established, so it remains excluded from the baseline. If claimed before the relevant gates, it reduces cumulative raw material requirements by 1,000 Wood Blocks and 500 Mineral Sand. World pickups, variable Home Order rewards and finite 1:1 Resource Exchange options are also documented as optional sources, not baseline production.

Corrected baseline raw-material totals for the four-source RV21/RV22 scenario:
- Net Wood Blocks: 7,411,933 (recursive woodworking chain + direct RV2–6 costs − plot refunds − Prologue ×5).
- Net Mineral Sand: 5,536,650 (recursive ore chain + direct RV4–6 costs − plot refunds).
- If the optional Clear the Plot reward is claimed and usable before the gates, conditional totals fall to 7,410,933 Wood Blocks and 5,536,150 Mineral Sand.

Source links:
- Prologue quest reward: https://aniimo.gamevault.in/en/quests/prologue-the-wondrous-rv/
- Clear the Plot reward: https://aniimo.gamevault.in/en/quests/clear-the-plot-2/
- Wood Block source register: https://aniimo.gg/item/wood-block/
- Mineral Sand source register: https://www.aniimo.gg/item/mineral-sand/

Last updated: 2026-12-02.


## Clear the Plot quest availability bound — 2026-12-02

The one-time Home Quest reward of Wood Block ×1,000 and Mineral Sand ×500 is now bounded to the post-RV20 part of progression. The quest belongs to “Moonlight, Harvest, and Gathering,” which follows “The World Inside the RV”; that chapter's final milestone asks for RV20 with an Aniimo. Therefore this reward cannot fund RV2–20 gates. If claimed before RV21/RV22, it can offset raw inputs for those final processed-material requirements. In the baseline rate model, allocating the 1,000 Wood Blocks to RV21 and 500 Mineral Sand to RV22 saves approximately 24 minutes total; this does not change the rounded baseline because the reward remains excluded from the 114.60-day headline.

Sources:
- The World Inside the RV, final RV20 milestone and next chapter: https://aniimo.guide/en/quests/the-world-inside-the-rv
- Moonlight, Harvest, and Gathering: https://aniimo.guide/en/quests/moonlight-harvest-and-gathering
- Clear the Plot reward: https://aniimo.gamevault.in/en/quests/clear-the-plot-2/

Last updated: 2026-12-02.
