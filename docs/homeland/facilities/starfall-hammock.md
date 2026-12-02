# Starfall Hammock — Complete Facility Audit

**Last updated:** 2026-12-02  
**Current source check:** 2026-11-27 in-game; page snapshot 2026-11-28  
**Research status:** Two-level Leisure facility documented; both family-locked outputs, Faithful bonus, climate dependencies and worker bottlenecks reconciled  
**Facility class:** Materials Production / Leisure facility  
**Work ability:** Leisure Lv3  
**Matching personality:** Faithful (+20% work efficiency)  
**Unlock:** RV Level 12  
**Facility levels:** 2 (RV12, RV21)  
**Footprint / Habitability:** Current in-game-checked station table omits these fields; older furniture data lists 5×5 and 10 Habitability — retain as data-file-derived until client confirmation  
**Worker slots:** 1 Leisure Aniimo  
**Output storage:** 40 at both levels  
**E-mode:** Not applicable  
**Placement cap:** 1 at RV12; 2 from RV18

## 1. Facility role

The Starfall Hammock is a Leisure facility that gathers Star and Gold-Speck Cap. Both outputs are family-locked and have environmental requirements:
- Star ×2 is family-locked to Celestis/Stellarys and requires Cool (−1) from a Cooling Unit.
- Gold-Speck Cap ×8 is family-locked to Pouchwisp/Coinwisp and requires Warm (+1) from a Heat Furnace.

Faithful Aniimo work 20% faster at the Starfall Hammock. Faithful also benefits Joy Wheel Loom and Well. The facility has one worker slot, no input ingredients and no E-mode. Its two recipes are both 2,700-work Leisure Lv3 jobs.

## 2. Levels, unlocks, costs and capacity

| Facility level | RV unlock | Upgrade cost | Cumulative upgrade path | Output storage | New recipe |
| --- | ---: | ---: | ---: | ---: | --- |
| 1 | 12 | Initial build 54,000 | 54,000 | 40 | Star ×2 |
| 2 | 21 | 546,000 | 600,000 | 40 | Gold-Speck Cap ×8 |

The full sequential upgrade path is **600,000 Home Coins** (54,000 + 546,000). The Furniture Store's Level 2 direct-buy price is 599,000, one thousand below the sequential upgrade sum. Treat the direct-buy figure as a separate shop price; do not silently overwrite the upgrade arithmetic.

Placement capacity:
- RV12–17: 1 Starfall Hammock.
- RV18 onward: 2 Starfall Hammocks.

The second placement unlocks at RV18, three RV levels before the Level 2 Gold-Speck Cap recipe unlock at RV21. At RV22, two Level 2 Hammocks can operate in parallel if eligible family workers and climate coverage are available.

## 3. Complete recipe catalogue

| Recipe | Unlock / Facility level | Family restriction | Inputs | Workload | Required Leisure | Environment | Sale value |
| --- | --- | --- | --- | ---: | ---: | --- | ---: |
| Star ×2 | RV12 / Lv1 | Celestis or Stellarys | None | 2,700 | Lv3 | Cool (−1), Cooling Unit; 80% speed without | 780 |
| Gold-Speck Cap ×8 | RV21 / Lv2 | Pouchwisp or Coinwisp | None | 2,700 | Lv3 | Warm (+1), Heat Furnace; 80% speed without | 2,312 |

Neither recipe consumes input items. The outputs are gathered by the assigned eligible family Aniimo. No Resource Detector, Recipe Note or Formula Note gate is listed for either recipe.

## 4. Leisure worker roster and family restrictions

The current in-game check lists seven Aniimo/forms with Leisure at the Starfall Hammock:

**Leisure Lv4 — 2 forms**
- Pouchwisp Prismana Form
- Stellarys Prismana Form

**Leisure Lv3 — 3 forms**
- Pouchwisp
- Stellarys
- Stellarys Rainfall Form

**Leisure Lv1 — 2 forms**
- Celestis
- Coinwisp

### Family-locked eligibility

