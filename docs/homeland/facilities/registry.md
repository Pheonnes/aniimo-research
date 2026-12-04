# Homeland Facility Registry

**Dataset:** `data/homeland/facilities/facility-navigation-registry.json`  
**Registry scope:** navigation and documented facility-family coverage only.  
**Snapshot:** 2026-12-04

- [Canonical facility specifications](specifications.md) — source-backed mechanics for the 29 stable facility IDs.
- [Structured facility specification data](../../../data/homeland/facilities/facility-specifications.json) · [Schema](../../../schemas/facility-specifications.schema.json)

This registry gives every facility family one stable project-local key and one canonical overview path. The keys are repository identifiers, not game IDs.

## Coverage interpretation

The facility index reports 29/29 focused facility-family audits complete. That is a documentation-coverage statement only. It does **not** mean every value has been independently verified in the live client, nor that all recipe/method rows have been normalized into structured data. Recipe ingestion remains a separate HPF-1A workstream.

## Facility classes

| Class | Meaning |
| --- | --- |
| `resource_production` | Farmland, Mine, Well and Woodland |
| `materials_processing` | Material and food processing facilities |
| `item_production` | Aniipod and Dance Pad production |
| `power_infrastructure` | Power generation and grid extension |
| `environment_infrastructure` | Climate and light systems |
| `specialized_production` | Specialized facilities with family, environment or resource constraints |
| `aniimo_facility` | Aniimo incubation/care facility |

## Canonical data boundaries

- This registry owns facility identity keys and overview-page routing only.
- Facility overview/detail documents own facility-specific evidence and descriptive records.
- The future structured facility specification should own unlock RV, upgrade levels/costs, slots/caps, modules, power draw, environment footprint, output links and source provenance.
- The recipe catalogue owns formulas and execution methods; facility pages should link to recipe IDs rather than duplicate formula rows.
- Worker suitability and staffing recommendations belong in the worker-suitability datasets and should reference facility IDs.

## Registry

| Facility ID | Facility | Class | Canonical overview |
| --- | --- | --- | --- |
| `farmland` | Farmland | `resource_production` | [Open record](../../homeland/facilities/farmland.md) |
| `mine` | Mine | `resource_production` | [Open record](../../homeland/facilities/mine.md) |
| `well` | Well | `resource_production` | [Open record](../../homeland/facilities/well.md) |
| `woodland` | Woodland | `resource_production` | [Open record](../../homeland/facilities/woodland.md) |
| `carousel-mill` | Carousel Mill | `materials_processing` | [Open record](../../homeland/facilities/carousel-mill.md) |
| `crafting-table` | Crafting Table | `materials_processing` | [Open record](../../homeland/facilities/crafting-table.md) |
| `jukebox-dryer` | Jukebox Dryer | `materials_processing` | [Open record](../../homeland/facilities/jukebox-dryer.md) |
| `claw-game-cooker` | Claw Game Cooker | `materials_processing` | [Open record](../../homeland/facilities/claw-game-cooker.md) |
| `simmering-pot` | Simmering Pot | `materials_processing` | [Open record](../../homeland/facilities/simmering-pot.md) |
| `bouncy-brew-keg` | Bouncy Brew Keg | `materials_processing` | [Open record](../../homeland/facilities/bouncy-brew-keg.md) |
| `phonolfactory-table` | Phonolfactory Table | `materials_processing` | [Open record](../../homeland/facilities/phonolfactory-table.md) |
| `woodworking-bench` | Woodworking Bench | `materials_processing` | [Open record](../../homeland/facilities/woodworking-bench.md) |
| `chimney-kiln` | Chimney Kiln | `materials_processing` | [Open record](../../homeland/facilities/chimney-kiln.md) |
| `joy-wheel-loom` | Joy Wheel Loom | `materials_processing` | [Open record](../../homeland/facilities/joy-wheel-loom.md) |
| `blazing-stove` | Blazing Stove | `materials_processing` | [Open record](../../homeland/facilities/blazing-stove.md) |
| `pickling-jar` | Pickling Jar | `materials_processing` | [Open record](../../homeland/facilities/pickling-jar.md) |
| `aniipod-maker` | Aniipod Maker | `item_production` | [Open record](../../homeland/facilities/aniipod-maker.md) |
| `dance-pad-polisher` | Dance Pad Polisher | `item_production` | [Open record](../../homeland/facilities/dance-pad-polisher.md) |
| `crackle-generator` | Crackle Generator | `power_infrastructure` | [Open record](../../homeland/facilities/crackle-generator.md) |
| `crackle-power-pole` | Crackle Power Pole | `power_infrastructure` | [Open record](../../homeland/facilities/crackle-power-pole.md) |
| `heat-furnace` | Heat Furnace | `environment_infrastructure` | [Open record](../../homeland/facilities/heat-furnace.md) |
| `cooling-unit` | Cooling Unit | `environment_infrastructure` | [Open record](../../homeland/facilities/cooling-unit.md) |
| `sunlamp` | Sunlamp | `environment_infrastructure` | [Open record](../../homeland/facilities/sunlamp.md) |
| `tidewhisper-sandcastle` | Tidewhisper Sandcastle | `specialized_production` | [Open record](../../homeland/facilities/tidewhisper-sandcastle.md) |
| `nimbus-bed` | Nimbus Bed | `specialized_production` | [Open record](../../homeland/facilities/nimbus-bed.md) |
| `dewy-house` | Dewy House | `specialized_production` | [Open record](../../homeland/facilities/dewy-house.md) |
| `starfall-hammock` | Starfall Hammock | `specialized_production` | [Open record](../../homeland/facilities/starfall-hammock.md) |
| `floral-windmill` | Floral Windmill | `specialized_production` | [Open record](../../homeland/facilities/floral-windmill.md) |
| `hatchinator` | Hatchinator | `aniimo_facility` | [Open record](../../homeland/facilities/hatchinator.md) |

## Next structured layer

Populate facility specifications from existing facility pages and source manifests, preserving field-level provenance and unresolved conflicts. Do not infer missing RV gates, upgrade costs, slot counts or environmental effects from facility names or category placement.
