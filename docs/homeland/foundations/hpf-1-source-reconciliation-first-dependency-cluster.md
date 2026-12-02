# HPF-1 Source Reconciliation & First Dependency Cluster — 2026-12-02

Last updated: 2026-12-02
Status: ACTIVE — first source reconciliation and sampled formula cluster; not full-catalogue completion.
Milestone: [HPF-1 Production Intelligence Foundation](hpf-1-production-intelligence-milestone.md)

## 1. Source baseline reconciliation

The previous working assumption treated AniimoTools' 468 displayed rows as the primary recipe denominator. Current comparison shows at least two current public catalogues with different row totals and overlapping-but-not-identical inclusion rules. Keep separate source ledgers until row-level comparison is complete.

| Source | Current displayed scope | Special counts exposed | Treatment |
| --- | ---: | --- | --- |
| AniimoTools Home Recipes | 468 rows / 23 stations; page says updated 20 Nov 2026 | 24 Quick; 14 family-only; 31 environment rows; 42 timed crops; 34 worked recipes | Baseline A; capture exact source rows and date |
| Aniimo Camp Home Recipes | 385 rows / 23 stations | 11 species-only; 25 environment rows; 38 timed crops; 25 worked recipes | Baseline B; capture exact source rows and date checked 2 Dec 2026 |
| AniimoVerse Homeland database | headline 783; explanatory text 640 production formulas | Different homepage counters and text scope | Baseline C; internal discrepancy; do not choose one total |
| Metabot | 263 facility + 39 hand-crafting entries | Different inclusion model | Baseline D |
| AniimoFR | 240 recipe entries | Scope details require row comparison | Baseline E |
| AniimoHomeland calculator | 208 source outputs | Six upstream rows described as unverified | Baseline F |
| Wikily | 201 entries | 29 facilities; work and Electric methods represented | Baseline G |

Counts are source-specific and are not additive. Electric rows may be counted as execution methods in one source and not counted as unique formulas in another. Quick, family-only, climate, season, Premium and note-gated classifications can overlap. Do not use any displayed count as the final unique-formula total until row-level reconciliation is done.

### Material differences requiring resolution

| Attribute | AniimoTools | Aniimo Camp | Difference |
| --- | ---: | ---: | ---: |
| Total rows | 468 | 385 | 83 |
| Quick | 24 | not shown as a global counter in extracted page | Needs row mapping |
| Family/species-only | 14 | 11 | 3 |
| Environment affected | 31 | 25 | 6 |
| Timed crops | 42 | 38 | 4 |
| Worked recipes accelerated by meal | 34 | 25 | 9 |

The 83-row gap cannot be explained by the six-row environment difference alone. Candidate causes to test: different inclusion of Electric execution rows, Premium alternatives, recipe families, seasonal/collaboration entries, newly added rows, hidden/filtered station data and source update timing. These are hypotheses, not established causes.

## 2. Timing model — reconciled source observations

Both sources publish the same base workload conversion tables in the current snapshots checked:

**Processing operations (work/min):**

| Required level | Worker Lv1 | Lv2 | Lv3 | Lv4 |
| --- | ---: | ---: | ---: | ---: |
| Lv1 | 60 | 180 | 240 | 300 |
| Lv2 | 45 | 60 | 180 | 240 |
| Lv3 | 30 | 45 | 60 | 180 |

**Field, Mine, Well, Play and Aniipod operations (work/min):**

| Required level | Worker Lv1 | Lv2 | Lv3 | Lv4 |
| --- | ---: | ---: | ---: | ---: |
| Lv1 | 60 | 90 | 120 | 150 |
| Lv2 | 45 | 75 | 105 | 135 |
| Lv3 | 30 | 60 | 90 | 120 |

Both sources report ×0.2 work rate when the food bowl is empty and +20% speed for matching station personality. Keep these as source-reported modifiers until in-client tests. AniimoTools reports Plant Growth Tonic for 42 timed rows and Energizing Work Meal for 34 worked rows; Aniimo Camp reports 38 and 25 respectively. These are unresolved source-scope differences, not values to average.

Formula:
`staffed elapsed minutes = workload units / effective work units per minute`
Do not apply processing rates to gathering/production operations. Store real-time growth timers separately from work units.

