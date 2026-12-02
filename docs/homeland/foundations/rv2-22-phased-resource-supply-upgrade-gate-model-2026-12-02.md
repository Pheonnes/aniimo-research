# RV2–22 Phased Resource Supply & Upgrade-Gate Model — 2026-12-02

**Last updated:** 2026-12-02  
**Status:** Secondary-source phased model complete; live-client and player-inventory validation open  
**Parent:** HPF-1 Production Intelligence Foundation  
**Related:** HPF-1A Canonical Recipe Catalogue · HPF-1B Primary Resource Systems · RV6–22 Dual-Chain Production Model

## 1. Executive finding

The prior maximum-layout comparison was not a valid RV progression estimate. It used the RV22 maximum of 21 Woodland plots to model the materials required to reach RV22, even though the 21st Woodland plot unlocks only after RV22 is reached. The correct pre-RV22 cap is 20 plots.

This report replaces that shortcut with a just-in-time (JIT), level-by-level material gate model. For every RV upgrade, it:
- Converts the required woodworking and ore-chain intermediates back to Wood Blocks and Mineral Sand.
- Credits plot-clearance refunds only after the plot becomes available.
- Uses the facility level and placement cap available **before** the target RV upgrade.
- Models Woodland byproduct growth and Mine Mineral Sand byproduct rates.
- Compares both chains in parallel at each upgrade gate.
- Preserves the RV21/RV22 plate-count source conflict as separate scenarios.

### Current model outputs

| Scenario | Combined phased material-gate floor |
|---|---:|
| Four-source RV21/RV22 convergence; Woodland climate fully supported; Mine staffed by recommended-level Playful workers or E-mode at 120% | **114.60 continuous days** |
| Same ore scenario; every Mine staffed by Earth Lv4 + Playful (theoretical roster upper bound) | **113.73 days** |
| Same ore scenario; no level-5/6 Woodland climate support, using best available lower-tier/slow-cycle alternatives | **197.58 days** |
| Aniiland higher RV21/RV22 plate counts; baseline Mine staffing/E-mode; full Woodland climate | **401.48 days** |
| AniimoWiki higher RV21/RV22 plate counts; baseline Mine staffing/E-mode; full Woodland climate | **403.20 days** |

These are **not player ETAs**. They are modeled resource-gate floors under explicit continuous-operation assumptions. They exclude starting inventory, stockpiling effects, facility purchases/upgrades, Home Coin farming, quests, title/habitability gates, hauling, storage congestion, downtime, worker scarcity, power-grid competition, and construction-time overlap. RV2 bootstrap is resolved: Prologue: The Wondrous RV awards Wood Block ×5 before RV2; the RV2 cost consumes 3 and leaves 2. The separate Clear the Plot Home Quest can award another 1,000 Wood Blocks and 500 Mineral Sand. It follows The World Inside the RV Home Quest chapter, whose final milestone asks for RV20 with an Aniimo; treat this as a post-RV20 reward, not an early progression source.

## 2. RV upgrade demand and conversion rules

### Woodworking chain

- Rough Lumber ×1 consumes Wood Block ×8.
- Standard Planks ×1 consumes Rough Lumber ×8 = Wood Block ×64.
- Laminated Beams ×1 consumes Standard Planks ×8 = Wood Block ×512.
- Densified Timber Component ×1 consumes Laminated Beams ×4 = Wood Block ×2,048.

### Ore chain

- Coarse-Sifted Ore ×1 consumes Mineral Sand ×8.
- Sintered Ore Brick ×1 consumes Coarse-Sifted Ore ×8 = Mineral Sand ×64.
- Refined Ore ×1 consumes Sintered Ore Brick ×8 = Mineral Sand ×512.
- Microcrystalline Ore Plate ×1 consumes Refined Ore ×4 = Mineral Sand ×2,048.

### RV upgrade material schedule

