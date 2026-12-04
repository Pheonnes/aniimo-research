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
| Cocoa Powder | Carousel Mill | Cocoa ×6 | 1 item; workload 81; Wind Lv3; 54s nominal batch duration |
| Milled Rice | Carousel Mill | Rice ×18 | 1 item; workload 54; Wind Lv1; 54s nominal batch duration |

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
- Milled Rice: 1 output from 18 Rice; 54 workload, Wind Lv1; 54s nominal Carousel Mill batch duration.
- Cocoa Powder: 1 output from 6 Cocoa; 81 workload, Wind Lv3; 54s nominal Carousel Mill batch duration.
- Deep Rock Spring Water: standard Well output 6; Resource Detector Lv6 variant output 9; workload 2,700 and Water Lv3.
- At Water Lv4, the Well timing source reports 22m30s; applying the source-reported Faithful ×1.2 modifier gives 18m45s. With the Resource Detector output of 9, 72 water units require 8 batches, or 3.75 Well-equivalents in a 40-minute window.
- Malt Sugar, Cocoa Spread and Cranberry Chocolate formula workloads, ability levels, input quantities and sale values are present.
- The final product sale value arithmetic is internally consistent: 12 × 13,480 = 161,760.

### Blocking gaps

1. The normalized dependency graph stores null output_quantity for Carousel Mill formulas, but the source-native Carousel Mill recipe ledger resolves both outputs to 1. This is a graph normalization gap, not a missing source fact.
2. The Well output and timing source records reproduce OPIEST's 3.75-Well figure when using the Resource Detector Lv6 output (9) and Water Lv4 + Faithful ×1.2 timing (18m45s). This is a source-model calculation, not a stopwatch-confirmed in-game result.
3. OPIEST's 10.53 Farmland / 8 Woodland utilization still cannot be reproduced from the captured source rows. Direct Cranberry demand is 84; the source row yields 7 per 40-minute plot cycle, implying 12 Cranberry plot-cycles. Direct Cocoa demand is 72; the source row yields 6 per 40-minute Woodland cycle, implying 12 Cocoa plot-cycles. The tool's lower reported land counts therefore require a different supported yield, plot accounting method, or calculation rule that is not yet documented in the canonical data.
4. The canonical Farmland placement-cap schedule omits RV20 and RV21. OPIEST reports 40 plots at RV20; the missing canonical entries must remain unresolved until an authoritative source is mapped.
5. The exact Prismana Lv4 form/assignment and the point at which the +20% personality modifier is applied should be preserved as explicit assumptions until the source formula or live countdown is independently confirmed.

## 5. Benchmark disposition

**Do not mark the OPIEST benchmark as reproduced or validated.** The final sale arithmetic and downstream recipe quantities reconcile, but the OPIEST land-utilization figures are still unreconciled, and several formula graph fields need to be backfilled from already-captured source ledgers. The reported 12-unit result is a useful external target for future regression testing once those source records are complete.

## 6. Next data work

1. Backfill Carousel Mill output_quantity=1 for Cocoa Powder and Milled Rice in the normalized graph, preserving the source path and nominal batch timing.
2. Add the Well standard and Resource Detector variants plus Water Lv4 timing to the calculation crosswalk used by this benchmark.
3. Reconcile OPIEST's Farmland and Woodland plot utilization against the full raw-resource demand and source-native yield rows; do not assume Quick Cranberry or Quick Cocoa formulas without evidence.
4. Map authoritative RV20 Farmland and Woodland placement caps before inserting them into the canonical facility specification.
5. Keep worker speed equations explicit and formula-specific; do not generalize the single Well timing to unrelated stations.
