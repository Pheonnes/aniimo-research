# OPIEST RV20 Cranberry Chocolate Benchmark Audit

**Snapshot:** 2026-12-04  
**External benchmark:** OPIEST Homeland Plot Calculator, RV20 Cranberry Chocolate example  
**Status:** Partially reconstructed; not independently reproducible from the current canonical dataset.

## 1. OPIEST benchmark claim

The public OPIEST page reports the following configuration and result:

- RV20, Quick formulas enabled, four Well slots configured with Prismana Lv.4 + Faithful +20%.
- 12 Cranberry Chocolate per 40-minute window.
- 13,480 Home Coins per unit; 161,760 total.
- Approximately 3.75 / 4 Wells, 10.53 Farmland plots and 8 Woodland plots.
- The companion benchmark describes Deep Rock Spring Water at an 18m45s cycle under the stated worker configuration.

These are OPIEST calculator outputs, not independently verified game results. The main page currently labels itself v6.3 while the linked devlog describes v6.5; this audit does not assume those version labels describe identical calculation data.

## 2. Canonical recipe chain recovered

The current canonical graph contains this exact final recipe:

| Stage | Formula | Inputs | Output / timing fields |
| --- | --- | --- | --- |
| Final | Blazing Stove — Cranberry Chocolate | Cocoa Spread ×1 + Dried Cranberries ×1 | 1 item; 405 workload; Fire Lv3; 13,480 sale value |
| Cocoa Spread | Simmering Pot | Cocoa Powder ×1 + Malt Sugar ×1 | 1 item; 324 workload; Fire Lv3; 8,350 sale value |
| Dried Cranberries | Jukebox Dryer | Cranberry ×7 | 1 item; 81 workload; Dark Lv3; 2,080 sale value |
| Malt Sugar | Simmering Pot | Premium Wheat ×15 + Milled Rice ×2 + Deep Rock Spring Water ×6 | 1 item; 243 workload; Fire Lv3; 3,440 sale value |
| Cocoa Powder | Carousel Mill | Cocoa ×6 | Output quantity is null; workload 81; Wind Lv3; electric-method timer 54s is source-reported/modelled |
| Milled Rice | Carousel Mill | Rice input is not fully linked in the current graph extract | Output quantity is null; workload 54; Wind Lv1; electric-method timer 54s is source-reported/modelled |

Source paths are retained on the canonical formula and edge records: `docs/homeland/facilities/blazing-stove.md`, `simmering-pot.md`, `jukebox-dryer.md`, and the Carousel Mill normalization crosswalk.

## 3. Exact 12-unit input arithmetic

For 12 final units, assuming the listed downstream recipe quantities are per one finished output:

- Cocoa Spread: 12
- Dried Cranberries: 12
- Cocoa Powder: 12
- Malt Sugar: 12
- Cranberries: 84 (12 × 7)
- Premium Wheat: 180 (12 × 15)
- Milled Rice: 24 (12 × 2)
- Deep Rock Spring Water: 72 (12 × 6)
- Cocoa: 72 if each Cocoa Powder batch yields one; that output quantity is currently null, so 72 is conditional, not a confirmed demand.

This is ingredient demand, not proof that all those inputs can be produced inside the same 40-minute window. Intermediate production has its own facility workloads, worker eligibility and batch constraints.

## 4. What current source data can and cannot reproduce

### Supported by the current structured records

- Cranberry: 7 per 40-minute Farmland formula, RV16, Freeze.
- Cocoa: 6 per 40-minute Woodland formula, RV18, Warm +2 / Heat Furnace condition; the source notes 50% speed without the heat condition.
- Premium Wheat: 15 per 40-minute Farmland formula, RV12.
- Dried Cranberries: consumes 7 Cranberry per output; 81 workload, Dark Lv3.
- Malt Sugar, Cocoa Spread and Cranberry Chocolate formula workloads, ability levels, input quantities and sale values are present.
- The final product sale value arithmetic is internally consistent: 12 × 13,480 = 161,760.

### Blocking gaps

1. Cocoa Powder output quantity is null. Its input is 6 Cocoa, but the graph cannot prove how many Cocoa Powder units one formula yields.
2. Milled Rice output quantity is null, and the current graph does not provide a complete source-native Rice-to-Milled-Rice production chain for this benchmark.
3. Deep Rock Spring Water has no matching source-native production row in the current resource catalogue. The 72-unit requirement is known from the Malt Sugar input edge, but well cycle time/output per workload is not represented here.
4. The canonical Well specification records Faithful ×1.2 and one worker slot per Well, but not a complete RV placement-cap schedule or the exact Prismana Lv.4 workload equation needed to validate 3.75 Wells.
5. OPIEST's 10.53 Farmland / 8 Woodland utilization cannot be reproduced from the currently captured canonical rows. The direct Cranberry record alone implies 84 / 7 = 12 Cranberry harvest outputs/plots for a single 40-minute harvest window if each plot produces 7; the calculator may be applying additional yields, Quick variants or a different plot accounting convention. No matching Quick Cranberry formula is currently present in the canonical source catalogue.
6. The current Farmland cap schedule omits RV20 and RV21. OPIEST reports 40 plots at RV20; the missing canonical entries must remain unresolved until an authoritative source is mapped.

## 5. Benchmark disposition

**Do not mark the OPIEST benchmark as reproduced or validated.** The final sale arithmetic and downstream recipe quantities reconcile, but key upstream production outputs and the Well throughput model are missing. The reported 12-unit result is a useful external target for future regression testing once those source records are complete.

## 6. Next data work

1. Retrieve the original Carousel Mill source rows for Cocoa Powder and Milled Rice, including batch output quantities and full inputs.
2. Locate the source-native Well formula for Deep Rock Spring Water: output quantity, workload, level, unlock, ability requirements and any electric-method variant.
3. Reconcile OPIEST's Farmland and Woodland plot utilization against canonical yield rows and any Quick formula variants.
4. Map authoritative RV20 Farmland and Woodland placement caps before inserting them into the canonical facility specification.
5. Keep worker speed equations explicit and formula-specific; do not reverse-engineer a global multiplier from the single 18m45s benchmark.
