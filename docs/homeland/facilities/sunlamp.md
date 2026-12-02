# Sunlamp — Complete Facility Audit

**Last updated:** 2026-12-02  
**Current source check:** 2026-11-27 in-game; page snapshot 2026-11-28  
**Research status:** Single-level light-support facility documented; all current light-gated crop and Leisure outputs catalogued  
**Facility class:** Auxiliary Facilities  
**Work ability:** Light Lv1 required  
**Matching personality:** None listed  
**Unlock:** RV Level 9  
**Facility levels:** 1  
**Footprint / Habitability:** Not stated in the current in-game-checked station page; older furniture records list 1×1 and 5 Habitability — retain as data-file-derived pending live confirmation  
**Worker slots:** 1 Light Aniimo  
**Storage:** None  
**E-mode:** Not applicable  
**Coverage:** 9×9 square  
**Placement cap:** 1 at RV9; 2 at RV13; 3 at RV19

## 1. Facility role

The Sunlamp simulates sunlight for plots and facilities around it, but only while a Light Aniimo is assigned and working. It has one level and no recipes of its own. Unlike Heat Furnace and Cooling Unit, it does not change temperature; it provides the separate **Light** climate requirement.

Light-gated production runs at **0% / does not work without a Sunlamp**. The facility supports:
- Farmland crops: Lavender, Grapes, Sorghum, Magic Pumpkin and Memory Lanternfruit.
- Woodland crops: Walnut and Orange Flower.
- Floral Windmill outputs: Scales ×8 and the Resource Detector Lv8 Scales ×12 formula.

The Sunlamp does not consume grid power and is not an E-mode facility. It occupies one Light worker slot while active. No matching personality bonus is listed.

## 2. Unlock, cost and placement progression

| RV level | New Sunlamp placements | Total placement cap | Purchase cost per Sunlamp | Cumulative cost at cap |
| --- | ---: | ---: | ---: | ---: |
| RV9 | 1 | 1 | 15,700 | 15,700 |
| RV13 | +1 | 2 | 15,700 | 31,400 |
| RV19 | +1 | 3 | 15,700 | 47,100 |

The Sunlamp is a one-level item purchased for **15,700 Home Coins** each. The maximum three-Sunlamp layout costs 47,100 Home Coins. There is no upgrade ladder; the cap increases at RV13 and RV19.

**Placement source conflict:** AniimoTools' later in-game check lists 1/2/3 placements at RV9/13/19. Aniimo Pocket's older item summary says “up to 1”. This audit adopts the later 27 November in-game-checked placement table and retains the older one-placement statement as a stale source snapshot.

## 3. Light Aniimo roster

The 27 November 2026 in-game check lists **11 Aniimo/forms** with Light. All listed forms have Light Lv3, although the Sunlamp's minimum requirement is Light Lv1.

**Light Lv3 — 11 forms**
- Fenmane Prismana Form
- Fulmintis Prismana Form
- Glacy Prismana Form
- Glynsera Prismana Form
- Helion
- Hypnyto Prismana Form
- Luminelle Prismana Form
- Lunara
- Melloblum Prismana Form
- Royalby Prismana Form
- Sherro Prismana Form

No Light Lv1 or Lv2 forms are listed in the current in-game roster snapshot. No personality bonus is listed for the Sunlamp.

Staffing:
- Any Light Lv1+ Aniimo can meet the station requirement, but the currently listed Light roster consists of Lv3 forms.
- The Light climate exists only while a Light Aniimo is actively working the Sunlamp.
- Helion or Lunara are accessible non-Prismana Light-capable options in the current roster.

## 4. Coverage and light mechanics

- Coverage is a **9×9 square** around the Sunlamp.
- Any plot or station that overlaps the coverage receives Light; the entire plot does not need to be centred inside the area.
- A field touching the coverage at the edge counts.
- Light is a separate climate condition from temperature. A plot can need Light and also need Warm, Cool, Scorching or Freeze.
- A crop that requires Light does not work without it; unlike temperature mismatch, the recorded no-lamp penalty is 0%.
- The Sunlamp does not accelerate a crop beyond its normal growth timer; it restores the required environment condition.

## 5. Complete current recipes requiring Sunlamp

These are outputs of other facilities that require Light. The Sunlamp itself does not produce them.

| Product | Facility | Input / batch | Additional gate | Sale value | Without Sunlamp |
| --- | --- | --- | --- | ---: | --- |
| Lavender ×7 | Farmland | Seed ×1 | — | 483 | 0% / no work |
| Magic Pumpkin ×8 | Farmland | Seed ×1 | Formula Notes · Magic Pumpkin; seasonal window | 488 | 0% / no work |
| Memory Lanternfruit ×8 | Farmland | Seed ×1 | Formula Notes - Remembrance Lampfruit; seasonal window | 488 | 0% / no work |
| Grapes ×9 | Farmland | Seed ×1 | — | 837 | 0% / no work |
| Sorghum ×10 | Farmland | Seed ×1 | — | 2,480 | 0% / no work |
| Walnut ×6 + Wood Block ×47 | Woodland | Seed ×1 | — | 720 | 0% / no work |
| Orange Flower ×8 + Wood Block ×122 | Woodland | Seed ×1 | — | 1,840 | 0% / no work |
| Scales ×8 | Floral Windmill | Family-only Somniwing, Gracewing or Flutternym; Leisure workload 2,700 | — | 1,680 | 0% / no work |
| Scales ×12 | Floral Windmill | Family-only Somniwing, Gracewing or Flutternym; Leisure workload 2,700 | Resource Detector Lv8 | 2,520 | 0% / no work |