## 3. First dependency cluster — staple crops to processed goods and food inputs

This is a verified-source transcription sample, not the full 385/468 import. The source row is represented exactly where the public page exposes it; absent output quantities are explicitly unknown rather than inferred.

| Stage | Facility | Output | Inputs | Work/timer | Tier | Evidence notes |
| --- | --- | --- | --- | --- | --- | --- |
| Raw crop | Farmland | Wheat ×5 | Wheat Seed ×1 | 4 min real time | T1 | Plant Growth Tonic flag |
| Raw crop | Farmland | Potato ×2 | Potato Seed ×1 | 11 min real time | T2 | Plant Growth Tonic flag |
| Raw crop | Farmland | Rice ×18 | Rice Seed ×1 | 40 min real time | T3 | Plant Growth Tonic flag |
| Raw crop | Farmland | Soybean ×16 | Soybean Seed ×1 | 40 min real time | T3 | Plant Growth Tonic flag |
| Raw crop | Farmland | Cotton ×7 | Cotton Seed ×1 | 40 min real time | T4 | Plant Growth Tonic flag |
| Raw crop | Farmland | Rose ×8 | Rose Seed ×1 | 40 min real time | T4 | Plant Growth Tonic; cold condition shown by AniimoTools/Camp |
| Raw crop | Farmland | Strawberry ×8 | Strawberry Seed ×1 | 40 min real time | T5 | Plant Growth Tonic; cold condition |
| Raw crop | Farmland | Sugarcane ×6 | Sugarcane Seed ×1 | 40 min real time | T5 | Plant Growth Tonic; hot condition |
| Raw crop | Farmland | Ginseng ×3 | Ginseng Seed ×1 | 40 min real time | T6 | Plant Growth Tonic; cold condition |
| Raw crop | Farmland | Grapes ×9 | Grape Seed ×1 | 40 min real time | T6 | Plant Growth Tonic; light enforced |
| Raw crop | Farmland | Premium Wheat ×15 | Wheat Seed ×1 | 40 min real time | T6 | Separate output identity from Wheat |
| Raw crop | Farmland | Agave ×6 | Agave Seed ×1 | 40 min real time | T7 | Plant Growth Tonic; hot condition |
| Raw crop | Farmland | Cranberry ×7 | Cranberry Seed ×1 | 40 min real time | T7 | Plant Growth Tonic; cold condition |
| Processing | Carousel Mill | Wheatmeal | Wheat ×50 | 54 work; Electric 54 sec | T1 | Output quantity not exposed in captured page text |
| Processing | Carousel Mill | Milled Rice | Rice ×18 | 54 work; Electric 54 sec | T2 | Output quantity not exposed in captured page text |
| Processing | Carousel Mill | Tofu | Soybean ×16 | 54 work; Electric 54 sec | T2 | Output quantity not exposed in captured page text |
| Processing | Carousel Mill | Refined Flour | Premium Wheat ×15 | 81 work; Electric 54 sec | T5 | Output quantity not exposed in captured page text |
| Processing | Jukebox Dryer | Potato Chips | Potato ×8 | 54 work; Electric 54 sec | T1 | Separate from crop timer |
| Processing | Jukebox Dryer | Dried Strawberries | Strawberry ×8 | 68 work; Electric 54 sec | T4 | Cold condition on upstream Strawberry |
| Processing | Jukebox Dryer | Dried Ginseng | Ginseng ×3 | 81 work; Electric 54 sec | T5 | Cold condition on upstream Ginseng |
| Processing | Blazing Stove | Creamy Potato Soup | Potato ×15 + Plain Fresh Water ×8 | 135 work; Electric 2 min | T1 | Premium Potato Soup is separate output/formula |
| Processing | Blazing Stove | Premium Potato Soup | Potato ×15 + Plain Fresh Water ×8 | 135 work; Electric 2 min | T1 | Separate named variant, same listed inputs |
| Processing | Blazing Stove | Soy Sauce Fried Rice | Milled Rice ×1 + Soy Sauce ×1 | 203 work; Electric 3 min | T1 | Depends on Mill and Pickling Jar chain |
| Processing | Blazing Stove | Soy Sauce Tofu | Tofu ×1 + Soy Sauce ×1 | 203 work; Electric 3 min | T2 | Depends on Mill and Pickling Jar chain |
| Processing | Blazing Stove | Strawberry Candy | Strawberry ×8 + Malt Sugar ×1 | 324 work; Electric 4 min | T4 | Recipe Note gate |
| Processing | Blazing Stove | Strawberry Cream Puff | Refined Flour ×1 + Strawberry ×16 + Coconut Oil ×1 | 243 work; Electric 3 min | T5 | Three upstream branches |

