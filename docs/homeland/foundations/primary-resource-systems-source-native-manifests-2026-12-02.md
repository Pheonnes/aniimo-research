Last updated: 2026-12-02 — byproduct and Mine storage reconciliation
Capture date: 2026-12-02
Status: SOURCE-NATIVE FIRST-PASS CAPTURE — four primary resource systems
Scope: AniimoTools and Aniimo Camp visible station rows; no client screenshots required for facts already published in these sources.

## Executive result

The first four resource systems now have source-native row manifests captured from both AniimoTools and Aniimo Camp. Counts below count visible execution rows, so Electric alternatives are separate rows where the source lists them.

| System | AniimoTools | Aniimo Camp | Difference |
| --- | ---: | ---: | ---: |
| Farmland | 25 | 21 | +4 Tools |
| Woodland | 17 | 17 | 0 |
| Mine | 14 | 14 | 0 |
| Well | 20 | 16 | +4 Tools |
| Total | 76 | 68 | +8 Tools |

This is a bounded reconciliation of four systems only. It does not explain the full 468 versus 385 source headline difference (83 rows). The remaining 75-row arithmetic difference is outside this four-system capture and still requires station-by-station comparison; do not assume it is caused only by Electric mode.

The source pages do not expose stable row IDs. Identifiers in this document are local synthetic IDs based on source + station + ordinal. They are not IDs supplied by the websites.

## Source definitions and provenance

- AniimoTools recipe inventory: 468 visible rows across 23 production stations; page exposes 24 Quick rows, 14 family-only rows, 31 climate-dependent rows and a separate Electric-mode view. Captured 2026-12-02: https://aniimotools.dev/systems/recipes/
- Aniimo Camp recipe inventory: 385 visible rows across 23 stations; page separately describes timed crop rows, meal-accelerated worked rows, species-specific rows and environment-dependent rows. Captured 2026-12-02: https://aniimocamp.com/library/system-recipes/
- AniimoPlay facility index: 29 facility families; Farmland 25, Woodland 17, Mine 7, Well 10 recipe entries in the published index snapshot. Updated 31 October 2026: https://aniimoplay.com/homeland/facilities
- Metabot facility index: 23 recipe-producing facilities, 263 facility recipes plus 39 hand-crafting recipes: https://metabot.gg/en/aniimo/homeland/facilities
- Aniimo.gg/Beskor: 615 displayed production records; row-level capture remains outstanding: https://aniimo.gg/homeland/recipes/

Evidence class: community-maintained secondary databases. They are not official developer documentation. The row manifests below are source transcription, not live-client verification.

## Farmland — source-native manifests

AniimoTools: 25 rows. All consume one matching seed. Output quantities and tiers:
| Local ID | Output | Yield | Tier | Timer / status |
| --- | --- | ---: | ---: | --- |
| AT-FAR-001 | Moondew Radish | 8 | 1 | 40 min; Harvest Moon season ended 28 Oct 2026; Recipe Note |
| AT-FAR-002 | Waxing Moon Pepper | 8 | 1 | 40 min; Harvest Moon season ended 28 Oct 2026; Recipe Note |
| AT-FAR-003 | Wheat | 5 | 1 | 4 min |
| AT-FAR-004 | Potato | 2 | 2 | 11 min |
| AT-FAR-005 | Quick Wheat | Quick | 2 | 20 min |
| AT-FAR-006 | Rice | 18 | 3 | 40 min |
| AT-FAR-007 | Soybean | 16 | 3 | 40 min |
| AT-FAR-008 | Cotton | 7 | 4 | 40 min |
| AT-FAR-009 | Quick Potato | Quick | 4 | 40 min |
| AT-FAR-010 | Rose | 8 | 4 | 40 min |
| AT-FAR-011 | Lavender | 7 | 5 | 40 min |
| AT-FAR-012 | Magic Pumpkin | 8 | 5 | 40 min; seasonal Formula Note; source says until 9 Dec 2026 |
| AT-FAR-013 | Memory Lanternfruit | 8 | 5 | 40 min; seasonal Formula Note: Remembrance Lampfruit; source says until 9 Dec 2026 |
| AT-FAR-014 | Strawberry | 8 | 5 | 40 min |
| AT-FAR-015 | Sugarcane | 6 | 5 | 40 min |
| AT-FAR-016 | Ginseng | 3 | 6 | 40 min |
| AT-FAR-017 | Grapes | 9 | 6 | 40 min |
| AT-FAR-018 | Premium Wheat | 15 | 6 | 40 min |
| AT-FAR-019 | Quick Rice | Quick | 6 | 40 min |
| AT-FAR-020 | Agave | 6 | 7 | 40 min |
| AT-FAR-021 | Cranberry | 7 | 7 | 40 min |
| AT-FAR-022 | Quick Strawberry | Quick | 7 | 40 min |
| AT-FAR-023 | Premium Potato | 6 | 8 | 40 min |
| AT-FAR-024 | Quick Agave | Quick | 8 | 40 min |
| AT-FAR-025 | Sorghum | 10 | 8 | 40 min |

