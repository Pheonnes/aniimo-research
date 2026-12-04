# Leisure Gathering Facilities — Canonical Output Catalogue

**Snapshot:** 2026-12-04  
**Scope:** Tidewhisper Sandcastle, Nimbus Bed, Dewy House, Starfall Hammock and Floral Windmill. These are gathering jobs, not ingredient-consuming crafting recipes. Each formula has an output edge and no consumed-input edges.

## Tidewhisper Sandcastle — 5 formulas

| Output formula | Facility level / RV | Output per batch | Workload | Required Leisure | Eligible families | Sale value | Gate / environment |
|---|---|---:|---:|---:|---|---:|---|
| Sea Salt | Lv1 / RV5 | 10 | 1,800 | Lv1 | Panpanta, Piopiota, Popota, Susuta | 160 | None |
| Quick Sea Salt | Lv2 / RV8 | 23 | 2,250 | Lv2 | Panpanta, Piopiota, Popota, Susuta | 368 | Resource Detector Lv2 |
| Pearl | Lv3 / RV13 | 2 | 2,700 | Lv3 | Sherro, Sheldon, Shelly | 900 | Warm (+1), Heat Furnace |
| Quick Pearl | Lv4 / RV20 | 4 | 2,700 | Lv3 | Sherro, Sheldon, Shelly | 1,800 | Resource Detector Lv9; Warm (+1) |
| Sweet Cone | Lv5 / RV22 | 2 | 2,700 | Lv3 | Sugartini, Sugarslime, Sugarfish | 2,532 | Freeze (−2), Cooling Unit |

Matching personality: Judicious (+20%). One Leisure worker; no inputs and no E-mode. One placement from RV5; two from RV14. Output storage is 200 at Level 1 and 460 from Level 2.

Quick Sea Salt yields 2.3× the base output for 25% more workload. Quick Pearl doubles output at the same workload. Pearl requires Warm; Sweet Cone requires Freeze. The family restriction is a hard gate, separate from ability level.

## Nimbus Bed — 3 formulas

| Output formula | Facility level / RV | Output per batch | Workload | Required Leisure | Eligible families | Sale value | Gate |
|---|---|---:|---:|---:|---|---:|---|
| Wool | Lv1 / RV10 | 4 | 2,250 | Lv2 | Turbo, Dreaple, Nimbi | 560 | None |
| Quick Wool | Lv2 / RV13 | 6 | 2,700 | Lv3 | Turbo, Dreaple, Nimbi | 840 | Resource Detector Lv5 |
| Petals | Lv3 / RV16 | 6 | 2,700 | Lv3 | Irisal, Irisalis, Iris | 1,380 | None |

Matching personality: Judicious (+20%). One Leisure worker; no inputs, climate gate or E-mode. One placement at RV10; two from RV16. Output storage is 80 at Level 1 and 120 from Level 2.

Quick Wool yields 50% more output for 20% more workload. Wool feeds Joy Wheel Loom yarn; Petals feed Dye, Jello and other crafting/perfumery chains. Do not sell Petals automatically if downstream production needs them.

## Dewy House — 2 formulas

| Output formula | Facility level / RV | Output per batch | Workload | Required Leisure | Eligible families | Sale value | Gate |
|---|---|---:|---:|---:|---|---:|---|
| Aromathyst | Lv1 / RV6 | 4 | 2,250 | Lv2 | Fragrancier, Dewy | 224 | None |
| Quick Aromathyst | Lv2 / RV11 | 12 | 2,700 | Lv3 | Fragrancier, Dewy | 672 | Resource Detector Lv3 |

Matching personality: Instinctive (+20%). One Leisure worker; no inputs, climate gate or E-mode. One placement at RV6; two from RV17. Output storage is 80 at Level 1 and 240 at Level 2.

Quick Aromathyst triples output for 20% more workload. Fragrancier is a scarce eligible worker and also benefits Phonolfactory Table. Compare the value of Aromathyst gathering against the worker's alternative perfume-production role.