| Target RV | Woodworking material | Ore material | Raw Wood Block equivalent | Raw Mineral Sand equivalent |
|---:|---|---|---:|---:|
| 2 | Wood Block ×3 | — | 3 | — |
| 3 | Wood Block ×25 | — | 25 | — |
| 4 | Wood Block ×100 | Mineral Sand ×120 | 100 | 120 |
| 5 | Wood Block ×550 | Mineral Sand ×250 | 550 | 250 |
| 6 | Wood Block ×1,300 | Mineral Sand ×700 | 1,300 | 700 |
| 7 | Rough Lumber ×290 | Coarse-Sifted Ore ×360 | 2,320 | 2,880 |
| 8 | Rough Lumber ×1,100 | Coarse-Sifted Ore ×640 | 8,800 | 5,120 |
| 9 | Rough Lumber ×1,520 | Coarse-Sifted Ore ×800 | 12,160 | 6,400 |
| 10 | Rough Lumber ×2,000 | Coarse-Sifted Ore ×2,400 | 16,000 | 19,200 |
| 11 | Standard Planks ×320 | Sintered Ore Brick ×350 | 20,480 | 22,400 |
| 12 | Standard Planks ×910 | Sintered Ore Brick ×480 | 58,240 | 30,720 |
| 13 | Standard Planks ×1,230 | Sintered Ore Brick ×760 | 78,720 | 48,640 |
| 14 | Standard Planks ×1,590 | Sintered Ore Brick ×1,060 | 101,760 | 67,840 |
| 15 | Laminated Beams ×390 | Refined Ore ×150 | 199,680 | 76,800 |
| 16 | Laminated Beams ×480 | Refined Ore ×310 | 245,760 | 158,720 |
| 17 | Laminated Beams ×630 | Refined Ore ×380 | 322,560 | 194,560 |
| 18 | Laminated Beams ×800 | Refined Ore ×520 | 409,600 | 266,240 |
| 19 | Densified Timber Component ×400 | Microcrystalline Ore Plate ×220 | 819,200 | 450,560 |
| 20 | Densified Timber Component ×490 | Microcrystalline Ore Plate ×270 | 1,003,520 | 552,960 |
| 21 | Densified Timber Component ×830 | Microcrystalline Ore Plate ×460* | 1,699,840 | 942,080* |
| 22 | Densified Timber Component ×1,190 | Microcrystalline Ore Plate ×1,320* | 2,437,120 | 2,703,360* |

*The 460/1,320 pair is the four-source post-patch working scenario. Aniiland and AniimoWiki list higher quantities; see Section 7.



**Raw material total, four-source plate scenario:** the recursive woodworking products require 7,435,760 Wood Blocks; add direct RV2–6 Wood Block costs ×1,978, subtract the 15 plot refunds ×25,800 and the Prologue reward ×5 = **7,411,933 net Wood Blocks** from production/other sources. The ore chain requires 5,548,480 Mineral Sand; add direct RV4–6 Mineral Sand costs ×1,070 and subtract plot refunds ×12,900 = **5,536,650 net Mineral Sand**. The optional Clear the Plot quest reward is excluded; if claimed before use, subtract a further 1,000 Wood Blocks and 500 Mineral Sand.

## 3. Plot-clearance refunds — timing matters

The RV-level reference lists 15 additional plots, Plot 2 through Plot 16. Clearing each plot returns Wood Blocks and Mineral Sand. The rewards are not available before the RV level that unlocks the plot; do not subtract a plot's refund from the same upgrade that unlocks it.

| Plot unlocked at RV | Wood Blocks returned | Mineral Sand returned |
|---:|---:|---:|
| 2 | 40 | 20 |
| 3 | 80 | 40 |
| 4 | 120 | 60 |
| 5 | 240 | 120 |
| 6 | 360 | 180 |
| 7 | 540 | 270 |
| 8 | 780 | 390 |
| 9 | 1,080 | 540 |
| 10 | 1,440 | 720 |
| 11 | 1,880 | 940 |
| 12 | 2,420 | 1,210 |
| 13 | 3,020 | 1,510 |
| 14 | 3,740 | 1,870 |
| 15 | 4,560 | 2,280 |
| 16 | 5,500 | 2,750 |
| **Total** | **25,800** | **12,900** |

The refunds are material offsets, not production yields. The phase tables below credit a refund only to the next eligible upgrade stage.

## 4. Woodland phased capacity

Wood Block is a secondary output of each completed Woodland tree job. The byproduct quantity is associated with the formula's unlock tier, not a blanket yield for every formula on the highest-level facility:
- Woodland Lv1 Willow: Wood Block ×1 per 10m40s cycle.
- Lv2 formulas: ×8 per 40-minute cycle.
- Lv3 formulas: ×21 per 40-minute cycle.
- Lv4 formulas: ×47 per 40-minute cycle.
- Lv5 formulas: ×75 per 40-minute cycle.
- Lv6 formulas: ×122 per 40-minute cycle.

