# Heat Furnace — Complete Facility Audit

**Last updated:** 2026-12-02  
**Current source check:** 2026-11-27 in-game; page snapshot 2026-11-28  
**Research status:** Single-level environmental facility documented; Fire ability-to-temperature mapping and all current dependent recipes catalogued  
**Facility class:** Auxiliary Facilities  
**Work ability:** Fire Lv1 required; Fire Lv2 raises the setting to Scorching  
**Matching personality:** None listed  
**Unlock:** RV Level 7  
**Facility levels:** 1  
**Footprint / Habitability:** Not stated in the current in-game-checked station page; do not infer  
**Worker slots:** 1 Fire Aniimo  
**Storage:** None  
**E-mode:** Not applicable  
**Coverage:** 9×9 square  
**Placement cap:** 1 at RV7; 2 at RV12; 3 at RV17

## 1. Facility role

The Heat Furnace raises the climate of the plots and facilities around it, but only while a Fire Aniimo is assigned and working. It has one level and no recipes of its own. Its effect is environmental support for Farmland, Woodland, Starfall Hammock and Tidewhisper Sandcastle outputs.

The Fire worker's ability level determines the temperature:
- Fire Lv1: **Warm (+1)**.
- Fire Lv2 or higher: **Scorching (+2)**.

A Heat Furnace does not consume power and is not an E-mode facility. It does consume one Fire worker slot while active. There is no matching personality bonus listed.

## 2. Unlock, cost and placement progression

| RV level | New Furnace placements | Total placement cap | Purchase cost per Furnace | Cumulative cost at cap |
| --- | ---: | ---: | ---: | ---: |
| RV7 | 1 | 1 | 8,200 | 8,200 |
| RV12 | +1 | 2 | 8,200 | 16,400 |
| RV17 | +1 | 3 | 8,200 | 24,600 |

The Furnace is a one-level item purchased for **8,200 Home Coins** each. The maximum three-Furnace layout costs 24,600 Home Coins before any other climate facility. The cap is based on RV progression, not a Furnace upgrade ladder.

## 3. Fire Aniimo roster and temperature selection

The 27 November 2026 in-game check lists 25 Fire-capable Aniimo/forms:

**Fire Lv4 — 4 forms**
- Infergon Prismana Form
- Magmarex Prismana Form
- Scorchhowl Prismana Form
- Sparkelf Prismana Form

**Fire Lv3 — 10 forms**
- Ekrim Prismana Form
- Flamerion
- Ignitis Prismana Form
- Infergon
- Inferlupa Prismana Form
- Magmarex
- Scorchhowl
- Scorchhowl Highland Form
- Scorchhowl Thunderstorm Form
- Sparkelf

**Fire Lv2 — 7 forms**
- Flameruff
- Flameruff Highland Form
- Ignitis Highland Form
- Inferlupa
- Lavazar
- Sparki
- Squashel

**Fire Lv1 — 4 forms**
- Emberpup
- Emberpup Highland Form
- Squarrel
- Wisptis Highland Form

Staffing choices:
- Use a Fire Lv1 worker when Warm (+1) is sufficient.
- Use any Fire Lv2+ worker when Scorching (+2) is required.
- Fire Lv3 or Lv4 does not create a higher climate setting than Scorching; no reason to reserve a rare Lv4 solely for temperature if a Fire Lv2 worker can provide the required +2.
- The climate disappears if no Fire Aniimo is actively working the Furnace.

## 4. Coverage and climate mechanics

- Coverage is a **9×9 square** around the Furnace.
- Any plot or station that overlaps the coverage receives its climate; the entire plot does not need to be centred inside the area.
- A field touching the coverage at the edge counts.
- Climate effects combine in overlapping zones according to their signed temperature values. Example: Freeze (−2) overlapping Warm (+1) creates Cool (−1) in the shared area.
- The Heat Furnace does not make a field grow instantly. It restores the correct environment multiplier; growth timers, crop preparation, planting, watering, harvesting and hauling remain separate.

Environmental growth multipliers from the current climate model:
- Correct climate: 100%.
- One temperature step away: 80%.
- Two steps away: 50%.
- More than two steps away: 20%.
- Light-gated crops with no Sunlamp: 0% / no work.

The 80%/50% penalties are confirmed by the current in-game-checked crop table for the listed recipes. The general climate-distance ladder is a derived model; validate unusual overlaps and any patch-specific exceptions in the client.

## 5. Complete current recipes requiring Heat Furnace

These are outputs of other facilities that require Warm or Scorching to run at full speed. The Furnace itself does not produce them.

| Product | Facility | Input / batch | Climate | Speed without correct climate | Sale value |
| --- | --- | --- | --- | ---: | ---: |
| Sugarcane ×6 | Farmland | Seed ×1 | Scorching +2 | 50% | 486 |
| Agave ×6 | Farmland | Seed ×1 | Scorching +2 | 50% | 1,440 |
| Agave ×10 (Quick) | Farmland; Ecological Module Lv9 | Seed ×1 | Scorching +2 | 50% | 2,400 |
| Cherry Blossom ×7 | Woodland | Seed ×1 | Warm +1 | 80% | 308 |
| Palm Bark ×6 | Woodland | Seed ×1 | Scorching +2 | 50% | 720 |
| Chestnut ×7 | Woodland | Seed ×1 | Warm +1 | 80% | 700 |
| Natural Rubber ×3 | Woodland | Seed ×1 | Scorching +2 | 50% | 1,110 |
| Coconut ×5 | Woodland | Seed ×1 | Scorching +2 | 50% | 1,100 |
| Cocoa ×6 | Woodland | Seed ×1 | Scorching +2 | 50% | 1,860 |
| Coconut ×8 (Quick) | Woodland; Ecological Module Lv8 | Seed ×1 | Scorching +2 | 50% | 1,760 |
| Gold-Speck Cap ×8 | Starfall Hammock; family-only Pouchwisp/Coinwisp | Leisure workload 2,700 | Warm +1 | 80% | 2,312 |
| Pearl ×2 | Tidewhisper Sandcastle; family-only Sherro/Sheldon/Shelly | Leisure workload 2,700 | Warm +1 | 80% | 900 |

