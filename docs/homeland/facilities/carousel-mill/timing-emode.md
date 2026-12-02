# Carousel Mill — Timing, Staffing & E-mode

Source lists one Wind worker requirement per recipe: Wind 1 for Wheatmeal/Milled Rice/Tofu; Wind 2 for Lavender Powder; Wind 3 for later recipes. Tenacious is the matching personality, source-reported +20% speed.

| Workload | Batch duration | Recipes |
| ---: | --- | --- |
| 54 | 54 seconds | Wheatmeal, Milled Rice, Tofu |
| 68 | 54 seconds | Lavender Powder |
| 81 | 54 seconds | Ginseng Powder, Coconut Oil, Refined Flour, Cocoa Powder, Pearl Powder, Bright Silver Powder, Gold Dust, Sorghum Flour |
| 162 | 1m48s | Rice Drink, Coconut Milk |

These are source-reported workload/time pairs, not a universal worker-rate formula.

E-mode unlocks from RV12 with Crackle power and can run without Aniimo at the listed batch time, up to 20% faster at full efficiency. Keep the “up to 20% faster” claim separate from the displayed batch duration until client countdown behavior is measured.

Record network supply, power pole connection, generator level and interruptions separately from recipe workload. Stopwatch each batch with exact worker form/level/personality and E-mode supply.

Source: https://aniimoguide.com/homeland/facilities/carousel-mill and https://aniimoguide.com/homeland/recipes — build 1.1.3846247, checked 23 Nov 2026. Community-maintained.


## 2026-12-02 source reconciliation update

Current AniimoTools and AniimoPlay pages agree on the Carousel Mill's E-mode batch timers: 54 seconds at nominal 100% supply for 54-, 68- and 81-work formulas; 1m48s for the 162-work Rice Drink and Coconut Milk formulas. At 120% supply, the simple calculated estimates are 45 seconds and 1m30s respectively. Treat these as calculated estimates unless the live station countdown confirms that the displayed timer is already efficiency-adjusted.

AniimoTools' current Wind work-rate table:
- Recipe requires Wind Lv1: Wind Lv1 60, Lv2 180, Lv3 240, Lv4 300 work/min.
- Recipe requires Wind Lv2: Wind Lv1 45, Lv2 60, Lv3 180, Lv4 240 work/min.
- Recipe requires Wind Lv3: Wind Lv1 30, Lv2 45, Lv3 60, Lv4 180 work/min.
- Tenacious personality multiplies staffed work rate by 1.2; empty food bowl multiplies it by 0.2.
- Player assistance adds 120 work/min on most work steps and is separate from Aniimo Work Efficiency.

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