| Output | Eligible family | Current listed workers | Minimum listed Leisure |
| --- | --- | --- | ---: |
| Star ×2 | Celestis or Stellarys | Celestis, Stellarys, Stellarys Rainfall, Stellarys Prismana Form | Lv3 |
| Gold-Speck Cap ×8 | Pouchwisp or Coinwisp | Pouchwisp, Pouchwisp Prismana Form, Coinwisp | Lv3 |

Celestis and Coinwisp are eligible by family but only Leisure Lv1 in the current roster. They are below the recipe's Leisure Lv3 recommendation and therefore substantially slower. Stellarys/Pouchwisp and their higher forms are the practical workers for full throughput.

## 5. Worker rates, Faithful bonus and derived batch times

Leisure Lv3 work rates:

| Recipe asks for | Leisure Lv1 | Leisure Lv2 | Leisure Lv3 | Leisure Lv4 |
| --- | ---: | ---: | ---: | ---: |
| Leisure Lv3 | 30 work/min | 60 work/min | 90 work/min | 120 work/min |

Modifiers:
- Faithful personality: ×1.2 work efficiency at Starfall Hammock, Joy Wheel Loom and Well.
- Empty food bowl: ×0.2 work rate.
- Energizing Work Meal speeds worked recipes; Plant Growth Tonic affects timed crop growth instead.

**Derived batch times without personality or food modifiers:**
- Leisure Lv1 Celestis/Coinwisp: 2,700 ÷ 30 = 90 minutes.
- Leisure Lv3 Stellarys/Pouchwisp: 2,700 ÷ 90 = 30 minutes.
- Leisure Lv4 Stellarys/Pouchwisp Prismana: 2,700 ÷ 120 = 22m30s.

With Faithful personality:
- Leisure Lv1: 75 minutes.
- Leisure Lv3: 25 minutes.
- Leisure Lv4: 18m45s.

The highest-throughput staffing options are Stellarys Prismana Form for Star and Pouchwisp Prismana Form for Gold-Speck Cap, assuming each has Faithful personality. The family restriction prevents using one family for the other recipe.

## 6. Climate requirements and layout

### Star ×2 — Cool (−1)

- Requires a Cooling Unit staffed by Ice Lv1 for Cool (−1), or an overlap of Freeze (−2) and Warm (+1).
- Without the required Cool climate, the job runs at 80% according to the current environment table.
- The eligible worker is Celestis/Stellarys family; Starfall staffing and climate staffing use different ability types and worker slots.

### Gold-Speck Cap ×8 — Warm (+1)

- Requires a Heat Furnace staffed by Fire Lv1 for Warm (+1).
- A Fire Lv2+ Furnace sets Scorching (+2), which is not the required Warm state unless adjusted by an overlapping Cooling Unit.
- Without Warm, the job runs at 80%.
- The eligible worker is Pouchwisp/Coinwisp family.

### Layout implications

One Heat Furnace and one Cooling Unit can support both outputs in separate zones. If their 9×9 areas overlap, the shared area combines Warm (+1) and Freeze (−2) into Cool (−1). Place:
- Gold-Speck Cap production in the Warm-only area.
- Star production in the Cool overlap area.
- Avoid putting Star in the full Freeze area or Gold-Speck Cap in the Cool overlap.

## 7. Output efficiency and min-max

- Star ×2 sells for 780 per 2,700-work batch.
- Gold-Speck Cap ×8 sells for 2,312 per 2,700-work batch.
- Both recipes have identical workload and required Leisure level; the difference in output value is driven by product value and family availability, not processing time.
- At Leisure Lv4 + Faithful, either batch takes 18m45s. The theoretical facility-only gross sale rate is 2,496 Home Coins/hour for Star and about 7,398 Home Coins/hour for Gold-Speck Cap.
- These are gross rates, not net profit. They exclude the opportunity cost of the assigned worker, environmental staffing, Home Order demand, storage and hauling.