**Important dependency links established from this sample:**
- Wheat → Wheatmeal; Premium Wheat → Refined Flour.
- Rice → Milled Rice → Soy Sauce Fried Rice.
- Soybean → Tofu → Soy Sauce Tofu.
- Potato → Potato Chips and Potato Soup.
- Strawberry → Dried Strawberries, Strawberry Candy and Strawberry Cream Puff.
- Strawberry Candy additionally consumes Malt Sugar; Cream Puff consumes Refined Flour and Coconut Oil.
- These branches compete for shared crop output. A production planner must allocate stock once across all target products, not independently reserve the same crop for each recipe.

## 4. Electric execution comparison — sample findings

Electric execution is not a second unique formula when input/output identity is unchanged. It is a method row linked to the staffed formula. The following examples show the trade-off between staff-free clock time and high-level worker throughput:

| Formula | Staffed work | Lv1 worker | Lv4 worker | Electric timer |
| --- | ---: | ---: | ---: | ---: |
| Wheatmeal | 54 work | 54 sec | 11 sec | 54 sec |
| Milled Rice | 54 work | 54 sec | 11 sec | 54 sec |
| Tofu | 54 work | 54 sec | 11 sec | 54 sec |
| Refined Flour | 81 work | 81 sec at Lv3 rate | 27 sec | 54 sec |
| Potato Chips | 54 work | 54 sec | 11 sec | 54 sec |
| Strawberry Candy | 324 work | 5 min 24 sec at Lv3 | 1 min 48 sec | 4 min |

The comparison demonstrates why Electric should not be assumed faster. For a high-level eligible worker, staffed time can be substantially shorter; Electric's benefit is freeing the worker for another job. A correct optimizer must compare opportunity cost of the worker against power draw, queueing and shared grid capacity. The source page gives station power ranges but the captured rows here do not include every level-specific draw; do not calculate energy cost yet.

## 5. Data quality and open issues

| ID | Priority | Issue | Evidence state | Next action |
| --- | --- | --- | --- | --- |
| HPF-SRC-001 | P0 | 468 vs 385 total rows | Confirmed source-page counters | Acquire exact row IDs/rows from both pages; classify missing 83 |
| HPF-SRC-002 | P0 | 14 vs 11 species/family-only rows | Confirmed source-page counters | Compare lists; identify three unmatched records |
| HPF-SRC-003 | P0 | 31 vs 25 environment rows | Confirmed source-page counters | Compare lists; check source date/build and enforced vs condition |
| HPF-SRC-004 | P1 | 42 vs 38 timed crop rows | Confirmed source-page counters | Compare crop/timed output list |
| HPF-SRC-005 | P1 | 34 vs 25 worked rows accelerated by meal | Confirmed source-page counters | Compare supported recipe list |
| HPF-SRC-006 | P1 | Recipe output quantity omitted in extracted Mill rows | Page text omission | Inspect station detail or client UI; do not assume ×1 |
| HPF-VAL-001 | P0 | Work rates and modifiers | Public-source agreement, not client-confirmed | Controlled timer tests for processing and gathering classes |
| HPF-VAL-002 | P1 | Electric time vs staffed level 4 | Public-source examples | Test grid draw, queueing, pause conditions and worker availability |

## 6. Source references and capture dates

- AniimoTools Home Recipes, page says updated 20 November 2026; checked 2 December 2026: https://aniimotools.dev/systems/recipes/
- Aniimo Camp Home Recipes, checked 2 December 2026: https://aniimocamp.com/library/system-recipes/
- AniimoVerse Homeland database, checked 2 December 2026: https://www.aniimoverse.com/homeland
- AniimoVerse Homeland guide, checked 2 December 2026: https://www.aniimoverse.com/guides/homeland