The number of available Woodland plots rises as follows: RV2 3; RV3 4; RV4 5; RV5 6; RV6 7; RV7 8; RV8 9; RV9 10; RV10 11; RV11 12; RV12 13; RV13 14; RV14 15; RV15 16; RV16 17; RV17 18; RV18 19; RV19 20; RV22 21. There is no new Woodland placement at RV20 or RV21. RV22's 21st plot is unlocked only after the RV22 upgrade.

### Formula and climate selection

For the ideal 40-minute rate at Woodland Lv5 and Lv6, the relevant climate conditions must be supplied. At Lv5, the newly unlocked high-yield formulas have Warm +2 or Freeze −2 conditions. At Lv6, Cocoa/Quick Coconut require Warm +2 and Orange Flower requires Light/Sunlamp. Climate coverage and staffing across every plot have not been live-tested.

A lower-yield fallback exists when climate is not supplied:
- At Woodland Lv5, Quick Lemon (Lv4 formula, Ecological Module Lv4) yields Wood Block ×47 on its 40-minute cycle, better than running a Lv5 formula at 50% speed.
- At Woodland Lv6, Cocoa at 50% speed yields Wood Block ×122 over an 80-minute cycle; this is a stronger no-climate fallback than the Lv4 Quick Lemon option.

### Just-in-time Wood Block gate schedule

Rates are based on the Woodland level and plot cap available at the **previous** RV level. Plot credits are from plots already unlocked by that previous level.

| Target RV | Current Woodland level | Plots | Wood Blocks/min | Raw-equivalent demand | Prior plot credit | Net Wood Blocks | Supply hours |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 4 | 0.375 | 3 | 0 | 3 | 0.13 |
| 5 | 2 | 5 | 1.000 | 550 | 120 | 430 | 7.17 |
| 6 | 2 | 6 | 1.200 | 1,300 | 240 | 1,060 | 14.72 |
| 7 | 2 | 7 | 1.400 | 2,320 | 360 | 1,960 | 23.33 |
| 8 | 3 | 8 | 4.200 | 8,800 | 540 | 8,260 | 32.78 |
| 9 | 3 | 9 | 4.725 | 12,160 | 780 | 11,380 | 40.14 |
| 10 | 3 | 10 | 5.250 | 16,000 | 1,080 | 14,920 | 47.37 |
| 11 | 3 | 11 | 5.775 | 20,480 | 1,440 | 19,040 | 54.95 |
| 12 | 4 | 12 | 14.100 | 58,240 | 1,880 | 56,360 | 66.62 |
| 13 | 4 | 13 | 15.275 | 78,720 | 2,420 | 76,300 | 83.25 |
| 14 | 4 | 14 | 16.450 | 101,760 | 3,020 | 98,740 | 100.04 |
| 15 | 5 | 15 | 28.125 | 199,680 | 3,740 | 195,940 | 116.11 |
| 16 | 5 | 16 | 30.000 | 245,760 | 4,560 | 241,200 | 134.00 |
| 17 | 5 | 17 | 31.875 | 322,560 | 5,500 | 317,060 | 165.78 |
| 18 | 5 | 18 | 33.750 | 409,600 | 0 | 409,600 | 202.27 |
| 19 | 6 | 19 | 57.950 | 819,200 | 0 | 819,200 | 235.61 |
| 20 | 6 | 20 | 61.000 | 1,003,520 | 0 | 1,003,520 | 274.19 |
| 21 | 6 | 20 | 61.000 | 1,699,840 | 0 | 1,699,840 | 464.44 |
| 22 | 6 | 20 | 61.000 | 2,437,120 | 0 | 2,437,120 | 665.88 |

**Wood chain JIT resource-gate floor:** 113.70 days with climate support. With no climate support at Woodland Lv5/6 and the fallback formula choices above, the phased Wood Block supply schedule rises to approximately 197.39 days.

Bootstrap resolution: the Prologue: The Wondrous RV quest awards Wood Block ×5 at its “Collect your RV” step, before RV2 is upgraded. RV2 consumes 3, leaving 2 in inventory. After RV2, Plot 2 returns 40; RV3 consumes 25, then Plot 3 returns 80. This leaves 97 available before RV4, so the RV4 Wood Block ×100 requirement has a residual deficit of 3 (the phased table reflects this). This source is documented by GameVault's quest step and Beskor's Wood Block item record.

