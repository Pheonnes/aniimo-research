# Tidewhisper Sandcastle — Complete Facility Audit

**Last updated:** 2026-12-02  
**Current source check:** 2026-11-27 in-game; page snapshot 2026-11-28  
**Research status:** Five-level Leisure facility documented; all five outputs, family restrictions, Resource Detector gates and environmental dependencies reconciled  
**Facility class:** Materials Production / Leisure facility  
**Work ability:** Leisure Lv1–3  
**Matching personality:** Judicious (+20% work efficiency)  
**Unlock:** RV Level 5  
**Facility levels:** 5 (RV5, RV8, RV13, RV20, RV22)  
**Footprint / Habitability:** Not shown in the later in-game-checked station table; retain older data-file values only if separately verified  
**Worker slots:** 1 Leisure Aniimo  
**Output storage:** 200 at Level 1; 460 at Level 2+  
**E-mode:** Not applicable  
**Placement cap:** 1 at RV5; 2 from RV14

## 1. Facility role

The Tidewhisper Sandcastle is a Leisure facility that gathers Sea Salt, Pearl and Sweet Cone. Each recipe is family-locked: only specific Aniimo families can run the corresponding activity, regardless of their Leisure level. The facility has five levels and five current recipe entries.

Judicious Aniimo work 20% faster at the Tidewhisper Sandcastle. Judicious also benefits the Crafting Table and Nimbus Bed. The facility has one worker slot, no input ingredients and no E-mode. It produces raw resource outputs that are used by multiple processing chains.

## 2. Levels, unlocks, costs and capacity

| Facility level | RV unlock | Upgrade cost | Cumulative upgrade path | Output storage | New recipe |
| --- | ---: | ---: | ---: | ---: | --- |
| 1 | 5 | Initial build 1,500 | 1,500 | 200 | Sea Salt ×10 |
| 2 | 8 | 9,800 | 11,300 | 460 | Sea Salt ×23 (Resource Detector Lv2) |
| 3 | 13 | 81,000 | 92,300 | 460 | Pearl ×2 |
| 4 | 20 | 486,800 | 579,100 | 460 | Pearl ×4 (Resource Detector Lv9) |
| 5 | 22 | 2,280,000 | 2,859,100 | 460 | Sweet Cone ×2 |

The full sequential upgrade path is **2,859,100 Home Coins** (1,500 + 9,800 + 81,000 + 486,800 + 2,280,000). The Furniture Store's Level 5 direct-buy price is 2,291,300, which is separate from the sequential upgrade sum.

Placement capacity:
- RV5–13: 1 Sandcastle.
- RV14 onward: 2 Sandcastles.

The second placement unlocks at RV14, before the facility's later Level 4 and Level 5 upgrades. At RV22, two Level 5 Sandcastles can operate in parallel if enough family-eligible Leisure Aniimo are available.

## 3. Complete recipe catalogue

| Recipe | Unlock / Facility level | Family restriction | Inputs | Workload | Required Leisure | Sale value |
| --- | --- | --- | --- | ---: | ---: | ---: |
| Sea Salt ×10 | RV5 / Lv1 | Panpanta, Piopiota, Popota or Susuta | None | 1,800 | Lv1 | 160 |
| Sea Salt ×23 | RV8 / Lv2; Resource Detector Lv2 | Panpanta, Piopiota, Popota or Susuta | None | 2,250 | Lv2 | 368 |
| Pearl ×2 | RV13 / Lv3 | Sherro, Sheldon or Shelly | None | 2,700 | Lv3 | 900 |
| Pearl ×4 | RV20 / Lv4; Resource Detector Lv9 | Sherro, Sheldon or Shelly | None | 2,700 | Lv3 | 1,800 |
| Sweet Cone ×2 | RV22 / Lv5 | Sugartini, Sugarslime or Sugarfish | None | 2,700 | Lv3 | 2,532 |

Environmental requirements:
- Pearl ×2 requires Warm (+1) from a Heat Furnace; without the correct climate it runs at 80%.
- Sweet Cone ×2 requires Freeze (−2) from a Cooling Unit; without the correct climate it runs at 50%.
- Sea Salt recipes have no listed climate requirement.

No recipe uses raw material inputs. The output is gathered by the assigned family Aniimo.

## 4. Leisure worker roster and family restrictions

The current in-game check lists 15 forms for the Sandcastle's family-locked Leisure tasks:

**Leisure Lv4 — 3 forms**
- Panpanta Prismana Form
- Sherro Prismana Form
- Sugartini Prismana Form

**Leisure Lv3 — 7 forms**
- Panpanta
- Piopiota
- Piopiota Nighttime Form
- Sherro
- Sherro Thunderstorm Form
- Sugarslime
- Sugartini

