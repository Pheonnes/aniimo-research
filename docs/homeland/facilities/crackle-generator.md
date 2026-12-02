# Crackle Generator — Complete Facility Audit

**Last updated:** 2026-12-02  
**Current source check:** 2026-11-27 in-game; power-output rule updated 2026-11-12  
**Research status:** Five-level power facility documented; Power Module, worker output, grid capacity and E-mode economics reconciled  
**Facility class:** Auxiliary Facilities  
**Work ability:** Lightning  
**Matching personality:** None listed  
**Unlock:** Power Module Level 1 (available from RV12)  
**Facility levels:** 5 (Power Module Lv1–5, RV12/14/16/18/20)  
**Footprint / Habitability:** Not listed in the later in-game-checked page; older furniture records show 1×1 and 5 Habitability — retain as data-file-derived pending live client check  
**Worker slots:** 1 Lightning Aniimo per generator  
**Storage:** No product storage; produces grid power  
**Power range:** 11×11  
**Placement cap:** 1 from RV12; 2 from RV15; 3 from RV18

## 1. Facility role

The Crackle Generator supplies the electrical grid used by E-mode facilities in the Homeland. It is an auxiliary power source, not an item-production or Home Coin facility. Each Generator needs one Lightning Aniimo assigned to produce power continuously. A lower-than-required Lightning ability level reduces output.

The Generator is unlocked through the RV's Power Module rather than a normal facility RV gate. The Power Module is available at RV12 and has five levels, unlocked at RV12, 14, 16, 18 and 20. The Generator must be upgraded separately to match the Power Module's level.

The Generator's 11×11 supply radius connects to E-mode facilities and to Crackle Power Poles. Poles have a 7×7 range and extend the grid through overlapping coverage. Multiple Generators and Power Poles can form one shared grid.

## 2. Power Module unlocks and costs

Power Module upgrades are separate from Generator upgrades.

| Power Module level | RV unlock | Module upgrade cost | Modification Toolkit | Cumulative module Home Coins |
| --- | ---: | ---: | ---: | ---: |
| 1 | 12 | 8,700 | 0 | 8,700 |
| 2 | 14 | 12,000 | 1 | 20,700 |
| 3 | 16 | 20,000 | 1 | 40,700 |
| 4 | 18 | 28,000 | 1 | 68,700 |
| 5 | 20 | 30,000 | 1 | 98,700 |

Full Power Module progression costs **98,700 Home Coins and 4 Modification Toolkits**. The Module level determines the maximum Generator level available; upgrading the Module does not automatically upgrade the Generator.

## 3. Generator levels, output and costs

| Generator level | Power Module required | RV unlock | Generator upgrade cost | Cumulative Generator cost | Full output | Lightning level for full output |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Lv1 | 12 | Initial placement 21,000 | 21,000 | 600 W | Lv1 |
| 2 | Lv2 | 14 | 45,000 | 66,000 | 800 W | Lv2 |
| 3 | Lv3 | 16 | 120,000 | 186,000 | 1,000 W | Lv3 |
| 4 | Lv4 | 18 | 340,000 | 526,000 | 1,200 W | Lv3 |
| 5 | Lv5 | 20 | 720,000 | 1,246,000 | 1,500 W | Lv3 |

The full Generator upgrade path is **1,246,000 Home Coins**. Combined with the complete Power Module path, one fully upgraded Generator and Module cost **1,344,700 Home Coins plus 4 Modification Toolkits**. This combined figure excludes Crackle Power Poles.

Placement capacity:
- RV12–14: 1 Generator.
- RV15–17: 2 Generators.
- RV18 onward: 3 Generators (current cap through RV22).

At RV20, three Level 5 Generators can provide 4,500 W total when each is staffed by a Lightning Lv3 Aniimo.

## 4. Lightning worker roster

AniimoTools' in-game check (27 November 2026) lists **24 Aniimo/forms** with Lightning.

**Lightning Lv4 — 4 forms**
- Blazen Prismana Form
- Fenmane Prismana Form
- Fulmintis Prismana Form
- Luminelle Prismana Form

**Lightning Lv3 — 10 forms**
- Besauce
- Blazen
- Cornet Prismana Form
- Dazmand
- Fenmane
- Fulmintis
- Jabster Prismana Form
- Jaguaraun
- Luminelle
- Luminelle Rainfall Form

**Lightning Lv2 — 6 forms**
- Hoptail
- Scorchhowl Thunderstorm Form
- Sherro Thunderstorm Form
- Thornblade Thunderstorm Form
- Turbo Rainfall Form
- Veilfloat

**Lightning Lv1 — 4 forms**
- Bolty
- Bulbly
- Fentuft
- Nimbi Rainfall Form

No matching personality bonus is listed. A fully upgraded Generator (Levels 3–5) only needs Lightning Lv3 for full output under the 12 November 2026 power-output change. This makes Lightning Lv3 workers the efficient staffing target for late-game Generators; assigning Lv4 forms does not increase the listed maximum output.

## 5. Worker level and actual output

