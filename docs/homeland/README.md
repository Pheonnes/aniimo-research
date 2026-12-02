# Homeland Research

## Facilities
- [Facility index](facilities/README.md)
- [Mine](facilities/mine.md)
- [Well](facilities/well.md)
- [Woodland](facilities/woodland.md)

## Recipes and production
- [Recipe Notes — Dream Spark Unlocks](recipes/recipe-notes-dream-sparks.md)

## Data boundaries
- Facility pages: unlocks, upgrades, storage, slots, recipe availability, environment, power and facility-specific outputs/byproducts.
- Recipe pages: one normalized record per output/recipe variant, including inputs, workload, yield and source. Recipe Note/Dream Spark unlock cost is a separate one-time unlock field, not a per-batch ingredient.
- Worker pages: exact Aniimo form, work abilities, levels, personality and assignment constraints.
- Economy pages: raw-versus-processed values, opportunity cost, whole-chain throughput and bottlenecks.
- Change log: version changes and affected records.

Do not duplicate canonical recipe rows or profitability calculations across facility pages.

## Timing standard
Record workload, worker-stage time, growth/timer time, preparation, hauling and storage transfer separately. A displayed workload is not automatically an elapsed-time measurement.