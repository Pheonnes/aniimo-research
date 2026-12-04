# OPIEST Aniimo Homeland Calculator — Source Integration Register

**Snapshot:** 2026-12-04  
**Source status:** Public community reference; unofficial and patch-sensitive  
**Current inspected calculator page:** https://opiest.itch.io/aniimo-homeland-plot-calculator  
**Current inspected guide:** https://opiest.blogspot.com/2026/11/aniimo-homeland-plot-calculator.html  
**Current inspected update:** https://opiest.itch.io/aniimo-homeland-plot-calculator/devlog/1824731/update-v65-best-for-order-delivery-mode-8090-finals-top-tier-wood-mine-filter-clickable-multi-mode-trees

## 1. Purpose and placement

This register catalogs OPIEST's publicly readable Aniimo Homeland calculator and companion guide as an external research source. It is an index and comparison layer, not a second canonical database.

- GitHub canonical structured records remain authoritative for this project.
- OPIEST statements retain source attribution and their own version context.
- No OPIEST value is promoted into canonical game data solely because the calculator displays it.
- Differences are recorded as comparison tasks; do not overwrite existing values.
- The calculator's downloadable ZIP/source code is not required for this public-documentation integration. No claim is made that private creator files or the complete live data endpoint have been obtained.

## 2. Source/version ledger

| Source | Version/context | Publicly documented scope | Use |
|---|---|---|---|
| itch.io calculator page | Page metadata says v6.3; updated 2026-12-02 | 220+ permanent items; RV 1–22; recipe trees; 40-minute layout; worker slots; optimizer description | Feature and data-domain inventory |
| OPIEST companion guide | Published 2026-11-23; live page reflects later v6.5 wording | Calculator operation, 40-minute math, facility traits, optimization strategy, bottleneck advice | Detailed methodology reference |
| v6.5 devlog | Published 2026-12-02 | Order Delivery solver, 80–90% final-product target, top-tier Woodland/Mine filter, Multi Mode inspection | Version-specific change record |

**Version caution:** The itch.io page's descriptive body still labels the calculator v6.3, while the companion guide and devlog describe v6.5 functionality. Treat this as documentation-version drift, not proof that all page sections or embedded runtime have identical versions. Recheck version labels on future visits.

## 3. Catalogued subject areas

| ID | Subject | Publicly stated content | Existing canonical destination |
|---|---|---|---|
| OPIEST-01 | Item catalogue | 220+ permanent items; raw, food, desserts, drinks, scents, crafts, upgrade components, EXP items, Aniipods; temporary seasonal items excluded | `data/homeland/resources/canonical-items-and-dependency-edges.json` |
| OPIEST-02 | Recipe/dependency trees | Multi-stage recipes; ingredient drill-down; facility/RV/category search | Canonical production graph and facility recipe ledgers |
| OPIEST-03 | 40-minute land planning | Farmland and Woodland requirements based on harvest yield; fractional plot utilization | Resource production source catalogue; growables/raw-material foundations |
| OPIEST-04 | Gathering facilities | Well, Mine, Tidewhisper Sandcastle, Dewy House, Nimbus Bed, Starfall Hammock, Floral Windmill | Facility specifications and work-ability records |
| OPIEST-05 | Worker speed model | E-Mode 120%, Worker Lv. 1–3, Prismana Lv. 4, matching +20% traits; per-slot configuration | Worker suitability model and calculated RV staffing baseline |
| OPIEST-06 | RV unlocks/caps | RV-dependent facility caps, unlocks and Quick Formula availability | Facility specifications and RV progression data |
| OPIEST-07 | Quick Formulas | Examples include Quick Wheat, Rice, Coconut and Pearl; selected-RV unlock gating | Resource formula variants and unlock records |
| OPIEST-08 | Optimization | MAX, manual Multi Mode, Best for Home Coins, Best for Order Delivery | Derived planner/calculation layer; never canonical source facts |
| OPIEST-09 | Economy | Gross 40-minute sale value and net value added | Item economy/sale-value fields and derived economy calculations |
| OPIEST-10 | Climate zoning | Freeze, Scorching, Warm, Cool, Light/Sunlamp examples | Growables, environment and facility placement foundations |
| OPIEST-11 | Progression utility | Wood Block, Mineral Sand, woodworking components, ore plates, EXP products and Aniipods | Crafting, RV upgrade and utility product catalogues |

