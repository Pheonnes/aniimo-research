# Woodworking Bench — Complete Timber Conversion Catalogue

**Snapshot:** 2026-12-04  
**Scope:** Four current timber conversion formulas, dependency edges, facility progression, Artisanship staffing, Electric execution and the RV6–22 wood-material demand model.

## Canonical recipe catalogue

Each batch yields one output. No Co-op Store sale value is listed for these four products; do not treat a dash as a confirmed zero-price or proof that selling is impossible.

| Formula | Bench level / RV | Input per batch | Output | Workload | Required Artisanship |
|---|---|---|---|---:|---:|
| Rough Lumber | Lv1 / RV6 | Wood Block ×8 | Rough Lumber ×1 | 34 | Lv2 |
| Standard Planks | Lv2 / RV10 | Rough Lumber ×8 | Standard Planks ×1 | 34 | Lv2 |
| Laminated Beams | Lv3 / RV14 | Standard Planks ×8 | Laminated Beams ×1 | 41 | Lv3 |
| Densified Timber Component | Lv4 / RV18 | Laminated Beams ×4 | Densified Timber Component ×1 | 41 | Lv3 |

No Recipe Note, Formula Note or Crafting Module gate is listed; the formulas unlock with the Bench level and RV gate.

## Facility progression

| Level | RV unlock | Upgrade cost | Cumulative path | Power draw | Placement cap |
|---|---:|---:|---:|---:|---:|
| 1 | RV6 | Initial build 4,200 | 4,200 | 15 | 1 |
| 2 | RV10 | 16,300 | 20,500 | 30 | 2 |
| 3 | RV14 | 75,000 | 95,500 | 45 | 3 |
| 4 | RV18 | 340,000 | 435,500 | 60 | 4 |

- Full upgrade path per Bench: 435,500 Home Coins.
- One worker slot; output storage listed as 20.
- Footprint 2 × 1.5; Habitability 10.
- E-mode unlocks at RV12.
- Four Level 4 Benches draw 240 power total.

## Staffing and execution

**Work ability:** Artisanship. **Matching personality:** Energetic (+20% staffed work rate).

| Recipe requirement | Artisanship Lv1 | Lv2 | Lv3 | Lv4 |
|---|---:|---:|---:|---:|
| Artisanship Lv2 | 45 work/min | 60 | 180 | 240 |
| Artisanship Lv3 | 30 work/min | 45 | 60 | 180 |

Energetic multiplies staffed work rate by 1.2. An empty food bowl applies a ×0.2 work-rate modifier. Player assistance adds 120 work/min separately and is not multiplied by the facility Work Efficiency modifier.

**Ability-level conflict:** Older recipe indexes and calculators list Artisanship Lv2 for all four outputs. The later AniimoTools in-game check (27 November 2026) and Wikily recipe panel specify Artisanship Lv3 for Laminated Beams and Densified Timber Components. The canonical records use the later Lv2/Lv3 split; the older record remains a source conflict, not the current recommendation.

**E-mode:** 27 seconds per batch at 100% supply and 22.5 seconds at 120% supply, fixed across all four recipes. It frees the Artisanship worker but consumes power and does not remove input, storage or hauling constraints.

## RV6–22 timber demand and conversion calculations

The RV upgrade schedule in the facility audit records:

| RV progression block | Product demanded by RV upgrades | Direct output demand | Upstream input to make that demand |
|---|---|---:|---:|
| RV6 → RV10 | Rough Lumber | 4,910 | Wood Block ×39,280 |
| RV10 → RV14 | Standard Planks | 4,050 | Rough Lumber ×32,400 → Wood Block ×259,200 |
| RV14 → RV18 | Laminated Beams | 2,300 | Standard Planks ×18,400 → Rough Lumber ×147,200 → Wood Block ×1,177,600 |
| RV18 → RV22 | Densified Timber Component | 2,910 | Laminated Beams ×11,640 → Standard Planks ×93,120 → Rough Lumber ×744,960 → Wood Block ×5,959,680 |

If all required RV materials are made from scratch with no existing stock, the derived conversion requirements are:

- Rough Lumber batches: **929,470**
- Standard Planks batches: **115,570**
- Laminated Beams batches: **13,940**
- Densified Timber Component batches: **2,910**
- Total Woodworking Bench batches: **1,061,890**
- Raw Wood Blocks: **7,435,760**

These are conversion requirements, not additional RV screen costs. Existing inventory reduces new production. Home Coin, RV conditions, build timers and the separate ore chain are excluded.

## Woodland supply and theoretical throughput

Wood Blocks are a Woodland co-output, not a separate timed job. The Woodland audit lists 122 Wood Blocks per Level 6 harvest batch and a 40-minute growth cycle. At RV22, the placement cap is 21 Woodlands.

At that theoretical maximum:
- 21 × 122 = 2,562 Wood Blocks per 40-minute cycle.
- Average raw supply = 64.05 Wood Blocks/minute.
- 7,435,760 Wood Blocks ÷ 64.05/min = about 80.62 continuous days.

This is a theoretical raw-supply lower bound. It assumes all 21 plots remain active, every cycle completes without downtime, all produce 122 Wood Blocks, and no output is diverted. It excludes growth modifiers, environment, planting/harvesting work, hauling and storage.

**Bench processing lower bound:** 1,061,890 batches × 27 seconds equals about 331.8 days on one E-mode Bench at 100%, or 276.5 days at 120%. At the RV18 cap of four Level 4 Benches, the corresponding idealized times are about **83.0 days at 100%** or **69.1 days at 120%**, assuming 240 power and continuous inputs.

These are separate stage estimates, not an end-to-end progression ETA. The slower stage, inventory, power, sequential RV unlocks and hauling determine actual completion.

## Source boundaries and unresolved fields

- No Co-op Store sale prices are listed; do not classify these four outputs as coin-farming goods without current client evidence.
- The Artisanship Lv2-versus-Lv3 conflict for the two upper recipes remains documented.
- Woodland Wood Block output, growth and hauling constrain the upstream supply model.
- Storage is listed as 20, but unit semantics and full-buffer behavior remain unresolved.
- No new gameplay tests were performed.

## Sources

- [AniimoTools — Woodworking Bench](https://aniimotools.dev/systems/homeland/stations/woodworking-bench/)
- [Wikily — Woodworking Bench](https://wikily.gg/aniimo/homeland-furniture/woodworking-bench/)
- [Aniimo Camp — Home Recipes](https://aniimocamp.com/library/system-recipes/)
- [AniimoTools — RV levels](https://aniimotools.dev/systems/homeland/rv-levels/)
- [AniimoTools — Woodland](https://aniimotools.dev/systems/homeland/stations/woodland/)
- Facility source ledger: `docs/homeland/facilities/woodworking-bench.md`
- RV6–22 dual-chain progression model: `docs/homeland/foundations/rv6-22-dual-chain-production-model-2026-12-02.md`

Last organized: 2026-12-04.