## 5. Mine phased capacity

Mine byproduct yield rises by Mine level:
- Lv1 Rock job: Mineral Sand ×3, 900 work.
- Lv2 Clay job: ×16, 2,250 work.
- Lv3 Shell job: ×32, 2,250 work.
- Lv4 Copper Ore job: ×56, 2,700 work.
- Lv5 Quartz Ore job: ×86, 2,700 work.
- Lv6 Gem job: ×122, 2,700 work.
- Lv7 Silver Ore job: ×165, 2,700 work.

Mine levels unlock at RV3, 6, 9, 12, 15, 18 and 21. Mine placements available by RV: RV3 2; RV5 3; RV7 4; RV9 5; RV11 6; RV13 7; RV15 8; RV17 9; RV19 10. Intermediate RV levels retain the previous cap.

Baseline cycle assumption:
- A recommended-level Playful Earth Aniimo completes each tier in 12.5 minutes at Lv1 and 25 minutes at Lv2–7.
- After RV12, Mine E-mode at 120% power has the same 12.5/25-minute reference cycle.
- This uses the Mine's listed Playful +20% bonus. An empty food bowl reduces work rate sharply and invalidates these continuous-cycle assumptions.

Theoretical optimized staffing:
- Earth Lv4 + Playful can complete Lv1 in 5 minutes, Lv2–3 in about 13m53s, and Lv4–7 in 18m45s.
- This is an upper bound only. It assumes a fed Earth Lv4 Playful worker on every Mine. AniimoTools lists only two Earth Lv4 forms; actual duplicate/roster availability and assignment feasibility have not been verified.

### Just-in-time Mineral Sand gate schedule

| Target RV | Current Mine level | Mines | Mineral Sand/min | Raw-equivalent demand | Prior plot credit | Net Mineral Sand | Supply hours |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 1 | 2 | 0.480 | 120 | 60* | 60 | 2.08 |
| 5 | 1 | 2 | 0.480 | 250 | 60 | 190 | 6.60 |
| 6 | 1 | 3 | 0.720 | 700 | 120 | 580 | 13.43 |
| 7 | 2 | 3 | 1.920 | 2,880 | 180 | 2,700 | 23.44 |
| 8 | 2 | 4 | 2.560 | 5,120 | 270 | 4,850 | 31.58 |
| 9 | 2 | 4 | 2.560 | 6,400 | 390 | 6,010 | 39.13 |
| 10 | 3 | 5 | 6.400 | 19,200 | 540 | 18,660 | 48.59 |
| 11 | 3 | 5 | 6.400 | 22,400 | 720 | 21,680 | 56.46 |
| 12 | 3 | 6 | 7.680 | 30,720 | 940 | 29,780 | 64.63 |
| 13 | 4 | 6 | 13.440 | 48,640 | 1,210 | 47,430 | 58.82 |
| 14 | 4 | 7 | 15.680 | 67,840 | 1,510 | 66,330 | 70.50 |
| 15 | 4 | 7 | 15.680 | 76,800 | 1,870 | 74,930 | 79.64 |
| 16 | 5 | 8 | 27.520 | 158,720 | 2,280 | 156,440 | 94.74 |
| 17 | 5 | 8 | 27.520 | 194,560 | 2,750 | 191,810 | 116.16 |
| 18 | 5 | 9 | 30.960 | 266,240 | 0 | 266,240 | 143.32 |
| 19 | 6 | 9 | 43.920 | 450,560 | 0 | 450,560 | 170.98 |
| 20 | 6 | 10 | 48.800 | 552,960 | 0 | 552,960 | 188.85 |
| 21 | 6 | 10 | 48.800 | 942,080* | 0 | 942,080* | 321.75 |
| 22 | 7 | 10 | 66.000 | 2,703,360* | 0 | 2,703,360* | 682.67 |

*RV4's 60 credit is the cumulative Plot 2 + Plot 3 refund available before RV4. RV21/RV22 raw demand uses 460/1,320 plates.

**Mine chain JIT resource-gate floor:** 92.22 days under recommended-level Playful staffing / 120% E-mode reference. With Earth Lv4 + Playful staffing on every Mine, the theoretical Mine supply floor falls to 66.71 days.

Mine E-mode power draw by level is 30/60/90/120/150/180/210. At RV21, ten Lv7 Mines in E-mode draw 2,100 listed power in total. Grid competition with the other electric facilities remains a separate constraint.