The full-output level is not just a recommendation: assigning a lower-level Lightning Aniimo reduces the Generator's output.

The 12 November 2026 update changed the work/output requirements:
- Generator Level 2 requires Lightning Lv2 for full 800 W.
- Generator Level 3 requires Lightning Lv3 for full 1,000 W.
- Generator Level 4 requires Lightning Lv3 for full 1,200 W.
- Generator Level 5 now requires Lightning Lv3 for full 1,500 W; older data that required Lv4 is historical and superseded.

Community testing records these lower-level output examples:

| Generator level | Maximum output | Worker level | Observed output |
| --- | ---: | ---: | ---: |
| Lv2 | 800 W | Lightning Lv1 | 480 W |
| Lv2 | 800 W | Lightning Lv2 | 800 W |
| Lv3 | 1,000 W | Lightning Lv1 | about 333 W |
| Lv3 | 1,000 W | Lightning Lv2 | about 667 W |
| Lv3 | 1,000 W | Lightning Lv3 | 1,000 W |
| Lv5 | 1,500 W | Lightning Lv2 | 1,000 W |
| Lv5 | 1,500 W | Lightning Lv3 | 1,500 W |

Do not interpolate unlisted values for every Generator/worker pairing. The exact examples above are community-reported; the maximum output and full-output ability requirements are also listed by the in-game-checked station source.

## 6. E-mode power demand and 120% efficiency

E-mode opens at RV12 after the Power Module is unlocked. It removes the need for an Aniimo at the powered facility, but one Lightning Aniimo is still required for each Crackle Generator. Hauling Aniimo are still needed to move finished output from E-mode facilities.

**Power supply rate formula:**

`Supply rate = total Generator output ÷ total draw of connected, switched-on E-mode facilities`

The rate is capped at 120%. To maintain 120%:

`Maximum draw = total Generator output ÷ 1.2`

| Generator output | Maximum total draw for 120% |
| ---: | ---: |
| 600 W | 500 W |
| 800 W | 666.7 W |
| 1,000 W | 833.3 W |
| 1,200 W | 1,000 W |
| 1,500 W | 1,250 W |
| 3 × 1,500 W = 4,500 W | 3,750 W |

A 600 W Level 1 Generator can therefore keep six Level 5 processing facilities at 120% (6 × 75 W = 450 W), but eight Level 5 facilities use 600 W and drop to 100%. Ten Level 5 facilities use 750 W and drop to 80%.

At RV20, three Level 5 Generators staffed by Lightning Lv3 workers provide 4,500 W. The grid can support up to 3,750 W of connected E-mode draw at 120%.

### Facility power draw

- Processing facilities (Carousel Mill, Crafting Table, Jukebox Dryer, Claw Game Cooker, Joy Wheel Loom, Phonolfactory Table, Bouncy Brew Keg, Simmering Pot, Blazing Stove, Woodworking Bench, Chimney Kiln and Pickling Jar): **facility level × 15 W**.
- Mine, Well, Aniipod Maker and Dance Pad Polisher: **facility level × 30 W**.
- Only facilities with a recipe selected, switched on and operating in E-mode draw power. Facilities switched off, with no recipe selected or operating in normal staffed mode draw 0 W.
- Farmland, Woodland, Leisure facilities, Hatchinator, Heat Furnace, Cooling Unit and Sunlamp do not use E-mode.

### E-mode roster

The 16 facilities with E-mode are:
1. Mine
2. Well
3. Carousel Mill
4. Crafting Table
5. Jukebox Dryer
6. Claw Game Cooker
7. Joy Wheel Loom
8. Phonolfactory Table
9. Bouncy Brew Keg
10. Simmering Pot
11. Blazing Stove
12. Woodworking Bench
13. Chimney Kiln
14. Pickling Jar
15. Aniipod Maker
16. Dance Pad Polisher

## 7. Crackle Power Pole and grid layout

- Crackle Generator range: 11×11.
- Crackle Power Pole range: 7×7.
- Overlapping Generator and Pole ranges connect facilities into one shared grid.
- A Crackle Power Pole costs 3,600 Home Coins.
- Placement capacity rises by six at each Power Module milestone: RV12 = 6; RV14 = 12; RV16 = 18; RV18 = 24; RV20 = 30.
- Thirty Poles at the RV20 cap cost **108,000 Home Coins** if all are purchased at 3,600 each.

The Pole extends coverage; it does not create power. Do not count Pole placement as additional wattage. A grid's total output is determined by its staffed Generators; its draw is determined by connected E-mode facilities currently running.

## 8. Min-max recommendations

