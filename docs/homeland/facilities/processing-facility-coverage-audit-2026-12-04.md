# Materials Processing Facility Coverage Audit

**Date:** 2026-12-04  
**Scope:** All 12 materials-processing facilities and their focused recipe, timing, staffing, upgrade, power and lifecycle records.  
**Evidence boundary:** Documentation and structured-data reconciliation only. Source transcription is not live-client verification.

## 1. Coverage result

The canonical dependency graph contains **178 downstream formulas across all 12 materials-processing facilities**. The facility-specific recipe ledgers and the canonical graph have matching formula counts for the current structured inventory, with important version, seasonal and source-capture qualifications below.

| Facility | Canonical formulas | Focused source records | Main operating model |
|---|---:|---|---|
| Carousel Mill | 14 | Index + recipes + upgrades/power + timing/E-mode | Wind / Tenacious; 7 levels; E-mode RV12; 20 output storage |
| Crafting Table | 32 | Index + recipes + upgrades/power + timing/E-mode | Artisanship / Judicious; 9 levels; E-mode RV12; 20 output storage |
| Jukebox Dryer | 14 | Complete facility audit | Dark / Nimble; 8 levels; E-mode RV12; 20 output storage |
| Claw Game Cooker | 17 | Complete facility audit | Fire / Practical; 7 levels; E-mode RV12; 20 output storage |
| Simmering Pot | 17 | Complete facility audit | Fire / Practical; 7 levels; E-mode RV12; 20 output storage |
| Bouncy Brew Keg | 20 | Complete facility audit | Water / Energetic; 6 levels; E-mode RV12; 20 output storage |
| Phonolfactory Table | 16 | Complete facility audit | Perfumery / Instinctive; 7 levels; E-mode RV12; 20 output storage |
| Woodworking Bench | 4 | Complete facility audit | Artisanship / Energetic; 4 levels; E-mode RV12; 20 output storage |
| Chimney Kiln | 4 | Complete facility audit | Fire / Practical; 4 levels; E-mode RV12; 20 output storage |
| Joy Wheel Loom | 7 | Complete facility audit | Wind / Faithful; 5 levels; E-mode RV12; 20 output storage |
| Blazing Stove | 21 | Complete facility audit | Fire / Nimble; 6 levels; E-mode RV12; 20 output storage |
| Pickling Jar | 12 | Complete facility audit | Dark / Playful; 6 levels; E-mode RV12; 20 output storage |
| **Total** | **178** | **12 / 12 facilities documented** | |

Formula counts refer to structured formula records, not necessarily the number of all source rows or method rows. E-mode variants are execution methods, not new item recipes.

## 2. Important source reconciliation

### AniimoCamp captured-section gaps

The station-level reconciliation records localize **26 of the 83 method-row difference** between the broader 468-row and 385-row source snapshots:
- Carousel Mill: four current formulas absent from the captured AniimoCamp section; Normal + Electric rows = 8 method rows.
- Crafting Table: nine current formulas absent from the captured AniimoCamp section; Normal + Electric rows = 18 method rows.
- Bouncy Brew Keg: three Level 6 / RV22 identities absent; Normal + Electric rows = 6 method rows.
- Phonolfactory Table: three RV22 / Level 7 identities absent; Normal + Electric rows = 6 method rows.
- Blazing Stove: three Level 6 / RV22 identities absent; Normal + Electric rows = 6 method rows.

The five localizations total 44 method rows by direct arithmetic (8 + 18 + 6 + 6 + 6). The source reconciliation summary's "26 of 83" uses a different localized count/basis and must not be silently equated with this five-facility sum. This is a reconciliation inconsistency requiring the underlying HPF method-row ledger to be re-audited before the 83-row gap is declared closed. **57 rows remain unlocalized according to the prior summary**, but the 26-vs-44 basis conflict means the residual is provisional.

### Recipe identity and seasonal status

