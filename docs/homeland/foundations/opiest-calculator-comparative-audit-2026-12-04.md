# OPIEST Aniimo Homeland Calculator — Comparative Audit (2026-12-04)

**Status:** External reference reviewed; interactive engine and live data payload not independently inspected.
**External tool:** https://opiest.itch.io/aniimo-homeland-plot-calculator
**Latest update reviewed:** v6.5 devlog, 2026-12-02.
**Purpose:** Map the calculator's useful coverage and optimization ideas to the canonical Homeland foundation without duplicating or promoting unverified claims.

## 1. Executive disposition

Use OPIEST as a **secondary planning and algorithm-comparison reference**. Do not replace canonical GitHub data, import its outputs as facts, or treat its calculated layouts as guaranteed in-game outcomes.

The public landing page still displays v6.3 wording and a 220+ permanent-item claim, while its latest linked devlog announces v6.5. The v6.5 changes include a dedicated Order Delivery strategy, a Home Coin strategy, top-tier Woodland/Mine filtering, and clickable product rows in Multi Mode. The page therefore has stale presentation metadata relative to the latest development log.

The HTML5 iframe was not accessible to the available page reader in this review. The interactive controls, bundled JavaScript, live data endpoint, and downloaded ZIP were not inspected. No claim is made that the calculator was operated or that its underlying data was extracted.

## 2. What the tool says it models

The public page describes:
- RV 1–22 recipe and item coverage, with 220+ permanent items.
- Recipe dependency trees and drill-down from finished products to intermediate inputs.
- A 40-minute planning horizon for Farmland, Woodland and gathering-facility requirements.
- RV-aware Quick Formula unlocks.
- Individual worker slots for Well, Mine, Tidewhisper Sandcastle, Dewy House, Nimbus Bed, Starfall Hammock and Floral Windmill.
- Nine gathering constraints: Farmland, Woodland, Well, Mine, Tidewhisper Sandcastle, Dewy House, Nimbus Bed, Starfall Hammock and Floral Windmill.
- Facility caps, MAX quantity, manual Multi Mode, and optimizer-generated multi-product layouts.
- Worker choices described as Prismana Lv.4, Worker Lv.1–3, E-Mode 120%, and matching +20% personality traits.
- Live data synchronization and local offline caching.

These are statements from the tool's own documentation, not independent confirmations of current game mechanics.

## 3. v6.5 optimizer changes

The 2026-12-02 v6.5 development log describes two strategies:

1. **Best for Home Coins:** Simplex linear programming across unlocked, sellable Food and Craft recipes, followed by integer polishing and verification against the configured mixed-worker roster. It excludes zero-Coin utility items.
2. **Best for Order Delivery:** Targets 80–90% coverage of the selected RV tier's latest final crafted products, with at least one of each selected target, then uses remaining capacity for Home Coins.

Both strategies are described as filtering out recipes that require lower-tier Woodland or Mine drops when a higher tier is unlocked. This is an explicit optimizer policy, not proof that lower-tier materials are never useful or that this policy suits every player's stockpile and order priorities.

The v6.5 log says the optimizer uses fresh calculations from its synchronized RV 1–22 data rather than hardcoded output presets. That claim remains uninspected because the embedded engine and data payload were inaccessible in this pass.

## 4. Comparison with our canonical foundation

Our current GitHub counts are:
- 240 canonical item identities.
- 198 normalized formulas in the current dependency graph.
- 327 consumed-input edges.
- 198 primary-output edges.
- 59 source-native resource formula rows tracked in a separate resource catalogue.
- 29 facility families in the facility navigation/specification layer.

These are different record units and scopes from OPIEST's 220+ permanent-item claim. Do not infer that either catalogue is larger or more complete from the headline counts.

Our existing model is broader in facility scope: it registers 29 facility families and 23 recipe-producing facilities. The OPIEST page's optimizer documents nine gathering/resource constraints, not the complete 23-producer recipe network. It should therefore be treated as a production-layout optimizer over its supported inputs, not as a complete replacement for the recipe catalogue.

Our existing source and audit records already separate:
- Growth timers from planting, tending, harvesting, staffed workload and hauling.
- Staffed elapsed time from Electric-mode batch timers and grid supply.
- Workload from worker rate, level, matching personality, food state and player assistance.
- Raw gross sale value from input opportunity cost and net processed value.
- Wood Block and Mineral Sand as co-output/byproduct rules, not independent timed source jobs.
- Facility caps, placement, storage and logistics from recipe identity.

The external calculator's 40-minute planning horizon must not be interpreted as a universal crop growth duration. Our current source-native Farmland catalogue contains multiple distinct growth times, including short cycles and 40-minute rows. Woodland also has a distinct Willow Wood timer. The 40-minute figure is a normalization horizon, not a single universal timer.

## 5. High-value comparisons to perform

