# Resource Production Catalogue

**Canonical structured file:** [`resource-production-source-catalogue.json`](../../../data/homeland/resources/resource-production-source-catalogue.json)  
**Snapshot:** 2026-12-04  
**Scope:** Farmland, Mine, Well and Woodland source-native production records.

## Imported coverage

| Facility | Records | Included |
| --- | ---: | --- |
| Farmland | 25 | Crop formulas, level/RV unlocks, source growth/environment, tending abilities, yields, seed costs, unit sale values and source-model gross/hour |
| Mine | 7 | Output rows, workload, Earth requirement, Mineral Sand byproduct and upgrade/power/storage baseline |
| Well | 10 | Normal and Resource Detector output variants, workload, Water requirement and sale values |
| Woodland | 17 | Tree formulas, seed, primary output, Wood Block byproduct, growth, RV/facility level, climate/module gates and source prices |

Total: **59 source-derived production rows**.

## Canonical modeling rules

- Formula/output rows are distinct from facility specifications.
- Quick formulas and Resource Detector variants remain separate formula records.
- Byproducts remain explicit byproduct fields, never material inputs.
- Facility growth, active work, environmental modifiers, stockpile, and Hauling are separate stages.
- RV unlock and facility level are separate fields.
- Source-model gross/hour is not a measured production rate.
- Null or unresolved values are not zero and must not be silently interpolated.

## Known limitations retained

1. Farmland's 23 November crop table is pre-26-November patch context for its watering assumptions. Rain auto-watering is documented, but current formula-level Water requirements and post-patch timing are not established by this source.
2. The two seasonal moon crops have an unresolved Ability Distribution discrepancy; the source notes that game files list Grass and Dark while the displayed recipe row also includes Earth.
3. Mine and Well worker timing and E-mode values are source-reported models, not stopwatch-confirmed values.
4. Woodland's four-role ability coverage varies by formula and source display. Follow the live formula Ability Distribution for individual assignment; do not assign every ability to every tree formula by default.
5. Woodland stockpile-limit unit semantics, haul capacity, haul duration and final Home Storage transfer remain unknown.
6. Farmland RV20/RV21 placement caps are not listed by the source and are intentionally left null.

## What this catalogue is not

It is not a fully verified live-client dataset, a complete end-to-end throughput calculator, or a player-specific active-facility plan. It does not estimate total cycle time where work-stage timing, queueing, environmental state or hauling is unresolved.

## Next normalization layer

Create item/resource identity records and cross-link each output to downstream recipe inputs. Then normalize facility capability specifications and work-stage requirements with field-level provenance. Keep raw source rows accessible so later source updates can be reconciled without losing history.
