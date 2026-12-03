# RV 21–22 Microcrystalline Ore Plate cost conflict — 2026-12-02

Status: HIGH-IMPACT SOURCE CONFLICT; LIVE-CLIENT SCREENSHOT REQUIRED
Parent: Homeland → RV Progression → Unverified & Disputed Findings
Supersedes: any prior statement that 3,720 / 10,500 are the settled RV 20→21 / RV 21→22 values.

## Executive result

Two late RV upgrade levels have material-cost conflicts across public sources. The lower-cost cluster reports **460 plates for RV 20→21** and **1,320 for RV 21→22**. AniimoPlay/AniimoGuide report **3,720** and **10,580**. Aniiland reports **3,720** and **10,500**.

The disagreement is too large to treat as rounding. No official public notice located in this pass publishes these material counts. The live RV upgrade screen or a reliable current client-data extract is required before the master cost table can be marked verified.

## Source comparison

| Source | RV 20→21 plates | RV 21→22 plates | Source notes |
| --- | ---: | ---: | --- |
| AniimoTools | 460 | 1,320 | RV levels page dated 28 Nov 2026; labels its costs as in-game values |
| Aniimo database (aniimo.th.gl) | 460 | 1,320 | RV-level records show both values |
| MOANIIMO | 460 | 1,320 | RV upgrade total-cost table |
| Metabot | 460 | 1,320 | Microcrystalline Ore Plate item page lists all four RV-level costs |
| AniimoPlay | 3,720 | 10,580 | Planner states build 1.1.3846247 / 29 Oct 2026 data files |
| AniimoGuide | 3,720 | 10,580 | Same displayed planner values and update lineage as AniimoPlay; do not count as an independent confirmation |
| Aniiland | 3,720 | 10,500 | Planner 3.1.7; cost table says checked 31 Oct 2026 |

The three lower-cost records in AniimoTools, aniimo.th.gl and Metabot/MOANIIMO should not automatically be treated as four independent confirmations; source data lineage is not fully established. Likewise AniimoPlay and AniimoGuide appear to be a related planner lineage.

## Other late-tier costs that agree

The sources agree on the adjacent values:
- RV 18→19: 220 Microcrystalline Ore Plates.
- RV 19→20: 270 plates.
- RV 20→21: Densified Timber Component ×830.
- RV 21→22: Densified Timber Component ×1,190.
- RV 21→22 Home Coin: 52,600,000.

The open disagreement is the Microcrystalline Ore Plate amount at RV 20→21 and RV 21→22. Do not let agreement on coins or Densified Timber Components conceal the plate conflict.

## Quantified planning impact

For the two disputed upgrades together:
- Lower-cost cluster: 460 + 1,320 = **1,780 plates**.
- AniimoPlay/AniimoGuide: 3,720 + 10,580 = **14,300 plates**.
- Aniiland: 3,720 + 10,500 = **14,220 plates**.

Difference from the lower-cost cluster:
- AniimoPlay/AniimoGuide: **12,520 additional plates**.
- Aniiland: **12,440 additional plates**.

At the four-stage Chimney Kiln chain, one Microcrystalline Ore Plate requires 4 Refined Ore; one Refined Ore requires 8 Sintered Ore Brick; one Sintered Ore Brick requires 8 Coarse-Sifted Ore; one Coarse-Sifted Ore requires 8 Mineral Sand. Therefore 1 plate = 2,048 Mineral Sand if expanded from raw input with no intermediate stock.

Two-upgrade raw Mineral Sand implications:
- 1,780 plates = 3,645,440 Mineral Sand.
- 14,300 plates = 29,286,400 Mineral Sand.
- 14,220 plates = 29,122,560 Mineral Sand.

These are derived material expansion factors, not player-time estimates. They exclude RV upgrade rewards, starting stock, byproducts, bonuses, station queues, worker capacity, hauling, storage, and power. The 2,048 multiplier is valid for the four-stage recipe chain as recorded; it does not establish which RV plate count is correct.

## Correction to prior project wording

The earlier project notes described 3,720 and 10,500 as corrected/current RV requirements. That wording is withdrawn. These are values from the Aniiland / AniimoPlay-family source cluster, not a settled cross-source consensus. The 460 / 1,320 values are shown by AniimoTools and several other databases. Until client validation, the canonical RV upgrade cost fields must be marked **CONFLICT — DO NOT USE AS A SINGLE DEFINITIVE TOTAL**.

Do not overwrite historical values. Keep source, date/build, and value per source. Planner outputs that recursively expand the RV path must expose both scenarios rather than silently choosing one.

## Required validation

Capture the actual RV upgrade screen for:
1. RV 20→21 (check the displayed Microcrystalline Ore Plate count).
2. RV 21→22 (check the displayed Microcrystalline Ore Plate count).

For each capture record:
- region/server and client build
- current RV level
- exact displayed Home Coin and both material costs
- screenshot timestamp
- whether the value is before or after any seasonal/shop conversion
- confirmation that the item icon/label is Microcrystalline Ore Plate, not Refined Ore or another ore item

If the player cannot currently access those levels, obtain a current build data-table record with stable item and upgrade IDs. Do not treat a fan planner screenshot alone as proof of current client state.

## Completion impact

- RV20→21 / RV21→22 material-cost reconciliation: **OPEN**.
- High-impact raw ore planning affected: **YES**.
- Source provenance captured: **7 source records / 3 apparent source clusters**.
- Live-client confirmation: **0/2 levels in this pass**.
- Overall foundation completion: **NOT CALIBRATED**. The former 85% figure is a historical project checkpoint only and is not a valid whole-game completion estimate. This audit reopens a previously overconfident cost conclusion; it does not increase completion.

## Sources

- AniimoTools RV levels (dated 28 Nov 2026): https://aniimotools.dev/systems/homeland/rv-levels/
- Aniimo.th.gl RV Level 21: https://aniimo.th.gl/db/rv_levels/rv_level_21
- Aniimo.th.gl RV Level 22: https://aniimo.th.gl/db/rv_levels/rv_level_22
- MOANIIMO total-cost table: https://aniimo.kr/en/systems/camper-home-level-up-total-cost
- Metabot Microcrystalline Ore Plate: https://metabot.gg/en/aniimo/items/microcrystalline-ore-plate
- AniimoPlay RV levels: https://aniimoplay.com/homeland/rv-levels
- AniimoGuide RV levels: https://aniimoguide.com/homeland/rv-levels
- Aniiland RV upgrade costs: https://aniiland.wintira.win/field-library/rv-upgrade-costs

Last updated: 2026-12-02.
