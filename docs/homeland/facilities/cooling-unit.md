# Cooling Unit — Complete Facility Audit

**Last updated:** 2026-12-02  
**Current source check:** 2026-11-27 in-game; page snapshot 2026-11-28  
**Research status:** Single-level environmental facility documented; Ice ability-to-temperature mapping and all current dependent recipes catalogued  
**Facility class:** Auxiliary Facilities  
**Work ability:** Ice Lv1 required; Ice Lv2 sets Freeze  
**Matching personality:** None listed  
**Unlock:** RV Level 7  
**Facility levels:** 1  
**Footprint / Habitability:** Not stated in the current in-game-checked station page; do not infer  
**Worker slots:** 1 Ice Aniimo  
**Storage:** None  
**E-mode:** Not applicable  
**Coverage:** 9×9 square  
**Placement cap:** 1 at RV7; 2 at RV13; 3 at RV17

## 1. Facility role

The Cooling Unit lowers the climate of nearby plots and facilities, but only while an Ice Aniimo is assigned and working. It has one level and no recipes of its own. Its effect supports cold-preferring Farmland, Woodland, Starfall Hammock and Tidewhisper Sandcastle outputs.

The Ice worker's ability level determines the temperature:
- Ice Lv1: **Cool (−1)**.
- Ice Lv2 or higher: **Freeze (−2)**.

A Cooling Unit does not consume power and is not an E-mode facility. It occupies one Ice worker slot while active. No matching personality bonus is listed.

## 2. Unlock, cost and placement progression

| RV level | New Cooling Unit placements | Total placement cap | Purchase cost per Unit | Cumulative cost at cap |
| --- | ---: | ---: | ---: | ---: |
| RV7 | 1 | 1 | 8,200 | 8,200 |
| RV13 | +1 | 2 | 8,200 | 16,400 |
| RV17 | +1 | 3 | 8,200 | 24,600 |

The Cooling Unit is a one-level item purchased for **8,200 Home Coins** each. Three units at the RV17 cap cost 24,600 Home Coins. This is a placement expansion, not a facility upgrade ladder.

## 3. Ice Aniimo roster and temperature selection

The 27 November 2026 in-game check lists **30 Aniimo/forms** with Ice:

**Ice Lv4 — 3 forms**
- Glynsera Prismana Form
- Jabster Prismana Form
- Sugartini Prismana Form

**Ice Lv3 — 9 forms**
- Geoclaw
- Glynsera
- Glynsera Nighttime Form
- Jabster
- Jabster Rainfall Form
- Prawnch
- Stellarys Prismana Form
- Sugarslime
- Sugartini

**Ice Lv2 — 9 forms**
- Bouldus Snowfield Form
- Fenrier
- Fenrier Nighttime Form
- Glacy
- Pawney Snowfield Form
- Pomawk Snowfield Form
- Rookey Snowfield Form
- Turbo Plateau Form
- Waleetle Snowfield Form

**Ice Lv1 — 9 forms**
- Baleetle Snowfield Form
- Bonesky
- Bonesky Nighttime Form
- Helmut Snowfield Form
- Nimbi Plateau Form
- Pomegg Snowfield Form
- Pranky Snowfield Form
- Skippy Snowfield Form
- Sugarfish

Staffing choices:
- Use Ice Lv1 when Cool (−1) is sufficient.
- Use Ice Lv2+ when Freeze (−2) is required.
- Ice Lv3 or Lv4 does not create a colder setting than Freeze; no reason to reserve a rare Lv4 solely for climate if an Ice Lv2 worker can provide −2.
- The climate disappears if no Ice Aniimo is actively working the Unit.

## 4. Coverage and climate mechanics

- Coverage is a **9×9 square** around the Cooling Unit.
- Any plot or station that overlaps the coverage receives its climate; the entire plot does not need to be centred inside the area.
- A field touching the coverage at the edge counts.
- Climate effects combine in overlapping zones according to their signed temperature values. Example: Freeze (−2) overlapping Warm (+1) creates Cool (−1) in the shared area.
- The Cooling Unit does not make a field grow instantly. It restores the correct environment multiplier; growth timers, crop preparation, planting, watering, harvesting and hauling remain separate.

Environmental growth multipliers from the current climate model:
- Correct climate: 100%.
- One temperature step away: 80%.
- Two steps away: 50%.
- More than two steps away: 20%.
- Light-gated crops with no Sunlamp: 0% / no work.

The 80%/50% penalties are confirmed by the current in-game-checked crop table for the listed recipes. The general climate-distance ladder is a derived model; validate unusual overlaps and patch-specific exceptions in the client.

## 5. Complete current recipes requiring Cooling Unit

These are outputs of other facilities that require Cool or Freeze to run at full speed. The Cooling Unit itself does not produce them.