Aniimo Camp: 21 rows. The page lists the same common crop rows plus Captain Spud; it does not list Magic Pumpkin, Memory Lanternfruit, Premium Potato, Quick Agave or Sorghum in its current Farmland section.
- AC-FAR-001 Captain Spud ×5; Sweet Potato Seeds ×1; 13 min; limited-window collaboration recipe, Recipe Note: Sweet Potato.
- AC-FAR-002 Moondew Radish ×8; Moondew Radish Seed ×1; 40 min; limited-window season recipe, Recipe Note.
- AC-FAR-003 Waxing Moon Pepper ×8; Waxing Moon Pepper Seed ×1; 40 min; limited-window season recipe, Recipe Note.
- AC-FAR-004 Wheat ×5; Wheat Seed ×1; 4 min.
- AC-FAR-005 Potato ×2; Potato Seed ×1; 11 min.
- AC-FAR-006 Quick Wheat; Wheat Seed ×1; 20 min.
- AC-FAR-007 Rice ×18; Rice Seed ×1; 40 min.
- AC-FAR-008 Soybean ×16; Soybean Seed ×1; 40 min.
- AC-FAR-009 Cotton ×7; Cotton Seed ×1; 40 min.
- AC-FAR-010 Quick Potato; Potato Seed ×1; 40 min.
- AC-FAR-011 Rose ×8; Rose Seed ×1; 40 min.
- AC-FAR-012 Lavender ×7; Lavender Seed ×1; 40 min.
- AC-FAR-013 Strawberry ×8; Strawberry Seed ×1; 40 min.
- AC-FAR-014 Sugarcane ×6; Sugarcane Seed ×1; 40 min.
- AC-FAR-015 Ginseng ×3; Ginseng Seed ×1; 40 min.
- AC-FAR-016 Grapes ×9; Grape Seed ×1; 40 min.
- AC-FAR-017 Premium Wheat ×15; Wheat Seed ×1; 40 min.
- AC-FAR-018 Quick Rice; Rice Seed ×1; 40 min.
- AC-FAR-019 Agave ×6; Agave Seed ×1; 40 min.
- AC-FAR-020 Cranberry ×7; Cranberry Seed ×1; 40 min.
- AC-FAR-021 Quick Strawberry; Strawberry Seed ×1; 40 min.

Farmland reconciliation: 20 output/formula labels are common. AniimoTools-only rows are Magic Pumpkin, Memory Lanternfruit, Premium Potato, Quick Agave and Sorghum (5). Aniimo Camp-only row is Captain Spud (1). Net row-count difference is +4 Tools. These are source-scope differences, not proof that a row is unavailable in the game. AniimoPlay and Metabot exact Farmland row sets still need to be transcribed and compared.

## Woodland — source-native manifests

Both AniimoTools and Aniimo Camp list 17 rows. All consume one matching seed. Timers are real-time crop/tree timers; Willow Wood is the only 11-minute row in this list, the rest are 40 minutes.

| Local ID | Output | Yield | Seed | Tier | Timer |
| --- | --- | ---: | --- | ---: | --- |
| WOOD-001 | Willow Wood | 5 | Willow Seed | 1 | 11 min |
| WOOD-002 | Bamboo | 10 | Emerald Bamboo Seed | 2 | 40 min |
| WOOD-003 | Lemon | 8 | Lemon Tree Seed | 2 | 40 min |
| WOOD-004 | Apple | 8 | Apple Tree Seed | 3 | 40 min |
| WOOD-005 | Cherry Blossom | 7 | Cherry Tree Seed | 3 | 40 min |
| WOOD-006 | Maple Syrup | 9 | Maple Tree Seed | 3 | 40 min |
| WOOD-007 | Quick Bamboo | Quick | Emerald Bamboo Seed | 3 | 40 min |
| WOOD-008 | Chestnut | 7 | Chestnut Tree Seed | 4 | 40 min |
| WOOD-009 | Palm Bark | 6 | Palm Tree Seed | 4 | 40 min |
| WOOD-010 | Quick Lemon | Quick | Lemon Tree Seed | 4 | 40 min |
| WOOD-011 | Walnut | 6 | Walnut Tree Seed | 4 | 40 min |
| WOOD-012 | Coconut | 5 | Coconut Tree Seed | 5 | 40 min |
| WOOD-013 | Natural Rubber | 3 | Rubber Tree Seed | 5 | 40 min |
| WOOD-014 | Quick Maple Syrup | Quick | Maple Tree Seed | 5 | 40 min |
| WOOD-015 | Cocoa | 6 | Cocoa Seed | 6 | 40 min |
| WOOD-016 | Orange Flower | 8 | Bitter Orange Tree Seed | 6 | 40 min |
| WOOD-017 | Quick Coconut | Quick | Coconut Tree Seed | 6 | 40 min |