Source status: third-party community-maintained databases/guides. Their displayed rows are evidence of what each source currently publishes, not official client verification.

## 7. Progress accounting

- Source baselines identified: 7
- Source baseline schemas/row definitions reconciled: partial; exact row mapping not yet done
- Full AniimoTools rows ingested: 0/468 as a formally validated ledger
- Full Aniimo Camp rows ingested: 0/385 as a formally validated ledger
- Formula examples transcribed in this record: 25
- Complete unique formula total: unknown pending row-level deduplication
- Full dependency graph: not complete
- Live-client checks: pending
- HPF-1 remains ACTIVE.

Do not convert the 25 examples into a 25-row completed-import count; they are a sample subset. Formal ingestion requires stable source-row identifiers and reconciliation evidence.

Last updated: 2026-12-02.


## 8. First-stage direct processing economics — 2026-12-02

Current published Home Coin values support five batch-level raw-to-processed comparisons. These are direct value uplifts, not net profit or Home Coins/hour.

| Chain | Raw inputs | Raw sale-value benchmark | Output | Output sale value | Direct uplift |
| --- | --- | ---: | --- | ---: | ---: |
| Wheat → Wheatmeal | 50 Wheat × 1 | 50 | 1 Wheatmeal | 70 | +20 |
| Rice → Milled Rice | 18 Rice × 10 | 180 | 1 Milled Rice | 240 | +60 |
| Soybean → Tofu | 16 Soybean × 11 | 176 | 1 Tofu | 230 | +54 |
| Premium Wheat → Refined Flour | 15 Premium Wheat × 52 | 780 | 1 Refined Flour | 1,260 | +480 |
| Potato → Potato Chips | 8 Potato × 8 | 64 | 1 Potato Chips | 110 | +46 |

**Formula:** direct processing uplift = processed output sale value − sum(raw input quantities × raw-item sale value). This is the value added by the processing stage before worker opportunity cost, elapsed time, power, facility investment, hauling, storage, and downstream opportunity cost.

| Chain | Uplift as % of raw input value |
| --- | ---: |
| Wheatmeal | 40.0% |
| Milled Rice | 33.3% |
| Tofu | 30.7% |
| Refined Flour | 61.5% |
| Potato Chips | 71.9% |

Do not treat these percentages as profitability rankings. Different chains have different growth timers, crop output per seed, seed prices, worker requirements, work units, Electric timers, downstream demand and byproduct behavior. In particular, raw-item sale value is an opportunity-cost benchmark; seed cost is needed when modelling the full farm cycle, but should not be double-counted when comparing processing against selling the same raw crop.

Source price evidence checked 2 December 2026:
- Wheat: 1 Home Coin each; Wheatmeal: 70 each — Aniimo Pocket: https://www.aniimopocket.com/items/wheat/ and https://www.aniimopocket.com/items/wheatmeal/
- Rice: 10 Home Coins each; Milled Rice: 240 each — Daily Aniimo: https://dailyaniimo.com/homeland/items/rice and https://dailyaniimo.com/homeland/items/milled-rice
- Soybean: 11 Home Coins each; Tofu: 230 each — Aniimo Pocket: https://www.aniimopocket.com/items/soybean/ and https://www.aniimopocket.com/items/tofu/
- Premium Wheat: 52 Home Coins each; Refined Flour: 1,260 each — Daily Aniimo: https://dailyaniimo.com/homeland/items/premium-wheat
- Potato: 8 Home Coins each; Potato Chips: 110 each — Aniimo Pocket: https://www.aniimopocket.com/items/potato/ and GameVault: https://aniimo.gamevault.in/en/items/potato-chips/

These are community-maintained sale-value snapshots, not official live-market feeds. Recheck against the in-game Co-op Store before using them for a final optimization decision.

## 9. Progress accounting — economics sample added
- Direct processing-uplift examples: 5 chains.
- Formula/sample rows in the preceding cluster: 26 (sample only).
- Formal row-level ingestion: still 0/468 AniimoTools and 0/385 Aniimo Camp validated rows.
- Full net Home Coins/hour: not yet calculated; staffing, seed costs, total elapsed cycle, power, hauling and downstream allocation remain incomplete.
- Last updated: 2026-12-02.
