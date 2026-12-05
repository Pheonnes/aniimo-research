# Formula Worker-Level Efficiency Matrix

This is the quantitative bridge between each formula's required work level and the worker's captured ability level.

- [Structured matrix — 198 formulas × 4 worker levels](../../../data/homeland/facilities/formula-worker-level-efficiency-matrix.json)
- [JSON Schema](../../../schemas/homeland-formula-worker-level-efficiency-matrix.schema.json)
- [Facility requirement lookup](../../../data/homeland/facilities/facility-work-requirements.json)
- [Aniimo form suitability and work levels](../../../data/homeland/work-abilities/aniimo-form-homeland-work-suitability.json)

## How to read it

Each formula has four scenarios, for worker ability levels 1–4. The source uses separate processing and Leisure item-generator efficiency tables.

| Worker vs formula step | Processing rate | Leisure item-generator rate |
|---|---:|---:|
| Lv1 on Lv1 | 100% | 100% |
| Lv2 on Lv1 | 300% | 150% |
| Lv1 on Lv2 | 75% | 60% |
| Lv2 on Lv2 | 100% | 100% |
| Lv3 on Lv3 | 100% | 100% |
| Lv4 on Lv3 | 300% | 133% |
| Lv4 on Lv4 | 100% | 100% |

This shows why work levels are not simple eligible/ineligible flags. An over-level worker can work faster than the matching-level baseline; an under-level worker may still contribute at a reduced rate in the source model.

## Worked comparison: Fire on a Fire Lv2 recipe

The Chimney Kiln's Coarse-Sifted Ore formula has workload 34 and requires Fire Lv2. The source processing matrix gives:

| Worker | Rate vs matching baseline | Relative time |
|---|---:|---:|
| Fire Lv1 | 75% | 133.33% |
| Fire Lv2 | 100% | 100% |
| Fire Lv3 | 300% | 33.33% |
| Fire Lv4 | 400% | 25% |

So Fire Lv2 is 33.33% faster than Fire Lv1 for this Lv2 step (equivalently, the Lv1 worker takes 33.33% longer than the Lv2 baseline). Fire Lv3 completes the same workload in one-third of the matching-level time, and Fire Lv4 in one-quarter. These are relative comparisons; seconds require the facility-specific base rate.

- This matrix covers the 198 formulas in the canonical processing/Leisure production graph. Resource producers (Farmland, Mine, Well and Woodland) use separate stage-specific models; see [Resource Production × Aniimo Work Suitability](../resources/resource-production-form-worker-suitability.md). Do not apply this matrix to their growth or extraction timers.

## Limits

- The matrix reports relative work-rate percentages and relative time, not seconds or minutes.
- There is no single universal base work rate for all facilities in the source model. Absolute elapsed time must use the correct facility-specific timing source.
- Processing and Leisure models are distinct.
- Personality, food bowl, E-mode, player assistance, station storage, and Hauling are separate modifiers or stages and are excluded.
- These are calculations from source-reported model values, not new in-game tests.

Snapshot: 2026-12-04.
