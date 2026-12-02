# HPF-1 Source Reconciliation & First Dependency Cluster — 2026-12-02

Last updated: 2026-12-02
Status: ACTIVE — first source reconciliation and sampled formula cluster; not full-catalogue completion.

**Current checkpoint (2026-12-02):** Blazing Stove, Bouncy Brew Keg, Pickling Jar, Jukebox Dryer, Joy Wheel Loom, Tidewhisper Sandcastle, Carousel Mill and Crafting Table station matching account for 52 of the 83 method-row difference; 31 remain unresolved. Phonolfactory's Level7 capture ambiguity remains uncounted. Phonolfactory's Level7 capture ambiguity remains uncounted. Phonolfactory's three Level 7 rows remain a capture ambiguity and are not counted. This does not close any HPF-1A exit gate.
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


## Source inventory expansion and count-scope correction — 2026-12-02

A fresh source pass found additional catalogue definitions and corrected the earlier interpretation of the 468/385 comparison. Keep all totals source-native; none is a deduplicated unique-formula denominator.

| Source | Current published scope | Capture/build detail | Interpretation |
| --- | ---: | --- | --- |
| AniimoTools Home Recipes | 468 recipe rows; 23 production stations | Page updated 20 Nov 2026; checked 2 Dec | Recipe-row baseline A. Separately, its Home Stations page (28 Nov; in-game checked 27 Nov) says 27 stations take Aniimo. Its crops/facilities index describes 29 total facilities. These are three different structural counts, not a contradiction. |
| Aniimo Camp Home Recipes | 385 rows; 23 stations | Checked 2 Dec 2026 | Recipe-row baseline B; 83 fewer rows than AniimoTools. |
| Aniimo.gg Production Recipes | 615 shown | Current page crawl; no explicit build/capture definition visible | Separate source C. The page groups records by facility and includes repeated output names/variants; do not assume 615 unique canonical formulas. |
| AniimoPlay facility index | 29 total facilities; 23 recipe-producing facilities | Game-data build 1.1.3846247; checked 31 Oct 2026 | The 23 listed recipe-facility counts sum to 262 (derived arithmetic). Six remaining facilities are auxiliary/Aniimo facilities without recipe counts. |
| Metabot | 263 facility recipes + 39 hand-crafting recipes | Described as retail data | Close to AniimoPlay's derived 262 facility rows, but one-row difference remains unresolved; 39 hand-crafting is a separate scope. |
| AniimoVerse Homeland database | Headline 783; explanatory text 640 | Checked 2 Dec 2026 | Internal source conflict; retain both, neither is a verified total. |
| AniimoFR | 240 entries | Prior source snapshot | Scope still needs row-level comparison. |
| AniimoHomeland calculator | 208 source outputs | Current page description; six upstream rows flagged unverified | Output catalogue, not equivalent to recipe rows. |
| Wikily | 201 entries | Prior source snapshot | Different inclusion rules; row comparison pending. |

### Structural-count correction

AniimoTools' 468 recipe rows are explicitly described as covering 23 production stations. Its separate stations index says 27 stations of the Home take Aniimo, while the facility index describes 29 facility families overall. Aniimo Camp's 23-station count is therefore most safely read as its recipe-producing station groups, not as the complete count of every facility/work station in the Home. Do not compare these three numbers as if they measured the same thing.

AniimoPlay's published 29-facility index lists 23 facilities with recipe counts. Summing those listed counts gives 262. Metabot independently states 263 facility recipe rows. This is a useful near-match for a narrower facility-recipe scope, but the one-row difference and build-date gap need row-level reconciliation before treating them as equivalent.

### Category-counter comparison remains source-specific

- AniimoTools: 24 Quick, 14 family-only, 31 environment-affected (9 light, 12 warm, 10 cool), 42 timed crop rows, 34 worked rows accelerated by Energizing Work Meal.
- Aniimo Camp: 11 species-only, 25 environment rows, 38 timed crop rows, 25 meal-accelerated worked rows.
- These counters may overlap within a source and are not additive. The differences are not explained by the total-row gap.

### Aniimo.gg sample observations

