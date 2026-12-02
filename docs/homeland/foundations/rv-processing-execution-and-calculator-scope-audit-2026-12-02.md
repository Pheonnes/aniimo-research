# RV Processing Execution Semantics & Calculator Scope Audit — 2026-12-02

**Status:** Cross-source semantics reconciled; live-client validation and logistics remain open  
**Scope:** Woodworking Bench, Chimney Kiln, RV material chains, AniimoPlay recipe index and AniimoHomeland calculator  
**Parents:** HPF-1A Canonical Recipe Catalogue & Dependency Graph; HPF-1B Primary Resource Systems Catalogue & Yield Baselines

## 1. Executive findings

This audit resolves an important interpretation risk in the late RV production model: **workload, staffed elapsed time and Electric-mode batch time are three separate measures**.

AniimoTools' 28 November station pages (marked in-game checked 27 November) explicitly separate them:
- Workload is the recipe's work-unit requirement.
- Staffed elapsed time is workload divided by the worker's ability-level work rate, with personality/food modifiers.
- Electric mode uses the recipe's fixed batch timer divided by the grid supply rate. The page gives 27 seconds at 100% supply and 22.5 seconds at 120%.

AniimoPlay's 29 October recipe index displays the same 27-second batch value alongside 34/41 workload. Its facility index says its source data includes E-mode recipes and their batch time and power draw. Therefore the best-supported interpretation is that AniimoPlay's 27 seconds is the **100%-power Electric-mode timer**, not the staffed worker elapsed time. Do not feed 27 seconds into the staffed-work model.

The four-stage woodworking and ore chains are structurally symmetric: each final top-tier component requires 2,048 units of its raw byproduct/input and 293 processing batches across the four recipe stages. This is a material dependency fact, not a 293-batch real-time estimate; facilities, staffing, power, storage and hauling determine elapsed completion.

## 2. Canonical processing chain

### Woodworking Bench

| Stage | Output per batch | Input per batch | Workload | Required Artisanship | RV unlock |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rough Lumber | 1 | Wood Block ×8 | 34 | 2 | 6 |
| Standard Planks | 1 | Rough Lumber ×8 | 34 | 2 | 10 |
| Laminated Beams | 1 | Standard Planks ×8 | 41 | 3 | 14 |
| Densified Timber Component | 1 | Laminated Beams ×4 | 41 | 3 | 18 |

### Chimney Kiln

| Stage | Output per batch | Input per batch | Workload | Required Fire | RV unlock |
| --- | ---: | ---: | ---: | ---: | ---: |
| Coarse-Sifted Ore | 1 | Mineral Sand ×8 | 34 | 2 | 6 |
| Sintered Ore Brick | 1 | Coarse-Sifted Ore ×8 | 34 | 2 | 10 |
| Refined Ore | 1 | Sintered Ore Brick ×8 | 41 | 3 | 14 |
| Microcrystalline Ore Plate | 1 | Refined Ore ×4 | 41 | 3 | 18 |

### Full expansion for one top-tier output

| Stage | Batches | Input material consumed / intermediate output |
| --- | ---: | --- |
| Stage 1 | 256 | 2,048 raw Wood Blocks or Mineral Sand |
| Stage 2 | 32 | 256 Stage-1 outputs |
| Stage 3 | 4 | 32 Stage-2 outputs |
| Stage 4 | 1 | 4 Stage-3 outputs |
| **Total** | **293** | **2,048 raw units → 1 top-tier output** |

The expansion is the same for Densified Timber Component and Microcrystalline Ore Plate. It assumes no starting intermediate inventory, no bonus output and no recipe variation.

## 3. Workload versus elapsed time

AniimoTools' checked worker-rate tables state:
- For recipes requiring ability Lv2: ability Lv2 = 60 work/min, Lv3 = 180 work/min, Lv4 = 240 work/min.
- For recipes requiring ability Lv3: ability Lv3 = 60 work/min, Lv4 = 180 work/min.
- Energetic at Woodworking Bench and Practical at Chimney Kiln multiply the worker's work rate by 1.2.
- An empty food bowl multiplies work rate by 0.2.
- Active player assistance adds 120 work/min to the Aniimo's rate; it is reflected in the station timer, not in the station's own Work Efficiency.

### Staffed batch times (derived from published rates)

| Workload / requirement | At required level | At next listed level | At Lv4 |
| --- | ---: | ---: | ---: |
| 34 work / Lv2 | 34 s at Lv2 | 11.33 s at Lv3 | 8.5 s at Lv4 |
| 41 work / Lv3 | 41 s at Lv3 | — | 13.67 s at Lv4 |

