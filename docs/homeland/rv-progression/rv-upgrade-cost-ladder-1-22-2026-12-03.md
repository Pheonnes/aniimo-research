# RV Upgrade Cost Ladder, RV 1–22 — Structured Catalogue — 2026-12-03

**Last updated:** 2026-12-03
**Status:** Structured ladder complete for cost, materials, timers, gates and rewards; rewards single-source except RV 15; live-client verification 0/22
**Parent:** Homeland → RV Progression
**Data:** [`rv-upgrade-costs-1-22-2026-12-03.json`](../../../data/homeland/rv-progression/rv-upgrade-costs-1-22-2026-12-03.json)
**Related:** [RV 15 cost report](rv15-upgrade-cost-report-2026-12-03.md) · [RV progression and modules](../foundations/rv-progression-modules.md) · [RV 21/22 plate dispute](unverified-disputed/rv21-rv22-microcrystalline-ore-plate-cost-conflict-2026-12-02.md)

## 1. What this record adds

The repository previously held RV costs only as narrative tables and as a proposed 15–22 extract that was never committed. This catalogue is the first machine-readable RV ladder covering all 22 levels with, per level: Home Coin cost, wood material, ore material, build timer, Habitability requirement, title gate, placement and quest prerequisites, rewards, and flags.

Source: AniimoTools RV levels, page dated 28 November 2026. RV 15 was independently cross-checked against Aniimo Database and matches on cost, materials, timer, Habitability and title.

## 2. Ladder

| RV | Home Coin | Wood material | Ore material | Timer | Habitability | Title gate |
| ---: | ---: | --- | --- | ---: | ---: | --- |
| 1 | Gifted | — | — | — | — | — |
| 2 | 140 | Wood Block ×3 | — | 30 s | — | — |
| 3 | 800 | Wood Block ×25 | — | 5 min | — | — |
| 4 | 2,900 | Wood Block ×100 | Mineral Sand ×120 | 15 min | — | — |
| 5 | 7,300 | Wood Block ×550 | Mineral Sand ×250 | 45 min | — | — |
| 6 | 32,000 | Wood Block ×1,300 | Mineral Sand ×700 | 1 h 30 | — | — |
| 7 | 69,000 | Rough Lumber ×290 | Coarse-Sifted Ore ×360 | 2 h | — | Student III |
| 8 | 180,000 | Rough Lumber ×1,100 | Coarse-Sifted Ore ×640 | 2 h 30 | — | — |
| 9 | 260,000 | Rough Lumber ×1,520 | Coarse-Sifted Ore ×800 | 3 h | — | — |
| 10 | 510,000 | Rough Lumber ×2,000 | Coarse-Sifted Ore ×2,400 | 3 h 30 | 13,000 | — |
| 11 | 680,000 | Standard Planks ×320 | Sintered Ore Brick ×350 | 4 h | 13,500 | Wayfarer I |
| 12 | 1,060,000 | Standard Planks ×910 | Sintered Ore Brick ×480 | 4 h 30 | 14,000 | — |
| 13 | 1,930,000 | Standard Planks ×1,230 | Sintered Ore Brick ×760 | 5 h | 14,500 | — |
| 14 | 2,620,000 | Standard Planks ×1,590 | Sintered Ore Brick ×1,060 | 6 h | 15,000 | — |
| 15 | 3,760,000 | Laminated Beams ×390 | Refined Ore ×150 | 7 h | 15,500 | Wayfarer II |
| 16 | 4,900,000 | Laminated Beams ×480 | Refined Ore ×310 | 8 h | 16,000 | — |
| 17 | 8,630,000 | Laminated Beams ×630 | Refined Ore ×380 | 9 h | 17,000 | — |
| 18 | 11,600,000 | Laminated Beams ×800 | Refined Ore ×520 | 10 h | 18,000 | — |
| 19 | 17,100,000 | Densified Timber Component ×400 | Microcrystalline Ore Plate ×220 | 11 h | 19,000 | Wayfarer III |
| 20 | 20,800,000 | Densified Timber Component ×490 | Microcrystalline Ore Plate ×270 | 12 h | 20,000 | — |
| 21 | 34,300,000 | Densified Timber Component ×830 | Microcrystalline Ore Plate ×460* | 13 h | 22,000 | Trailblazer I |
| 22 | 52,600,000 | Densified Timber Component ×1,190 | Microcrystalline Ore Plate ×1,320* | 14 h | 24,000 | — |