Aniimo Camp's environment index marks Walnut and Orange Flower as enforced Light requirements; Palm Bark, Coconut and Natural Rubber as Hot; Cocoa as Hot; Quick Coconut as Hot; Apple as an environment-sensitive output; Maple Syrup and Quick Maple Syrup as Cold; Cherry Blossom and Chestnut are listed as environment-dependent. These are environment classifications, not additional row counts. Exact current client enforcement and environmental modifiers require verification.

## Mine — source-native manifests

Both sources list seven material outputs and an Electric alternative for each, 14 execution rows total. No raw input is listed.
| Local ID | Output | Yield | Tier | Staffed work | Staffed time at Lv4 | Electric timer |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| MINE-001 | Rock | 6 | 1 | 900 | 6 min | 15 min |
| MINE-002 | Clay | 10 | 2 | 2250 | 17 min | 30 min |
| MINE-003 | Shell | 6 | 3 | 2250 | 17 min | 30 min |
| MINE-004 | Copper Ore | 5 | 4 | 2700 | 23 min | 30 min |
| MINE-005 | Quartz Ore | 4 | 5 | 2700 | 23 min | 30 min |
| MINE-006 | Gem | 2 | 6 | 2700 | 23 min | 30 min |
| MINE-007 | Silver Ore | 2 | 7 | 2700 | 23 min | 30 min |

Each Electric row repeats the same output and yield. AniimoTools states Electric mode is available from RV12 and draws 30 power at level 1 up to 210 at the top level. A source-text anomaly exists on the Silver Ore Electric row: the page appends the Energizing Work Meal label to the Electric row even though the row gives a fixed 30-minute real-time timer. Keep the anomaly flagged; do not assume the meal affects the Electric timer.

## Well — source-native manifests

AniimoTools lists 10 base formula rows, each with a matching Electric execution row, 20 rows total. Aniimo Camp lists eight base formulas and their Electric alternatives, 16 rows total. The Camp list omits both Snowmelt Cold Spring formulas (normal and Quick), accounting for four execution rows.

| Local ID | Output | Yield | Tier | Staffed work | Staffed time at Lv4 | Electric timer |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| WELL-001 | Well Water (Quick) | quantity not stated | 1 | 1800 | 12 min | 30 min |
| WELL-002 | Well Water | 10 | 1 | 1800 | 12 min | 30 min |
| WELL-003 | Plain Fresh Water | 8 | 2 | 2250 | 17 min | 30 min |
| WELL-004 | Fresh Water (Quick) | quantity not stated | 3 | 2700 | 23 min | 30 min |
| WELL-005 | Deep Rock Spring Water | 6 | 4 | 2700 | 23 min | 30 min |
| WELL-006 | Deep Rock Spring Water (Quick) | quantity not stated | 4 | 2700 | 23 min | 30 min |
| WELL-007 | Natural Mineral Spring | 6 | 5 | 2700 | 23 min | 30 min |
| WELL-008 | Natural Mineral Water (Quick) | quantity not stated | 5 | 2700 | 23 min | 30 min |
| WELL-009 | Snowmelt Cold Spring (Quick) | quantity not stated | 6 | 2700 | 23 min | 30 min |
| WELL-010 | Snowmelt Cold Spring | 6 | 6 | 2700 | 23 min | 30 min |

The two AniimoTools-only Well formula families are Snowmelt Cold Spring and Quick Formula — Snowmelt Cold Spring; each has staffed and Electric execution rows. AniimoTools states Well Electric mode begins at RV12 and draws 30 power at level 1 up to 180 at the top level.

## Timing and staffing model captured from Aniimo Camp

For field, mine, well, play and Aniipod work, the source publishes these work rates (work units/minute), based on required ability level versus Aniimo level:

| Required ability level | Aniimo Lv1 | Lv2 | Lv3 | Lv4 |
| --- | ---: | ---: | ---: | ---: |
| Lv1 | 60 | 90 | 120 | 150 |
| Lv2 | 45 | 75 | 105 | 135 |
| Lv3 | 30 | 60 | 90 | 120 |

For these worked recipes, elapsed staffed time = work units ÷ applicable work rate. Example: Mine Rock is 900 work; an Lv4 worker on an Lv1 requirement clears 150 work/minute, yielding 6 minutes before modifiers. The source says a matching station personality letter works 20% faster. An empty food bowl multiplies work speed by 0.2. Energizing Work Meal speeds worked recipes; Plant Growth Tonic shortens timed crop recipes. The exact tonic/meal duration reduction is not quantified in this manifest.

Do not merge these clocks:
- Crop/tree real-time growth timer.
- Staffed work-unit timer.
- Electric fixed timer.
- Queue/waiting time.
- Preparation, seed/material replenishment, collection and hauling.
- End-to-end cycle time.