**Leisure Lv2 — 2 forms**
- Popota
- Sheldon

**Leisure Lv1 — 3 forms**
- Shelly
- Sugarfish
- Susuta

### Family-locked recipe eligibility

| Output | Eligible Aniimo | Minimum listed Leisure |
| --- | --- | ---: |
| Sea Salt ×10 / ×23 | Panpanta, Piopiota, Popota, Susuta | Lv1 / Lv2 by recipe |
| Pearl ×2 / ×4 | Sherro, Sheldon, Shelly | Lv3 |
| Sweet Cone ×2 | Sugartini, Sugarslime, Sugarfish | Lv3 |

The assigned Aniimo must meet both conditions: it must be in the eligible family list and have sufficient Leisure ability. A high-level Leisure Aniimo from another family cannot replace the named family.

## 5. Worker rates, personality and derived batch times

Leisure work rates:

| Recipe asks for | Leisure Lv1 | Leisure Lv2 | Leisure Lv3 | Leisure Lv4 |
| --- | ---: | ---: | ---: | ---: |
| Leisure Lv1 | 60 work/min | 90 work/min | 120 work/min | 150 work/min |
| Leisure Lv2 | 45 work/min | 75 work/min | 105 work/min | 135 work/min |
| Leisure Lv3 | 30 work/min | 60 work/min | 90 work/min | 120 work/min |

Modifiers:
- Judicious personality: ×1.2 work efficiency at Tidewhisper Sandcastle, Nimbus Bed and Crafting Table.
- Empty food bowl: ×0.2 work rate.
- Energizing Work Meal speeds worked recipes; Plant Growth Tonic affects timed crop growth instead.

**Derived batch times without personality or food modifiers:**

| Recipe | At recommended level | At Leisure Lv4 |
| --- | ---: | ---: |
| Sea Salt ×10 — 1,800 / Lv1 | 30m | 12m |
| Sea Salt ×23 — 2,250 / Lv2 | 30m | 16m 40s |
| Pearl ×2 — 2,700 / Lv3 | 30m | 22m 30s |
| Pearl ×4 — 2,700 / Lv3 | 30m | 22m 30s |
| Sweet Cone ×2 — 2,700 / Lv3 | 30m | 22m 30s |

With Judicious personality, divide those times by 1.2:
- Sea Salt ×10 at Leisure Lv4 + Judicious: 10m.
- Sea Salt ×23 at Leisure Lv4 + Judicious: 13m53s.
- Pearl ×2/×4 or Sweet Cone ×2 at Leisure Lv4 + Judicious: 18m45s.

A Leisure Lv4 Judicious worker is the fastest option, but the eligible family restriction remains the primary staffing constraint.

## 6. Output efficiency and min-max

### Sea Salt: Quick Recipe ×23

- Base Sea Salt: 10 output for 1,800 work.
- Quick Sea Salt: 23 output for 2,250 work, unlocked at Resource Detector Lv2.
- Output increases by 130% (2.3×) while workload increases by only 25%.
- At Leisure Lv4, base recipe takes 12m for 10 salt (50 salt/min); Quick takes 16m40s for 23 salt (82.8 salt/min).
- At Leisure Lv4 + Judicious, the times are 10m and about 13m53s; the throughput ratio is unchanged.
- Raw sale values are 160 vs 368. At Leisure Lv4 + Judicious, the theoretical facility-only gross sale rates are 960 Home Coins/hour vs about 1,590 Home Coins/hour.

The Quick Sea Salt formula is therefore the preferred salt-production recipe once Resource Detector Lv2 is unlocked, provided the eligible family worker is available.

### Pearl: Resource Detector Lv9 ×4

- Pearl ×2 and Pearl ×4 both cost 2,700 work and require Leisure Lv3.
- Resource Detector Lv9 doubles output from two to four without increasing workload.
- At Leisure Lv4 + Judicious, both take 18m45s; gross sale value doubles from 900 to 1,800 per batch.
- Pearl requires Warm (+1) from a Heat Furnace. Without it, the Leisure job is 80% efficient according to the current environment table.
- Pearl is family-locked to Sherro, Sheldon and Shelly. A Sherro Prismana Form is a top-tier worker if available; Sheldon and Shelly are lower-level alternatives.

### Sweet Cone: late-game output

- Sweet Cone ×2 is unlocked at RV22 / Sandcastle Level 5.
- It is family-locked to Sugartini, Sugarslime and Sugarfish.
- It requires Freeze (−2) from a Cooling Unit; without Freeze, the job is only 50% efficient.
- It sells for 2,532 per batch and takes 18m45s at Leisure Lv4 + Judicious.
- The Sandcastle's Level 5 upgrade cost is high (2,280,000); it should be prioritized when Sweet Cone demand or its Home Order value justifies the investment, not automatically as soon as RV22 is reached.

