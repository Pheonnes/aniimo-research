# OPIEST RV20 Land-Utilization Reconciliation

**Snapshot:** 2026-12-04  
**Scope:** Reconcile the OPIEST RV20 Cranberry Chocolate example's reported 10.53 Farmland plots and 8 Woodland plots against canonical source-native production yields.  
**Disposition:** Unreconciled. Do not normalize OPIEST's land estimates into canonical production data.

## 1. External benchmark values

The OPIEST public calculator example reports 12 Cranberry Chocolate per 40-minute window, with approximately 10.53 Farmland plots and 8 Woodland plots. The calculator page and its companion guide have version-label drift (main page body v6.3; linked update/devlog v6.5). Treat these as external calculator outputs, not authoritative game facts.

## 2. Canonical direct recipe demand

The current canonical recipe chain requires the following per 1 Cranberry Chocolate:

- Cocoa Spread ×1 = Cocoa Powder ×1 + Malt Sugar ×1.
- Dried Cranberries ×1 = Cranberry ×7.
- Malt Sugar ×1 = Premium Wheat ×15 + Milled Rice ×2 + Deep Rock Spring Water ×6.
- Cocoa Powder ×1 = Cocoa ×6.
- Milled Rice ×1 = Rice ×18.

For 12 finished products, direct raw-resource demand is:

| Resource | Demand | Source-native output per batch | 40-minute batch-equivalents |
| --- | ---: | ---: | ---: |
| Cranberry | 84 | 7 | 12 |
| Premium Wheat | 180 | 15 | 12 |
| Rice | 24 | 18 standard / 79 Quick | 1.333 standard / 0.304 Quick |
| Cocoa | 72 | 6 | 12 |

These are arithmetic batch-equivalents only. They do not include seed/work/harvest stages, environmental speed penalties, crop weather, staffing, queues, or hauling.

## 3. What the published land numbers imply

- 84 Cranberry / 10.53 plots = approximately **7.977 Cranberry per plot**.
- 72 Cocoa / 8 trees = **9 Cocoa per tree**.
- 180 Premium Wheat / 10.53 plots = approximately **17.094 Premium Wheat per plot**, if the same plot count is meant to cover this input as well.
- 24 Rice / 10.53 plots = approximately **2.279 Rice per plot**; Quick Rice would require only 0.304 batch-equivalents at its source-listed output of 79.

The first two implied yields do not match the source-native baseline rows (Cranberry 7; Cocoa 6). The Farmland count may be an aggregate fractional allocation across different crop formulas rather than a literal number of plots dedicated to one crop. The Woodland figure may use a yield or capacity rule not represented in the source-native record. Neither interpretation is proven.

## 4. Quick Formula check

Current source-native catalogue contains:
- Farmland Quick Wheat, Quick Potato, Quick Rice, Quick Strawberry and Quick Agave.
- Woodland Quick Bamboo, Quick Lemon, Quick Maple Syrup and Quick Coconut.

It does **not** contain Quick Cranberry, Quick Premium Wheat or Quick Cocoa. Therefore Quick Rice is a valid variant to consider for the 24 Rice demand, but it cannot explain the Cranberry or Cocoa yield discrepancy. Do not invent Quick variants.

## 5. Patch-sensitive blockers

### Farmland
The captured 23 November recipe source described one plot as watered twice. The 26 November official update says rain now waters Home crops automatically, but does not specify current crop-by-crop watering effects, updated growth timers, yield multipliers, or whether Water remains in the formula Ability Distribution. The existing 7 Cranberry and 15 Premium Wheat values are source-reported batch outputs; no post-update multiplier is recorded.

### Woodland
Cocoa is listed as 6 primary output per tree batch, with a 40-minute growth timer and Warmth +2 / Heat Furnace requirement. The source says 50% speed without the required environment. No Cocoa Quick formula exists in the captured catalogue. The reported 8-tree result therefore implies a 9-Cocoa-per-tree yield or a different output accounting rule not represented in the current source rows.

## 6. Placement caps are a separate question

Farmland placement caps are now source-reconciled through RV22: RV19 = 40, RV20 = 40, RV21 = 40 and RV22 = 42. The RV20/RV21 values were added from the Aniiland RV1–RV22 progression table and cross-checked against the RV20 database page.

Woodland placement caps are now source-reconciled through RV22: RV19 = 20, RV20 = 20, RV21 = 20 and RV22 = 21. The full schedule is recorded in the canonical facility specification and focused Woodland upgrade ledger.

Well and Mine placement caps have also been source-reconciled, completing cap schedules for all nine named OPIEST facilities. Placement caps, plot-equivalents consumed by a recipe, and production yield are three distinct measures; keep them separate in the schema.

## 7. Required next evidence

1. Capture the OPIEST RV20 Cranberry Chocolate configuration with every selected formula, environmental setting, worker assignment, output target, and facility-cap display visible. A public page description alone is insufficient to reconstruct its internal solver.
2. Locate the exact current post-26-Nov Farmland yield and watering rule for Cranberry and Premium Wheat, including whether rainfall changes yield or only removes tending.
3. Locate the exact current Woodland Cocoa yield and any unlocked alternate formula at RV20.
4. Determine whether OPIEST's fractional Farmland number means physical plots, time-weighted plot-equivalents, or an optimizer allocation across formulas.
5. Determine whether the 8 Woodland number means trees planted, occupied plots, batches per cycle, or solver-equivalent facility capacity.
6. Only after these definitions are known, add a reproducible calculation fixture and compare it with the 12-unit / 40-minute benchmark.

## 8. Canonical-data policy

No production yields, crop multipliers, facility caps, or Quick formulas were changed in this reconciliation. The existing source-native values remain intact. The OPIEST figures are preserved as a regression target with unresolved assumptions, not promoted as canonical facts.

## 9. Source records

- Canonical resource catalogue: `data/homeland/resources/resource-production-source-catalogue.json`.
- Canonical recipe graph: `data/homeland/resources/canonical-items-and-dependency-edges.json`.
- Farmland crop table: `docs/homeland/facilities/farmland/recipes.md`.
- Farmland watering and patch boundary: `docs/homeland/facilities/farmland/watering-timing.md`.
- Woodland outputs: `docs/homeland/facilities/woodland/outputs.md`.
- Woodland timing/environment: `docs/homeland/facilities/woodland/timing-environment.md`.
- Woodland full lifecycle: `docs/homeland/facilities/woodland/tree-harvest-haul-rv-storage-lifecycle.md`.


## Browser-rendered calculator evidence
The embedded public calculator page was opened directly. It displays Cranberry Chocolate as the selected benchmark, RV20 caps of 40 Farmland / 20 Woodland / 4 Wells / 10 Mines, Prismana Lv4 + Faithful Well timing of 18m45s, Quick: ON, and a 12-unit / 40-minute benchmark description. Its FAQ defines decimal plot/station figures as utilization across the 40-minute window, not literal fractional buildings. This resolves the meaning of the decimal values but not the discrepancy between OPIEST's implied raw yields and the canonical source-native yield rows. Source: https://html-classic.itch.zone/html/21017410/index.html?v=1796194634.