**Min-max recommendations**
1. **Use Leisure Lv4 Faithful family workers.** Stellarys Prismana Form for Star and Pouchwisp Prismana Form for Gold-Speck Cap are the strongest listed options.
2. **Do not use Celestis or Coinwisp as primary workers** if a Leisure Lv3+ family form is available; they meet family eligibility but not the recipe's recommended ability level.
3. **Prioritize Gold-Speck Cap only when its demand or sale value justifies the Level 2 upgrade.** The 546,000 upgrade unlocks Gold-Speck Cap at RV21.
4. **Keep the correct climate active.** Both outputs run at 80% without their climate requirement; the two recipes need opposite temperatures.
5. **Use two Hammocks from RV18** if both outputs will be run concurrently. The second placement arrives before the Level 2 recipe unlock, so it can support parallel Star production earlier.
6. **Reserve the correct family worker.** Stellarys cannot replace Pouchwisp for Gold-Speck Cap and vice versa.
7. **Do not assign a rare Faithful form solely for the +20% if another higher-value job exists.** Faithful also speeds Joy Wheel Loom and Well; compare its opportunity cost across those facilities.
8. **Manage the 40-item buffer.** Storage does not increase at Level 2; frequent hauling can become the bottleneck if both Hammocks run.

## 8. Source conflicts and validation status

- AniimoTools' Starfall Hammock page is marked “In the game · checked 27 Nov 2026” and lists two levels, two recipes, seven eligible forms, Faithful +20%, output storage, upgrade costs, placement and climate requirements.
- Aniimo Camp independently lists Star ×2, its Celestis family restriction and 2,700-work Leisure Lv3 requirement.
- Aniiland 3.1.7 independently lists Star and Gold-Speck Cap, RV12/RV21 unlocks, yields and sale values.
- Wikily independently confirms the RV12 unlock, 54,000 Home Coin build cost, 40-item storage, 5×5 footprint, 10 Habitability and Faithful bonus.
- Older data-file records list only one placement; the later AniimoTools in-game-checked page lists a second placement from RV18 and is preferred for the current count.

### Open verification tasks

1. Confirm current Furniture Store Level 2 direct-buy price (599,000) against the sequential upgrade total (600,000).
2. Verify Starfall Hammock's second placement at RV18 and whether the cap remains two through RV22.
3. Confirm the 40-item storage cap in the current client.
4. Test the Cool (−1) and Warm (+1) environmental requirements live, including the 80% speed penalty without climate.
5. Measure actual Leisure Lv4 Faithful batch times and the empty-food-bowl penalty.
6. Verify Celestis and Coinwisp remain Leisure Lv1 in the current form roster and test whether any new form adds family eligibility.
7. Compare Gold-Speck Cap and Star net Home Coin/hour after worker opportunity cost and Home Order demand.

## 9. Source register

1. AniimoTools — Starfall Hammock, 27 November 2026 in-game check; page snapshot 28 November: https://aniimotools.dev/systems/homeland/stations/starfall-hammock/  
   Primary source for two levels, two recipes, seven eligible forms, Faithful bonus, costs, storage, placements and climate requirements.
2. Aniimo Camp — Home Recipes: https://aniimocamp.com/library/system-recipes/  
   Independent Star recipe, Celestis family restriction, workload and Leisure timing.
3. Aniiland — Aniimo Materials Buildings: https://aniiland.wintira.win/field-library/recipes-aniimo-materials  
   Independent RV12/RV21 unlocks, yields and sale values.
4. Wikily — Starfall Hammock: https://wikily.gg/aniimo/homeland-furniture/starfall-hammock/  
   Independent build cost, output storage, footprint, Habitability and Faithful bonus.
5. AniimoTools — Heat Furnace / Cooling Unit: https://aniimotools.dev/systems/homeland/stations/heat-furnace/ and https://aniimotools.dev/systems/homeland/stations/cooling-unit/  
   Climate requirements and overlapping temperature rules.
6. AniimoTools — Home Production Simulator: https://aniimotools.dev/systems/homeland/production-simulator/  
   Leisure work rates and climate multipliers.

**Version discipline:** This record was last updated 2026-12-02. Preserve source publication/check dates above. Every substantive revision must refresh the Last updated date and current revision metadata, while retaining original source dates in history. Synchronize Notion, GitHub and Dropbox in the same work pass.