1. **Prioritize Power Module and Generator progression only when E-mode has a real use.** RV12 unlocks the system, but a low-output Level 1 Generator may be insufficient for a large E-mode Home.
2. **Match Generator level to Lightning worker level.** A Level 5 Generator staffed by Lightning Lv3 reaches 1,500 W after the 12 November update. Do not reserve a rare Lv4 Lightning form just to staff a Level 5 Generator.
3. **Budget Module and Generator upgrades separately.** The Module costs 98,700 Home Coins + 4 Modification Toolkits; one full Generator costs 1,246,000 Home Coins. Three full Generators cost 3,738,000 Home Coins, before Module and Power Poles.
4. **Use power on low-draw processing facilities first.** They draw only 15 W per facility level. Mine, Well, Aniipod Maker and Dance Pad Polisher draw twice as much and often run faster with high-level staffed Aniimo.
5. **Maintain a 120% buffer, not merely 100%.** Keep total connected draw at or below output ÷ 1.2. Do not size the grid to exactly the generator's nameplate output if the goal is maximum speed.
6. **Use Power Poles to solve coverage, not capacity.** The Pole only extends the grid. It does not add watts.
7. **Account for worker slots and hauling.** Each Generator consumes one Lightning worker; each E-mode facility frees its assigned worker but still needs hauling to clear output storage.
8. **Switch off idle E-mode facilities.** A powered facility with no useful recipe running should not consume capacity.
9. **Recalculate after every RV or Power Module upgrade.** Generator placement caps and Power Pole caps increase at specific milestones; the RV level itself does not automatically raise Generator output.
10. **Keep historical Generator requirements separate.** The 12 November 2026 update lowered the Lightning requirement for Level 5 full output from Lv4 to Lv3 and adjusted work requirements. Do not apply older Lv4 assumptions to the current model.

## 9. Source conflicts and validation status

- AniimoTools' Crackle Generator page is marked “In the game · checked 27 Nov 2026” and confirms five levels, 600/800/1,000/1,200/1,500 W outputs, upgrade prices, Lightning roster and placement counts.
- MOANIIMO's RV Home E-mode guide is updated 12 November 2026 and documents the Power Module upgrade costs, Generator worker/output requirements, observed lower-level output, power draw formulas, 120% capacity thresholds and the change allowing Lightning Lv3 to run a Level 5 Generator at full output.
- GameWith and Wikily independently confirm the Power Module level gates, Generator upgrade costs, no standard recipes and 11×11 area.
- Aniimo Pocket confirms the Generator's auxiliary role and Power Module Level 1 purchase gate.
- Beskor's Home Power System guide independently confirms that Generators and Poles form a shared grid and that facilities must overlap the grid to receive power.

### Open verification tasks

1. Verify the lower-level output figures (e.g. Level 2 Generator with Lightning Lv1 = 480 W) in the live client after the 12 November update.
2. Confirm exact Lightning work thresholds for Generator Level 4 and all unlisted lower-level pairings; do not interpolate from the current examples.
3. Test a 3 × Level 5 Generator grid with three Lightning Lv3 Aniimo at sustained 4,500 W output.
4. Verify 120% power supply at 3,750 W draw and measure any fluctuations when multiple facilities begin/finish batches.
5. Confirm all E-mode facilities only draw power when switched on with a recipe selected.
6. Measure how much the 11×11 Generator and 7×7 Pole coverage overlaps in actual facility placement.
7. Validate current Power Pole purchase price and maximum placement count at each Power Module level.
8. Test whether weather, time of day or any status effect changes Generator output; current guide says E-mode speed itself is unaffected by weather/day-night.

## 10. Source register

1. AniimoTools — Crackle Generator, 27 November 2026 in-game check; page snapshot 28 November: https://aniimotools.dev/systems/homeland/stations/crackle-generator/  
   Primary source for five Generator levels, outputs, upgrade costs, Lightning roster and placement counts.
2. MOANIIMO — RV Home E-mode Guide, updated 12 November 2026: https://aniimo.kr/en/systems/camper-home-electric-mode-guide  
   Primary detailed community reference for Power Module costs, Generator worker output, 120% thresholds, power draw and grid logic.
3. MOANIIMO — 12 November 2026 update summary: https://aniimo.kr/en/systems/update-2026-11-12  
   Documents the Generator output/workload changes and Lightning Lv3 full-output update.
4. GameWith — Crackle Generator: https://gamewith.ai/aniimo/en/facilities/crackle-generator  
   Independent upgrade cost and Power Module gate cross-check.
5. Wikily — Crackle Generator: https://wikily.gg/aniimo/homeland-furniture/crackle-generator  
   Independent Power Module unlock, generator levels, 11×11 range and upgrade-cost cross-check.
6. Aniimo Pocket — Crackle Generator: https://www.aniimopocket.com/items/crackle-generator-level-1/  
   Item role and acquisition cross-check.
7. Aniimo Pocket — Crackle Power Pole: https://www.aniimopocket.com/items/crackle-power-pole/  
   Power Pole role and purchase cost.
8. Beskor — Home Power System: https://www.aniimo.gg/guide/home-power-system/  
   Independent grid connection and E-mode explanation.

**Version discipline:** This record was last updated 2026-12-02. Preserve source publication/check dates above. Every substantive revision must refresh the Last updated date and current revision metadata, while retaining original source dates in history. Synchronize Notion, GitHub and Dropbox in the same work pass.
