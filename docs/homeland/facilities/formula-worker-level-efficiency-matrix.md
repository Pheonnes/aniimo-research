# Formula Worker-Level Efficiency Matrix

This lookup compares every canonical processing/Leisure formula against worker ability levels 1–4. It uses the facility-operation rate family that matches the formula's ability and station, rather than applying one generic rate table to every ability.

- [Structured matrix — 198 formulas × four worker levels](../../../data/homeland/facilities/formula-worker-level-efficiency-matrix.json)
- [JSON Schema](../../../schemas/homeland-formula-worker-level-efficiency-matrix.schema.json)
- [Aniimo form × facility suitability](aniimo-form-facility-work-suitability-index.md)
- [Resource production × Aniimo suitability](../resources/resource-production-form-worker-suitability.md)

## Rate families

**Standard processing** applies to the source tables used by Fire, Dark, Water, Artisanship, Wind and Perfumery processing facilities. The source processing matrix expresses relative work rate by required step and worker level.

**Leisure item-generator** applies to Leisure formulas. It is a distinct work-rate family and must not be replaced with the standard processing matrix.

**Lightning processing** applies to Aniipod Maker and Dance Pad Polisher. Their operation-specific table is slower than the standard processing family at higher worker levels:

| Required Lightning level | Lv1 worker | Lv2 worker | Lv3 worker | Lv4 worker |
|---|---:|---:|---:|---:|
| Lv1 | 60 | 90 | 120 | 150 |
| Lv2 | 45 | 75 | 105 | 135 |
| Lv3 | 30 | 60 | 90 | 120 |

Values are work/minute from the facility timing tables. The matrix calculates relative rate and time against the worker matching the required level.

## Worked comparison: Fire on a Fire Lv2 recipe

The Chimney Kiln's Coarse-Sifted Ore formula has workload 34 and requires Fire Lv2:

| Worker | Rate vs matching baseline | Relative time |
|---|---:|---:|
| Fire Lv1 | 75% | 133.33% |
| Fire Lv2 | 100% | 100% |
| Fire Lv3 | 300% | 33.33% |
| Fire Lv4 | 400% | 25% |

## Explicit unresolved rate-table exception

Crafting Table's Premium Rose Freshener is source-listed with Perfumery Lv2 in the formula ledger, while the Crafting Table's operation-specific timing table documents Artisanship rates. The Perfumery work rate at this station is not established by that table. Its four worker-level rate and time cells are therefore null rather than borrowing a rate from another station.

## Limits

- Relative time is a comparison against the matching-level worker, not seconds or minutes.
- Absolute elapsed time requires the correct facility-specific work rate and workload.
- Resource producers (Farmland, Mine, Well and Woodland) use separate stage-specific models; see [Resource Production × Aniimo Work Suitability](../resources/resource-production-form-worker-suitability.md). Do not apply these processing matrices to their growth or extraction timers.
- Personality, food bowl, E-mode, player assistance, station storage and Hauling are separate modifiers or stages and are excluded.
- Values are calculations from source-reported model tables, not new in-game tests.

Snapshot: 2026-12-04.
