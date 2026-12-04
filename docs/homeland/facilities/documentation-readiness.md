# Homeland Facility Documentation Readiness

**Snapshot:** 2026-12-04  
**Structured companion:** `data/homeland/facilities/facility-documentation-profiles.json`

## What the inspection found

All 29 canonical facility overview pages were fetched and profiled. The pages fall into three documentation shapes:

| Overview shape | Count | Interpretation |
| --- | ---: | --- |
| Short index pages | 4 | Farmland, Mine, Well and Woodland point to focused subpages; the overview itself is not the data record |
| Source-reconciliation hubs | 2 | Carousel Mill and Crafting Table overview pages emphasize station-level source differences |
| Detailed facility audits | 23 | Narrative audits commonly include upgrade, recipe, staffing, timing, power/environment and unresolved-evidence sections |

The 23 detailed audits are substantial narrative records, but they are not yet a normalized facility specification layer. The first four resource systems need their linked detail pages and source-native manifests considered together; treating their short overview pages as complete records would lose most of the evidence.

## Recommended canonical extraction order

1. **Resource producers:** Farmland, Mine, Well and Woodland. Extract subpages and existing AniimoTools/Aniimo Camp manifests first, because crop timers, yields, mine/well outputs, environment and collection/hauling stages feed many downstream calculations.
2. **High-dependency processors:** Carousel Mill, Crafting Table, Chimney Kiln, Woodworking Bench and Joy Wheel Loom. Link their formula inputs to canonical resource items and RV gates.
3. **Remaining recipe facilities:** import recipe ledgers as formula/method rows, not as repeated text tables inside facility records.
4. **Infrastructure and specialized producers:** model power, climate/light coverage, family eligibility, capacity and incubation as facility capability records, not ordinary recipe rows.

## Extraction contract

For each facility, create a typed facility specification with:
- identity and class
- unlock RV / progression gate
- upgrade levels, costs, slots and placement limits
- power generation/draw and E-mode compatibility
- environment or climate coverage
- recipe/formula references
- work ability, family restrictions and worker requirements
- output/storage/collection/hauling behavior
- source references, capture dates, evidence grade and unresolved conflicts

Unknown values stay null/unknown with a field-level reason. A source claim must retain its source and date. Derived calculations must reference their inputs and formula version.

## Interpretation safeguards

- The 29/29 facility audit count is a documentation-coverage claim from the facility index, not a verified data-completeness score.
- Word count and Markdown table count are only structural indicators.
- The existing 468/385 recipe-method ingestion gap is independent of facility audit coverage.
- Do not use a facility's narrative recommendation as a canonical value when the underlying source row or calculation is available.
- Do not use the player's current active-facility selection to limit the full catalogue; keep catalogue coverage and active planner scope separate.

## Per-facility profile

| Facility ID | Overview shape | Words | Table lines | Next action |
| --- | --- | ---: | ---: | --- |
| `farmland` | index only | 97 | 0 | Extract subpages/manifests |
| `mine` | index only | 56 | 0 | Extract subpages/manifests |
| `well` | index only | 61 | 0 | Extract subpages/manifests |
| `woodland` | index only | 65 | 0 | Extract subpages/manifests |
| `carousel-mill` | source reconciliation hub | 342 | 5 | Join reconciliation to formula rows |
| `crafting-table` | source reconciliation hub | 420 | 5 | Join reconciliation to formula rows |
| `jukebox-dryer` | facility audit | 1908 | 50 | Normalize narrative audit |
| `claw-game-cooker` | facility audit | 2002 | 33 | Normalize narrative audit |
| `simmering-pot` | facility audit | 1792 | 34 | Normalize narrative audit |
| `bouncy-brew-keg` | facility audit | 3152 | 70 | Normalize narrative audit |
| `phonolfactory-table` | facility audit | 3062 | 57 | Normalize narrative audit |
| `woodworking-bench` | facility audit | 2851 | 26 | Normalize narrative audit |
| `chimney-kiln` | facility audit | 3330 | 53 | Normalize narrative audit |
| `joy-wheel-loom` | facility audit | 3334 | 35 | Normalize narrative audit |
| `blazing-stove` | facility audit | 3456 | 63 | Normalize narrative audit |
| `pickling-jar` | facility audit | 2823 | 46 | Normalize narrative audit |
| `aniipod-maker` | facility audit | 2010 | 25 | Normalize narrative audit |
| `dance-pad-polisher` | facility audit | 2309 | 25 | Normalize narrative audit |
| `crackle-generator` | facility audit | 2290 | 31 | Normalize narrative audit |
| `crackle-power-pole` | facility audit | 1534 | 12 | Normalize narrative audit |
| `heat-furnace` | facility audit | 1681 | 19 | Normalize narrative audit |
| `cooling-unit` | facility audit | 1598 | 17 | Normalize narrative audit |
| `sunlamp` | facility audit | 1700 | 16 | Normalize narrative audit |
| `tidewhisper-sandcastle` | facility audit | 2032 | 31 | Normalize narrative audit |
| `nimbus-bed` | facility audit | 1625 | 23 | Normalize narrative audit |
| `dewy-house` | facility audit | 1545 | 16 | Normalize narrative audit |
| `starfall-hammock` | facility audit | 1728 | 15 | Normalize narrative audit |
| `floral-windmill` | facility audit | 1577 | 15 | Normalize narrative audit |
| `hatchinator` | facility audit | 1842 | 24 | Normalize narrative audit |