## Starfall Hammock — 2 formulas

| Output formula | Facility level / RV | Output per batch | Workload | Required Leisure | Eligible families | Sale value | Environment |
|---|---|---:|---:|---:|---|---:|---|
| Star | Lv1 / RV12 | 2 | 2,700 | Lv3 | Celestis, Stellarys | 780 | Cool (−1), Cooling Unit |
| Gold-Speck Cap | Lv2 / RV21 | 8 | 2,700 | Lv3 | Pouchwisp, Coinwisp | 2,312 | Warm (+1), Heat Furnace |

Matching personality: Faithful (+20%). One Leisure worker; no inputs or E-mode. One placement from RV12; two from RV18. Output storage remains 40 at both levels.

Both outputs have the same workload and required ability. They require opposite climates and different Aniimo families. A second Hammock can support parallel Star production before the Level 2 Gold-Speck Cap unlock.

## Floral Windmill — 2 formulas

| Output formula | Facility unlock | Output per batch | Workload | Required Leisure | Eligible families | Sale value | Environment |
|---|---|---:|---:|---:|---|---:|---|
| Scales | RV18 / Lv1 | 8 | 2,700 | Lv3 | Somniwing, Gracewing, Flutternym | 1,680 | Light; Sunlamp required |
| Quick Scales | Resource Detector Lv8 | 12 | 2,700 | Lv3 | Somniwing, Gracewing, Flutternym | 2,520 | Light; Sunlamp required |

Matching personality: Nimble (+20%). One worker, one placement, 240 output storage, no inputs and no E-mode. Resource Detector Lv8 raises output by 50% without increasing workload. Light is a hard gate: without an active Sunlamp, the Windmill does not work.

## Shared modeling rules

1. **Family eligibility is a hard restriction.** A high Leisure level cannot substitute for the required Aniimo family.
2. **Ability level and personality are separate modifiers.** The matching personality adds +20% work efficiency where documented; it does not bypass the recipe's required Leisure level.
3. **Environment and infrastructure are separate dependencies.** Pearl and Gold-Speck Cap need Warm; Sweet Cone needs Freeze; Star needs Cool; Scales needs Light. The correct infrastructure must be present and active.
4. **Resource Detector unlocks are formula gates, not ingredients.** Keep them separate from per-batch material inputs.
5. **No consumed ingredients.** These are gathering jobs. Store no fake input edges; record only the primary output edge.
6. **Hauling and storage remain separate stages.** A completed gathering batch is not automatically available in the Home Warehouse.
7. **Gross sale rate is not net profit.** Worker opportunity cost, family scarcity, climate staffing, storage and downstream use matter.
8. **Do not sell all intermediates automatically.** Wool, Petals, Aromathyst, Pearl, Scales and other outputs can be important inputs to downstream recipes.

## Data boundaries

- Source-reported sale values are snapshots and may change.
- Facility-specific output storage capacities are listed in each source ledger; unit semantics and full-buffer behavior remain unresolved.
- Footprint and Habitability are omitted from several current in-game-checked station records; unknown values remain unknown.
- No new gameplay tests were performed.

## Sources

- [AniimoTools — Tidewhisper Sandcastle](https://aniimotools.dev/systems/homeland/stations/tidewhisper-sandcastle/)
- [AniimoTools — Nimbus Bed](https://aniimotools.dev/systems/homeland/stations/nimbus-bed/)
- [AniimoTools — Dewy House](https://aniimotools.dev/systems/homeland/stations/dewy-house/)
- [AniimoTools — Starfall Hammock](https://aniimotools.dev/systems/homeland/stations/starfall-hammock/)
- [AniimoTools — Floral Windmill](https://aniimotools.dev/systems/homeland/stations/floral-windmill/)
- Source ledgers: `docs/homeland/facilities/tidewhisper-sandcastle.md`, `nimbus-bed.md`, `dewy-house.md`, `starfall-hammock.md`, `floral-windmill.md`

Last organized: 2026-12-04.