## 6. Parallel stage bottleneck and combined floor

The RV upgrade waits for both its Woodworking and Ore materials. The JIT model therefore sums the slower of the two parallel material-supply times at each gate, rather than adding the entire Wood chain to the entire Ore chain.

| Target RV | Wood supply hours | Ore supply hours | Gate bottleneck |
|---:|---:|---:|---|
| 4 | 0.22 | 2.08 | Ore |
| 5 | 7.17 | 6.60 | Wood |
| 6 | 14.72 | 13.43 | Wood |
| 7 | 23.33 | 23.44 | Ore |
| 8 | 32.78 | 31.58 | Wood |
| 9 | 40.14 | 39.13 | Wood |
| 10 | 47.37 | 48.59 | Ore |
| 11 | 54.95 | 56.46 | Ore |
| 12 | 66.62 | 64.63 | Wood |
| 13 | 83.25 | 58.82 | Wood |
| 14 | 100.04 | 70.50 | Wood |
| 15 | 116.11 | 79.64 | Wood |
| 16 | 134.00 | 94.74 | Wood |
| 17 | 165.78 | 116.16 | Wood |
| 18 | 202.27 | 143.32 | Wood |
| 19 | 235.61 | 170.98 | Wood |
| 20 | 274.19 | 188.85 | Wood |
| 21 | 464.44 | 321.75 | Wood |
| 22 | 665.88 | 682.67 | Ore |

The four-source working scenario produces a combined JIT material-gate floor of **114.60 days**. The bottleneck is usually Woodland Wood Block supply, with Ore briefly controlling RV4, RV7, RV10–11 and RV22.

This is a no-starting-stock, no-extra-stockpile, no-idle-overlap model. In practice, material can be stockpiled during earlier stages and while an RV upgrade is under construction; this can shorten the JIT sum. Conversely, the model is optimistic about continuous operation and can materially understate real time if hauling, storage, worker, climate, power or plot setup blocks production.

## 7. RV21/RV22 plate-count scenarios

The current working scenario is RV21 460 plates and RV22 1,320 plates. AniimoTools' 28 November RV page and three other post-patch sources agree. AniimoTools records a 29 October fix to RV21/RV22 material requirements, but its public patch summary does not state the exact before/after quantities. Higher third-party values are preserved as potential legacy/stale data until live-client confirmation.

| Source scenario | RV21 plates | RV22 plates | Total RV19–22 plates | Combined JIT gate floor, baseline Mine |
|---|---:|---:|---:|---:|
| AniimoTools / AniimoPlay / Metabot / Aniimo.th.gl | 460 | 1,320 | 2,270 | **114.60 days** |
| Aniiland | 3,720 | 10,500 | 14,710 | **401.48 days** |
| AniimoWiki | 3,720 | 10,580 | 14,790 | **403.20 days** |

If every Mine can be staffed by a fed Earth Lv4 Playful Aniimo, combined full-climate floors become approximately 113.73 days (convergent), 317.64 days (Aniiland) and 318.93 days (AniimoWiki). This theoretical roster upper bound is not assumed as the default.

## 8. Processor capacity cross-check

### Woodworking Bench
- Total recursively required batches for the four RV product families: 1,061,890.
- Four Level 4 benches at 22.5 seconds/batch and continuous 120% E-mode: 69.13 days of parallel machine time.
- Four Level 4 benches at 27 seconds/batch and continuous 100% E-mode: 82.96 days.
- Four Level 4 benches have listed draw 60 each (240 combined). E-mode opens at RV12; placements increase 1/2/3/4 at RV6/10/14/18.

### Chimney Kiln
- Four-source convergent chain: 792,440 total Kiln batches.
- Four Level 4 Kilns at 22.5 seconds/batch and 120% E-mode: about 51.6 days.
- At 27 seconds/batch and 100% E-mode: about 61.9 days.
- Four Level 4 Kilns have listed draw 60 each (240 combined). E-mode opens at RV12; placements increase 1/2/3/4 at RV6/10/14/18.

These are all-machine, all-formula theoretical machine-time floors. They are not sequential progression estimates, because the copies and formula levels unlock over time. They show that under the baseline resource assumptions, raw Wood Block and Mineral Sand supply are the larger constraints than the fully upgraded processors. Actual throughput still depends on continuous input replenishment, hauling, storage, power and staffing.