The current Aniimo.gg recipe page displays 615 records and facility-grouped counts including Crafting Table 33, Blazing Stove 20, Farmland 16, Simmering Pot 15, Claw Game Cooker 14, Carousel Mill 14, Bouncy Brew Keg 13, Pickling Jar 12, Jukebox Dryer 12, Woodland 11, and a second Farmland group 10. It displays repeated output names in some groups (for example Potato/Wheat and Bamboo/Lemon entries at different listed times). This confirms that output-name deduplication alone is unsafe; facility, tier, input signature, timer/workload and unlock state must remain part of the row key. The page's 615 counter is retained as a separate source count, not accepted as a canonical formula total.

### Source-attribution correction

A prior note described an earlier 615 count as an AniimoVerse navigation snapshot. The newly retrieved current 615 page is Aniimo.gg (Beskor), while AniimoVerse's current Homeland page independently exposes 783 in its headline and 640 in its explanatory text. Until the earlier 615 capture can be re-opened and attributed unambiguously, record it as an unverified historical attribution rather than using it as an AniimoVerse baseline.

### Revised reconciliation tasks

| ID | Priority | Task | Required evidence |
| --- | --- | --- | --- |
| HPF-SRC-007 | P0 | Compare AniimoPlay 262 derived facility rows with Metabot 263 facility rows | Stable row lists; explain one-row difference |
| HPF-SRC-008 | P0 | Acquire Aniimo.gg 615 underlying row list | Export or stable per-row IDs; classify repeated outputs, tiers and variants |
| HPF-SRC-009 | P1 | Reconcile AniimoTools 23 production / 27 Aniimo-work stations / 29 facilities | Facility taxonomy crosswalk; identify which six non-recipe facility groups are excluded from recipe counts |
| HPF-SRC-010 | P1 | Correct historical 615 source attribution | Recover the exact prior source URL/snapshot or retain attribution as unknown |

### Updated evidence register

- AniimoTools recipe rows: https://aniimotools.dev/systems/recipes/
- AniimoTools Home Stations: https://aniimotools.dev/systems/homeland/stations/
- AniimoTools Crops & Facilities: https://aniimotools.dev/systems/homeland/crops-and-facilities/
- Aniimo Camp Home Recipes: https://aniimocamp.com/library/system-recipes/
- Aniimo.gg Production Recipes: https://www.aniimo.gg/homeland/recipes/
- AniimoPlay facilities (build 1.1.3846247, checked 31 Oct): https://aniimoplay.com/homeland/facilities
- Metabot Homeland facilities: https://metabot.gg/en/aniimo/homeland/facilities
- AniimoVerse Homeland: https://www.aniimoverse.com/homeland

### Current accounting

- Public source definitions catalogued in this comparison: 9.
- Distinct current recipe-row counters captured: 468, 385, 615, 262 (derived AniimoPlay facility sum), 263 facility + 39 hand-crafting, 783/640, 240, 208 and 201.
- Exact row-level reconciliation: not complete.
- Formal ingestion remains 0/468 AniimoTools and 0/385 Aniimo Camp validated rows; no claim of full ingestion is made for the other sources.
- Sample dependency rows remain 26; direct processing-uplift examples remain 5.
- Complete unique formula denominator: unknown.
- HPF-1 remains ACTIVE.

Last updated: 2026-12-02.


## Farmland row-level reconciliation — 2026-12-02

The 262-versus-263 facility-row difference is now localized to three named Farmland rows.

| Farmland source | Published count | Captain Spud | Moondew Radish | Waxing Moon Pepper |
| --- | ---: | --- | --- | --- |
| AniimoTools | 23 | No | No | No |
| AniimoPlay | 25 | No | Yes | Yes |
| Metabot | 26 | Yes | Yes | Yes |

Metabot lists 26 recipes across eight levels and includes all three rows. AniimoPlay lists 25 and includes Moondew Radish and Waxing Moon Pepper as seasonal, but omits Captain Spud. AniimoTools' maximum-level Farmland table lists 23 and omits all three.