## 7. Min-max recommendations

1. **Unlock Resource Detector Lv2 and use Sea Salt ×23.** It produces 2.3 times the salt for only 1.25 times the workload.
2. **Prioritize Resource Detector Lv9 before building a second Pearl pipeline.** Pearl ×4 doubles the output at the same workload.
3. **Use a Judicious eligible family worker.** The +20% bonus applies to all three Sandcastle outputs, but family eligibility comes first.
4. **Use Leisure Lv4 forms when available.** Panpanta, Sherro and Sugartini Prismana Forms provide the highest listed Leisure level for their respective families.
5. **Keep Pearl and Sweet Cone climate support active.** Pearl requires Warm (+1), Sweet Cone requires Freeze (−2); an idle or unstaffed Furnace/Unit means slower or zero output.
6. **Build two Sandcastles from RV14** if Sea Salt and Pearl/Sweet Cone are being produced concurrently. One worker slot per Sandcastle; ensure eligible families exist for both.
7. **Do not overspend on Level 5 solely for Sweet Cone.** The 2.28M upgrade cost is substantial; compare current recipe/order demand and the opportunity cost of other RV22 upgrades.
8. **Treat outputs as Home Coin sources and chain inputs.** Sea Salt feeds Pickling Jar and Claw Game Cooker; Pearl is used in crafting and orders; Sweet Cone is a later resource and order item.
9. **Keep storage and hauling separate.** Storage rises from 200 to 460 at Level 2; finished products still need a Hauling Aniimo to move them to Home storage.

## 8. Source conflicts and validation status

- AniimoTools' Tidewhisper Sandcastle page is marked “In the game · checked 27 Nov 2026” and lists five levels, five recipes, 15 eligible forms, Judicious +20%, output storage, upgrade costs, placement and Resource Detector gates.
- Aniimo Camp independently lists the Sea Salt, Pearl and Sweet Cone workloads and output quantities.
- Wikily independently confirms the facility's RV5 unlock, one worker slot, 200/460 storage, 1,500 build cost, 9,800 and 81,000 early upgrades, and family-locked recipe structure.
- Aniiland 3.1.7 is an older cross-check for family-locked Leisure recipes and sale values; the later in-game-checked table is preferred for current Level 4/5 gates and placements.

### Open verification tasks

1. Confirm current Furniture Store Level 5 direct-buy price vs the sequential upgrade sum (2,291,300 vs 2,859,100).
2. Verify the Level 4 Pearl ×4 Resource Detector Lv9 gate and the Sweet Cone ×2 Level 5 RV22 unlock in the live client.
3. Measure actual Leisure Lv4 Judicious times and the effect of food/meal modifiers.
4. Confirm the second placement at RV14 and whether the cap remains two through RV22.
5. Test whether the 460-item output buffer is shared between all recipes and measure hauling intervals.
6. Confirm Heat Furnace and Cooling Unit climate support remains active while the relevant family Aniimo is working.
7. Recheck whether Pearl/Sweet Cone sale prices or order demand changed in the latest patch.

## 9. Source register

1. AniimoTools — Tidewhisper Sandcastle, 27 November 2026 in-game check; page snapshot 28 November: https://aniimotools.dev/systems/homeland/stations/tidewhisper-sandcastle/  
   Primary source for five levels, five recipes, 15 eligible forms, Judicious bonus, output storage, upgrade costs, placements and recipe gates.
2. Aniimo Camp — Home Recipes: https://aniimocamp.com/library/system-recipes/  
   Independent Leisure work-rate, Sea Salt, Pearl and Sweet Cone recipe cross-check.
3. Wikily — Tidewhisper Sandcastle: https://wikily.gg/aniimo/homeland-crafting/facilities/tidewhisper-sandcastle/  
   Independent facility cost, storage, RV gates, family-only recipe and upgrade cross-check.
4. Aniiland — Aniimo Materials Buildings: https://aniiland.wintira.win/field-library/recipes-aniimo-materials  
   Historical 3.1.7 family recipe and sale-value comparison.
5. AniimoTools — Home Production Simulator: https://aniimotools.dev/systems/homeland/production-simulator/  
   Current environment and staffing calculations.
6. AniimoTools — Heat Furnace / Cooling Unit: https://aniimotools.dev/systems/homeland/stations/heat-furnace/ and https://aniimotools.dev/systems/homeland/stations/cooling-unit/  
   Climate requirements for Pearl and Sweet Cone.

**Version discipline:** This record was last updated 2026-12-02. Preserve source publication/check dates above. Every substantive revision must refresh the Last updated date and current revision metadata, while retaining original source dates in history. Synchronize Notion, GitHub and Dropbox in the same work pass.