## Reconciliation result and remaining uncertainty

- Four-system source capture: 76 AniimoTools execution rows vs 68 Aniimo Camp execution rows.
- Farmland: net +4 AniimoTools, with five Tools-only rows and one Camp-only row.
- Woodland: 17 vs 17; row names, outputs, seeds and tiers align in the accessible lists.
- Mine: 14 vs 14; seven outputs each with staffed and Electric methods align in the accessible lists.
- Well: net +4 AniimoTools; Camp omits the two Snowmelt Cold Spring formulas and their Electric alternatives.
- The four-system net difference is +8 AniimoTools. This does not settle the overall 83-row headline gap; the other stations still require matching.
- AniimoTools' Quick output quantities are not stated in several rows. Preserve “quantity not stated” rather than infer a multiplier.
- The source-native lists do not expose durable row IDs; synthetic IDs above are local keys only.
- No live-client verification has been performed in this pass. The source rows are community database observations, not official claims.

## Next research actions

1. Transcribe AniimoPlay and Metabot Farmland, Woodland, Mine and Well rows and compare to these manifests.
2. Acquire the complete Aniimo.gg/Beskor row set or record a bounded access limitation.
3. Normalize seed and output item identities, including Quick aliases and seasonal/collaboration variants.
4. Link all four systems to their downstream processors and calculate output per plot/placement-hour.
5. Add facility level/RV unlock, placement caps, environmental gates, module gates, byproducts, storage and collection constraints.
6. Validate high-impact timer and yield conflicts in the live client where needed.

## References

- AniimoTools: https://aniimotools.dev/systems/recipes/
- Aniimo Camp: https://aniimocamp.com/library/system-recipes/
- AniimoPlay: https://aniimoplay.com/homeland/facilities
- Metabot: https://metabot.gg/en/aniimo/homeland/facilities
- Aniimo.gg/Beskor: https://aniimo.gg/homeland/recipes/

Last updated: 2026-12-02.

## Cross-source expansion — 2026-12-02

### Source scope and capture results

A second pass expanded the first-pass AniimoTools/Aniimo Camp comparison using AniimoPlay, Metabot, Aniimo.gg/Beskor and Aniiland. Counts below are source-native station entries, not deduplicated canonical formulas.

| System | AniimoTools | Aniimo Camp | AniimoPlay | Metabot | Aniimo.gg/Beskor | Aniiland 3.1.7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Farmland | 25 | 21 | 25 | 26 | 16 visible in Farmland section | 25 |
| Woodland | 17 | 17 | 17 | 17 | 17 visible | 18 |
| Mine | 7 base outputs / 14 execution rows | 7 base outputs / 14 execution rows | 7 (index count; detail page inaccessible) | 7 | 7 | 8 |
| Well | 10 base formulas / 20 execution rows | 8 base formulas / 16 execution rows | 10 | 10 | 10 | 10 |

Important interpretation:
- AniimoTools and Aniimo Camp count separate Electric executions in their source views; canonical formula counts should link those methods to the base formula rather than treat them as unrelated outputs.
- AniimoPlay and Aniiland agree on 25 Farmland entries. Metabot has 26, with Captain Spud present in its Farmland list while AniimoPlay's current 25-row page does not list Captain Spud.
- AniimoPlay and Metabot both show 17 Woodland entries. Aniiland reports 18 because it includes Wood Block as an additional no-input row with no growth time or sale price. Keep Wood Block as an auxiliary/byproduct record until its production mechanism is resolved; do not count it as a planted tree formula.
- AniimoPlay and Metabot both report seven Mine outputs. Aniiland reports eight because it adds Mineral Sand at Mine Lv1, but its row has no time/work, no worker ability and no sale price. It is also used as an input to Coarse-Sifted Ore (8× Mineral Sand). Keep Mineral Sand as a separate unquantified mine-source record, not a fully timed mine job.
- Well has ten source-native formula rows in AniimoPlay, Metabot, Aniimo.gg and Aniiland. Aniimo Camp's current list omits the two Snowmelt Cold Spring variants (normal and Quick); AniimoTools has ten base formulas and separately lists Electric executions.
- Aniimo.gg/Beskor shows 16 entries in its visible Farmland (Level 5) section, 17 Woodland entries across its Level 4/5/6 groups, seven Mine outputs across Level 6 and Level 7, and ten Well entries across Level 1/4/6 groups. Its headline says 615 shown, but that count spans many repeated source/output records and 352 hand-crafting/no-facility entries. The visible Farmland subsection is partial evidence, not proof Beskor has only 16 Farmland formulas.
- AniimoPlay's Mine detail page could not be fetched directly in this pass; its facility index gives the seven-recipe count. Mine row-level values below are cross-checked against Metabot and Aniiland, not claimed as direct AniimoPlay transcription.
- AniimoPlay reports game data build 1.1.3846247 checked 31 Oct 2026. Metabot reports build 1.0.3857679, updated 5 Nov 2026. Aniiland labels its current data Planner 3.1.7, reference table updated 31 Oct 2026. The source builds/dates differ; retrieval recency does not itself establish a newer game-data version.