| Area | OPIEST reference | Existing canonical owner | Action |
| --- | --- | --- | --- |
| Recipe/item coverage | 220+ permanent items | canonical item graph and recipe manifests | Compare item identities and aliases; do not compare headline counts |
| Resource formulas | Farmland, Woodland, Mine, Well inputs | resource-production-source-catalogue.json | Row-match outputs, yields, tiers, RV gates and Quick variants |
| Facility caps | RV-dependent limits for nine constraints | facility-specifications.json and facility upgrade records | Compare each RV checkpoint; preserve missing RV values |
| Crop/tree timing | 40-minute layout horizon and yield-based plots | Farmland/woodland timing records | Compare each formula's actual timer, climate and Quick state |
| Well/Mine workload | Individual worker-slot configurations | Well/Mine timing and work-ability datasets | Compare workload, worker level, personality and E-mode separately |
| Production dependencies | Interactive recipe trees | canonical-items-and-dependency-edges.json | Compare missing inputs, byproducts, alternate routes and downstream consumers |
| Optimizer | Simplex + integer polish; two strategies | Floot planner and canonical calculation layer | Reproduce selected scenarios and compare outputs after matching all inputs |
| Order Delivery | 80–90% final-product coverage target | Order/recipe records (where catalogued) | Define final-product universe and target selection explicitly before implementing |

## 6. Specific claims requiring reconciliation

1. **40-minute horizon:** verify whether the calculator converts all resource requirements into a common 40-minute horizon while retaining per-formula timers. Do not replace individual growth times with 40 minutes.
2. **Facility caps:** compare the documented Farmland 40-at-RV20 / 42-at-RV22 and Woodland 20-at-RV20 / 21-at-RV22 values with the facility specification schedule. Keep RV20/RV21 unknowns where our source does not state them.
3. **Worker rates:** compare each calculator worker profile and matching-trait bonus with our source-specific rate tables. Do not assume one multiplier applies across field, gathering and processing operations.
4. **Prismana Lv.4:** resolve exact supported form identities and facility abilities against the exact-form roster, not a generic species label.
5. **E-Mode 120%:** establish whether the calculator's 120% represents grid supply rate, a worker mode, or a presentation label for each facility. Never merge grid supply with staffed work speed.
6. **Order Delivery target set:** obtain the exact selected-RV final-product list, selection logic and infeasibility behavior. The public description alone is insufficient to reproduce this strategy.
7. **Top-tier-only filter:** identify the exact Mine/Woodland resource tier mapping and whether the rule can be disabled. Treat it as a strategic preference rather than a universal game requirement.
8. **Optimizer feasibility:** compare fractional relaxation, integer-polishing, rounding, resource reuse and final verification behavior. A feasible mathematical solution must also satisfy actual batch sizes, recipe gates, stockpile state, hauling and power constraints.

## 7. Integration rules

- Keep OPIEST as a named external source in provenance; do not merge its derived outputs into source-native game-fact records.
- Capture the calculator version, devlog date, observation date, selected RV, Quick settings, facility caps and worker roster for every comparison.
- Match canonical item/formula IDs by station + output + input signature + relevant tier/gate + variant; output name alone is not a safe join key.
- Preserve unsupported or missing fields as unknown.
- Record differences as reconciliation leads; promote a value only when source evidence supports it.
- Compare optimizer results using identical inputs and constraints. Report both the OPIEST result and our independently calculated result, with the reason for any difference.
- Keep permanent, seasonal, collaboration and unavailable items distinct.
- Do not make Floot depend on OPIEST's live endpoint. The app must continue to operate from our versioned canonical GitHub data.

## 8. Access limitation and next extraction route

The public itch.io page links to an HTML5 iframe and lists a downloadable ZIP in its v6.5 devlog. The iframe could not be opened by the available reader, so the app's JavaScript, source data files, endpoint, cache behavior and license/redistribution terms have not yet been inspected.

Next extraction step: obtain the publicly offered ZIP or the underlying data export, inspect its file manifest and data structures, then compare records locally against the canonical item and formula IDs. If the package cannot be obtained or its source/data license does not permit reuse, continue with documented manual comparisons and cite the public tool pages only.

## 9. Sources

- OPIEST calculator landing page: https://opiest.itch.io/aniimo-homeland-plot-calculator
- OPIEST v6.5 devlog: https://opiest.itch.io/aniimo-homeland-plot-calculator/devlog/1824731/update-v65-best-for-order-delivery-mode-8090-finals-top-tier-wood-mine-filter-clickable-multi-mode-trees
- Existing canonical data registry: data/homeland/dataset-registry.json
- Existing canonical production graph: data/homeland/resources/canonical-items-and-dependency-edges.json
- Existing resource formula catalogue: data/homeland/resources/resource-production-source-catalogue.json
- Existing facility specification dataset: data/homeland/facilities/facility-specifications.json
- Existing processing semantics audit: docs/homeland/foundations/rv-processing-execution-and-calculator-scope-audit-2026-12-02.md
- Existing Farmland timing record: docs/homeland/facilities/farmland/watering-timing.md
- Existing Well timing record: docs/homeland/facilities/well/timing-staffing.md
- Existing Mine timing record: docs/homeland/facilities/mine/timing-staffing.md
- Existing Woodland timing record: docs/homeland/facilities/woodland/timing-environment.md

Last updated: 2026-12-04.