- Metabot 26 vs AniimoPlay 25: one-row difference is Captain Spud (collaboration-gated).
- Metabot 26 vs AniimoTools 23: three-row difference is Captain Spud plus Moondew Radish and Waxing Moon Pepper (Harvest Moon seasonal).
- AniimoPlay 25 vs AniimoTools 23: two-row difference is Moondew Radish and Waxing Moon Pepper.
- The 262 vs 263 total difference is therefore fully localized to Captain Spud in the published Farmland counts.
- This resolves published count arithmetic, not current in-client availability. Keep all three rows in the canonical catalogue with collaboration, seasonal and availability-status fields; do not silently count them as evergreen.

HPF-SRC-007 (AniimoPlay 262 vs Metabot 263 facility rows): RESOLVED at count level. HPF-SRC-009 (23 production / 27 Aniimo-work stations / 29 facilities): OPEN. HPF-SRC-008 (Aniimo.gg 615 row acquisition) and HPF-SRC-010 (historical 615 attribution): OPEN.

Sources:
- Metabot Farmland: https://metabot.gg/en/aniimo/homeland/facilities/farmland
- AniimoPlay Farmland: https://aniimoplay.com/homeland/facilities/farmland
- AniimoTools Crops & Facilities: https://aniimotools.dev/systems/homeland/crops-and-facilities/

Last updated: 2026-12-02.


## HPF-1A launch — current source-scope research — 2026-12-02

New milestone: **HPF-1A — Canonical Recipe Catalogue & Dependency Graph**. This is an execution milestone under HPF-1, not a replacement for the full Aniimo research goal. It requires complete accessible source manifests, row-level reconciliation, canonical item/formula records, dependency edges, unlock/variant crosswalks, timing metadata and three-store read-back verification.

Current public-source recheck:
- AniimoTools still publishes 468 rows across 23 production stations, updated 20 Nov 2026. Its page shows 24 Quick rows, 14 family-only rows and 31 climate-dependent rows, and exposes an Electric-mode view with station sections showing Electric alternatives.
- Aniimo Camp currently publishes 385 of 385 rows across 23 stations. It displays Electric alternatives too and reports 38 timed crop rows, 25 meal-accelerated worked rows, 11 species-specific rows and 25 environment-dependent rows.
- Both sites' Electric-mode rows mean the 83-row headline gap cannot be assumed to be entirely Electric variants. The difference may reflect different row inclusion, variants, update snapshots or category definitions. Exact station-by-station matching remains mandatory.
- Aniimo Camp's current Farmland list includes Captain Spud (limited-window collaboration, Sweet Potato seed, 13 min), Moondew Radish and Waxing Moon Pepper (seasonal, 40 min each), alongside evergreen crops. This is a current source-list observation, not live-client confirmation.
- Aniimo.gg/Beskor displays 615 production records, grouped by facility; the row export/build definition remains to be captured.
- AniimoPlay's 29-facility index and Metabot's 263 facility recipes + 39 hand-crafting remain separate source scopes. The 262/263 facility count difference is already localized to Captain Spud in Farmland.

Do not report the 83-row gap as resolved. The current test is: compare the station-level native rows, count normal and Electric methods separately, then classify every unmatched row. Preserve all source totals until the crosswalk proves the relationship.

Sources:
- AniimoTools: https://aniimotools.dev/systems/recipes/
- Aniimo Camp: https://aniimocamp.com/library/system-recipes/
- Aniimo.gg/Beskor: https://aniimo.gg/homeland/recipes/
- AniimoPlay: https://aniimoplay.com/homeland/facilities
- Metabot: https://metabot.gg/en/aniimo/homeland/facilities

HPF-1A milestone: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/hpf-1a-canonical-recipe-catalogue-dependency-graph-milestone.md

Last updated: 2026-12-02.


## Farmland source-count correction — current AniimoTools row list — 2026-12-02

A fresh line-level read of the current AniimoTools recipe table corrects the earlier 23-row Farmland statement. The live page currently labels Farmland **25** and lists 25 rows. Its 25-row list includes Moondew Radish and Waxing Moon Pepper (both marked ended 28 October 2026), but does not list Captain Spud. It includes additional seasonal Formula rows Magic Pumpkin and Memory Lanternfruit. The prior 23 count is stale and must not be used as the current AniimoTools Farmland count.

