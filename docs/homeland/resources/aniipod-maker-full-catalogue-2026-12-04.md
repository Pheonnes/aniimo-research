# Aniipod Maker — Complete Capture-Device Recipe Catalogue

**Snapshot:** 2026-12-04  
**Scope:** Three current capture-device formulas, Mine input dependencies, Lightning staffing and Electric execution.

## Canonical recipe catalogue

| Formula | Maker level / RV | Mine input per batch | Output | Workload | Required Lightning | Sale value |
|---|---|---|---|---:|---:|---|
| Aniipod | Lv1 / RV3 | Rock ×12 | Aniipod ×1 | 1,800 | Lv1 | Not listed |
| Aniipod Pro | Lv2 / RV6 | Clay ×10 | Aniipod Pro ×1 | 2,250 | Lv2 | Not listed |
| Aniipod Mega | Lv3 / RV9 | Shell ×6 | Aniipod Mega ×1 | 2,700 | Lv3 | Not listed |

Each batch produces one capture device. No byproduct is listed. These are capture utility items, not direct Home Coin products.

## Facility progression

| Level | RV unlock | Upgrade cost | Cumulative path | Power draw |
|---|---:|---:|---:|---:|
| 1 | RV3 | Initial build 400 | 400 | 30 |
| 2 | RV6 | 4,200 | 4,600 | 60 |
| 3 | RV9 | 24,000 | 28,600 | 90 |

- Full upgrade path: 28,600 Home Coins; source direct-buy Level 3 price also 28,600.
- One placement, one worker slot and output storage listed as 20.
- Footprint 4.5 × 4.5; Habitability 10.
- E-mode unlocks at RV12.

## Staffing and Electric execution

**Work ability:** Lightning. **Matching personality:** None listed. Do not assign a personality bonus that the facility source does not report.

| Recipe | Workload | Lightning required | Required-level staffed time | Lightning Lv4 staffed time |
|---|---:|---:|---:|---:|
| Aniipod | 1,800 | Lv1 | 30m | 12m |
| Aniipod Pro | 2,250 | Lv2 | 30m | 16m 40s |
| Aniipod Mega | 2,700 | Lv3 | 30m | 22m 30s |

E-mode unlocks at RV12 and uses a fixed timer across all three formulas: 30 minutes at 100% supply and 25 minutes at 120%. Power draw is 30 / 60 / 90 at Maker Levels 1–3.

A Lightning Lv4 worker is faster than E-mode for all three recipes. E-mode is useful when freeing the Lightning Aniimo for another facility or when unattended production is preferred and power is available. It is not the speed-max option for one Maker.

## Mine input chain

| Capture item | Mine source | Mine output per batch | Mine workload | Earth Lv4 Mine time | Mine batches per Maker batch |
|---|---|---:|---:|---:|---:|
| Aniipod | Mine Lv1 Rock | Rock ×6 | 900 | 6m | 2 |
| Aniipod Pro | Mine Lv2 Clay | Clay ×10 | 2,250 | 16m 40s | 1 |
| Aniipod Mega | Mine Lv3 Shell | Shell ×6 | 2,250 | 16m 40s | 1 |

Aniipod consumes 12 Rock while a Mine Lv1 Rock batch yields 6, so it needs two Mine batches. Pro and Mega each use one corresponding Mine batch.

Simplified serial lower bounds with no inventory, Earth Lv4 Mine and Lightning Lv4 Maker staffing:
- Aniipod: 12m Rock mining + 12m Maker work = 24m.
- Aniipod Pro: 16m40s mining + 16m40s Maker work = 33m20s.
- Aniipod Mega: 16m40s mining + 22m30s Maker work = 39m10s.

These omit hauling, travel, food, downtime, power and competing Mine uses. Existing stock or overlapping mining/processing changes elapsed time. Mineral Sand is a Mine byproduct, not an Aniipod Maker ingredient.

## Capture utility and limits

The facility is a conversion point for capture supplies. The community capture guide reports Aniipod as baseline, Aniipod Pro at 1.5× and Aniipod Mega at 2× catch rate. Those multipliers are reference-guide values, not controlled tests in this audit. Hyper, Trace and Ultra are other Aniipod models with different functions and are not produced by this Maker.

Practical allocation:
- Use a Lightning Lv4 worker when Maker speed matters; no personality-specific bonus is documented.
- Pro and Mega require their corresponding Mine tiers and stock buffers.
- Aniipod consumes twice the output of one Mine Rock batch.
- Use E-mode to free a Lightning worker, not to maximize single-station speed.
- Keep capture-device stock aligned to actual catching needs; no sale value is listed.

## Data boundaries and unresolved fields

- Catch-rate multipliers remain community-guide figures.
- No Co-op Store sale value is listed for the three outputs.
- Mine input acquisition and hauling are separate from Maker work time.
- Storage is listed as 20; unit semantics and full-buffer behavior remain unresolved.
- No new gameplay tests were performed.

## Sources

- [AniimoTools — Aniipod Maker](https://aniimotools.dev/systems/homeland/stations/aniipod-maker/)
- [Aniimo Camp — Home Recipes](https://aniimocamp.com/library/system-recipes/)
- [Aniimoplay — Aniipod Maker](https://aniimoplay.com/homeland/facilities/aniipod-maker)
- [AniimoVerse — Catching guide](https://www.aniimoverse.com/guides/catching)
- [AniimoTools — Mine](https://aniimotools.dev/systems/homeland/stations/mine/)
- Facility source ledger: `docs/homeland/facilities/aniipod-maker.md`

Last organized: 2026-12-04.
