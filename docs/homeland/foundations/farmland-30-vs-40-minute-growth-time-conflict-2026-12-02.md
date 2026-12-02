# Farmland 30-versus-40-Minute Growth-Time Conflict — 2026-12-02

**Status:** OPEN — conflicting secondary-source records; live-client timing not verified in this pass  
**Parent:** HPF-1B Primary Resource Systems Catalogue & Yield Baselines  
**Affected formulas:** Premium Potato, Quick Agave, Sorghum, Magic Pumpkin, Memory Lanternfruit

## Executive finding

A current cross-source check confirms a five-formula growth-time conflict.

| Formula | AniimoTools (28 Nov 2026; marked in-game checked 27 Nov) | AniimoPlay (build 1.1.3846247; checked 31 Oct) | AniimoGuide (updated 31 Oct) | Aniiland (Planner 3.1.7; updated 31 Oct) |
| --- | ---: | ---: | ---: | ---: |
| Premium Potato ×6 | 40 min | 30 min | 30 min | 30 min |
| Quick Agave ×10 | 40 min | 30 min | 30 min | 30 min |
| Sorghum ×10 | 40 min | 30 min | 30 min | 30 min |
| Magic Pumpkin ×8 | 40 min | Not present in current recipe table capture | Not present in current recipe table capture | 30 min |
| Memory Lanternfruit ×8 | 40 min | Not present in current recipe table capture | Not present in current recipe table capture | 30 min |

AniimoPlay's Farmland detail page explicitly says its values come from build 1.1.3846247 game data checked 31 October 2026. AniimoGuide reports the same build/date and is likely a related data presentation; do not count AniimoPlay and AniimoGuide as fully independent corroboration. Aniiland says Planner 3.1.7, updated 31 October, and describes a methodology based on in-game testing, screenshots and planner data. AniimoTools is a separately maintained source, dated 28 November and marked “In the game · checked 27 Nov 2026.”

For the three RV21/Lv8 formulas, two distinct source clusters (AniimoPlay/AniimoGuide and Aniiland) agree on 30 minutes; AniimoTools reports 40 minutes. For the two Magical Night formulas, Aniiland reports 30 and AniimoTools reports 40. This is sufficient to establish a documented conflict, not to declare either value the live-client truth.

## Throughput impact

A fixed 30-minute growth timer allows 2 batches per hour; 40 minutes allows 1.5 batches per hour. The 30-minute scenario is therefore 33.333% higher throughput than the 40-minute scenario, before sowing/harvesting/collection overhead, tonic effects, mutations, environmental penalties or storage congestion.

| Formula | Yield/batch | 30-min yield/hour | 40-min yield/hour | 30-min Home Coins/hour | 40-min Home Coins/hour |
| --- | ---: | ---: | ---: | ---: | ---: |
| Premium Potato | 6 | 12 | 9 | 4,632 | 3,474 |
| Quick Agave | 10 | 20 | 15 | 4,800 | 3,600 |
| Sorghum | 10 | 20 | 15 | 4,960 | 3,720 |
| Magic Pumpkin | 8 | 16 | 12 | 976 | 732 |
| Memory Lanternfruit | 8 | 16 | 12 | 976 | 732 |

Home Coin figures use published per-item values from AniimoTools/Aniiland and are gross harvest value only. They do not subtract seed cost, worker time, module/facility investment, hauling, storage or other opportunity costs. Seasonal rows are availability-gated; their hourly values are conditional and not current guaranteed production.

## Evidence details

### AniimoTools
- Farmland station page dated 28 November 2026; header says “Sources: In the game · checked 27 Nov 2026.”
- Level 8 rows show Sorghum ×10, Premium Potato ×6 and Agave ×10 at 40 minutes.
- Level 5 rows show Magic Pumpkin ×8 and Memory Lanternfruit ×8 at 40 minutes.
- Links:
  - https://aniimotools.dev/systems/homeland/stations/farmland/
  - https://aniimotools.dev/systems/recipes/

### AniimoPlay
- Farmland page updated 31 October 2026; states figures are from game data build 1.1.3846247, checked 31 October.
- Premium Potato ×6, Quick Agave ×10 and Sorghum ×10 each display 30 minutes.
- Link: https://aniimoplay.com/homeland/facilities/farmland

### AniimoGuide
- Farmland page updated 31 October 2026; reports build 1.1.3846247 checked 23 November in its footer/methodology.
- Premium Potato ×6, Quick Agave ×10 and Sorghum ×10 each display 30 minutes.
- Link: https://aniimoguide.com/homeland/facilities/farmland
- Treat as a related source presentation to AniimoPlay unless independent data lineage is established.

