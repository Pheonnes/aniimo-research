# Chimney Kiln & RV Ore-Chain Source Reconciliation — 2026-12-02

## Chimney Kiln & RV Ore-Chain Errata — 2026-12-02

**Last updated:** 2026-12-02  
**Status:** Source scenarios reconciled; prior timing and personality errors corrected; live RV panel verification open

### RV21/RV22 Microcrystalline Ore Plate source conflict

| RV upgrade | AniimoTools | AniimoPlay | Metabot | Aniimo.th.gl | Aniiland Planner 3.1.7 | AniimoWiki |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| RV19 | 220 | 220 | 220 | 220 | 220 | 220 |
| RV20 | 270 | 270 | 270 | 270 | 270 | 270 |
| RV21 | 460 | 460 | 460 | 460 | 3,720 | 3,720 |
| RV22 | 1,320 | 1,320 | 1,320 | 1,320 | 10,500 | 10,580 |

Four current sources converge on RV21 = 460 and RV22 = 1,320. Aniiland and AniimoWiki remain outliers. Do not silently discard the higher values. Live RV upgrade screen confirmation is the acceptance criterion.

### Recalculated RV ore-material scenarios

Recipes: 8 Mineral Sand → 1 Coarse-Sifted Ore; 8 Coarse-Sifted Ore → 1 Sintered Ore Brick; 8 Sintered Ore Brick → 1 Refined Ore; 4 Refined Ore → 1 Microcrystalline Ore Plate.

| Metric | Four-source convergent | Aniiland | AniimoWiki |
| --- | ---: | ---: | ---: |
| RV19–22 Microcrystalline Ore Plates | 2,270 | 14,710 | 14,790 |
| Total Refined Ore batches | 10,440 | 60,200 | 60,520 |
| Total Sintered Ore Brick batches | 86,170 | 484,250 | 486,810 |
| Total Coarse-Sifted Ore batches | 693,560 | 3,878,200 | 3,898,680 |
| Total Chimney Kiln batches | 792,440 | 4,437,360 | 4,460,800 |
| Mineral Sand for Kiln chain | 5,548,480 | 31,025,600 | 31,189,440 |
| Direct RV3–6 Mineral Sand | 1,070 | 1,070 | 1,070 |
| **Total Mineral Sand, RV3–22** | **5,549,550** | **31,026,670** | **31,190,510** |

### Corrected Mine supply model

The Mine's matching personality is **Playful**, not Practical. Practical belongs to the Chimney Kiln. Mine Level 7 Silver Ore yields 165 Mineral Sand per batch at 2,700 workload. The Mine reaches 10 placements from RV19; Level 7 unlocks at RV21.

With ten Level 7 Mines continuously producing Silver Ore:
- Earth Lv3, no personality bonus: 30 min/batch, 55 Mineral Sand/min across ten Mines.
- Earth Lv4, no personality bonus: 22m30s/batch, 73.33/min.
- Earth Lv4 + Playful: 18m45s/batch, 88/min.
- Mine E-mode at 120% supply: 25 min/batch, 66/min.

### Corrected Mine/Kiln elapsed-time comparison

| Source scenario | Mineral Sand demand | Mine days: Earth Lv3 | Mine days: Earth Lv4 | Mine days: Earth Lv4 + Playful | Mine days: E-mode 120% | Four Kilns days: 100% | Four Kilns days: 120% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Four-source convergent | 5,549,550 | 70.1 | 52.6 | 43.8 | 58.4 | 61.9 | 51.6 |
| Aniiland | 31,026,670 | 391.8 | 293.8 | 244.8 | 326.5 | 346.7 | 288.9 |
| AniimoWiki | 31,190,510 | 393.8 | 295.4 | 246.1 | 328.2 | 348.5 | 290.4 |

**Elapsed-time correction:** The earlier audit correctly calculated 5,943 and 4,953 total Kiln machine-hours for the convergent scenario, but mislabeled these as elapsed time with four parallel Kilns. Divide total machine-hours by four: 1,486 hours / 61.9 days at 100%, and 1,238 hours / 51.6 days at 120%. The prior 247.6/206.4-day figures are one-Kiln-equivalent machine time, not four-Kiln elapsed time.

The Mine E-mode row at 120% is **58.4 days** for the convergent Mineral Sand demand, not 70.0 days. The 70.1-day value applies to ten Earth Lv3 staffed Mines at 55/min.

This is an idealized endgame steady-state model, not a sequential RV progression ETA. Ten Mine placements are available from RV19 and Mine Level 7 from RV21. It assumes continuous inputs, full stock handling, no downtime and sufficient power.

### Source register

- AniimoTools Mine, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/mine/
- AniimoTools RV levels, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/rv-levels/
- AniimoPlay RV levels, build 1.1.3846247 checked 31 Oct 2026: https://aniimoplay.com/homeland/rv-levels
- Metabot Microcrystalline Ore Plate, build 1.0.3857679 checked 5 Nov 2026: https://metabot.gg/en/aniimo/items/microcrystalline-ore-plate
- Aniimo.th.gl RV21/RV22: https://aniimo.th.gl/db/rv_levels/rv_level_21 and https://aniimo.th.gl/db/rv_levels/rv_level_22
- Aniiland RV costs, Planner 3.1.7: https://aniiland.wintira.win/field-library/rv-upgrade-costs
- AniimoWiki RV planner: https://aniimowiki.dev/homeland/
- Aniimo Camp Home Recipes: https://aniimocamp.com/library/system-recipes/

### Open validation

1. Confirm RV21 and RV22 Microcrystalline Ore Plate counts from live RV upgrade panels.
2. Verify Silver Ore's 165 Mineral Sand byproduct in the current client.
3. Confirm Mine Level 7 and ten Mine placement cap in the same RV stage.
4. Measure actual Mine staffing with Earth Lv4 Playful and compare with E-mode.
5. Test whether the Mine's 200 output cap affects simultaneous Silver Ore and Mineral Sand collection.
6. Measure hauling/storage throughput at ten Mines and four Kilns.
7. Recalculate full RV progression using phased placement caps and current inventory rather than endgame steady-state assumptions.

Last updated: 2026-12-02.


### Version-history context — RV21/RV22 material correction

AniimoTools' official patch timeline records a **29 October 2026 fix to the materials required for RV Levels 21 and 22**. The public fix summary does not state the before/after quantities. The four-source 460/1,320 values are present in post-fix source snapshots (AniimoTools 28 Nov; AniimoPlay build 1.1.3846247 checked 31 Oct; Metabot checked 5 Nov; Aniimo.th.gl RV pages crawled in late November). Aniiland's planner data is checked 31 Oct and AniimoWiki retains the higher values. This makes the higher 3,720/10,500–10,580 figures plausible legacy/stale values, but the patch summary alone does not prove the exact delta. Keep both scenarios in the model until the live RV21/RV22 upgrade panels are checked.