Farmland and Woodland crop growth cycles are 40 minutes in the current record. Floral Windmill Scales are Leisure work: workload 2,700 takes 30 minutes at Leisure Lv3 and 22m30s at Leisure Lv4 before personality modifiers.

## 6. Production dependencies and min-max

The highest listed raw crop sale value in the Light-gated list is Sorghum ×10 (2,480), followed by Orange Flower ×8 (1,840), Scales ×12 (2,520) with Resource Detector Lv8, and Scales ×8 (1,680). These are gross sale values, not net profit. Their seeds, worker time, Floral Windmill family restriction, Wood Block byproducts and downstream recipes must be accounted for.

Key downstream dependencies:
- Grapes → Bouncy Brew Keg (Grape Juice), Blazing Stove (Rich Grape Compote), Claw Game Cooker (Grape Candy) and other drink/food chains.
- Sorghum → Pickling Jar (Sorghum Fermented Mash) → Blazing Stove (Orange Flower Rice Drink, RV22).
- Orange Flower → Jukebox Dryer (Dried Orange Flower) → Blazing Stove (Orange Flower Rice Drink).
- Walnut → Bouncy Brew Keg (Walnut Milk), Joy Wheel Loom (if used as material in other chains) and other downstream recipes.
- Scales → multiple perfume/craft recipes and other processing chains.
- Lavender → Carousel Mill (Lavender Powder) → Claw Game Cooker (Lavender Cookies) and Phonolfactory Table perfume recipes.

**Layout strategy:**
1. Place the Sunlamp to cover the highest-value and most frequently used Light-gated plots first: Sorghum, Grapes, Orange Flower and Walnut.
2. Use the same 9×9 area to cover a Floral Windmill if it is producing Scales; the Leisure job is also Light-gated.
3. Keep seasonal Magic Pumpkin and Memory Lanternfruit plots within Light coverage only while their Formula Notes and seasonal windows are available.
4. At RV13, the second Sunlamp can cover a separate crop/woodland cluster; at RV19, the third can support a dedicated Floral Windmill or a second large crop cluster.
5. Do not assign more Light workers than the number of Sunlamps actively running; one Light Aniimo per active lamp.
6. Since no Light Lv1 or Lv2 forms are listed in the current roster, a Lv3 Light form is the available practical staffing choice. Do not treat its high level as a bonus to the Sunlamp climate; Light remains Light.

The production simulator's 28 November example shows one Sunlamp arranged to cover 22 Farmland plots and three Woodland plots by placing it precisely at the intersection of four plot corners. This is an example layout, not a universal guarantee for every plot geometry; use Edit mode to confirm the actual 9×9 overlap.

## 7. Source conflicts and validation status

- AniimoTools' Sunlamp page is marked “In the game · checked 27 Nov 2026” and lists one level, RV9 unlock, 15,700 Home Coin cost, Light Lv1 requirement, 11 Light-capable forms, 9×9 coverage, 1/2/3 placement caps and all nine dependent outputs.
- The current production simulator confirms the 9×9 area, Light worker requirement, light-gated crop/Floral Windmill outputs and that these recipes do not work without the lamp.
- Aniimo Pocket independently lists the Sunlamp's 15,700 Home Coin purchase price and +5 Comfort, but its “up to 1” placement statement conflicts with the later in-game-checked RV9/13/19 placement table.
- Wikily independently lists the one-level RV9 unlock, 15,700 Home Coin cost, Light Lv1 requirement and 9×9 area.

### Open verification tasks

1. Confirm the RV13 and RV19 additional Sunlamp placements in the live Home furniture count.
2. Verify +5 Comfort in the current Furniture Details panel; it is reported by Aniimo Pocket but not listed in the current station table.
3. Confirm the 9×9 edge-intersection rule in Edit mode and test diagonal corner-only contact.
4. Measure how many Farmland/woodland plots a Sunlamp can cover in common Home layouts, rather than relying only on the 22+3 simulator example.
5. Verify whether the Sunlamp's light persists through worker hunger, sickness, travel and Home events.
6. Confirm current Formula Note acquisition and seasonal availability for Magic Pumpkin and Memory Lanternfruit.
7. Recheck the Scales ×12 Resource Detector Lv8 gate and family-only worker restriction after the next patch.

## 8. Source register

1. AniimoTools — Sunlamp, 27 November 2026 in-game check; page snapshot 28 November: https://aniimotools.dev/systems/homeland/stations/sunlamp/  
   Primary source for Light roster, one-level facility, cost, placement, 9×9 range and all dependent outputs.
2. AniimoTools — Home Production Simulator, 28 November 2026: https://aniimotools.dev/systems/homeland/production-simulator/  
   Light requirement, 9×9 coverage and optimized layout example.
3. AniimoTools — Crops & Facilities: https://aniimotools.dev/systems/homeland/crops-and-facilities/  
   Current crop and placement tables.
4. Aniimo Pocket — Sunlamp: https://www.aniimopocket.com/items/sunlamp/  
   Independent 15,700 Home Coin price, +5 Comfort and older placement count.
5. Wikily — Sunlamp: https://wikily.gg/aniimo/homeland-furniture/sunlamp/  
   Independent RV9 unlock, 15,700 Home Coin cost, Light Lv1 requirement and 9×9 coverage.
6. Aniimo Camp — Home Recipes: https://aniimocamp.com/library/system-recipes/  
   Independent light-gated crop and Leisure output cross-check.

**Version discipline:** This record was last updated 2026-12-02. Preserve source publication/check dates above. Every substantive revision must refresh the Last updated date and current revision metadata, while retaining original source dates in history. Synchronize Notion, GitHub and Dropbox in the same work pass.