The current AniimoPlay facility index also lists Farmland at 25 recipes and does not list Captain Spud in its 25-row Farmland facility data; Metabot lists 26 and includes Captain Spud alongside Moondew Radish and Waxing Moon Pepper. Therefore the previously localized 262/263 AniimoPlay/Metabot total difference remains Captain Spud at count level. Aniimo Camp's current recipe page includes Captain Spud, Moondew Radish and Waxing Moon Pepper in its Farmland list; its full station-level row count and exact set should be captured separately rather than assumed identical to AniimoPlay or AniimoTools.

Current source-specific Farmland observations:
- AniimoTools: 25 rows; Moondew Radish and Waxing Moon Pepper included; Captain Spud absent; Magic Pumpkin and Memory Lanternfruit appear as limited-window seasonal Formula rows.
- AniimoPlay: 25 rows; Moondew Radish and Waxing Moon Pepper included; Captain Spud absent in its listed set.
- Metabot: 26 rows; Captain Spud, Moondew Radish and Waxing Moon Pepper included.
- Aniimo Camp: current page includes Captain Spud plus the two Harvest Moon crops; complete row set to be transcribed.

This correction also reinforces the HPF-1A rule: never carry forward an old station count when the current source table exposes a newer row list. Preserve source snapshot dates and compare exact row identities.

Evidence:
- AniimoTools Farmland count and rows (current page updated 20 Nov 2026): https://aniimotools.dev/systems/recipes/
- AniimoPlay facility index: https://aniimoplay.com/homeland/facilities
- Metabot Farmland: https://metabot.gg/en/aniimo/homeland/facilities/farmland
- Aniimo Camp recipes: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.


## HPF-1 source-reconciliation checkpoint: Blazing Stove — 2026-12-02

This is the first fully enumerated station-level localization of the 468-vs-385 source method-row difference.

| Source | Blazing Stove identities / rows | Interpretation |
|---|---:|---|
| AniimoTools facility detail | 21 active formulas | Current facility count; includes 2 Magical Wonder Night limited-window formulas and the 3 RV22/Lv6 formulas |
| AniimoTools Home Recipes index | 46 method rows | 23 identities × Normal/Electric; 21 active + 2 archived Harvest Moon identities |
| AniimoPlay facility detail / recipe index | 23 recipe identities | 21 current + 2 archived Harvest Moon; six facility levels, RV22/Lv6, power 15→90 |
| Aniiland Planner 3.1.7 | 23 recipe identities | 21 current + 2 archived Harvest Moon; 2 Magical Night formulas |
| AniimoCamp Home Recipes | 18 identities / 36 method rows | 16 current + 2 archived; Normal and Electric are separate method rows |

### Five current formulas missing from the AniimoCamp station section

1. Honey-Glazed Pumpkin Cup — Lv2, Magical Wonder Night seasonal Formula Notes.
2. Magic Pumpkin Cake — Lv2, Magical Wonder Night seasonal Formula Notes.
3. Cranberry Soft Cake — Lv6, RV22.
4. Orange Flower Rice Drink — Lv6, RV22, premium Formula Notes.
5. Shredded Coconut Cake — Lv6, RV22.

Each missing identity has both Normal and Electric execution rows in the source-native method tables. Therefore the five omitted identities account for **10 of the 83 method-row gap** between AniimoTools (468) and AniimoCamp (385). The remaining **73 method rows** are not yet localized and require station-by-station reconciliation.

### Independent corroboration of incomplete AniimoCamp tier data

AniimoCamp's Blazing Stove section lists Electric draw from 15 at Lv1 up to 75 at its top tier. AniimoTools and AniimoPlay list six levels, RV22/Lv6, and draw rising to 90. The missing three Lv6 formulas and the 75-vs-90 power ceiling are consistent with an incomplete/older Blazing Stove data slice in AniimoCamp; do not use its 18-identity count as the complete current formula catalogue.

### Source-native row semantics

Do not compare 468 and 385 as unique formula counts. Both pages count Normal and Electric execution variants separately. Compare identities after collapsing execution method, while preserving the two source-native method rows in the raw manifest. Current formula count remains 21; archived Harvest Moon identities remain separate historical rows.

