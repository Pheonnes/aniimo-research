# Dewy House — Complete Facility Audit

**Last updated:** 2026-12-02  
**Current source check:** 2026-11-27 in-game; page snapshot 2026-11-28  
**Research status:** Two-level Leisure facility documented; family-locked Aromathyst output, Resource Detector gate and Instinctive staffing model reconciled  
**Facility class:** Materials Production / Leisure facility  
**Work ability:** Leisure Lv2–3  
**Matching personality:** Instinctive (+20% work efficiency)  
**Unlock:** RV Level 6  
**Facility levels:** 2 (RV6, RV11)  
**Footprint / Habitability:** Not shown in the later in-game-checked station table; retain older data-file values only if separately verified  
**Worker slots:** 1 Leisure Aniimo  
**Output storage:** 80 at Level 1; 240 at Level 2  
**E-mode:** Not applicable  
**Placement cap:** 1 at RV6; 2 from RV17

## 1. Facility role

The Dewy House is a Leisure facility that gathers Aromathyst. It has two recipes and two levels. Both recipes are family-locked to Fragrancier or Dewy; only those Aniimo families can perform the task regardless of their Leisure level.

Instinctive Aniimo work 20% faster at Dewy House. Instinctive also benefits the Phonolfactory Table. The facility has one worker slot, no input ingredients and no E-mode. Aromathyst is a raw Leisure output used in perfume/crafting chains and can also be sold directly.

## 2. Levels, unlocks, costs and capacity

| Facility level | RV unlock | Upgrade cost | Cumulative upgrade path | Output storage | New recipe |
| --- | ---: | ---: | ---: | ---: | --- |
| 1 | 6 | Initial build 4,200 | 4,200 | 80 | Aromathyst ×4 |
| 2 | 11 | 269,000 | 273,200 | 240 | Aromathyst ×12 (Resource Detector Lv3) |

The full sequential upgrade path is **273,200 Home Coins** (4,200 + 269,000). The Furniture Store's Level 2 direct-buy price is also 273,200.

Placement capacity:
- RV6–16: 1 Dewy House.
- RV17 onward: 2 Dewy Houses.

The second placement unlocks at RV17, six RV levels after the Level 2 recipe unlock at RV11. The 240-item output buffer is three times the Level 1 storage.

## 3. Complete recipe catalogue

| Recipe | Unlock / Facility level | Family restriction | Inputs | Workload | Required Leisure | Sale value |
| --- | --- | --- | --- | ---: | ---: | ---: |
| Aromathyst ×4 | RV6 / Lv1 | Fragrancier or Dewy | None | 2,250 | Lv2 | 224 |
| Aromathyst ×12 | RV11 / Lv2; Resource Detector Lv3 | Fragrancier or Dewy | None | 2,700 | Lv3 | 672 |

No climate requirement or input material is listed for either recipe. The outputs are gathered by the assigned eligible family Aniimo.

## 4. Leisure worker roster and family restriction

The current in-game check lists only **two eligible Aniimo**:

**Leisure Lv3 — 1 form**
- Fragrancier

**Leisure Lv1 — 1 form**
- Dewy

Both are eligible by family, but their Leisure levels differ:
- Fragrancier meets the Lv2 and Lv3 recipe requirements.
- Dewy is below the listed recommended level for both recipes; it can still work the station but has a lower work rate.
- The Quick Aromathyst ×12 recipe asks for Leisure Lv3, so Fragrancier is the only currently listed eligible worker at the required level.

The personality bonus is independent of family and ability level. An eligible Fragrancier or Dewy with Instinctive personality gains +20% work efficiency.

## 5. Worker rates, personality and derived batch times

Leisure work rates relevant to Dewy House:

| Recipe asks for | Leisure Lv1 | Leisure Lv2 | Leisure Lv3 | Leisure Lv4 |
| --- | ---: | ---: | ---: | ---: |
| Leisure Lv2 | 45 work/min | 75 work/min | 105 work/min | 135 work/min |
| Leisure Lv3 | 30 work/min | 60 work/min | 90 work/min | 120 work/min |

Modifiers:
- Instinctive personality: ×1.2 work efficiency at Dewy House and Phonolfactory Table.
- Empty food bowl: ×0.2 work rate.
- Energizing Work Meal speeds worked recipes; Plant Growth Tonic affects timed crop growth instead.

**Derived batch times without personality or food modifiers:**

| Recipe | Dewy (Leisure Lv1) | Fragrancier (Leisure Lv3) |
| --- | ---: | ---: |
| Aromathyst ×4 — 2,250 / Lv2 | 50m | about 21m26s |
| Aromathyst ×12 — 2,700 / Lv3 | 90m | 30m |

With Instinctive personality:
- Dewy, Aromathyst ×4: about 41m40s.
- Fragrancier, Aromathyst ×4: about 17m52s.
- Fragrancier, Aromathyst ×12: 25m.

Fragrancier is the clear staffing choice for both recipes. Dewy can work the station but is substantially slower and is not able to meet the Lv3 recommendation for the Quick recipe.

## 6. Output efficiency and min-max

### Aromathyst ×12 (Resource Detector Lv3)