These are unmodified staffed times. Apply the matching personality multiplier only to staffed work, and record food/meal effects separately. Do not multiply the Electric grid timer by the personality bonus.

### Electric-mode batch times

| Grid supply rate | Fixed batch timer |
| --- | ---: |
| 100% | 27 s |
| 120% | 22.5 s |

Electric mode opens at RV12. Per-facility power draw by level is 15 / 30 / 45 / 60; output storage is 20. Facility placement caps for both stations are 1 at RV6, 2 at RV10, 3 at RV14 and 4 at RV18. The per-level power draw and grid supply percentage are different variables; do not equate 120% supply with 120% station power draw.

## 4. Derived theoretical processing floor for one top-tier item

For one Densified Timber Component or Microcrystalline Ore Plate, with no starting intermediates and one station processing all stages sequentially:

- 288 batches use 34 workload (256 Stage-1 + 32 Stage-2).
- 5 batches use 41 workload (4 Stage-3 + 1 Stage-4).
- At a Lv3 worker across all stages: Lv2-required recipes run at 180 work/min; Lv3-required recipes at 60 work/min. Total active work time = 3,469 seconds = 57m 49s.
- At a Lv4 worker across all stages: Lv2-required recipes run at 240 work/min; Lv3-required recipes at 180 work/min. Total active work time = 2,516.33 seconds ≈ 41m 56s.
- With the matching +20% personality, the Lv4-worker theoretical active time becomes ≈ 34m 57s.

These are calculated station-active work totals only. They do not include the 2,048 raw-resource production time, input starvation, recipe switching, storage saturation (20 output units), hauling, power interruptions, worker feeding, facility construction, multiple concurrent jobs or queue management. They are not player ETAs. Electric-mode time is a separate execution alternative and should be modeled with power allocation and input/output logistics, not added to staffed worker time.

## 5. Source scope: AniimoPlay and AniimoHomeland calculator

### AniimoPlay recipe index

The current public index states:
- 264 Homeland recipe rows, updated 29 October 2026.
- 256 of 264 rows match the game's data files, build 1.1.3846247; it then says “the other 6” note the game's value.
- This wording accounts for 262 rows (256 + 6), leaving **2 rows unexplained by the published summary sentence**. This is a source-metadata arithmetic ambiguity; do not guess which rows are omitted or infer they are invalid.
- The source says its recipe table is checked row-by-row against build 1.1.3846247 data files, and that 46 recipes added in Season 1 Part 2 are taken from those files alone.
- Its recipe page shows Woodworking Bench and Chimney Kiln as four recipe stages each; the four formulas and inputs/workloads align with AniimoTools.
- The index includes both normal and seasonal rows; it identifies Magical Wonder Night rows as season recipes running 29 October–10 December 2026, and Harvest Moon rows as the first season, ended 28 October 2026.

### AniimoHomeland calculator

Its public material planner states:
- 208 source outputs are available.
- 202 source recipes can be calculated; six upstream unverified rows remain searchable but are blocked from numeric calculation.
- The six blocked rows originate from Aniimax's upstream unverified.csv.
- It subtracts finished stock, rounds remaining output up to whole batches, expands ingredients through the single recipe listed for each item, deducts ingredient stock once, and exposes unexpanded inputs when no production route is known.
- It does not calculate full-chain speed or profit and is not a live game feed. It explicitly does not include from-planting time; limited processing-stage estimates are only available for supported cases.
- Its saved-worker comparison is a coverage cross-check, not simultaneous worker assignment, a full headcount minimum proof, or confirmation that a complete RV upgrade is ready.

The 208 output / 202 calculable / 6 unverified scope is not directly comparable to AniimoPlay's 264 recipe-row count or AniimoTools' 468 expanded formula-row count. These are different record units and inclusion rules. Keep them as separate source-native metrics.

## 6. Data-model and audit rules

1. Keep workload, staffed elapsed seconds, Electric base seconds, grid supply rate, power draw, worker level, personality modifier, food modifier, player-assist rate, storage capacity and hauling delay in separate fields.
2. Do not copy AniimoPlay's 27-second batch time into the staffed elapsed-time field. Classify it as E-mode base timer with high confidence from the facility index's E-mode scope and the exact match to AniimoTools' 100%-grid value.
3. Keep AniimoTools' derived staffed times and AniimoPlay's recipe table values side by side; record the interpretation and evidence lineage.
4. Preserve the AniimoPlay 264-row metadata arithmetic gap (2 rows not explained by its summary sentence) until the publisher clarifies or the row-level audit identifies the two records.
5. Keep AniimoHomeland's 208/202/6 counts as output records / calculable recipes / blocked unverified rows; never merge them with facility formula totals.
6. The 293-batch and 2,048-raw-unit expansion is a deterministic dependency calculation; it does not imply 293 sequentially elapsed batches in a real Home.
7. Do not count the 20-unit output storage as throughput. It is a logistics constraint that can interrupt production if uncollected.
8. Keep E-mode's power-supply percentage separate from facility draw and from personality/worker efficiency.