## 9. Other RV progression gates and costs

Cumulative Home Coin cost from RV2 through RV22 is **161,042,140 Home Coins**. Listed RV construction timers sum to approximately **117 hours 5 minutes** (4.88 days), if added without overlap. The timers can overlap with production, so do not simply add them to the material-gate floor.

Important progression prerequisites from the RV reference:
- RV7: Student III title, 14 Farmland, 7 Woodland, Environmental Control System: Part 1.
- RV8: 16 Farmland, 8 Woodland, 4 Mines, Dream Cottage: Part 1.
- RV9: 18 Farmland, 9 Woodland, 2 Wells.
- RV10: 13,000 Habitability, 20 Farmland, 10 Woodland, 5 Mines, Dream Cottage: Part 2.
- RV11: Wayfarer I, 13,500 Habitability, 22 Farmland, 11 Woodland, Festival of Astra.
- RV12: 14,000 Habitability, 24 Farmland, 12 Woodland, 6 Mines, Facilities, Orders, and Life: Part 1.
- RV13: 14,500 Habitability, 26 Farmland, 13 Woodland.
- RV14: 15,000 Habitability, 28 Farmland, 14 Woodland, 7 Mines, Facilities, Orders, and Life: Part 2.
- RV15: Wayfarer II, 15,500 Habitability, 30 Farmland, 15 Woodland.
- RV16: 16,000 Habitability, 32 Farmland, 16 Woodland, 8 Mines.
- RV17: 17,000 Habitability, 34 Farmland, 17 Woodland.
- RV18: 18,000 Habitability, 36 Farmland, 18 Woodland, 9 Mines.
- RV19: Wayfarer III, 19,000 Habitability, 38 Farmland, 19 Woodland.
- RV20: 20,000 Habitability, 40 Farmland, 20 Woodland, 10 Mines, Lucky Gift.
- RV21: Trailblazer I, 22,000 Habitability, RV to the Future.
- RV22: 24,000 Habitability, 40 Lv8 Farmland, 4 Wells.

The plot count prerequisites, facility placements and material requirements are separate gates. The model assumes the player can satisfy the required plot counts and other prerequisites as they become available.

## 10. Optional quest, exploration and exchange sources

The baseline deliberately excludes these optional/non-recurring sources because their availability, player completion state or pickup quantities are not established for this progression schedule:

- **Prologue: The Wondrous RV:** step reward Wood Block ×5 at “Collect your RV”; this is included in the bootstrap correction above.
- **Clear the Plot (Home Quest, festival grounds):** the debris-clearing step awards Wood Block ×1,000 and Mineral Sand ×500. This is distinct from the numbered RV land-plot clearance refunds in Section 3. The quest belongs to the “Moonlight, Harvest, and Gathering” Home Quest chapter, which follows “The World Inside the RV”; that preceding chapter's final milestone asks for RV20 with an Aniimo. Treat this as a one-time **post-RV20** optional offset, not an early RV2–20 source. If claimed before RV21/RV22, it reduces the raw inputs for those late gates by 1,000 Wood Blocks and 500 Mineral Sand; do not subtract it twice. Under the baseline rate assumptions, optimally assigning the 1,000 Wood Blocks to the RV21 wood gate and the 500 Mineral Sand to the RV22 ore gate saves about 24 minutes in total. The combined headline remains 114.60 days when this optional reward is excluded.
- **World pickups:** Beskor lists 316 Wood Block pickup spots and 159 Mineral Sand dig spots across Idyll and Whisperwake Isles. The per-spot amounts and remaining pickup state are not standardized here, so no total is credited.
- **Home orders:** the item records list Wood Block and Mineral Sand as rewards in 84 and 92 three-star Home orders respectively. These are variable order rewards, not guaranteed progression supply.
- **Resource Exchange:** Wood Block and Mineral Sand can be exchanged in both directions at listed 1:1 quantities (1,000 / 5,000 / 10,000 options, each with a listed limit of 10). This is a finite balancing lever, not an infinite production source; it is excluded from the baseline.

The Clear the Plot quest reward is confirmed as a post-RV20 optional source in the available quest-chain documentation. The baseline JIT day estimates do not assume it is claimed; if it is claimed before RV21/RV22, it can offset only those late-stage raw inputs.

## 11. Assumptions and exclusions