| Product | Facility | Input / batch | Climate | Speed without correct climate | Sale value |
| --- | --- | --- | --- | ---: | ---: |
| Rose ×8 | Farmland | Seed ×1 | Cool −1 | 80% | 312 |
| Strawberry ×8 | Farmland | Seed ×1 | Cool −1 | 80% | 488 |
| Ginseng ×3 | Farmland | Seed ×1 | Cool −1 | 80% | 840 |
| Cranberry ×7 | Farmland | Seed ×1 | Freeze −2 | 50% | 1,470 |
| Strawberry ×26 (Quick) | Farmland; Ecological Module Lv7 | Seed ×1 | Cool −1 | 80% | 1,586 |
| Apple ×8 + Wood Block ×21 | Woodland | Seed ×1 | Cool −1 | 80% | 312 |
| Maple Syrup ×9 + Wood Block ×21 | Woodland | Seed ×1 | Freeze −2 | 50% | 315 |
| Maple Syrup ×30 + Wood Block ×75 (Quick) | Woodland; Ecological Module Lv6 | Seed ×1 | Freeze −2 | 50% | 1,050 |
| Star ×2 | Starfall Hammock; family-only Stellarys/Celestis | Leisure workload 2,700 | Cool −1 | 80% | 780 |
| Sweet Cone ×2 | Tidewhisper Sandcastle; family-only Sugartini/Sugarslime/Sugarfish | Leisure workload 2,700 | Freeze −2 | 50% | 2,532 |

Crop growth cycle is 40 minutes in the current record. Starfall Hammock and Tidewhisper Sandcastle are Leisure work jobs, not timed crop growth: workload 2,700 takes 30 minutes at Leisure Lv3 and 22m30s at Leisure Lv4 before any personality modifier.

## 6. Production implications and min-max layout

The Cooling Unit is essential for cold-dependent crops and products. Cranberry and Maple Syrup require Freeze (−2); without it their recorded growth speed falls to 50%. Rose, Strawberry, Ginseng, Apple and Star require Cool (−1); without it they run at 80%. Sweet Cone from Tidewhisper Sandcastle requires Freeze and falls to 50% without it.

**Efficient climate layout:**
- One Ice Lv2+ Cooling Unit can set Freeze (−2) across its 9×9 zone.
- One Ice Lv1 Cooling Unit sets Cool (−1) without needing a Heat Furnace.
- If Warm (+1) is also required, a Heat Furnace can overlap a Freeze (−2) Cooling Unit; the shared area becomes Cool (−1). This can create Cool, Freeze and Warm zones with fewer separate climate pieces.
- Use the overlap to support Rose/Apple/Strawberry/Ginseng/Star in the Cool band, Maple/Cranberry/Sweet Cone in the Freeze band, and Chestnut/Cherry Blossom in the Warm band.
- Avoid placing a Cool crop in the full Freeze area or a Freeze crop in the Warm/Cool overlap; the temperature is determined by the final combined setting.

**Worker allocation:**
- One Ice Aniimo is occupied per active Cooling Unit. Use Ice Lv2 only when Freeze is required; otherwise Ice Lv1 is sufficient.
- No personality bonus is listed, so a rare personality should not be reserved for this station.
- If multiple climate zones are required at once, use the Heat Furnace overlap method to reduce the number of separate Ice workers.

## 7. Source conflicts and validation status

- AniimoTools' Cooling Unit page is marked “In the game · checked 27 Nov 2026” and lists one level, RV7 unlock, 8,200 Home Coin cost, Ice Lv1–2 requirement, 30 Ice-capable forms, 9×9 coverage and all 10 dependent output rows.
- The current production simulator confirms the 9×9 climate zone, Ice staffing, Cool (−1) and Freeze (−2) output states, overlapping climate arithmetic and environmental speed multipliers.
- GameWith confirms the in-game description, RV7 unlock, 8,200 Home Coin cost and Ice ability.
- AniimoTools' current placement table lists 1/2/3 units at RV7/13/17. Older furniture pages that do not list the additional placement increases are incomplete snapshots.

### Open verification tasks

1. Confirm in the live client that Ice Lv1 produces Cool (−1) and Ice Lv2+ produces Freeze (−2), with no further decrease above −2.
2. Verify the Unit remains active only while the assigned Ice Aniimo is working and measure interruptions from hunger, sickness or events.
3. Confirm the 9×9 edge-intersection rule in Edit mode and test whether diagonal corner-only contact counts.
4. Test overlapping Freeze (−2) and Warm (+1) zones to verify the exact Cool (−1) result in the live client.
5. Check whether multiple Cooling Units of the same temperature stack or simply maintain the same setting.
6. Verify current placement caps at RV21 and RV22; the current table carries forward three from RV17.
7. Recheck the current cold-dependent crop and Leisure output list after the next patch.

## 8. Source register

1. AniimoTools — Cooling Unit, 27 November 2026 in-game check; page snapshot 28 November: https://aniimotools.dev/systems/homeland/stations/cooling-unit/  
   Primary source for Ice roster, 1-level facility, costs, placement, 9×9 range and all dependent products.
2. AniimoTools — Home Production Simulator, 28 November 2026: https://aniimotools.dev/systems/homeland/production-simulator/  
   Climate level mapping, overlapping temperature arithmetic, coverage and environmental speed multipliers.
3. GameWith — Cooling Unit: https://gamewith.ai/aniimo/en/facilities/cooling-unit  
   Independent item description, Ice ability and RV7/8,200 unlock.
4. AniimoTools — Crops & Facilities: https://aniimotools.dev/systems/homeland/crops-and-facilities/  
   Current crop and placement tables.
5. Aniimo Camp — Home Recipes: https://aniimocamp.com/library/system-recipes/  
   Independent environmental recipe and Leisure output cross-check.

**Version discipline:** This record was last updated 2026-12-02. Preserve source publication/check dates above. Every substantive revision must refresh the Last updated date and current revision metadata, while retaining original source dates in history. Synchronize Notion, GitHub and Dropbox in the same work pass.
