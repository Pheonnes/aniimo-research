# Aniimax Six Unverified Homeland Output Register — 2026-12-02

**Status:** Source rows enumerated; all six remain UNVERIFIED and excluded from numeric planning  
**Source snapshot:** Aniimax commit 25857d170881c1792b32c6d9cded298c1d883345  
**Downstream reference:** AniimoHomeland calculator reports 208 outputs, 202 calculable, six blocked upstream-unverified rows.

## 1. Finding

AniimoHomeland's Data Sources page identifies its recipe CSVs as coming from Aniimax commit `25857d170881c1792b32c6d9cded298c1d883345`. The upstream repository's `data/unverified.csv` lists exactly six output names across three facility families. The matching facility CSVs expose the source-native workload, yield, sale value and selected gate fields.

The six rows are:
- Nimbus Bed: Wool, Quick Wool, Petals.
- Starfall Hammock: Star.
- Floral Windmill: Scales, Quick Scales.

The repository README states that these three facility families' recipes have not yet been checked in game. AniimoHomeland therefore keeps them searchable but blocks numeric quantity planning. This is a correct evidence-control decision; the values below are upstream source assertions, not confirmed current-game facts.

## 2. Source-native row register

| Facility | Output | Sell value / item | Workload | Yield / batch | Facility level | Module gate | Environment | Status |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| Nimbus Bed | Wool | 140 | 2,250 | 4 | 1 | — | — | UNVERIFIED |
| Nimbus Bed | Quick Wool | 140 | 2,700 | 6 | 2 | Resource Detector 5 | — | UNVERIFIED |
| Nimbus Bed | Petals | 230 | 2,700 | 6 | 3 | — | — | UNVERIFIED |
| Starfall Hammock | Star | 390 | 2,700 | 2 | 1 | — | Cool | UNVERIFIED |
| Floral Windmill | Scales | 210 | 2,700 | 8 | 1 | — | Adequate | UNVERIFIED |
| Floral Windmill | Quick Scales | 210 | 2,700 | 12 | 1 | Resource Detector 8 | Adequate | UNVERIFIED |

The upstream CSVs do not provide a separate ingredient input for these raw-output rows. Do not invent one. Preserve blank fields as “not stated,” not zero.

## 3. Exact upstream provenance

Pinned upstream snapshot:
- Repository: https://github.com/ae-bii/aniimax
- Commit: https://github.com/ae-bii/aniimax/commit/25857d170881c1792b32c6d9cded298c1d883345
- Unverified list: https://github.com/ae-bii/aniimax/blob/25857d170881c1792b32c6d9cded298c1d883345/data/unverified.csv
- Nimbus Bed CSV: https://github.com/ae-bii/aniimax/blob/25857d170881c1792b32c6d9cded298c1d883345/data/nimbus_bed.csv
- Starfall Hammock CSV: https://github.com/ae-bii/aniimax/blob/25857d170881c1792b32c6d9cded298c1d883345/data/starfall_hammock.csv
- Floral Windmill CSV: https://github.com/ae-bii/aniimax/blob/25857d170881c1792b32c6d9cded298c1d883345/data/floral_windmill.csv
- AniimoHomeland source/method page: https://aniimohomeland.com/data-sources/

AniimoHomeland states that its recipe CSVs originate from the pinned Aniimax snapshot, and that Aniimax marks six recipes as unverified. The source README says Nimbus Bed, Starfall Hammock and Floral Windmill are the three facility families whose recipes have not been checked in game. The upstream project is MIT-licensed, as stated in its README.

## 4. Interpretation and safeguards

1. Keep these six as source-native provisional records with explicit UNVERIFIED status.
2. Do not use their yields, workloads, sale values, environment or module gates as current-game truth until in-game checked.
3. Do not promote them to the same evidence class as AniimoTools' station pages marked “In the game · checked 27 Nov 2026.”
4. AniimoHomeland's 208/202/6 counts now reconcile as 208 output entries = 202 quantity-plannable rows + six blocked upstream-unverified rows.
5. The six are not “missing from the game” and are not confirmed unavailable; they are unverified in the upstream dataset.
6. The three facility families may have additional current-game changes after the pinned snapshot; current-client validation remains necessary.

## 5. Milestone impact

- HPF-1A: the six upstream-unverified rows are now named and source-native fields captured; their current-game validation remains open.
- HPF-1B: these are not Farmland/Woodland/Mine/Well rows and do not alter the 2/5 gate score.
- The 208-output calculator count is now explicitly reconciled without merging it with AniimoPlay's 264 recipe rows or AniimoTools' 468 method rows.
- Overall foundation remains 85% qualitative and unchanged.

Last updated: 2026-12-02.