### Corrected Quick output quantities and timed-row values

The first-pass manifest left several Quick quantities unstated because AniimoTools did not expose them in that row view. AniimoPlay and Aniiland provide the following yields. These values supersede “quantity not stated” for the named variants, while preserving the original source-specific omission in the AniimoTools raw capture.

| System | Quick formula | Yield | Listed growth/work |
| --- | --- | ---: | --- |
| Farmland | Quick Wheat | 42 | 20 min |
| Farmland | Quick Potato | 46 | 40 min |
| Farmland | Quick Rice | 79 | 40 min |
| Farmland | Quick Strawberry | 26 | 40 min |
| Farmland | Quick Agave | 10 | 30 min |
| Woodland | Quick Bamboo | 23 | 40 min |
| Woodland | Quick Lemon | 42 | 40 min |
| Woodland | Quick Maple Syrup | 30 | 40 min |
| Woodland | Quick Coconut | 8 | 40 min |
| Well | Quick Well Water | 15 | 1,800 work |
| Well | Quick Fresh Water | 17 | 2,700 work |
| Well | Quick Deep Rock Spring Water | 9 | 2,700 work |
| Well | Quick Natural Mineral Spring Water | 9 | 2,700 work |
| Well | Quick Snowmelt Cold Spring | 9 | 2,700 work |

### Timer conflict — 30 vs 40 minutes

The first-pass AniimoTools transcription records 40 minutes for Magic Pumpkin, Memory Lanternfruit, Premium Potato, Quick Agave and Sorghum. AniimoPlay's build 1.1.3846247 page and Aniiland 3.1.7 both list 30 minutes for these current late-tier rows. AniimoVerse/AniimoTools have previously reported 40 minutes for Magical Night crops, while AniimoPlay and Aniiland report 30 minutes. This remains a source conflict requiring in-client timing. For provisional throughput calculations below, use 30 minutes as a clearly labelled two-source working assumption, not a final verified value.

Willow Wood's precise listed time is 10 min 40 sec (AniimoPlay and Aniiland), rather than the rounded 11 minutes used in the first-pass source table. Keep 10:40 in the normalized record.

### Facility progression, placement and storage crosswalk

| Facility | Level unlock RV sequence | RV22 placement cap | Storage by level |
| --- | --- | ---: | --- |
| Farmland | Lv1 RV1; Lv2 RV2; Lv3 RV5; Lv4 RV7; Lv5 RV9; Lv6 RV12; Lv7 RV16; Lv8 RV21 | 42 | 5, 10, 15, 20, 25, 30, 35, 40 |
| Woodland | Lv1 RV2; Lv2 RV4; Lv3 RV7; Lv4 RV11; Lv5 RV14; Lv6 RV18 | 21 | 8, 12, 16, 20, 24, 28 |
| Mine | Lv1 RV3; Lv2 RV6; Lv3 RV9; Lv4 RV12; Lv5 RV15; Lv6 RV18; Lv7 RV21 | 10 | Not captured in this pass |
| Well | Lv1 RV4; Lv2 RV8; Lv3 RV11; Lv4 RV13; Lv5 RV17; Lv6 RV21 | 4 | 300 at Lv1–2; 340 at Lv3–6 |

Well placements: RV1 one; RV8 two; RV14 three; RV19 four. Well power draw by level: 30, 60, 90, 120, 150, 180. Well E-mode is available from RV12. AniimoPlay describes E-mode as no-worker operation and says it can run up to 20% faster at full efficiency; the exact condition behind “full efficiency” requires separate power-grid verification.

Farmland and Woodland storage and placement caps are from AniimoPlay's facility pages, build 1.1.3846247 checked 31 Oct 2026. Mine placement cap and resource unlock sequence are from Aniiland 3.1.7. Well RV progression, storage, placements and power are cross-checked against AniimoPlay and Aniiland.

### Source-backed raw-sale and seed-cost baseline

Derived rate = (harvest quantity × unit sale price − one listed seed cost) ÷ listed growth time × 60. These are raw-material sale comparisons after seed purchase only. They exclude watering, growth modifiers, labour/assignment, facility cost, opportunity cost of using crops in processing, hauling, storage, power and order demand. They are not net profit or final optimization rankings.

| Farmland output | Yield × unit price | Seed cost | Net per harvest | Listed timer | Seed-adjusted Home Coins / plot-hour |
| --- | ---: | ---: | ---: | --- | ---: |
| Sorghum | 10 × 248 | 165 | 2,315 | 30 min | 4,630 |
| Premium Potato | 6 × 386 | 1 | 2,315 | 30 min | 4,630 |
| Quick Agave | 10 × 240 | 97 | 2,303 | 30 min | 4,606 |
| Quick Strawberry | 26 × 61 | 32 | 1,554 | 40 min | 2,331 |
| Cranberry | 7 × 210 | 97 | 1,373 | 40 min | 2,059.5 |
| Agave | 6 × 240 | 97 | 1,343 | 40 min | 2,014.5 |