- Base recipe: 4 Aromathyst for 2,250 work.
- Quick recipe: 12 Aromathyst for 2,700 work.
- Output increases 3× while workload increases only 20%.
- At Fragrancier's Leisure Lv3 rate (105 work/min for the Lv2 recipe, 90 work/min for the Lv3 recipe), base output takes about 21m26s and Quick output takes 30m.
- Throughput rises from about 11.2 Aromathyst/hour to 24 Aromathyst/hour — approximately 2.14×.
- Sale value rises from 224 to 672 per batch. The theoretical facility-only gross sale rate rises from about 627 Home Coins/hour to 1,344/hour.
- Instinctive reduces both times by 20% without changing the relative throughput ratio.

The Resource Detector Lv3 Quick formula is therefore strongly preferred once unlocked, particularly because the eligible Fragrancier is the only listed worker who meets the Lv3 recipe requirement.

### Family and worker bottleneck

Dewy House has only two eligible workers in the current roster. This is a harder constraint than the one-worker facility slot: the same Fragrancier may also be valuable at the Phonolfactory Table, where Instinctive gives another +20% bonus. Compare the value of Aromathyst/hour with the value of perfume output before assigning Fragrancier permanently.

## 7. Min-max recommendations

1. **Unlock Resource Detector Lv3 and use Aromathyst ×12.** It triples output for only 20% more workload.
2. **Use Fragrancier with Instinctive personality where possible.** It meets the Lv3 recipe requirement and receives the station's +20% bonus.
3. **Treat Dewy as a fallback worker.** Dewy is eligible by family but only Leisure Lv1, so it is significantly slower, especially on the Lv3 Quick recipe.
4. **Compare Fragrancier assignment against Phonolfactory Table demand.** Both Dewy House and Phonolfactory Table benefit from Instinctive; the Fragrancier may be more valuable at the downstream perfume station depending on recipe margins.
5. **Build the second Dewy House only if Aromathyst demand justifies it.** The second placement opens at RV17, but the only eligible high-level worker is Fragrancier. A second station does not double output if the family worker cannot staff both.
6. **Use the 240-item buffer to avoid frequent hauling.** Storage triples from 80 to 240 at Level 2; finished Aromathyst still needs to be transferred by a Hauling Aniimo.
7. **Do not sell every Aromathyst batch if the Phonolfactory Table is active.** Reserve enough for perfume recipes before selling surplus.
8. **Do not overvalue the Level 2 direct purchase price.** The 273,200 figure is also the full sequential upgrade cost; it is not an extra cost on top of Level 1.

## 8. Source conflicts and validation status

- AniimoTools' Dewy House page is marked “In the game · checked 27 Nov 2026” and lists two levels, two recipes, two eligible Aniimo, Instinctive +20%, storage, upgrade costs, placements and Resource Detector Lv3 gate.
- Aniimo Camp independently lists Aromathyst ×4 and Quick Aromathyst ×12, workloads and Leisure times.
- Aniiland 3.1.7 independently lists the two recipes, RV6/RV11 unlocks, family restrictions and sale values.
- Aniimoplay's older 31 October data-file page confirms the 2-level facility and worker list; the later in-game-checked source is preferred for current placement and storage.

### Open verification tasks

1. Confirm live Co-op Store Aromathyst price and whether the current sale value remains 56 per unit.
2. Test Fragrancier and Dewy with Instinctive vs non-Instinctive personality.
3. Verify the Resource Detector Lv3 gate for Aromathyst ×12 in the current client.
4. Confirm the second Dewy House placement at RV17 and whether the cap remains two through RV22.
5. Measure the 240-item output buffer and hauling intervals.
6. Compare Fragrancier's net value/hour at Dewy House against the Phonolfactory Table, including ingredient opportunity costs and downstream sale values.
7. Recheck the family eligibility list after the next patch; the current in-game roster lists only Fragrancier and Dewy.

## 9. Source register

1. AniimoTools — Dewy House, 27 November 2026 in-game check; page snapshot 28 November: https://aniimotools.dev/systems/homeland/stations/dewy-house/  
   Primary source for two levels, two recipes, eligible forms, Instinctive bonus, storage, costs, placements and Resource Detector gate.
2. Aniimo Camp — Home Recipes: https://aniimocamp.com/library/system-recipes/  
   Independent Aromathyst output, workload and Leisure timing cross-check.
3. Aniiland — Aniimo Materials Buildings: https://aniiland.wintira.win/field-library/recipes-aniimo-materials  
   Independent RV unlock, family restriction and sale value cross-check.
4. Aniimoplay — Dewy House: https://aniimoplay.com/homeland/facilities/dewy-house  
   Older data-file cross-check for facility levels and worker family.
5. AniimoTools — Phonolfactory Table: https://aniimotools.dev/systems/homeland/stations/phonolfactory-table/  
   Downstream use and competing Fragrancier staffing opportunity.
6. AniimoTools — Home Production Simulator: https://aniimotools.dev/systems/homeland/production-simulator/  
   Leisure work rates, personality modifier and time calculations.

**Version discipline:** This record was last updated 2026-12-02. Preserve source publication/check dates above. Every substantive revision must refresh the Last updated date and current revision metadata, while retaining original source dates in history. Synchronize Notion, GitHub and Dropbox in the same work pass.
