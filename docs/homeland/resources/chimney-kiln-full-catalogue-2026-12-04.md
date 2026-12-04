# Chimney Kiln — Complete Ore Conversion Catalogue

**Snapshot:** 2026-12-04  
**Scope:** Four current ore conversion formulas, their input/output edges, facility progression, Fire staffing and Electric execution. RV upgrade demand scenarios are kept separate from per-batch recipe formulas.

## Canonical recipe catalogue

Each formula yields one output item per batch. No Co-op Store sale value is listed for these four products.

| Formula | Kiln level / RV | Input per batch | Output | Workload | Required Fire |
|---|---|---|---|---:|---:|
| Coarse-Sifted Ore | Lv1 / RV6 | Mineral Sand ×8 | Coarse-Sifted Ore ×1 | 34 | Lv2 |
| Sintered Ore Brick | Lv2 / RV10 | Coarse-Sifted Ore ×8 | Sintered Ore Brick ×1 | 34 | Lv2 |
| Refined Ore | Lv3 / RV14 | Sintered Ore Brick ×8 | Refined Ore ×1 | 41 | Lv3 |
| Microcrystalline Ore Plate | Lv4 / RV18 | Refined Ore ×4 | Microcrystalline Ore Plate ×1 | 41 | Lv3 |

No Recipe Note, Formula Note or Crafting Module gate is listed; each recipe unlocks with the corresponding Kiln level and RV gate.

## Facility progression

| Level | RV unlock | Upgrade cost | Cumulative direct-buy price | Power draw | Placement cap |
|---|---:|---:|---:|---:|---:|
| 1 | RV6 | Initial build 4,200 | 4,200 | 15 | 1 |
| 2 | RV10 | 16,300 | 20,500 | 30 | 2 |
| 3 | RV14 | 75,000 | 95,500 | 45 | 3 |
| 4 | RV18 | 340,000 | 435,500 | 60 | 4 |

- Full upgrade path per Kiln: 435,500 Home Coins.
- One worker slot; output storage listed as 20.
- Footprint 5.5 × 5.5; Habitability 10.
- E-mode unlocks at RV12.
- Four Level 4 Kilns draw 240 power total.

## Staffing and execution

**Work ability:** Fire. **Matching personality:** Practical (+20% staffed work rate).

Source-reported operation-specific work rates:

| Recipe requirement | Fire Lv1 | Fire Lv2 | Fire Lv3 | Fire Lv4 |
|---|---:|---:|---:|---:|
| Fire Lv2 | 45 work/min | 60 | 180 | 240 |
| Fire Lv3 | 30 work/min | 45 | 60 | 180 |

Practical multiplies staffed work rate by 1.2. An empty food bowl applies a ×0.2 work-rate modifier. Player assistance adds 120 work/min separately and is not multiplied by the facility Work Efficiency modifier.

**E-mode:** 27 seconds per batch at 100% supply and 22.5 seconds at 120% supply. The timer is fixed across all four recipes and is not derived from workload. E-mode frees the Fire worker but consumes power and does not remove input, storage or hauling constraints.

## Conversion-chain calculations

The four formulas form a strict conversion ladder:

- 8 Mineral Sand → 1 Coarse-Sifted Ore
- 8 Coarse-Sifted Ore → 1 Sintered Ore Brick
- 8 Sintered Ore Brick → 1 Refined Ore
- 4 Refined Ore → 1 Microcrystalline Ore Plate

For a requested quantity of Microcrystalline Ore Plates, the upstream chain requires 4 Refined Ore per plate, 32 Sintered Ore Bricks, 256 Coarse-Sifted Ore and 2,048 Mineral Sand per plate, before adding any direct demand for intermediate products.

The canonical recipe graph stores per-batch inputs and outputs. It does not embed one particular RV progression demand scenario into the recipe rows.

## RV progression demand scenarios

The facility audit records the convergent four-source RV21/RV22 values as RV21 = 460 and RV22 = 1,320 Microcrystalline Ore Plates. Aniiland and AniimoWiki remain higher outliers. The competing values must remain separate until the live RV upgrade panels settle the discrepancy.

For the four-source convergent scenario, the audit's full RV6→RV22 calculation is:

| Material / stage | Total demand or batches |
|---|---:|
| Coarse-Sifted Ore direct RV demand | 4,200 |
| Sintered Ore Brick direct RV demand | 2,650 |
| Refined Ore direct RV demand | 1,360 |
| Microcrystalline Ore Plates | 2,270 |
| Coarse-Sifted Ore batches required | 693,560 |
| Sintered Ore Brick batches required | 86,170 |
| Refined Ore batches required | 10,440 |
| Microcrystalline Ore Plate batches | 2,270 |
| Total Kiln batches | 792,440 |
| Mineral Sand for Kiln chain | 5,548,480 |
| Direct RV3–6 Mineral Sand | 1,070 |
| Total Mineral Sand, RV3–22 | 5,549,550 |

These are calculated conversion requirements from the documented RV schedule, not additional recipe inputs or a progression ETA. Existing stock reduces the required new production.

## Mine supply and Kiln throughput assumptions

Mineral Sand is a Mine co-output. The Mine audit reports 165 Mineral Sand per Level 7 Silver Ore batch at workload 2,700. The endgame benchmark assumes ten Mine placements (available from RV19) and Mine Level 7 (available from RV21); it must not be projected backward onto earlier RV stages.

**Correction retained from the 2026-12-02 errata:** Mine's matching personality is Playful, not Practical. Practical is the Chimney Kiln match.

The four-source convergent model estimates:
- Ten Earth Lv3 Mines: about 70.1 days to supply the full Mineral Sand demand.
- Ten Earth Lv4 Mines: about 52.6 days.
- Ten Earth Lv4 + Playful Mines: about 43.8 days.
- Ten Mine E-mode at 120%: about 58.4 days.

Four Level 4 Kilns operating continuously in E-mode are modeled at about 61.9 days at 100% supply or 51.6 days at 120%. These are idealized steady-state lower bounds assuming continuous inputs, sufficient power, no downtime and no storage/hauling bottleneck. They are not a sequential RV6→RV22 completion-time estimate.

## Data boundaries and unresolved fields

- No Co-op Store sale prices are listed; do not treat the four ore products as coin-farming goods.
- Mineral Sand yield, Mine staffing timing and Kiln timing are source-reported/modelled. Current-client hauling and sustained throughput are not independently measured here.
- Output storage is listed as 20, but its unit semantics and full-buffer behavior remain unresolved.
- RV21/RV22 Microcrystalline Ore Plate demand remains disputed between four convergent sources and two higher outlier sources.
- Existing inventory, direct RV material demand, Kiln conversion demand and Mine byproduct supply must remain distinct in calculator logic.
- No new gameplay tests were performed.

## Sources

- [AniimoTools — Chimney Kiln](https://aniimotools.dev/systems/homeland/stations/chimney-kiln/)
- [Wikily — Chimney Kiln](https://wikily.gg/aniimo/homeland-furniture/chimney-kiln/)
- [Aniimo Camp — Home Recipes](https://aniimocamp.com/library/system-recipes/)
- [AniimoTools — RV levels](https://aniimotools.dev/systems/homeland/rv-levels/)
- [AniimoTools — Mine](https://aniimotools.dev/systems/homeland/stations/mine/)
- Facility source ledger and errata: `docs/homeland/facilities/chimney-kiln.md`
- RV ore-chain reconciliation: `docs/homeland/foundations/chimney-kiln-rv-ore-chain-reconciliation-2026-12-02.md`

Last organized: 2026-12-04.