\* Disputed. Aniiland reports 3,720 / 10,500 and AniimoWiki 3,720 / 10,580. See [dispute record](unverified-disputed/rv21-rv22-microcrystalline-ore-plate-cost-conflict-2026-12-02.md).

Placement and quest prerequisites per level are stored in the JSON; the kitchen-table view is omitted here to avoid duplicating a large table across pages.

## 3. Derived totals (E4)

| Metric | Value |
| --- | ---: |
| Home Coins, RV 2 → 22 | **161,042,140** |
| Wood Block (direct, RV 2–6) | 1,978 |
| Rough Lumber | 4,910 |
| Standard Planks | 4,050 |
| Laminated Beams | 2,300 |
| Densified Timber Component | 2,910 |
| Raw Wood Block equivalent | **7,437,738** |
| Mineral Sand (direct, RV 4–6) | 1,070 |
| Coarse-Sifted Ore | 4,200 |
| Sintered Ore Brick | 2,650 |
| Refined Ore | 1,360 |
| Microcrystalline Ore Plate | 2,270 |
| Raw Mineral Sand equivalent | **5,549,550** |

The coin total independently reconciles with the 161,042,140 figure recorded earlier in the project. Raw equivalents use the four-source 460 / 1,320 plate scenario.

## 4. Material tier structure

| Block | Wood tier | Ore tier |
| --- | --- | --- |
| RV 2–6 | Wood Block | Mineral Sand |
| RV 7–10 | Rough Lumber | Coarse-Sifted Ore |
| RV 11–14 | Standard Planks | Sintered Ore Brick |
| RV 15–18 | Laminated Beams | Refined Ore |
| RV 19–22 | Densified Timber Component | Microcrystalline Ore Plate |

Each tier consumes 8 of the previous tier per unit, except the top tier, which consumes 4. Raw multiplier by tier: 1, 8, 64, 512, 2,048.

## 5. Rewards and conflicts

Every level awards Credits and a consumable package; Prismana Eggs fall at RV 10 (Fenmane), 15, 18 and 22. Credits per level are 100,000 (RV 1–5), 200,000 (6–10), 300,000 (11–15) and 400,000 (16–22), the last corroborating the project's 5.8 million total.

**RV 15 reward conflict.** The two databases disagree on composition, not just wording:

| Item | AniimoTools (28 Nov 2026) | Aniimo Database (th.gl) |
| --- | --- | --- |
| Prismana Egg | ×1 | listed |
| Startrail Sparkle | ×1 | listed |
| Dream Spark | ×1 | ×500 |
| Wishstar | ×500 | not listed |
| Bud Ticket | not listed | ×40 |
| Plant Growth Tonic | ×40 | ×20 |
| Energizing Work Meal | ×20 | listed, no quantity |
| Credits | 300,000 | 300,000 |

AniimoTools' Wishstar and Credits columns are internally consistent with every other level, so the Aniimo Database row appears to have shifted Wishstar into the Dream Spark field. This is a hypothesis, not a resolution; the [RV 15 report](rv15-upgrade-cost-report-2026-12-03.md) now carries both versions.

## 6. Gaps

- Rewards are single-source for 21 of 22 levels.
- Unlock lists per level are not carried in the JSON; the existing [RV progression and modules](../foundations/rv-progression-modules.md) page holds them and is incomplete for RV 11–22.
- RV 21 and RV 22 ore plate counts remain disputed.
- No level has been verified against a live upgrade panel.
- Facility upgrade costs required to produce each tier are separate and are not included in the 161,042,140 figure.

## 7. Sources

1. AniimoTools — RV levels, page dated 28 November 2026: https://aniimotools.dev/systems/homeland/rv-levels/
2. Aniimo Database — RV Level 15: https://aniimo.th.gl/db/rv_levels/rv_level_15
3. Aniiland RV upgrade costs (Planner 3.1.7): https://aniiland.wintira.win/field-library/rv-upgrade-costs
4. AniimoWiki RV planner: https://aniimowiki.dev/homeland/

Last updated: 2026-12-03.
