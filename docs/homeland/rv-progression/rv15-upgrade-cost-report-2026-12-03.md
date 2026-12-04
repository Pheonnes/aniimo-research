# RV 15 Upgrade Cost Report — Materials, Labor and Component Pricing

**Report date:** 2026-12-03
**Scope:** Single upgrade step, RV 14 → RV 15
**Parent:** Homeland → RV Progression
**Evidence class:** E3 (secondary databases, two-source agreement on headline costs) plus E4 (derived calculations, labelled throughout)
**Status:** Cost and material figures corroborated by two independent databases; labor figures are modelled floors, not player timings; live-client confirmation 0/1 levels

## 1. Executive summary

RV 15 is the first upgrade that consumes **Laminated Beams** and **Refined Ore**, the third tier of the woodworking and ore chains. It costs **3,760,000 Home Coins**, **390 Laminated Beams** and **150 Refined Ore**, and takes **7 hours** to build. It requires **Wayfarer II** and **15,500 Habitability**. ([Aniimo Database RV 15](https://aniimo.th.gl/db/rv_levels/rv_level_15); [AniimoTools RV levels](https://aniimotools.dev/systems/homeland/rv-levels/), page dated 28 November 2026.)

Expanded to raw inputs, that is **199,680 Wood Block** and **76,800 Mineral Sand**, produced through **28,470 Woodworking Bench batches** and **10,950 Chimney Kiln batches**. Modelled processing time at the three-Bench / three-Kiln cap available before RV 15 is about **98.6 hours** at 100% power (82.1 hours at 120%), and about **116 hours** of upstream Woodland supply is the binding gathering constraint. These are continuous-operation floors, not realistic ETAs.

Two sources agree on every headline number for this level. The project's open RV 21/RV 22 Microcrystalline Ore Plate dispute does not touch RV 15, whose ore material is Refined Ore.

## 2. Upgrade requirements

| Field | Value | Status |
| --- | --- | --- |
| Target level | RV 15 (from RV 14) | Confirmed by two sources |
| Home Coin cost | 3,760,000 | E3, two-source agreement |
| Wood material | Laminated Beams ×390 | E3, two-source agreement |
| Ore material | Refined Ore ×150 | E3, two-source agreement |
| Build timer | 7 hours | E3, two-source agreement |
| Habitability gate | 15,500 | E3, two-source agreement |
| Title gate | Wayfarer II | E3, two-source agreement |
| Placement prerequisites | 30 Farmland, 15 Woodland | E3, single source (see §7) |

**Unlocks at RV 15** ([Aniimo Database RV 15](https://aniimo.th.gl/db/rv_levels/rv_level_15)):

- Aniimo placement cap rises to **38**.
- **Plant Research Module** upgrade to Lv. 4.
- **Resource Detector** upgrade to Lv. 6.
- Higher functional-facility placement allowance and a higher order limit.
- New Home Shop and Furniture Procurement stock, including more advanced production facilities.

**One-time rewards** (two sources, composition conflicts — see §7): Prismana Egg ×1, Startrail Sparkle ×1, Wishstar ×500, Dream Spark ×1, Plant Growth Tonic ×40, Energizing Work Meal ×20, and **300,000 Credits** per AniimoTools. Aniimo Database instead lists Dream Spark ×500, Bud Ticket ×40 and Plant Growth Tonic ×20 with no Wishstar. Credits are a separate currency from Home Coins and are not netted against the upgrade fee here.

## 3. Material requirements

### 3.1 Bill of materials as displayed on the upgrade screen

| Line | Item | Quantity | Tier | Produced at |
| --- | --- | ---: | --- | --- |
| 1 | Laminated Beams | 390 | Wood tier 3 | Woodworking Bench Lv.3 (RV 14) |
| 2 | Refined Ore | 150 | Ore tier 3 | Chimney Kiln Lv.3 (RV 14) |

### 3.2 Expansion to intermediate and raw materials

Both tier-3 products sit at the same position in their chains, so each unit is 512 raw inputs and 73 processing batches. (E4, derived from the recipe ladder in [Woodworking Bench audit](https://aniimotools.dev/systems/homeland/stations/woodworking-bench/) and [Chimney Kiln audit](https://aniimotools.dev/systems/homeland/stations/chimney-kiln/).)

| Stage | Wood chain | Ore chain |
| --- | --- | --- |
| Required tier-3 output | Laminated Beams ×390 | Refined Ore ×150 |
| Recipe | Standard Planks ×8 → Laminated Beams ×1 | Sintered Ore Brick ×8 → Refined Ore ×1 |
| Tier-2 batches | Standard Planks ×3,120 | Sintered Ore Brick ×1,200 |
| Tier-1 batches | Rough Lumber ×24,960 | Coarse-Sifted Ore ×9,600 |
| Total processing batches | **28,470** | **10,950** |
| Raw input | **Wood Block ×199,680** | **Mineral Sand ×76,800** |
| Total raw units | **276,480** | |

**Per-unit content:** 1 Laminated Beam = 8 Standard Planks = 64 Rough Lumber = **512 Wood Block**. 1 Refined Ore = 8 Sintered Ore Brick = 64 Coarse-Sifted Ore = **512 Mineral Sand**. Both recipes carry a workload of 41 and require Artisanship Lv.3 / Fire Lv.3 respectively.

**Plot-clearance credit:** clearing the Plot 15 awarded at RV 15 returns 4,560 Wood Block and 2,280 Mineral Sand, but the refund arrives after the upgrade, so it cannot fund it. Netting it against later gates, the RV 15 gate itself needs 199,680 Wood Block and 76,800 Mineral Sand; the RV 16 gate benefits from the refund. (E4, [RV2–22 phased model](../foundations/rv2-22-phased-resource-supply-upgrade-gate-model-2026-12-02.md).)

## 4. Component pricing

### 4.1 Upgrade fee

| Metric | Value | Basis |
| --- | ---: | --- |
| Home Coin fee | 3,760,000 | E3 |
| Required component units | 540 | 390 + 150 |
| Fee per component unit | **6,962.96 Home Coins** | E4 |
| Fee per raw input unit (Wood Block + Mineral Sand) | **13.60 Home Coins** | E4 |
| Fee per 1,000 Wood Block equivalent | 18,830 Home Coins | E4 |
| Fee per 1,000 Mineral Sand equivalent | 48,958 Home Coins | E4 |

The per-unit figures are attribution only. The game does not price Laminated Beams or Refined Ore in Home Coins for sale; current facility tables list no Co-op Store sale price for either product, so they are progression goods rather than sellable commodities ([Woodworking Bench audit](https://aniimotools.dev/systems/homeland/stations/woodworking-bench/); [Chimney Kiln audit](https://aniimotools.dev/systems/homeland/stations/chimney-kiln/)).

### 4.2 Production capital required to make the components

RV 15 cannot be supplied without the tier-3 facility levels, both of which unlock at RV 14.

| Facility | Level needed | Cumulative Home Coin cost | Direct buy at that level | Power draw |
| --- | ---: | ---: | ---: | ---: |
| Woodworking Bench | Lv.3 | 95,500 (4,200 + 16,300 + 75,000) | 95,500 | 45 |
| Chimney Kiln | Lv.3 | 95,500 (4,200 + 16,300 + 75,000) | 95,500 | 45 |
| **Total** | | **191,000** | 191,000 | 90 per pair |

If both facilities are charged entirely to this upgrade, total Home Coin outlay is **3,951,000**. In practice both are RV 14 prerequisites already amortised across RV 14–18, so the incremental cost of RV 15 is the 3,760,000 fee alone. Costs and placement counts per the [Woodworking Bench](https://aniimotools.dev/systems/homeland/stations/woodworking-bench/) and [Chimney Kiln](https://aniimotools.dev/systems/homeland/stations/chimney-kiln/) audits.

**Throughput configuration before RV 15:** three Benches and three Kilns (RV 14 placement cap). Running all six in E-mode draws up to **270 power** and is the configuration used for the processing estimates in §5.

### 4.3 Value of the reward package

The reward package is not convertible to Home Coins at a verified rate, so no net-cost figure is claimed. The two databases also disagree on composition: AniimoTools lists Wishstar ×500, Dream Spark ×1 and Plant Growth Tonic ×40, while Aniimo Database lists Dream Spark ×500, Bud Ticket ×40 and Plant Growth Tonic ×20 ([AniimoTools RV levels](https://aniimotools.dev/systems/homeland/rv-levels/); [Aniimo Database RV 15](https://aniimo.th.gl/db/rv_levels/rv_level_15)). The 300,000 Credits, which both agree on and which belong to a different currency, are the only directly quantified item. AniimoTools' Wishstar and Credits columns are consistent across every level, which suggests the Aniimo Database row shifted Wishstar into the Dream Spark field, but that is a hypothesis rather than a resolution.

## 5. Labor estimates

All figures are modelled, not measured. Three separate clocks are kept apart, per the project timing standard: upstream gathering, machine processing, and the 7-hour build timer.

### 5.1 Upstream gathering supply

| Chain | Raw units needed | Configuration before RV 15 | Rate | Gross supply time | Net of plot credit |
| --- | ---: | --- | ---: | ---: | ---: |
| Woodland → Wood Block | 199,680 | Woodland Lv.5, 15 plots | 28.125/min | 118.3 h (4.93 days) | 116.1 h |
| Mine → Mineral Sand | 76,800 | Mine Lv.4, 7 mines | 15.68/min | 81.6 h (3.40 days) | 79.6 h |

Rates come from the [RV2–22 phased model](../foundations/rv2-22-phased-resource-supply-upgrade-gate-model-2026-12-02.md), which assumes 40-minute Woodland cycles with climate support and recommended-level Playful Mine staffing. The two chains run in parallel, so the Woodland side is the binding upstream constraint at roughly **4.9 days** of continuous production.

### 5.2 Processing labor — E-mode (no worker assigned)

E-mode timer is 27 s/batch at 100% power and 22.5 s/batch at 120%, regardless of recipe ([Woodworking Bench](https://aniimotools.dev/systems/homeland/stations/woodworking-bench/); [Chimney Kiln](https://aniimotools.dev/systems/homeland/stations/chimney-kiln/)).

| Power supply | Chain | Batches | Machine-hours | Elapsed hours (3 stations) |
| --- | --- | ---: | ---: | ---: |
| 100% | Woodworking Bench | 28,470 | 213.5 | 71.2 |
| 100% | Chimney Kiln | 10,950 | 82.1 | 27.4 |
| 100% | **Combined** | 39,420 | **295.7** | **98.6 h (4.11 days)** |
| 120% | Woodworking Bench | 28,470 | 177.9 | 59.3 |
| 120% | Chimney Kiln | 10,950 | 68.4 | 22.8 |
| 120% | **Combined** | 39,420 | **246.4** | **82.1 h (3.42 days)** |

### 5.3 Processing labor — staffed

Rates: 41 workload at the required Lv.3 = 60 work/min (41 s/batch); Artisanship/Fire Lv.4 = 180 work/min (13.67 s/batch); matching Energetic/Practical personality adds +20%; player assistance adds a flat 120 work/min.

| Staffing | Wood machine-hours | Ore machine-hours | Combined machine-hours | Elapsed hours (3 + 3) |
| --- | ---: | ---: | ---: | ---: |
| Minimum viable, Lv.3 worker, no bonuses | 324.2 | 124.7 | 449.0 | 149.7 |
| Lv.4 Prismana worker, no personality | 108.1 | 41.6 | 149.7 | 49.9 |
| Lv.4 + matching personality | 90.1 | 34.6 | 124.7 | 41.6 |
| Lv.4 + personality + player assisting | 57.9 | 22.3 | 80.2 | 26.7 |

Staffed play overtakes E-mode only with high-level workers and active assistance; unattended staffed throughput at the minimum viable level is far slower than E-mode. The player-assisted row is an active-play figure, not an AFK rate.

### 5.4 Build timer

7 hours, fixed. It can run alongside material production for the next gate but not before the materials and fee are paid.

### 5.5 Consolidated critical path

| Phase | Duration (floor) |
| --- | ---: |
| Gather Wood Block (Woodland, parallel) | ~118 h |
| Gather Mineral Sand (Mine, parallel) | ~82 h |
| Process 39,420 batches (E-mode, 3 + 3) | ~99 h at 100%, ~82 h at 120% |
| RV build timer | 7 h |
| **End-to-end if fully sequential** | **~224 h (9.3 days)** at 100% |
| **Realistic with gathering and processing overlapped** | **~5–6 days** plus fee farming |

These are floors under continuous operation, all conditions met, no hauling or storage delay, no power contention and no competing use of Woodlands, Mines, Benches or Kilns.

## 6. Planning recommendation

1. **Stage the wood chain before RV 14.** Laminated Beams cannot be made until the Bench reaches Lv.3 at RV 14, but Rough Lumber and Standard Planks can be stocked earlier. Holding 3,120 Standard Planks ready removes the two heaviest wood batches (24,960 + 3,120) from the RV 15 critical path.
2. **Bank the 3,760,000 Home Coins before starting materials.** At 540 component units the fee dominates the cost, and material production cannot be converted into coins.
3. **Use E-mode on both facilities** unless a Lv.4 Prismana Artisanship/Fire worker with matching personality is idle. At minimum viable staffing, E-mode is roughly 1.5× faster than a Lv.3 worker.
4. **Keep three Benches and three Kilns powered.** 270 power is the requirement for the modelled 98.6-hour processing floor at 100%. Verify grid headroom before committing the whole Home to E-mode.
5. **Do not spend the Plot 15 refund early.** The 4,560 Wood Block and 2,280 Mineral Sand arrive after the RV 15 upgrade and belong to the RV 16 gate.
6. **Treat the Prismana Egg as the main non-coin reward.** It is the only RV 15 reward with progression value beyond consumables, alongside the Plant Research Lv.4 and Resource Detector Lv.6 unlocks.

## 7. Risks, conflicts and validation gaps

- **Two-source agreement, not client verification.** Aniimo Database and AniimoTools agree on 3,760,000 / 390 / 150 / 7 h / 15,500 / Wayfarer II. Neither is official developer documentation; a live RV 15 upgrade panel has not been captured.
- **Unlock list differs by source.** The project's existing [RV progression and modules](../foundations/rv-progression-modules.md) table records only Plant Research Lv.4 for RV 15, while Aniimo Database also lists Resource Detector Lv.6 and the order-limit and placement increases. The repo table treats RV 11–22 unlock rows as incomplete rather than wrong.
- **Placement prerequisites are single-source.** The requirement for 30 Farmland and 15 Woodland at RV 15 comes from the AniimoVerse-derived phased model, not from the two RV cost databases, which list only Habitability and title.
- **Reward package conflicts.** AniimoTools and Aniimo Database agree on the 300,000 Credits and the Prismana Egg but differ on Wishstar, Dream Spark, Bud Ticket and Plant Growth Tonic quantities. Neither is client-verified; the structured ladder carries both versions.
- **Labor figures are derived.** Batch counts, machine-hours and supply hours are E4 calculations from recipe and facility data; they assume no starting stock, no purchases and no downtime.
- **Out of scope here:** RV 21/RV 22 Microcrystalline Ore Plate conflict (see [dispute record](unverified-disputed/rv21-rv22-microcrystalline-ore-plate-cost-conflict-2026-12-02.md)). RV 15 uses Refined Ore and is unaffected.

## 8. Method notes

- Raw equivalents: Wood Block ×8 → Rough Lumber; ×8 → Standard Planks; ×8 → Laminated Beams (512 per beam). Mineral Sand ×8 → Coarse-Sifted Ore; ×8 → Sintered Ore Brick; ×8 → Refined Ore (512 per ore).
- Batch counts assume every intermediate is manufactured from scratch at the tier-3 recipe's own facility.
- E-mode elapsed time divides machine-hours by the RV 14 placement cap of three per facility; the cap rises to four at RV 18, after this gate.
- Staffed times use operation-specific work-rate tables; the 41-workload recipes are computed at 60 work/min (Lv.3), 180 work/min (Lv.4) and +120 work/min for player assistance.
- Home Coin per-unit figures are attribution of the flat upgrade fee across materials, not market prices.

## 9. Sources

1. Aniimo Database — RV Level 15: https://aniimo.th.gl/db/rv_levels/rv_level_15 (costs, materials, timer, gates, unlocks, rewards)
2. AniimoTools — RV levels, page dated 28 November 2026: https://aniimotools.dev/systems/homeland/rv-levels/ (independent agreement on costs, materials, timer, gates)
3. AniimoTools — Woodworking Bench: https://aniimotools.dev/systems/homeland/stations/woodworking-bench/ (recipe ladder, workloads, Artisanship levels, E-mode timer, level costs)
4. AniimoTools — Chimney Kiln: https://aniimotools.dev/systems/homeland/stations/chimney-kiln/ (recipe ladder, workloads, Fire levels, E-mode timer, level costs)
5. AniimoTools — Woodland: https://aniimotools.dev/systems/homeland/stations/woodland/ (Wood Block byproduct, growth cycle)
6. AniimoTools — Mine: https://aniimotools.dev/systems/homeland/stations/mine/ (Mineral Sand byproduct, Mine levels)
7. Project records: [RV2–22 phased supply model](../foundations/rv2-22-phased-resource-supply-upgrade-gate-model-2026-12-02.md), [RV6–22 dual-chain model](../foundations/rv6-22-dual-chain-production-model-2026-12-02.md), [RV progression and modules](../foundations/rv-progression-modules.md)

**Derived-calculation disclaimer:** every number in §3.2, §4.1, §5.1–5.5 and §8 is calculated by this report from the source values above. No figure in those sections has been observed in the game client.

Last updated: 2026-12-03.