## 7. Sources and provenance

- AniimoTools Woodworking Bench (28 Nov 2026; in-game checked 27 Nov): https://aniimotools.dev/systems/homeland/stations/woodworking-bench/
- AniimoTools Chimney Kiln (28 Nov 2026; in-game checked 27 Nov): https://aniimotools.dev/systems/homeland/stations/chimney-kiln/
- AniimoPlay facility index (updated 31 Oct 2026; states it includes E-mode batch time and power draw): https://aniimoplay.com/homeland/facilities
- AniimoPlay recipe index (updated 29 Oct 2026; build 1.1.3846247): https://aniimoplay.com/homeland/recipes
- AniimoHomeland materials calculator: https://aniimohomeland.com/recipes/
- AniimoLand RV cost source (Planner 3.1.7; checked 31 Oct): https://aniiland.pages.dev/field-library/rv-upgrade-costs

These are independent community-maintained references or calculators, not official developer documentation. AniimoTools labels the station values in-game checked; AniimoPlay states its recipe table is checked against game data files. This pass did not perform a fresh live-client test.

## 8. Milestone impact and next validation

- HPF-1A: source-scope metadata expanded; AniimoPlay's 264-row statement and AniimoHomeland's 208/202/6 counts now have explicit definitions and limitations. Global 468 vs 385 reconciliation remains open.
- HPF-1B Gate C: Mine row-level access and Beskor Farmland visibility blockers remain CLOSED based on the corrected source crosswalks; do not revert them to open merely because the facility-detail URL is inaccessible.
- HPF-1B Gate D: woodworking/ore stage edges and raw expansion factors are confirmed across sources; full canonical item IDs and all 23-station edges remain open.
- HPF-1B Gate E: staffed/E-mode semantics are now separated; live-client timer, power, storage/hauling and full-cycle validation remain open.
- Overall foundation remains 85% qualitative and unchanged.

Last updated: 2026-12-02.


## Row-level enumeration of Aniimax's six upstream-unverified outputs — 2026-12-02

The six rows are now enumerated directly from Aniimax commit 25857d170881c1792b32c6d9cded298c1d883345:
- Nimbus Bed: Wool (yield 4, workload 2,250, facility Lv1); Quick Wool (yield 6, workload 2,700, facility Lv2, Resource Detector 5); Petals (yield 6, workload 2,700, facility Lv3).
- Starfall Hammock: Star (yield 2, workload 2,700, facility Lv1, Cool environment).
- Floral Windmill: Scales (yield 8, workload 2,700, facility Lv1, Adequate environment); Quick Scales (yield 12, workload 2,700, facility Lv1, Resource Detector 8, Adequate environment).

Upstream data/unverified.csv names exactly these six. Its README states these three facility families' recipes have not been checked in game. Keep all fields provisional and blocked from numeric planning; do not infer missing inputs or treat the CSV values as client-verified.

Detailed register: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/aniimax-six-unverified-output-row-register-2026-12-02.md


## RV20→21 / RV21→22 Microcrystalline Ore Plate cost conflict — 2026-12-02

A fresh cross-source audit found a major cost disagreement. AniimoTools (28 Nov), aniimo.th.gl, MOANIIMO and Metabot list RV20→21 = 460 plates and RV21→22 = 1,320 plates. AniimoPlay/AniimoGuide list 3,720 and 10,580; Aniiland lists 3,720 and 10,500. AniimoPlay/AniimoGuide are treated as one related lineage, not two independent confirmations. Source dates/builds and exact counts are recorded in [the RV21/RV22 cost conflict report](rv21-rv22-microcrystalline-ore-plate-cost-conflict-2026-12-02.md).

The prior wording that 3,720 / 10,500 were corrected/current settled values is withdrawn. The disputed two-upgrade total is 1,780 plates in the lower-cost cluster, 14,300 in the AniimoPlay/AniimoGuide cluster, or 14,220 in Aniiland. With the 2,048 raw Mineral Sand expansion per plate, the corresponding raw ore scenarios are 3,645,440 / 29,286,400 / 29,122,560. These are derived theoretical material totals, not player ETAs. Keep the conflict open and require current in-client RV20→21 and RV21→22 upgrade-screen captures before selecting one value.

Overall foundation remains 85% qualitative; this reopened a previously overconfident conclusion and does not justify an increase.