Crop growth cycle is 40 minutes in the current record. Starfall Hammock and Tidewhisper Sandcastle are Leisure work jobs, not timed crop growth: workload 2,700 takes 30 minutes at Leisure Lv3 and 22m30s at Leisure Lv4 before any personality modifier.

## 6. Production implications and min-max layout

The Furnace is required for high-volume Scorching crops and for keeping Warm crops at full speed. The highest-value Scorching outputs in this table include Agave ×10 Quick (2,400), Cocoa ×6 (1,860), Agave ×6 (1,440), Natural Rubber ×3 (1,110), Coconut ×5 (1,100) and Palm Bark ×6 (720). These are gross sale values, not net profit; the relevant crop or Woodland chain still has seed cost, Wood Block byproducts, growth time and hauling.

**Efficient climate layout:**
- One Fire Lv2+ Furnace can set Scorching (+2) for the whole 9×9 zone; a second Furnace is not required just to make the same area hotter.
- A Fire Lv1 Furnace provides Warm (+1) and can be combined with a Cooling Unit set to Freeze (−2). Their overlap becomes Cool (−1), allowing one climate layout to cover Warm, Cool and Freeze crops in adjacent/overlapping zones.
- Use the Heat Furnace + Cooling Unit overlap deliberately: place the Warm and Freeze zones so the shared band covers Rose/Apple/Strawberry/Ginseng/Star while the outer zones cover Chestnut/Cherry Blossom and Maple/Cranberry/Sweet Cone respectively.
- Do not assume a Scorching (+2) Furnace is needed for Warm (+1) crops if the zone is otherwise too hot; climate values are signed, so over-heating can move a field away from its required setting.

**Worker allocation:**
- One Fire Aniimo is occupied per active Furnace. If the Home needs two climate zones at once (e.g. Scorching and a Warm/Freeze overlap), plan separate Furnace posts.
- The Fire worker does not gain a personality bonus at the Furnace; choose the lowest level that achieves the required temperature.
- A Fire Lv2 worker can provide Scorching while a Fire Lv1 worker can separately provide Warm if two Furnace placements are available.

## 7. Source conflicts and validation status

- AniimoTools' Heat Furnace page is marked “In the game · checked 27 Nov 2026” and lists one level, RV7 unlock, 8,200 Home Coin cost, Fire Lv1 required, 25 Fire-capable forms, 9×9 coverage and all 12 dependent output rows.
- The current production simulator confirms the 9×9 climate zone, Fire staffing, Warm (+1) and Scorching (+2) output states, and overlapping climate arithmetic.
- GameWith confirms the in-game description, RV7 unlock, 8,200 Home Coin cost and Fire ability.
- Daily Aniimo's 14 October guide independently describes the Furnace's Warm and Scorching use cases, but the later in-game-checked record is preferred for exact recipe yields and current placement counts.

### Open verification tasks

1. Confirm in the live client that Fire Lv1 produces Warm (+1) and Fire Lv2+ produces Scorching (+2), with no further increase above +2.
2. Verify the Furnace remains active only while the assigned Fire Aniimo is working and measure any interruption from hunger, sickness or events.
3. Confirm the 9×9 edge-intersection rule in Edit mode and test whether diagonal corner-only contact counts.
4. Test overlapping Warm and Freeze zones to verify the exact −1 Cool result in the live client.
5. Check whether multiple Furnaces of the same temperature stack or simply maintain the same setting.
6. Verify current placement caps at RV21 and RV22; the current table carries forward three from RV17.
7. Recheck the current crop list and any new seasonal or event recipes that may require heat.

## 8. Source register

1. AniimoTools — Heat Furnace, 27 November 2026 in-game check; page snapshot 28 November: https://aniimotools.dev/systems/homeland/stations/heat-furnace/  
   Primary source for Fire roster, 1-level facility, costs, placement, 9×9 range and all dependent products.
2. AniimoTools — Home Production Simulator, 28 November 2026: https://aniimotools.dev/systems/homeland/production-simulator/  
   Climate level mapping, overlapping temperature arithmetic, coverage and environmental speed multipliers.
3. GameWith — Heat Furnace: https://gamewith.ai/aniimo/en/facilities/heat-furnace  
   Independent item description, Fire ability and RV7/8,200 unlock.
4. Daily Aniimo — Heat Furnace guide, updated 14 October 2026: https://dailyaniimo.com/homeland/facilities/heat-furnace  
   Independent Warm/Scorching use cases and crop list.
5. AniimoTools — Crops & Facilities: https://aniimotools.dev/systems/homeland/crops-and-facilities/  
   Current crop and placement tables.
6. Aniimo Camp — Home Recipes: https://aniimocamp.com/library/system-recipes/  
   Independent environmental recipe and Leisure output cross-check.

**Version discipline:** This record was last updated 2026-12-02. Preserve source publication/check dates above. Every substantive revision must refresh the Last updated date and current revision metadata, while retaining original source dates in history. Synchronize Notion, GitHub and Dropbox in the same work pass.