## 4. Calculator-reported facility reference

These values are reproduced as **OPIEST-reported references**, not independently verified current game facts.

| Facility | OPIEST cap/unlock statement | Matching trait | Timer model |
|---|---|---|---|
| Farmland | 40 at RV20; 42 at RV22 | Fixed climate timer | Yield-based |
| Woodland | 20 at RV20; 21 at RV22 | Fixed climate timer | Yield-based |
| Well | 4; fourth Well at RV19 | Faithful | Workload speed |
| Mine | 10 at RV19+ | Playful | Workload speed |
| Tidewhisper Sandcastle | 2 at RV14+ | Judicious | Workload speed |
| Dewy House | 2 at RV17+ | Instinctive | Workload speed |
| Nimbus Bed | 2 at RV16+ | Judicious | Workload speed |
| Starfall Hammock | 2 at RV18+ | Faithful | Workload speed |
| Floral Windmill | 1 at RV18+ | Nimble | Workload speed |

OPIEST explicitly separates fixed climate growth timers for Farmland/Woodland from workload-speed gathering stations. Preserve that distinction in comparisons.

## 5. Calculator-reported benchmark

OPIEST's guide gives an RV20 Cranberry Chocolate example:
- Prismana Lv.4 + Faithful +20% Well configuration.
- 12 Cranberry Chocolate per 40-minute cycle.
- 13,480 Home Coins per unit; 161,760 total gross sale value.
- Approximately 3.75/4 Wells, 10.53 Farmland plots and 8 Woodland plots in the displayed layout.
- Other listed specialized stations remain available in the example.

This is a **calculator benchmark**, not a validated in-game result or a canonical staffing recommendation. Recreate it from our canonical graph and compare every input, unlock, worker assumption, timer, plot yield and sale value before drawing conclusions.

## 6. Worker and timing claims to compare

OPIEST describes:
- E-Mode as 120%.
- Worker Lv.1–3 output as scaling with the gap between assigned Ability Level and required Job Level, with an optional matching +20% personality bonus.
- Prismana Lv.4 + matching trait as a high-speed benchmark.
- Per-slot configuration rather than a single global worker speed.
- Wells and Tidewhisper Sandcastles as potential bottlenecks in water-heavy/specialized chains.

Do not infer the exact speed equation from this prose. Compare it against existing work-ability timing and worker-suitability records. Record the equation only if the source explicitly exposes it or our own evidence derives it transparently.

## 7. v6.5 change record

The 2026-12-02 devlog states:
1. New Best for Order Delivery mode targets 80–90% coverage of the selected RV tier's latest final crafted products, with at least one of each targeted product, then optimizes remaining capacity for Home Coins.
2. Best for Home Coins uses Simplex linear programming plus integer polishing across unlocked crafted Food and Craft chains, excluding zero-coin utility items.
3. Both optimizers enforce the highest unlocked Woodland and Mine tiers, excluding lower-tier drops.
4. Product names/icons in locked Multi Mode rows remain clickable to inspect the recipe tree without changing locked quantities or the combined layout.
5. Order Delivery uses a faster candidate-screening pass followed by integer polishing on the winning set.

The page's earlier v6.3 description still mentions Best Variety (6–11 products). Treat this as superseded by v6.5 only where the v6.5 devlog explicitly describes replacement; retain the historical v6.3 feature in version history, not as a current feature.

## 8. Integration workflow

For each subject area:
1. Find the matching canonical records before creating anything.
2. Capture the exact OPIEST wording/value, URL, page/update version and access date.
3. Map OPIEST item/facility names to stable project IDs; preserve unmatched names in a gap list.
4. Compare field-by-field: identity, ingredients, quantities, output, facility, RV unlock, Quick Formula, yield, timer, trait, worker model, cap and sale value.
5. Classify each comparison as match, mismatch, missing in canonical data, missing in OPIEST, scope mismatch, or not comparable.
6. Keep source-reported, game-observed, officially documented and calculated values in separate evidence classes.
7. Only update canonical datasets after the evidence rules and validation steps in `docs/homeland/data-model.md` are satisfied.
8. Recompute staffing and economy outputs after any accepted upstream change.

