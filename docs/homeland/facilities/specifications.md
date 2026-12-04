# Facility Specifications — Canonical Reference

This page routes facility mechanics to one normalized record per facility family.

## Canonical structured record

- [Facility specifications JSON](../../../data/homeland/facilities/facility-specifications.json)
- [Facility specification schema](../../../schemas/facility-specifications.schema.json)
- [Facility navigation registry](../../../data/homeland/facilities/facility-navigation-registry.json)
- [Homeland dataset registry](../../../data/homeland/dataset-registry.json)

The specification dataset covers all 29 facility IDs. It consolidates source-backed facility identity/class, RV unlock, facility levels, work ability, matching personality, worker slots, storage, Electric mode, power, environmental coverage and placement caps where the source pages state them.

## What belongs where

| Information | Canonical home |
|---|---|
| Facility ID, name, class and documentation route | Facility navigation registry |
| RV unlock, level schedule, slots, storage, Electric mode, power, environment, placement | Facility specifications |
| Recipe inputs, outputs, workload, method and recipe gates | Canonical production graph and facility recipe catalogue |
| Ability level by exact Aniimo form | Work-ability roster datasets |
| RV upgrade material costs | RV upgrade cost ledger |
| Facility-specific upgrade costs and purchase-price disputes | Facility upgrade source pages until a normalized upgrade-cost dataset exists |
| Calculated staffing assignments | Worker-suitability outputs |
| Player's selected operating facilities | Floot planner configuration, never the full game catalogue |

## Evidence and unknowns

Each facility record links to the source Markdown pages used. Individual fields carry a status such as source-reported, unknown, conflicted or not applicable. A null value is not a zero and is not a value to estimate.

This is a first normalization pass, not a claim that every facility field is complete. Some RV level schedules, placement caps, power draws, footprints and habitability values remain unknown where source pages do not state them. Existing disagreements remain visible in the qualification notes.

## Maintenance

Update the matching facility record when a source page changes. Preserve source publication/check dates in the underlying source page. Keep recipe, worker and upgrade-cost records separate; link them by facility_id rather than copying their contents here.