- **Claw Game Cooker:** canonical graph has 17 rows. Its focused ledger includes 15 regular rows and two seasonal-window rows. AniimoTools is reported to show 16 recipes and includes Sea Salt Roasted Pumpkin; the status of Roasted Waxing Moon Pepper is not aligned across captured sources. Keep both source rows, but do not automatically treat both as currently available.
- **Simmering Pot:** canonical graph has 17 rows. The detailed table also shows archived Umbral Sweet Spicy Sauce, while the active inventory includes Golden Lantern Pumpkin Soup. Keep archived and seasonal flags separate from evergreen availability.
- **Crafting Table:** 32 active formulas plus archived Harvest Platter. AniimoTools reports 32 active; AniimoPlay reports 32 active plus the archived row; Aniiland's 32-row list omits Glowfruit Lantern Set and includes the archived row. Premium Rose Freshener ability and seasonal tiers retain conflicts.
- **Blazing Stove:** 21 current formulas; two ended Harvest Moon formulas are archived and excluded from the active graph. Honey-Glazed Pumpkin Cup facility-tier conflict remains unresolved.
- **Pickling Jar:** 12 current formulas plus archived Harvest Moon Umbral Pickle. Candied Lanternfruit is RV10/Lv2 provisionally, while AniimoTools lists Lv1.
- **Joy Wheel Loom:** current five-level / seven-recipe structure adopted; direct-purchase Level 5 value conflicts with the arithmetic sum of sequential upgrade costs.
- **Jukebox Dryer:** Level 8 cumulative/bought-at-level price has a 921,010 discrepancy in one source. The listed Level 8 upgrade cost remains separately recorded; do not use the inconsistent cumulative purchase value in budgets.
- **Carousel Mill:** 14 current formulas agree across AniimoTools, AniimoPlay and Aniiland. Four formulas are absent from the captured AniimoCamp section; its top power tier is also lower than the other sources.
- **Bouncy Brew Keg and Phonolfactory Table:** current 20- and 16-formula inventories are retained; the captured AniimoCamp view is missing three RV22 identities from each.

## 3. Shared operating rules

1. **Worker time is not recipe workload.** Workload must be divided by the effective work rate for the exact required ability level and actual worker ability level.
2. **Personality is facility-specific.** Use the matching personality only where the focused audit documents it; do not assume the same modifier across unrelated facilities.
3. **Food state matters.** Several facility audits model an empty bowl as a 0.2 work-rate multiplier. Do not apply this to Electric mode.
4. **Player assistance is an active-play method.** Some source tables report +120 work/minute from player contribution; this is not unattended staffing throughput.
5. **Electric/E-mode is a distinct production method.** It requires power, usually unlocks at RV12, and does not consume a worker. Timers and power draw are facility- and level-specific.
6. **E-mode supply efficiency is not a universal timer multiplier.** Preserve base timer, 100% supply and 120% supply separately where the source distinguishes them.
7. **Input availability is a separate bottleneck.** E-mode does not eliminate upstream crops, Mine/Well/Leisure supply, module gates, Recipe Notes or seasonal windows.
8. **Output buffer and hauling are production constraints.** Most processing facilities hold 20 output items; a full buffer can stop or constrain production until collected.
9. **One worker slot is the normal facility pattern**, but use the facility's own record rather than assuming.
10. **Gross sale value is not net profit.** Account for input opportunity cost, upstream facility time, worker opportunity cost, power, storage, hauling and active recipe availability.

## 4. Formula graph and source data interpretation

- The 178 processing formulas are already represented in `data/homeland/resources/canonical-items-and-dependency-edges.json`.
- Formula inputs, primary outputs, byproducts and downstream consumers must remain connected through canonical IDs.
- Do not create duplicate recipe records in a second processing dataset.
- Facility audits remain the narrative evidence layer for worker, timing, power, upgrades, storage, conflicts and assumptions.
- Future machine-readable operating parameters should reference formula IDs and facility IDs, rather than repeat ingredient/output quantities.
- Archived seasonal formulas should remain queryable for history but be excluded from a current production plan unless the active event/season gate is explicitly satisfied.

## 5. Highest-priority normalization work

1. Reconcile the Claw Game Cooker 16-vs-17 source count and seasonal row status.
2. Resolve the method-row reconciliation basis (44 locally enumerated vs 26 previously summarized; 83 total difference).
3. Normalize the 12 facilities' worker-rate tables, food/personality/player modifiers and exact timing units without converting modelled values into verified timers.
4. Normalize per-level upgrade costs, power draw, placement schedules and storage limits.
5. Keep E-mode timer data separate from staffed worker timing; do not derive one from the other.
6. Join all 178 formulas to input/output edges and confirm every active/archived/seasonal flag.
7. Reconcile the remaining source capture gaps from the original source-row ledger before making a completeness claim.

## 6. Sources inspected

- GitHub focused facility pages and subpages for all 12 processing facilities under `docs/homeland/facilities/`.
- Canonical graph: `data/homeland/resources/canonical-items-and-dependency-edges.json`.
- Facility registry/specifications: `data/homeland/facilities/facility-specifications.json`.
- Source reconciliation records embedded in Carousel Mill, Crafting Table, Bouncy Brew Keg, Phonolfactory Table and Blazing Stove facility audits.
- AniimoTools, AniimoPlay, Aniiland and AniimoCamp sources linked within the facility records; their snapshot dates/build labels are retained in those records.

## 7. Status

**Coverage:** 12/12 materials-processing facilities documented; 178 formula records present in the canonical graph.  
**Completeness:** Not declared. Seasonal/archived status and source-row/method-row differences remain unresolved.  
**Live verification:** Not performed as part of this documentation audit.  
**No recipe or production values were changed by this report.**