## 9. Prioritized work queue

| Priority | Task | Completion condition |
|---|---|---|
| P0 | Crosswalk the 220+ OPIEST item claims against the existing 240 canonical item identities | Every match/unmatched item classified; no duplicate identities created |
| P0 | Compare the nine facility cap/unlock claims against facility specifications and RV progression | Every claim mapped to a canonical field or explicit conflict/gap |
| P0 | Reconstruct RV20 Cranberry Chocolate benchmark from existing formula graph | Inputs, outputs, yields, station time, worker assumptions and sale values reconciled |
| P1 | Compare all listed +20% traits and worker tiers against worker-suitability/timing records | Formula-level differences and unknowns logged |
| P1 | Compare Quick Formula unlock milestones and yields | Each OPIEST example linked to the correct resource formula variant/unlock |
| P1 | Map climate examples to growables/environment records | Every example matched or marked unmatched |
| P2 | Catalog v6.5 optimizer constraints as planner requirements | Requirements documented without treating solver output as canonical data |
| P2 | Inspect companion guide sections and additional linked articles | Each useful guide is indexed once under its subject |
| P2 | Add future version-diff snapshots | Changes are appended with source date/version; prior snapshots retained |

## 10. Source limitations

- OPIEST labels the tool unofficial and warns that recipes, Quick Formula unlocks, workload timers, sale prices and RV caps may lag patches.
- Item icons/images are described as indicative only.
- The public page says the calculator syncs with a centralized OPIEST data source and uses local browser cache; the actual endpoint and complete underlying dataset have not been extracted here.
- The ZIP is listed beside “Play in browser,” but this integration does not depend on obtaining it.
- Public guide text supports feature and methodology cataloguing, not a claim that every one of the 220+ item records has been individually inspected.

## 11. Source links

- Calculator: https://opiest.itch.io/aniimo-homeland-plot-calculator
- Companion guide: https://opiest.blogspot.com/2026/11/aniimo-homeland-plot-calculator.html
- v6.5 devlog: https://opiest.itch.io/aniimo-homeland-plot-calculator/devlog/1824731/update-v65-best-for-order-delivery-mode-8090-finals-top-tier-wood-mine-filter-clickable-multi-mode-trees

---
This register is a navigational and comparison artifact. Canonical item, formula, facility, progression and staffing facts remain in their designated datasets.


## First-pass reconciliation results (2026-12-04)
- [Item and facility reconciliation report](opiest-first-pass-reconciliation-2026-12-04.md)
- [Machine-readable named-item/facility crosswalk](../../../data/homeland/external-sources/opiest-named-item-facility-crosswalk-2026-12-04.json)
- 27 named item examples checked: 26 exact canonical item-name matches. One unresolved guide label, "Flour", is not mapped to a canonical identity.
- Four Quick Formula names are controls/variants, not separate item identities.
- All 9 named OPIEST facility families resolve to canonical facility IDs.
- All 9 of the 9 named OPIEST facility families now have populated placement-cap schedules in the canonical facility specification.
- The sample is not a full 220+ item reconciliation.


## Latest benchmark reconstruction

- [OPIEST RV20 Cranberry Chocolate benchmark audit](opiest-rv20-cranberry-chocolate-benchmark-audit-2026-12-04.md): recipe chain reconstructed and Well demand now reproduces the 3.75-Well benchmark under the Resource Detector Lv6 + Water Lv4 + Faithful assumptions. Land utilization remains unreconciled. The canonical graph already records Cocoa Powder and Milled Rice output quantities as 1 each, source-transcribed from the Carousel Mill recipe ledger. Farmland and Woodland placement-cap schedules are now source-reconciled through RV22. Well and Mine placement-cap schedules have now been populated from the RV progression records.


