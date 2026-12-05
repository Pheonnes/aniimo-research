# Conditional Personality-Adjusted Staffed Work Times

This dataset applies the documented +20% matching-personality work-efficiency bonus to the existing facility-specific worker-level timing scenarios as a **conditional** comparison.

- [Structured 788-scenario dataset](../../../data/homeland/facilities/formula-staffed-work-times-with-conditional-personality-bonus.json)
- [JSON Schema](../../../schemas/homeland-formula-staffed-work-times-with-conditional-personality-bonus.schema.json)
- [Facility personality mapping](facility-personality-efficiency-mapping.md)
- [Unmodified staffed work times](formula-staffed-work-times-by-aniimo-level.md)

## Calculation

For a facility with a matching personality letter:

`adjusted_work_rate = base_work_rate × 1.20`

`adjusted_work_time = base_work_time ÷ 1.20`

This reduces time to 83.333...% of base time. It does not increase item yield by 20%.

## Coverage

- 197 formulas × four worker levels = 788 scenarios.
- 764 scenarios are at facilities with a documented personality match.
- 24 scenarios are at facilities without a documented matching-personality bonus.
- All 788 rows mark the individual form's personality as unknown/not joined.

The adjusted time is only realized when the actual worker has the facility's matching personality letter. This dataset does not assert that any particular Aniimo form has that personality. The base work rate still uses the source-specific formula rate family (standard processing, Lightning processing or Leisure).

The calculation excludes E-mode, power, player assistance, food-bowl modifiers, environmental penalties, queue time, ingredients, output buffers and Hauling. It is staffed work-stage time, not end-to-end production cycle time.
