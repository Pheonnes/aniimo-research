# Joy Wheel Loom — Complete Textile Recipe Catalogue

**Snapshot:** 2026-12-04  
**Scope:** Seven current formulas, consumed-input/output edges, facility progression, Wind staffing, Electric execution and cross-facility input chains.

## Canonical recipe catalogue

Each batch yields one output item. Sale values are source-reported Co-op Store buy-back snapshots.

| Formula | Loom level / RV | Inputs per batch | Output | Workload | Required Wind | Sale value |
|---|---|---|---|---:|---:|---:|
| Cotton Thread | Lv1 / RV7 | Cotton ×7 | Cotton Thread ×1 | 68 | Lv2 | 410 |
| Cotton Fabric | Lv2 / RV10 | Cotton Thread ×1 | Cotton Fabric ×1 | 68 | Lv2 | 610 |
| Woolen Yarn | Lv2 / RV10 | Wool ×4 | Woolen Yarn ×1 | 68 | Lv2 | 760 |
| Wool Fabric | Lv3 / RV15 | Woolen Yarn ×1 | Wool Fabric ×1 | 81 | Lv3 | 1,190 |
| Palm Rope | Lv3 / RV15 | Palm Bark ×6 | Palm Rope ×1 | 81 | Lv3 | 1,150 |
| Dyed Cotton Fabric | Lv4 / RV19 | Cotton Fabric ×1 + Dye ×1 | Dyed Cotton Fabric ×1 | 243 | Lv3 | 6,920 |
| Sisal Plush Mat | Lv5 / RV21 | Agave Fiber ×1 + Woolen Yarn ×1 | Sisal Plush Mat ×1 | 162 | Lv3 | 4,680 |

No Recipe Note or Formula Note is listed for these seven formulas.

## Facility progression

| Level | RV unlock | Upgrade cost | Cumulative path | Power draw | Placement cap |
|---|---:|---:|---:|---:|---:|
| 1 | RV7 | Initial build 8,200 | 8,200 | 15 | 1 |
| 2 | RV10 | 16,300 | 24,500 | 30 | 1 |
| 3 | RV15 | 85,000 | 109,500 | 45 | 2 |
| 4 | RV19 | 360,000 | 469,500 | 60 | 2 |
| 5 | RV21 | 1,090,000 | 1,559,500 | 75 | 2 |

- Full sequential upgrade path: 1,559,500 Home Coins.
- Direct-buy Level 5 figure in the source is 1,200,400, which conflicts with the sequential sum; retain as an unresolved price discrepancy.
- One worker slot and output storage listed as 20.
- E-mode unlocks at RV12; two Level 5 Looms draw 150 power.
- Footprint and Habitability are not listed in the current in-game-checked station record; they remain unknown.

## Staffing and execution

**Work ability:** Wind. **Matching personality:** Faithful (+20% staffed work rate); Faithful also matches Well and Starfall Hammock.

| Recipe requirement | Wind Lv1 | Wind Lv2 | Wind Lv3 | Wind Lv4 |
|---|---:|---:|---:|---:|
| Wind Lv2 | 45 work/min | 60 | 180 | 240 |
| Wind Lv3 | 30 work/min | 45 | 60 | 180 |

Faithful multiplies staffed work rate by 1.2. An empty food bowl applies a ×0.2 work-rate modifier. Player assistance adds 120 work/min separately and does not receive the facility Work Efficiency modifier.

**E-mode:** RV12 unlock. 68- and 81-work recipes: 54 seconds at 100%, 45 seconds at 120%. Sisal Plush Mat: 108 seconds / 90 seconds. Dyed Cotton Fabric: 162 seconds / 135 seconds. These are source-reported/modelled fixed timers, not Aniimo work-rate calculations.

## Cross-facility dependencies

- Cotton Thread: Farmland Cotton ×7.
- Cotton Fabric: one Cotton Thread.
- Woolen Yarn: Nimbus Bed Wool ×4.
- Wool Fabric: one Woolen Yarn.
- Palm Rope: Woodland Palm Bark ×6; Palm Bark requires the documented heat environment.
- Dyed Cotton Fabric: one Cotton Fabric + one Dye. Dye is a Crafting Table output.
- Sisal Plush Mat: one Agave Fiber from Jukebox Dryer + one Woolen Yarn. Agave Fiber consumes Agave from Farmland; Wool comes from Nimbus Bed.
- Sisal Plush Mat is an input to Crafting Table's Orange Flower Scented Mat, so the RV21 Loom recipe feeds an RV22 crafting recipe.

The recipe graph keeps the Loom formulas distinct from their upstream resource stages. Raw crop growth, Nimbus Bed gathering, Dye production, Dryer processing, hauling and storage are separate production stages.

## Source-reported gross value uplifts

| Processing step | Input market value | Output sale value | Gross uplift |
|---|---:|---:|---:|
| Cotton → Cotton Thread | 308 | 410 | +102 |
| Cotton Thread → Cotton Fabric | 410 | 610 | +200 |
| Wool → Woolen Yarn | 560 | 760 | +200 |
| Woolen Yarn → Wool Fabric | 760 | 1,190 | +430 |
| Palm Bark → Palm Rope | 720 | 1,150 | +430 |
| Cotton Fabric + Dye → Dyed Cotton Fabric | 4,890 | 6,920 | +2,030 |
| Agave Fiber + Woolen Yarn → Sisal Plush Mat | 3,040 | 4,680 | +1,640 |

These are gross sale-value differences, not net profit. They exclude worker time, facility cost, power, upstream production and hauling. The high nominal station-only throughput of Dyed Cotton Fabric and Sisal Plush Mat does not make either a universal best farm; both depend on multi-stage inputs.

## Data boundaries and unresolved fields

- Sale values are source snapshots and may change.
- Loom Level 5 direct-buy price (1,200,400) does not equal the sequential upgrade sum (1,559,500).
- Footprint and Habitability are not present in the current in-game-checked station record.
- Input acquisition timing for Wool, Palm Bark, Dye and Agave Fiber is a separate upstream stage; station-only timers are not whole-chain throughput.
- Output storage is listed as 20; unit semantics and full-buffer behavior remain unresolved.
- No new gameplay tests were performed.

## Sources

- [AniimoTools — Joy Wheel Loom](https://aniimotools.dev/systems/homeland/stations/joy-wheel-loom/)
- [Aniiland — recipe table](https://aniiland.pages.dev/field-library/recipes-cooking)
- [Aniimo Camp — Home Recipes](https://aniimocamp.com/library/system-recipes/)
- [AniimoTools — Farmland / Crops & Facilities](https://aniimotools.dev/systems/homeland/crops-and-facilities/)
- [AniimoTools — Woodland](https://aniimotools.dev/systems/homeland/stations/woodland/)
- [AniimoTools — Nimbus Bed](https://aniimotools.dev/systems/homeland/stations/nimbus-bed/)
- [AniimoTools — Jukebox Dryer](https://aniimotools.dev/systems/homeland/stations/jukebox-dryer/)
- Facility source ledger: `docs/homeland/facilities/joy-wheel-loom.md`

Last organized: 2026-12-04.