| Woodland output | Yield × unit price | Seed cost | Net per harvest | Listed timer | Seed-adjusted Home Coins / plot-hour |
| --- | ---: | ---: | ---: | --- | ---: |
| Cocoa | 6 × 310 | 122 | 1,738 | 40 min | 2,607 |
| Orange Flower | 8 × 230 | 122 | 1,718 | 40 min | 2,577 |
| Quick Coconut | 8 × 220 | 75 | 1,685 | 40 min | 2,527.5 |
| Natural Rubber | 3 × 370 | 75 | 1,035 | 40 min | 1,552.5 |
| Quick Maple Syrup | 30 × 35 | 21 | 1,029 | 40 min | 1,543.5 |
| Coconut | 5 × 220 | 75 | 1,025 | 40 min | 1,537.5 |

The top three Farmland rates are sensitive to the unresolved 30/40-minute conflict. If the correct timer were 40 minutes instead, Sorghum and Premium Potato would each be 3,472.5 and Quick Agave would be 3,454.5 per plot-hour. Do not use the 30-minute rate for final min-maxing until client timing is verified.

### First canonical dependency edges

These are direct source-backed edges, not a complete graph. Quantities are per listed processing batch.

| Primary output | Downstream consumer | Input quantity | Dependency significance |
| --- | --- | ---: | --- |
| Wheat | Wheatmeal | 50 | Base grain-processing chain |
| Premium Wheat | Refined Flour | 15 | Advanced flour chain |
| Rice | Milled Rice | 18 | Core cooking, drink and dessert chain |
| Soybean | Tofu | 16 | Tofu, dried bean curd and soy sauce chain |
| Potato | Potato Chips | 8 | Dryer chain |
| Potato | Growth Bud | 23 | Growth item chain |
| Premium Potato | Potato Starch | 6 plus Snowmelt Cold Spring ×6 | Late-tier cooking chain |
| Strawberry | Strawberry Jam / Juice | 8 each | Preserve and drink branches |
| Sugarcane | Rock Candy | 6 | Sweetener branch |
| Sorghum | Sorghum Flour | 10 | Flour branch |
| Sorghum | Sorghum Fermented Mash / Sorghum Porridge | 10 plus Snowmelt Cold Spring ×6 | Late-tier recipe branch |
| Rose | Rose Concentrate / Growth Fruit | 12 / 8 | Fragrance and growth branches |
| Ginseng | Ginseng Powder | 3 | Food, aroma and drink branch |
| Willow Wood | Wood Sculpture | 19 | Direct craft branch |
| Wood Block | Rough Lumber | 8 | Timber-processing branch; Wood Block source still needs clarification |
| Bamboo | Bamboo Ware | 10 | Craft branch |
| Lemon | Dried Lemon Slices | 8 | Dryer and downstream drink chain |
| Maple Syrup | Maple Sugar Chunk | 18 | Sweetener branch |
| Palm Bark | Palm Rope | 6 | Loom and craft chain |
| Coconut | Coconut Oil / Coconut Milk | 5 each | Dryer, cosmetics and drink chains |
| Natural Rubber | Rubber Duck | 3 | Direct craft chain |
| Cocoa | Cocoa Powder | 6 | Dessert and beverage chains |
| Orange Flower | Dried Orange Flower | 8 | Perfume, mat and event recipe chain |
| Rock | Aniipod / River-Washed Stones | 12 / 18 (plus Well Water ×5 for stones) | Item production and crafting |
| Clay | Aniipod Pro / Pottery | 10 / 15 (plus Well Water ×8 for Pottery) | Item production and crafting |
| Shell | Aniipod Mega | 6 | Item production |
| Copper Ore | Wind Chime / Star Wish Lantern | 5 each (plus Woolen Yarn ×1 and Star ×2 for Wind Chime) | Crafting and decor |
| Quartz Ore | Porcelain | 4 (plus Deep Rock Spring Water ×6) | Crafting input |
| Gem | Gemstone Dust / Premium Gemstone Dust | 2 each (plus Scales ×8) | Advanced crafting |
| Silver Ore | Bright Silver Powder / Quicksilver Springstone | 2 / 2 (latter also Snowmelt Cold Spring ×6) | Advanced crafting |
| Mineral Sand | Coarse-Sifted Ore | 8 | Mineral Sand source remains unquantified |
| Well Water | Pottery / River-Washed Stones | 8 / 5 | Water bottleneck for craft chains |
| Plain Fresh Water | Premium Potato Soup / Strawberry Juice | 8 / 8 | Food and beverage chain |
| Deep Rock Spring Water | Porcelain / Ginseng Water | 6 / 6 | Processing and beverage chain |
| Natural Mineral Spring | Coconut Milk / Agave Drink | 6 / 6 | Beverage and ingredient chain |
| Snowmelt Cold Spring | Potato Starch / Quicksilver Springstone | 6 / 6 | Late-tier hard gate |