Sources:
- AniimoTools recipe index: https://aniimotools.dev/systems/recipes/
- AniimoTools Blazing Stove: https://aniimotools.dev/systems/homeland/stations/blazing-stove/
- AniimoPlay Blazing Stove: https://aniimoplay.com/homeland/facilities/blazing-stove
- AniimoPlay recipe index: https://aniimoplay.com/homeland/recipes
- Aniiland cooking recipes, Planner 3.1.7: https://aniiland.pages.dev/field-library/recipes-cooking
- AniimoCamp Home Recipes: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.


## Bouncy Brew Keg — station-level source-native row reconciliation — 2026-12-02

| Source | Current identities / rows | Interpretation |
|---|---:|---|
| AniimoTools Bouncy Brew Keg | 20 recipe identities / 40 method rows | Six facility levels through RV22; Normal and Electric methods |
| AniimoPlay Bouncy Brew Keg | 20 recipe identities | Independent build 1.1.3846247 snapshot; same six-level ladder and 20 identities |
| AniimoCamp Home Recipes | 17 identities visible / 34 method rows | Captured section ends after Level 5; Normal and Electric alternatives are separate rows |

### Three Level 6 / RV22 identities absent from the captured AniimoCamp section

1. **Cocoa Sweet Cone** — Sweet Cone ×2 + Cocoa Spread ×1; Level 6, RV22.
2. **Red Sorghum Rice Drink** — Sorghum Fermented Mash ×1; Level 6, RV22.
3. **Sugar Core Sweet Cone** — Sweet Cone ×2 + Agave Syrup ×1; Level 6, RV22.

Each identity has Normal and Electric execution rows in AniimoTools/AniimoPlay. The three omitted identities therefore account for **6 method rows** in the source comparison. AniimoCamp's Blazing Stove and Bouncy Brew Keg sections both stop at a listed top power of 75, while AniimoTools/AniimoPlay show the Level 6 top power of 90; this is consistent with missing RV22-tier data in the captured AniimoCamp view.

This is classified as a bounded source-capture coverage gap, not proof that AniimoCamp's underlying dataset intentionally excludes the recipes. The visible page may be stale, filtered or incompletely rendered; retain the limitation until a refreshed full capture confirms the rows.

Sources:
- AniimoTools Bouncy Brew Keg, checked in-game 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/bouncy-brew-keg/
- AniimoPlay Bouncy Brew Keg, build 1.1.3846247, checked 31 Oct 2026: https://aniimoplay.com/homeland/facilities/bouncy-brew-keg
- AniimoCamp Home Recipes, captured 2 Dec 2026: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.


## Phonolfactory Table — station-level source-native row reconciliation — 2026-12-02

| Source | Recipe identities / method rows | Interpretation |
|---|---:|---|
| AniimoTools facility detail | 16 current recipes | Seven levels through RV22/Lv7; power 15→105 |
| AniimoPlay facility detail | 16 current recipes | Independent build 1.1.3846247 snapshot corroborates the 16 named recipes and RV22 tier |
| AniimoCamp Home Recipes | 13 visible identities / 26 method rows | Captured section ends at Level 6; Normal and Electric variants are separate rows; top power 90 |

### Three RV22 / Level 7 identities absent from the captured AniimoCamp section

1. **Coconut Milk Lotion** — Coconut Milk ×1 + Aromathyst ×8.
2. **Gold Dust Sachet** — Dried Flowers ×1 + Gold Dust ×1.
3. **Orange Flower Skin Balm** — Dried Orange Flower ×1 + Aromathyst ×8 + Snowmelt Cold Spring ×6.

The three missing identities each have Normal and Electric execution rows in AniimoTools/AniimoPlay, accounting for **6 method rows**. AniimoCamp's captured section stops after Premium Mixed Perfume at Level 6 and reports top Electric power 90; AniimoTools/AniimoPlay include the seventh RV22 level and top power 105. This is consistent with incomplete RV22-tier capture in AniimoCamp, not proof that the underlying dataset intentionally excludes these recipes.

Combined method-row gap localization:
- Blazing Stove: 10 rows.
- Bouncy Brew Keg: 6 rows.
- Phonolfactory Table: 6 rows.
- **Total localized: 22 of 83; 61 remain unresolved** across other stations.