1. The player starts with zero relevant inventory except the documented Prologue: The Wondrous RV reward of 5 Wood Blocks. Three are consumed by RV2 and two carry forward. The optional Clear the Plot quest reward is not included in the baseline.
2. All 15 listed plots are purchased and cleared as soon as unlocked.
3. All Woodland plots and Mine placements are active continuously at their maximum available cap for that RV level.
4. Woodland formula cycles complete at the stated time, with full climate support in the primary scenario.
5. Mine staffing uses recommended-level Playful Earth Aniimo, fed; after RV12, E-mode at 120% is an equivalent baseline timer.
6. No downtime, stockpile overflow, hauling delay, blocked path, missing worker, power-grid shortfall or other facility competes for the same workers/power.
7. All required intermediate products are manufactured through the documented chains; no purchases, trades, order rewards or other external sources.
8. The convergent RV21/RV22 plate scenario is the baseline, while Aniiland/AniimoWiki remain separate scenarios.
9. The model does not include Home Coin acquisition time, quest/story completion, title promotion, Habitability construction, plot purchase cost, module costs, facility purchase/upgrade cost or other unrelated prerequisites.
10. JIT phase durations assume no useful inventory carried between gates. Real stockpiling and construction-time overlap can shorten the sum; real logistics and operational constraints can lengthen it.

## 12. Validation checklist and next work

- [ ] Verify the Prologue ×5 Wood Block reward in the live client and confirm the two-block remainder after RV2.
- [ ] Check whether the optional Clear the Plot Home Quest has been completed and when its Wood Block ×1,000 / Mineral Sand ×500 reward becomes available.
- [ ] Verify each RV material amount and prerequisite on the live RV panel, especially RV21 and RV22.
- [ ] Confirm all plot-clearance refunds and the timing of when each becomes usable.
- [ ] Live-test Woodland Wood Block yield by formula tier and verify 40-minute cycle with each ability/environment configuration.
- [ ] Verify that the assumed maximum number of Woodland plots and Mines can all run concurrently with the available Aniimo roster.
- [ ] Confirm climate support coverage for all level-5/6 Woodland plots, or use the fallback formula case.
- [ ] Test Mine recommended-level Playful cycle times, Earth Lv4 + Playful cycle times and E-mode 100%/120% values.
- [ ] Measure hauling capacity, trips, route time, stockpile limits and Home Storage transfer for both resource facilities.
- [ ] Model power grid concurrency with 10 Mines, four Woodworking Benches, four Kilns and all other electric facilities.
- [ ] Replace JIT no-stockpile assumption with a dynamic inventory/stockpile simulation once the user's actual starting inventory and plot/facility state are known.

## 13. Sources

- AniimoTools RV levels, updated 28 Nov 2026: https://aniimotools.dev/systems/homeland/rv-levels/
- Beskor Wood Block item and quest-reward sources: https://aniimo.gg/item/wood-block/
- Beskor Clear the Plot reward step: https://aniimo.gg/quest/clear-the-plot-6519044/
- GameVault Prologue: The Wondrous RV step rewards: https://aniimo.gamevault.in/en/quests/prologue-the-wondrous-rv/
- GameVault Clear the Plot festival-ground reward: https://aniimo.gamevault.in/en/quests/clear-the-plot-2/
- Aniimo Pocket Wood Block sources: https://www.aniimopocket.com/items/wood-block/
- Aniimo Pocket Clear the Plot quest: https://www.aniimopocket.com/quests/clear-the-plot-2/
- Aniimo Guide The World Inside the RV (final RV20 milestone; next chapter is Moonlight, Harvest, and Gathering): https://aniimo.guide/en/quests/the-world-inside-the-rv
- Aniimo Guide Moonlight, Harvest, and Gathering: https://aniimo.guide/en/quests/moonlight-harvest-and-gathering
- AniimoTools Woodland, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/woodland/
- AniimoTools Mine, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/mine/
- AniimoTools Woodworking Bench, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/woodworking-bench/
- AniimoTools Chimney Kiln, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/chimney-kiln/
- AniimoPlay RV levels: https://aniimoplay.com/homeland/rv-levels
- Aniiland RV upgrade costs: https://aniiland.wintira.win/field-library/rv-upgrade-costs
- Aniiland RV roadmap: https://aniiland.pages.dev/field-library/rv-level-roadmap
- AniimoWiki RV planner: https://aniimowiki.dev/homeland/

Last updated: 2026-12-02.