Dependency table is a first edge set; some processors have multiple alternative inputs or source naming aliases. The complete graph still needs canonical item IDs and all 23 station inventories.

### HPF-1B gate status after this pass

- Gate A — two-source native row manifests: COMPLETE.
- Gate B — bounded AniimoTools/Aniimo Camp reconciliation: COMPLETE.
- Gate C — cross-source expansion: IN PROGRESS. AniimoPlay, Metabot, Aniimo.gg/Beskor and Aniiland source groups have been transcribed to the accessible extent; the AniimoPlay Mine detail page is inaccessible and the Beskor Farmland section is visibly partial. These boundaries prevent full closure.
- Gate D — canonical items and dependency graph: IN PROGRESS. Direct dependency edges and Quick yields are added, but Wood Block, Mineral Sand, aliases and all downstream formulas still need canonical resolution.
- Gate E — complete baseline, verification and synchronized release: OPEN. Client timing, environmental effects, Mine storage, power-grid efficiency, byproducts and end-to-end cycle times remain.

Milestone score remains 2/5 complete. No gate is promoted merely because partial evidence has been captured.

### Source references for this expansion

- AniimoPlay facility index: https://aniimoplay.com/homeland/facilities
- AniimoPlay Farmland: https://aniimoplay.com/homeland/facilities/farmland
- AniimoPlay Woodland: https://aniimoplay.com/homeland/facilities/woodland
- AniimoPlay Well: https://aniimoplay.com/homeland/facilities/well
- AniimoPlay Mine detail page (inaccessible in this retrieval): https://aniimoplay.com/homeland/facilities/mine
- Metabot facilities index and row table: https://metabot.gg/en/aniimo/homeland/facilities
- Metabot Well: https://metabot.gg/en/aniimo/homeland/facilities/well
- Aniimo.gg/Beskor: https://aniimo.gg/homeland/recipes/
- Aniiland raw-material catalogue: https://aniiland.pages.dev/field-library/recipes-materials

Last updated: 2026-12-02.

## Byproduct reconciliation — Woodland Wood Block and Mine Mineral Sand — 2026-12-02

### Canonical classification

Wood Block and Mineral Sand are secondary outputs of regular facility jobs, not independent planted/processed formulas. Canonical production links each byproduct to its parent formula and execution method. Do not count either byproduct as an additional independent job.

### Woodland — Wood Block

The 17 Woodland formula rows group by facility level. Cross-source row comparisons support the Wood Block quantity being determined by Woodland facility level, not tree species. Every regular or Quick formula at the same facility level returns the same Wood Block quantity.

| Woodland level | Formula outputs in that level | Wood Block/job | Growth timer |
| --- | --- | ---: | --- |
| 1 | Willow Wood ×5 | 1 | 10 min 40 sec |
| 2 | Bamboo ×10; Lemon ×8 | 8 | 40 min |
| 3 | Apple ×8; Cherry Blossom ×7; Maple Syrup ×9; Quick Bamboo ×23 | 21 | 40 min |
| 4 | Palm Bark ×6; Chestnut ×7; Walnut ×6; Quick Lemon ×42 | 47 | 40 min |
| 5 | Coconut ×5; Natural Rubber ×3; Quick Maple Syrup ×30 | 75 | 40 min |
| 6 | Cocoa ×6; Orange Flower ×8; Quick Coconut ×8 | 122 | 40 min |

Wood Block is therefore a Woodland byproduct, not an extra tree formula or a no-input independent job. AniimoData's complete level-by-level table and Wikily item/recipe records support this grouping; AniimoTools' crop table independently shows the same byproduct quantity across different crops at a given level. AniimoVerse's short progression table associates one representative tree with each amount and describes the tree as the deciding factor; this is retained as a wording conflict, while the broader formula-row evidence supports the facility-level model.

Downstream edge: Rough Lumber consumes Wood Block ×8 per batch.

### Mine — Mineral Sand

All seven Mine jobs return Mineral Sand alongside their primary ore. Mineral Sand is not an eighth independent timed Mine job. Aniiland's separate Mineral Sand row is a source-native item/byproduct representation and is linked to the seven primary Mine formulas in the canonical model.

| Mine level | Primary output | Primary yield | Mineral Sand/job | Workload | Electric timer |
| --- | --- | ---: | ---: | ---: | --- |
| 1 | Rock | 6 | 3 | 900 | 15 min |
| 2 | Clay | 10 | 16 | 2,250 | 30 min |
| 3 | Shell | 6 | 32 | 2,250 | 30 min |
| 4 | Copper Ore | 5 | 56 | 2,700 | 30 min |
| 5 | Quartz Ore | 4 | 86 | 2,700 | 30 min |
| 6 | Gem | 2 | 122 | 2,700 | 30 min |
| 7 | Silver Ore | 2 | 165 | 2,700 | 30 min |