Sources:
- AniimoTools Phonolfactory Table, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/phonolfactory-table/
- AniimoPlay Phonolfactory Table, build 1.1.3846247: https://aniimoplay.com/homeland/facilities/phonolfactory-table
- AniimoCamp Home Recipes, captured 2 Dec 2026: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.


## Carousel Mill — station-level source-native row reconciliation — 2026-12-02

| Source | Recipe identities / method rows | Interpretation |
|---|---:|---|
| AniimoTools facility detail | 14 current recipes / 28 method rows | Seven levels through RV21/Lv7; Normal and Electric variants |
| AniimoPlay facility detail and recipe index | 14 current recipes | Independent build 1.1.3846247 snapshot; seven levels, top power105 |
| AniimoCamp Home Recipes | 10 visible identities / 20 method rows | Captured section ends after Coconut Milk at Level6; top power90 |

### Four current formulas absent from the captured AniimoCamp section

1. **Pearl Powder** — Pearl ×2; Level6.
2. **Bright Silver Powder** — Silver Ore ×2; Level7 / RV21.
3. **Gold Dust** — Gold-Speck Cap ×8; Level7 / RV21.
4. **Sorghum Flour** — Sorghum ×10; Level7 / RV21.

All four are present in AniimoTools and AniimoPlay and absent from the accessible AniimoCamp Carousel Mill section. Each has Normal and Electric execution rows, accounting for **8 method rows**. The 10 visible Camp identities agree with the other sources; no Camp-only Carousel Mill identities were found in the captured section. AniimoCamp's top power is 90 versus 105 in AniimoTools/AniimoPlay, consistent with incomplete Level7/RV21 coverage.

This is a bounded source-section coverage gap and contributes 8 to the 468-vs-385 net method-row reconciliation.

Sources:
- AniimoTools Carousel Mill, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/carousel-mill/
- AniimoPlay Carousel Mill, build 1.1.3846247: https://aniimoplay.com/homeland/facilities/carousel-mill
- AniimoPlay recipe index: https://aniimoplay.com/homeland/recipes
- AniimoCamp Home Recipes: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.


## Crafting Table — station-level source-native row reconciliation — 2026-12-02

| Source | Recipe identities / method rows | Interpretation |
|---|---:|---|
| AniimoTools facility detail | 32 current recipes / 64 method rows | Nine levels, RV3→RV22; power 15→135 |
| AniimoPlay facility detail | 33 identities | 32 current + 1 archived Harvest Platter; nine levels, power 15→135 |
| AniimoCamp Home Recipes | 24 visible identities / 48 method rows | 23 current + 1 archived Harvest Platter; captured section ends at Doll (Lv8), top power120 |

### Nine current formulas absent from the captured AniimoCamp section

1. **Magic Pumpkin Lantern** — Lv1, Magical Wonder Night seasonal Formula Notes.
2. **Memory Lantern** — Lv1, Magical Wonder Night seasonal Formula Notes.
3. **Glowfruit Lantern Set** — Lv1, Magical Wonder Night seasonal Formula Notes.
4. **Star Diamond** — Lv8.
5. **Pearl Face Cream** — Lv8.
6. **Quicksilver Springstone** — Lv9 / RV22.
7. **Glitter Powder** — Lv9 / RV22.
8. **Orange Flower Scented Mat** — Lv9 / RV22.
9. **Premium Quicksilver Springstone** — Lv9 / RV22, Crafting Module Lv8.

Each missing identity has Normal and Electric execution rows, accounting for **18 method rows**. The 23 current Camp identities visible in the captured section otherwise match the current list; its one archived Harvest Platter row is preserved as historical. The 120-vs-135 top power ceiling independently corroborates the missing Level9 tier.

This is a bounded source-section coverage gap and contributes 18 to the 468-vs-385 net method-row reconciliation.

Sources:
- AniimoTools Crafting Table, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/crafting-table/
- AniimoPlay Crafting Table, build 1.1.3846247, checked 31 Oct 2026: https://aniimoplay.com/homeland/facilities/crafting-table
- AniimoCamp Home Recipes: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.