## Land-utilization reconciliation (2026-12-04)
- [OPIEST RV20 land-utilization reconciliation](opiest-rv20-land-utilization-reconciliation-2026-12-04.md)
- Canonical raw-resource demand for 12 Cranberry Chocolate: Cranberry 84; Premium Wheat 180; Rice 24; Cocoa 72.
- Source-native batch yields: Cranberry 7; Premium Wheat 15; Rice 18 standard / 79 Quick; Cocoa 6.
- OPIEST's reported 10.53 Farmland and 8 Woodland figures imply yields/allocation rules not represented in the source-native catalogue. Quick Rice can reduce the Rice batch-equivalent, but no Quick Cranberry, Quick Premium Wheat or Quick Cocoa formula is recorded.
- The 26-November automatic-rain change makes the old "watered twice" Farmland source snapshot unsafe to use as a current multiplier. No current post-patch yield or crop-by-crop timing multiplier has been added.
- No canonical yield, formula or placement-cap values were changed. OPIEST land estimates remain a benchmark target, not promoted facts.


## Facility-cap reconciliation update (2026-12-04)
- Farmland: RV20 40, RV21 40, RV22 42. Added to the canonical schedule from the RV1–RV22 Aniiland progression table and cross-checked against the RV20 database page.
- Woodland: RV2 3; +1 per RV through RV19 20; RV20 20; RV21 20; RV22 21. Added from the Aniiland progression table and cross-checked against the RV20 database page.
- Updated canonical specification: `data/homeland/facilities/facility-specifications.json`.
- Updated focused ledgers: `docs/homeland/facilities/farmland/upgrades.md` and `docs/homeland/facilities/woodland/upgrades.md`.
- Well and Mine placement-cap schedules remain unstated; do not infer them.


## Complete facility-cap reconciliation (2026-12-04)
- Well: 1 at RV4, 2 at RV8, 3 at RV14, 4 at RV19; cap remains 4 through RV22.
- Mine: 2 at RV3, then +1 every two RV levels through 10 at RV19; cap remains 10 through RV22.
- Sources: https://aniimotools.dev/systems/homeland/stations/well/ and https://aniimotools.dev/systems/homeland/stations/mine/ (in-game snapshots checked 27 Nov 2026); RV19/RV20 database pages cross-check the terminal caps.
- Result: all 9 named OPIEST facility cap schedules are populated in `facility-specifications.json`. This resolves the cap coverage gap for this nine-facility comparison set.


## Embedded browser calculator inspection (2026-12-04)
The public itch.io iframe was opened directly at its HTML5 embed URL: https://html-classic.itch.zone/html/21017410/index.html?v=1796194634. The browser-rendered page exposes the default Cranberry Chocolate state and several useful labels:
- Default selected item: Cranberry Chocolate; Blazing Stove Lv5; RV18–22; 13,480 Coins/ea.
- Static benchmark header: RV20; 40 Farmland, 20 Woodland, 4 Wells, 10 Mines.
- Prismana Well speed: 18m45s per cycle for Prismana Lv4 + Faithful (+20%).
- Chart 1 description confirms Cocoa Spread (Cocoa Powder + Malt Sugar from Premium Wheat, Milled Rice and Deep Rock Spring Water) combined with Dried Cranberries.
- Chart 2 has Quick: ON and reports 12× per 40-minute cycle in the visible benchmark description.
- The page FAQ explicitly defines decimal plot/station counts (e.g. 5.47 plots or 3.75 Wells) as calculated utilization across the 40-minute window; practical physical placements must round up, while Multi Mode can use fractional remaining capacity.

This clarifies that OPIEST's 10.53 Farmland and 8 Woodland figures are utilization-equivalents, not literal fractional facilities. It does not reveal the exact yield inputs or solver formula. The rendered embed exposes UI text but not the contents of the separate `data.js` calculation/data module; no source-code or complete database extraction is claimed. The itch.io description says the interface and calculation logic were separated into `index.html` and `data.js`, but the public text view does not expose the script contents.

Sources:
- https://html-classic.itch.zone/html/21017410/index.html?v=1796194634
- https://opiest.itch.io/aniimo-homeland-plot-calculator