Downstream edge: Coarse-Sifted Ore consumes Mineral Sand ×8 per batch.

### Mine capacity and execution crosswalk

| Mine level | RV unlock | Storage | Electric draw |
| --- | ---: | ---: | ---: |
| 1 | RV 3 | 120 | 30 |
| 2 | RV 6 | 200 | 60 |
| 3 | RV 9 | 200 | 90 |
| 4 | RV 12 | 200 | 120 |
| 5 | RV 15 | 200 | 150 |
| 6 | RV 18 | 200 | 180 |
| 7 | RV 21 | 200 | 210 |

Mine placement: 2 available from RV3; capacity rises to 10 by RV19. Electric mode opens at RV12. This supersedes the earlier “Mine storage not captured” note and refines the placement-cap statement from “RV22” to “reaches 10 at RV19.”

### Sources and confidence

- AniimoTools Mine: https://aniimotools.dev/systems/homeland/stations/mine/
- AniimoCamp system recipes: https://aniimocamp.com/library/system-recipes/
- AniimoVerse Homeland progression: https://www.aniimoverse.com/guides/homeland-priorities
- AniimoData Homeland materials: https://aniimodata.com/homeland-materials.html
- Wikily Wood Block and Natural Rubber: https://wikily.gg/aniimo/items/wood-block/ and https://wikily.gg/aniimo/homeland-crafting/recipes/natural-rubber-4001029
- Beskor item records: https://aniimo.gg/item/wood-block/ and https://aniimo.gg/item/mineral-sand/

These are community-maintained secondary sources, not official developer documentation or live-client verification. Multiple independent source matches now support the byproduct quantities; live-client verification remains desirable.

### HPF-1B impact

- Gate C's earlier Mine-detail and Beskor Farmland visibility blockers are CLOSED by later source-index crosswalks: AniimoPlay's recipes index supplies all seven Mine jobs; Beskor Farmland is captured as Level5 16 + Level8 10. The facility-detail URL remains inaccessible but is not a row-level coverage blocker.
- Gate D advances: Wood Block and Mineral Sand are canonically classified, with parent byproduct edges and downstream consumers. Remaining aliases and the full 23-station graph are unfinished.
- Gate E remains OPEN: Mine capacity/byproduct baselines are documented, but live-client validation, environment effects, timer conflicts, complete staffing/throughput and end-to-end logistics remain.
- HPF-1B remains 2/5 fully closed gates. HPF-1A remains 0/7.

Last updated: 2026-12-02.


## Farmland growth-time conflict amendment — 2026-12-02

The source-native table above preserves AniimoTools' 40-minute values. Do not treat those values as settled for all late-tier formulas. A separate source comparison found:
- Premium Potato ×6: AniimoTools 40 min; AniimoPlay 30 min; AniimoGuide 30 min; Aniiland 30 min.
- Quick Agave ×10: AniimoTools 40 min; AniimoPlay 30 min; AniimoGuide 30 min; Aniiland 30 min.
- Sorghum ×10: AniimoTools 40 min; AniimoPlay 30 min; AniimoGuide 30 min; Aniiland 30 min.
- Magic Pumpkin ×8: AniimoTools 40 min; Aniiland 30 min.
- Memory Lanternfruit ×8: AniimoTools 40 min; Aniiland 30 min.

AniimoPlay and AniimoGuide report the same build/date and should be treated as a related source cluster, not two independent confirmations. Aniiland is a distinct source with a stated in-game testing/screenshot methodology. AniimoTools is dated 28 Nov and marked in-game checked 27 Nov. The current Aniimo Camp Farmland list omits these five recipe identities and cannot adjudicate their times.

At 30 min, each plot produces 2 batches/hour; at 40 min, 1.5 batches/hour. The 30-minute scenario yields 33.333% more batches/hour. Keep both scenarios for these five formulas until stopwatch/client validation. Do not extrapolate 30 minutes to other Quick formulas or all Lv8 crops.

Detailed conflict report and validation protocol:
https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/farmland-30-vs-40-minute-growth-time-conflict-2026-12-02.md

Last updated: 2026-12-02.


## Current source-access status correction — 2026-12-02

Later cross-source work supersedes the earlier Gate C blocker sentence: the Mine row-level gap is closed through the AniimoPlay Homeland Recipes index (seven timed Mine jobs plus a separate searchable Mineral Sand byproduct record), and the Beskor Farmland capture is complete at 26 visible rows (Level5 16 + Level8 10). The AniimoPlay Mine facility-detail URL remains inaccessible, but that URL limitation no longer blocks row-level coverage. Detailed crosswalks are linked from the HPF-1B milestone.