### Aniiland
- Recipe reference updated 31 October 2026; Planner 3.1.7.
- Premium Potato ×6, Quick Agave ×10, Sorghum ×10, Magic Pumpkin ×8 and Memory Lanternfruit ×8 each display 30 minutes.
- Link: https://aniiland.pages.dev/field-library/recipes-materials
- Its author describes the data as based on in-game testing, screenshots and planner data. Evidence status for each formula should be inspected individually before promoting to client-verified.

### Aniimo Camp
- Current Farmland list exposes 21 rows but omits all five affected identities (Magic Pumpkin, Memory Lanternfruit, Premium Potato, Quick Agave and Sorghum); it cannot adjudicate their timers in its current page scope.
- Link: https://aniimocamp.com/library/system-recipes/

## Interpretation and controls

1. Preserve 40 minutes as the AniimoTools source value and 30 minutes as the AniimoPlay/Aniiland source value. Do not overwrite one with the other.
2. For planning, show parallel 30-minute and 40-minute scenarios. Use neither as a verified live-client baseline until directly measured.
3. Keep formula identity, seed input, yield, facility level, RV unlock, ecological module requirement, environmental requirements and season availability as separate fields from the timer.
4. Distinguish the three permanent Lv8 recipes from the two Magical Night seasonal recipes.
5. A timer may change by patch or may be displayed differently by data sources. Record game build, observation date, recipe unlock and actual stopwatch interval in any client validation.
6. Do not infer that all Level 8 Farmland crops are 30 minutes: AniimoTools shows all three at 40; the conflict is specific to these rows.
7. Do not apply the 30-minute time to all Quick recipes. Quick Wheat is 20 minutes; Quick Potato, Quick Rice and Quick Strawberry remain 40 minutes in the captured source rows.

## Live-client validation protocol

For each affected formula:
- Confirm Farmland Level 5 or Level 8 and recipe unlock state.
- Record game version/build and region/client platform.
- Ensure the crop has been fully sown and the displayed growth timer has begun; exclude the time spent on reclaiming/sowing/watering/reaping.
- Capture the displayed timer at start and finish with timestamps or video.
- Repeat at least three cycles if practical, on separate plots, to rule out display rounding or an isolated UI anomaly.
- Record environmental setup and whether the required Sunlamp/Heat Furnace or other condition is satisfied.
- Record whether Plant Growth Tonic is active; run a separate unboosted control if possible.
- Do not use mutated crop completion time as the base formula timer.
- Compare actual elapsed growth phase only, not the entire worker cycle.

## Milestone impact

- HPF-1B Gate C: no change; this is timer evidence reconciliation, not a new row-count blocker.
- HPF-1B Gate D: no change; formula aliases and graph edges remain incomplete.
- HPF-1B Gate E: remains OPEN. This is a high-priority unresolved input to yield/hour and economics baselines.
- Any profitability or crop allocation ranking using the five formulas must retain two timer scenarios.
- Overall foundation estimate remains 85% qualitative and unchanged.

Last updated: 2026-12-02.


## Related timer precision issue — 10m40s versus 11m

The source comparison also surfaced a smaller precision difference for two early-game crops:
- Potato ×2: AniimoTools displays 11 min; AniimoPlay and Aniiland display 10 min 40 s.
- Willow Wood ×5: AniimoTools and Aniimo Camp display 11 min; AniimoPlay, Aniiland and Wikily display 10 min 40 s.

This is consistent with a rounded-minute display in some sources, but that interpretation is not proven. Preserve the source-native text and add a normalized exact-time field only when supported by the more precise records. At 10m40s there are 5.625 growth cycles per plot-hour; at 11m there are about 5.455. Treating 11m as exact understates theoretical throughput by 3.125% relative to 10m40s. This is a precision/normalization issue, distinct from the material 30-versus-40-minute conflict.

Sources:
- AniimoTools Farmland: https://aniimotools.dev/systems/homeland/stations/farmland/ (Potato shown as 11 min)
- AniimoTools Woodland: https://aniimotools.dev/systems/homeland/stations/woodland/ (Willow Wood shown as 11 min)
- AniimoPlay Farmland/Woodland: https://aniimoplay.com/homeland/facilities/farmland ; https://aniimoplay.com/homeland/facilities/woodland (Potato and Willow Wood shown as 10m40s)
- Aniiland: https://aniiland.pages.dev/field-library/recipes-materials (Willow Wood 10m40s; Potato 10m40s)
- Aniimo Camp: https://aniimocamp.com/library/system-recipes/ (Willow Wood and Potato shown as 11 min)
- Wikily Woodland: https://wikily.gg/aniimo/homeland-furniture/woodland/ (Willow Wood 10m40s)

Do not conflate this small rounding/precision issue with the unresolved 30/40-minute formula conflict. Both remain separately represented until client-side timing is captured.
