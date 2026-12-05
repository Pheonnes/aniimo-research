# Formula Staffed Work Times by Aniimo Ability Level

This dataset converts each formula's workload into calculated staffed work-stage seconds for worker levels 1–4.

- [Structured 197-form timing matrix](../../../data/homeland/facilities/formula-staffed-work-times-by-aniimo-level.json)
- [JSON Schema](../../../schemas/homeland-formula-staffed-work-times-by-aniimo-level.schema.json)
- [Relative worker-level matrix](../../../data/homeland/facilities/formula-worker-level-efficiency-matrix.json)
- [Form × facility suitability index](aniimo-form-facility-work-suitability-index.md)

## Calculation

`work seconds = formula workload ÷ operation-specific work/minute × 60`

The calculation uses exact work/minute values from facility timing tables, not rounded relative percentages.

## Rate families

- **Standard processing:** Fire, Dark, Water, Artisanship, Wind and Perfumery processing tables.
- **Lightning processing:** distinct Aniipod Maker and Dance Pad Polisher tables.
- **Leisure:** Leisure facility work-rate tables.

## Coverage and exception

- 197 formulas have four calculated worker-level scenarios (788 total).
- One formula is excluded: Crafting Table Premium Rose Freshener is source-listed with Perfumery Lv2, but the station timing table documents Artisanship rates. No Perfumery rate at that station is established.

## Scope

These values represent the staffed work stage only. They exclude personality, food-bowl status, player assistance, E-mode, power, queue time, ingredient supply, storage, collection and Hauling. They are not total production-cycle times.

For resource-producing facilities, use the separate [resource production timing and form suitability model](../resources/resource-production-form-worker-suitability.md). Crop growth, Mine/Well extraction and Woodland stage timings are not calculated with these processing tables.
