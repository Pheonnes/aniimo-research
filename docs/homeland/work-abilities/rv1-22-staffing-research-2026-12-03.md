# RV1–RV22 Homeland Staffing Research — 2026-12-03

**Record:** HWA-RV1-22-STAFFING-RESEARCH-2026-12-03  
**Status:** Research baseline and revised optimization framework; not yet a client-verified final staffing prescription.  
**Scope:** Homeland staffing from RV1 through current maximum RV22, covering field work, production, hauling, facility requirements, worker selection, capacity pressure, task switching and validation.  
**Build reference:** Aniimo 1.1 Part 2; Aniimoplay identifies game-data build 1.1.3846247.

## Executive conclusion

RV22 is the current maximum and provides 47 Aniimo places. RV1 has no placeable Homeland workers; automated worker assignments begin at RV2 with eight places. Capacity rises through RV22.

The existing per-RV staffing file is useful as an unlock and facility inventory, but its fixed hauling targets (2–8) are only a historical E4 heuristic. They are **not approved staffing recommendations**. The RV12 production-simulator example has the game asking for seven Hauling positions while its minimum-team layout models four hauling positions. This demonstrates that estimated requirements and a practical minimum team are different measures. It does not prove that four is universally optimal.

The staffing objective is:

> Maximize net completed production and delivered resources over time while minimizing unnecessary workers, task switching, input starvation, output blockage and opportunity cost.

Do not maximize filled facility slots, number of work abilities per Aniimo, or raw staffing headcount.

## 1. Evidence and interpretation rules

Use these evidence classes in follow-up records:

- **E1 — Direct client observation:** current in-game panel, screen recording, controlled test or player-provided screenshot/video with build and context.
- **E2 — Game-data extraction:** extracted client data with explicit build identifier. Useful for capacities, unlocks, recipes and work-ability tables; not proof of live AI behavior.
- **E3 — In-game checked secondary guide:** a guide that identifies the relevant panel or game check. Record its date and scope.
- **E4 — Derived model:** arithmetic, optimizer output, extrapolation or staffing recommendation built on E1–E3.
- **U — Unverified hypothesis/observation:** task switching, priority behavior or other mechanics not yet isolated in a controlled test.

Official patch notes and in-game upgrade cards outrank community guides. A client-data dump is strong for static unlock/cap values but does not prove how the live worker scheduler chooses tasks. A planner's simulated minimum team is a model, not a universal live-client result.

### Suitability, assignment and scheduler behavior

1. **Suitability** lists jobs a form is capable of performing.
2. **Assignment** is the post or facility where the player intends that Aniimo to work.
3. **Scheduler behavior** is what the live game actually has the Aniimo do when several eligible jobs, idle periods or hauling demands exist.

A form with several suitability types is not automatically more efficient. It may be pulled toward another eligible task, or be shared between posts at different times. The current sources do not establish that switching is random; describe it as task competition/priority selection until a controlled test distinguishes deterministic priority from randomness.

The “two job axes” wording in AniimoVerse refers to an Aniimo being read for elemental work and general work abilities. It must not be interpreted as proof that an Aniimo can perform two jobs simultaneously. AniimoTools' simulator explicitly states that no Aniimo holds two posts at once; it can be shared across posts that are idle at different times.

## 2. RV capacity ladder and staffing phases

Capacity is the total number of Aniimo that can be placed in the Home, not a guaranteed number of production workers. Dispatch, Homebuilding Zone/Wishstar use, field crews, hauling and workshop posts all compete for that shared cap.

| RV | Home capacity | New staffing / facility milestone | Staffing guidance |
|---:|---:|---|---|
| 1 | 0 | Farmland Lv1; manual Wheat loop; Rest Module | No automated worker roster. Complete the manual opening loop; keep Emberpup available for the opening objective. |
| 2 | 8 | Worker automation, Storage Unit/Hauling, Kitchen/feeding, Woodland, Carousel Mill, Dance Pad Polisher | Build only the field and production chain actually being used. Cover active crop jobs and enough hauling to prevent output blockage. |
| 3 | 11 | Mine, Crafting Table, Aniipod Maker | Add Earth for Mine, Artisanship for Crafting Table, Lightning for Aniipod Maker only when the recipe is in use. Preserve crop coverage. |
| 4 | 14 | Well, Claw Game Cooker, Jukebox Dryer; order refresh | Water for Well, Fire for cooker, Dark for dryer. Do not buy/staff every machine just because it unlocks. |
| 5 | 17 | Simmering Pot, Tidewhisper Sandcastle; Resource Detector/Crafting Module access | Add Fire/Tenacious for Simmering Pot and Leisure/Judicious for Tidewhisper only if their recipes/materials are needed. |
| 6 | 20 | Woodworking Bench, Chimney Kiln, Phonolfactory Table, Bouncy Brew Keg, Dewy House; Signal Transmitter/Dispatch; Plant Research | Major workforce squeeze. Artisanship, Fire, Perfumery, Water and Leisure become relevant. Budget dispatched Aniimo against the same Home cap. |
| 7 | 22 | Joy Wheel Loom; Heat Furnace and Cooling Unit; farmland/woodland tiers rise | Add Wind for Loom only when cloth is on the chain. Fire and Ice support climate equipment are conditional. |
| 8 | 24 | Blazing Stove, Pickling Jar; Well and Tidewhisper upgrade | Fire/Nimble and Dark/Playful are available roles. Add only for selected recipes. Homebuilding/Wishstar use competes with production for Aniimo capacity. |
| 9 | 26 | Facility/module progression; incubation module access | No universal need to staff every unlocked post. Review crop environment, recipe step and material queues before reallocating. |
| 10 | 28 | Nimbus Bed; second Crafting Table, Woodworking Bench and Chimney Kiln posts; higher facility tiers | First major workshop duplication. Keep best Artisanship/Fire specialists on actual bottleneck recipes; consider Electric mode at later RV levels. |
| 11 | 30 | Second Claw Game Cooker and Jukebox Dryer posts; Dispatch tier 2 | More competing Fire/Dark demand and up to two dispatched Aniimo. Do not automatically duplicate workers; check whether the second recipe is supplied and needed. |
| 12 | 32 | Crackle Generator and Power Module; Electric mode becomes available | Compare staffed production with Electric mode. Eligible facilities can run without a worker at up to 1.2× grid efficiency; hauling remains necessary. |
| 13 | 34 | Second Phonolfactory Table and Bouncy Brew Keg posts; module tiers | Perfumery is a severe roster constraint: Fragrancier has Perfumery Lv3 and Dewy has Lv1 in the current roster. Do not assume two high-rate perfume posts can both be staffed. |
| 14 | 36 | Third Woodworking Bench and Chimney Kiln; second Joy Wheel Loom and Tidewhisper posts | High production-slot pressure. Select recipes on the critical path; avoid staffing parallel copies with no input/output demand. |
| 15 | 38 | Second Crackle Generator, Blazing Stove and Pickling Jar posts; Mine and module upgrades | Lightning, Fire and Dark demand expands. Staff power generation only when the grid is power-bound and the gain exceeds worker opportunity cost. |
| 16 | 40 | Dispatch tier 3 (up to three Aniimo); additional leisure capacity | Dispatch can consume three of the 40 Home places. Treat those Aniimo as unavailable to field and workshop coverage. |
| 17 | 42 | Second Dewy House; Well/Phonolfactory/Brew Keg/module upgrades | Do not use the legacy seven-hauler number as a prescription. Rebalance based on field coverage, stockpile queues and worker interruption. |
| 18 | 43 | Fourth Woodworking Bench and Chimney Kiln posts; third generator; second Starfall Hammock; Floral Windmill | Peak workshop-slot expansion. Use Electric mode for low-value eligible posts and reserve specialists for active bottlenecks. |
| 19 | 44 | Further recipe/facility tiers; Wayfarer III gate | Capacity rises by one. No reason to add one worker to every facility. Prioritize only the slowest stage of the selected production chain. |
| 20 | 45 | Tidewhisper Sandcastle Lv4, Crafting Table Lv8, Power Module Lv5 | Late-game economy and power optimization. Use higher facility tiers only when recipes and input supply justify them. |
| 21 | 46 | Farmland Lv8, Mine Lv7, Well Lv6, new Starfall Hammock, high-level Wind/Dark/Fire/Perfumery facilities | More field and facility level capacity; field crew demand may rise. Recompute actual crop/ore/water workload rather than extrapolating a fixed worker ratio. |
| 22 | 47 | Tidewhisper Sandcastle Lv5, Crafting Table Lv9, Bouncy Brew Keg Lv6, Blazing Stove Lv6; current maximum | Final staffing is a recipe-specific portfolio. The 47 cap is not a target production headcount; reserve capacity for field work, dispatch or Wishstar production when more valuable. |

**Capacity source:** Aniimoplay RV1–22 guide, which attributes capacity, unlock and facility counts to game-data build 1.1.3846247; AniimoVerse's worker guide independently summarizes 8 places at RV2 through 47 at RV22. The current repository's RV production staffing JSON contains RV2–22 capacity and facility counts but no RV1 row.

## 3. Facility-to-job crosswalk

Always read the selected recipe's live **Ability Distribution** panel. The facility name alone may not communicate every crop-stage requirement, and some jobs are conditional.

| Facility / task | Work ability | Personality bonus |
|---|---|---|
| Farmland | Grass, Water, Dark, Earth; Hauling for moving completed output | None |
| Woodland | Grass, Water, Dark, Earth | None |
| Mine | Earth | Playful |
| Well | Water | Faithful |
| Carousel Mill | Wind | Tenacious |
| Joy Wheel Loom | Wind | Faithful |
| Crafting Table | Artisanship | Judicious |
| Woodworking Bench | Artisanship | Energetic |
| Claw Game Cooker | Fire | Practical |
| Simmering Pot | Fire | Tenacious |
| Chimney Kiln | Fire | Practical |
| Blazing Stove | Fire | Nimble |
| Jukebox Dryer | Dark | Nimble |
| Pickling Jar | Dark | Playful |
| Bouncy Brew Keg | Water | Energetic |
| Phonolfactory Table | Perfumery | Instinctive |
| Tidewhisper Sandcastle | Leisure | Judicious |
| Dewy House | Leisure | Instinctive |
| Nimbus Bed | Leisure | Judicious |
| Starfall Hammock | Leisure | Faithful |
| Floral Windmill | Leisure | Nimble |
| Dance Pad Polisher / Aniipod Maker | Lightning | No personality bonus |
| Heat Furnace | Fire | No personality bonus |
| Cooling Unit | Ice | No personality bonus |
| Sunlamp | Light | No personality bonus |
| Crackle Generator | Lightning | No personality bonus |

Personality matching is documented as +20% work efficiency once, after the ability requirement is met. It is a speed/workload modifier, not evidence of a 20% increase in item yield. Do not substitute personality for missing ability level.

## 4. Worker candidate pools — exact form and level matter

The repository's 585-row work-ability census is a capability catalogue, not an efficiency ranking. Candidate examples below are role pools, not a final assignment list. Verify exact form, ability level and individual personality before assigning.

| Job | Accessible / basic candidates | Higher-tier candidates / caveat |
|---|---|---|
| Hauling | Basic Grizbo, Bouldus, Shrubclaw, Waleetle and other Lv3 forms | Prismana Grizbo and other Prismana forms can reach Lv4. Avoid diverting a critical Fire/Water/Ice/Earth/Dark producer solely to increase hauling level. |
| Artisanship | Blazen, Thornblade, Eklue, Dazmand, Fulmintis and other Lv3 forms | Prismana forms can reach Lv4. Blazen and some others also carry Lightning, creating potential competing demand. |
| Fire | Flamerion is a useful basic Lv3 specialist; Ignitis and other forms are alternatives | Prismana Infergon, Magmarex and Scorchhowl can reach Lv4. Check their other jobs before using as haulers. |
| Water | Erlath and other basic Water Lv3 forms | Prismana Glacy and other forms can reach Lv4; Water is also needed by field/well work. |
| Grass | Basic Grass forms cover early sowing/field roles | Prismana Somniwing reaches Lv4; do not remove the only Grass coverage from crop/woodland tasks. |
| Earth | Shrubclaw, Bouldus and other basic Earth Lv3 forms | Prismana Grizbo reaches Lv4; Earth competes between Mine and field reclamation. |
| Wind | Cornet, Tromber, Tubster and other basic Wind Lv3 forms | Prismana Wind forms can reach Lv4; use for Loom/Mill only when the selected chain needs them. |
| Dark | Dreaple, Fragrancier, Pawney and other basic Dark Lv3 forms | Prismana Inferlupa/Pawney and others can reach Lv4; Dark also covers field reaping/reclaiming. |
| Lightning | Blazen, Dazmand, Fulmintis and other Lv3 forms | Prismana forms can reach Lv4; Lightning may be required for multiple utility facilities. |
| Ice | Geoclaw and other basic Ice Lv3 forms | Prismana Glynsera can reach Lv4; Ice demand is conditional on Cooling Units. |
| Light | Fennelun is a basic Light Lv3 option | Current catalogued Light ceiling is Lv3; Sunlamp demand is conditional on crop choice. |
| Leisure | Dreaple, Gracewing, Irisal and other basic Lv3 forms | Prismana Somniwing/Irisalis can reach Lv4; keep Leisure workers off higher-value production only when the leisure recipe has value. |
| Perfumery | Fragrancier Lv3 | Dewy is only Lv1. Current catalogue has no Perfumery Lv4 worker; two high-level perfume posts cannot both be staffed at full rate. |

**Availability rule:** Base forms are the progression default. Prismana forms are conditional upgrades, not assumed to be owned or available at every RV. The 261-form AniimoVerse catalogue and the 96-worker Aniimoplay list have different scopes; do not mix their counts without preserving source and form dimensions.

## 5. Efficiency rules that must drive the optimizer

### Compare ability level to recipe step level

The AniimoTools production simulator publishes separate efficiency tables for processing and field/leisure/generator work. For processing, a worker one level above a recipe step can be substantially faster; a worker below the required level can be heavily penalized. For Mine/Well/Leisure/Generator, the multiplier table differs. The model must use the selected recipe's step level, not just facility level.

### Personality comes after suitability and recipe level

Matching personality gives +20% work efficiency. For a step-3 processing recipe, the published table gives Lv3 + matching personality 120%, while Lv4 without the matching personality is 100%. This comparison should not be generalized to every step or job category.

### Feed the Home

AniimoTools reports an empty food bowl reduces every Home Aniimo's work contribution to ×0.2. Feeding is a system-wide prerequisite, not a minor bonus.

### Electric mode

From RV12, eligible facilities can operate without a worker using Electric mode, at up to ×1.2 according to grid efficiency. Compare the opportunity cost of a worker against Electric-mode speed and power cost. A workerless station still requires materials and hauling logistics.

### Field crew is not plot count

Farmland, Woodland and Mine placement caps are not equal to worker headcount. The selected crop, environmental conditions, watering, harvest timing and formula Ability Distribution determine actual field demand. A plan must not assign one worker per plot by default.

## 6. Corrected hauling policy

The legacy file uses a heuristic of roughly one hauler per five staffed stations, with a minimum of two. This was calibrated against one RV12 simulator example and is not validated across RV levels, layouts or production goals.

Replace that fixed ratio with a measured policy:

1. Start with the minimum Hauling coverage needed to keep the selected production plan from blocking.
2. Observe facility output buffers and Home storage. If a facility's output buffer fills and the next batch cannot start, hauling may be the bottleneck.
3. Add one hauling-capable worker at a time, then compare delivered resources and total completed production over the same interval.
4. Stop adding haulers when extra delivered output is smaller than production lost by diverting that worker from its best alternative role.
5. Prefer a worker whose non-hauling ability is not currently needed by a critical station. Do not automatically assign the highest-level hauler.
6. Treat the simulator's “game asks” requirement and its “minimum team” as separate metrics. The RV12 example shows 7 requested positions versus 4 modeled positions; neither number is a universal prescription.
7. Never assume that a worker with Hauling and Fire, Water, Ice, Earth or Dark can contribute fully to both at once.

**Hauling measurement target:** delivered units/hour; output-buffer occupancy; blocked-batch time; hauler travel/idle time; production-worker opportunity cost; net finished goods/hour.

## 7. Corrected multi-suitability policy

Multi-suitability is capability, not a free efficiency multiplier. It can be useful for filling shortages or sharing workers across posts with non-overlapping workloads, but it can also cause task competition.

- Prefer a dedicated single-job worker for a critical, continuously supplied production station when available.
- Use multi-suitability forms when they fill a shortage without displacing a more valuable job, or when jobs are naturally intermittent and can safely share one worker.
- Do not score a worker higher simply because it has more suitability icons.
- Do not assume “two job axes” means simultaneous work. The worker can only occupy one post at a time.
- Test whether Manage-tab assignment/locking prevents task switching; the sources do not yet prove its full effect on all AI priorities.
- Treat user-observed switching to another eligible suitability as U until a controlled client test establishes exact conditions and priority order.

## 8. Controlled client test plan

These tests are required before publishing a final “best worker per RV” table.

### Test A — Dedicated versus multi-suitability worker

Hold recipe, station level, input supply, food, grid and facility layout constant. Compare a dedicated worker against a multi-suitability worker with the same relevant ability level and personality if possible.

Record intended-task time share, number of task changes, time spent on each alternate job, completed batches/hour, and station idle time/reason. Repeat at least three times. Record exact form, ability levels, personality, facility and selected recipe.

### Test B — Assignment lock / Manage tab

Use the same worker and layout. Compare automatic assignment with explicit assignment through the facility Manage tab. Observe whether the worker leaves its assigned station when another eligible task becomes available. Do not assume the lock works until observed.

### Test C — Hauling increments

Run the same production plan with 0, 1, 2, 3… additional Hauling workers as the Home cap permits. Change only the hauling count between trials. Measure delivered goods/hour, output-buffer blockage, production batches/hour and opportunity cost from workers removed from production/field duty.

### Test D — RV milestone samples

At minimum test RV2, RV6, RV12, RV17, RV18 and RV22. These represent automation onset, first major station expansion, Electric mode, high-capacity midgame, late workshop expansion and maximum cap. Add intermediate RV levels when new facilities or duplicate posts materially change job competition.

### Test E — Food, power and environment controls

Repeat one baseline with full food, one with the food warning, and one with different power efficiency/environment conditions to confirm the size of their effects. Do not mix these variables into the task-switching test.

## 9. Required output of the final optimizer

The finished RV1–22 staffing catalog should have, for every level:

- capacity and number of Aniimo committed to dispatch/Wishstar activity;
- facility placement and upgrade caps;
- active recipe set and formula Ability Distribution;
- field crew requirements by role and level;
- candidate exact forms, separated into basic and Prismana;
- worker personality compatibility;
- intended assignment and task-switch risk;
- Electric-mode eligibility and grid requirement;
- measured hauling requirement rather than a fixed ratio;
- total headcount, unused reserve and combat-roster opportunity cost;
- throughput estimate, confidence class and source build.

The optimizer must support different goals (RV upgrade rush, Home Coin production, Aniimo EXP/Aniipod production, specific materials, or balanced operation). There is no single universally optimal staffing roster independent of recipe selection and owned forms.

## 10. Current open research questions

1. Exact scheduler priority when an Aniimo has several eligible work abilities.
2. Whether explicit Manage-tab assignment prevents all alternate-task switching.
3. Whether the game chooses the same task deterministically or appears random under identical conditions.
4. How hauling demand scales with facility layout, storage placement, distance and production throughput.
5. Whether a hauler can perform other work during a haul cycle and how busy-time display accounts for it.
6. Whether Electric mode is always superior for low-value facilities once grid load and hauling are included.
7. Exact field crew headcount by crop mix and plot tier, especially at RV21–22.
8. How to assign Prismana specialists without sacrificing critical basic-form coverage.
9. Current facility worker caps and exact per-facility Ability Distribution for every late-game recipe.
10. Live-client confirmation of the RV22 endgame plan; game-data extraction alone is not live AI verification.

## Sources reviewed

- AniimoVerse, “Homeland staffing and the best Aniimo workers” (updated 14 Nov 2026): https://www.aniimoverse.com/guides/homeland-staffing
- AniimoVerse, “Homeland Build Order for Free Players”: https://www.aniimoverse.com/guides/homeland-priorities
- AniimoTools, “Aniimo at work: who does which job in your Home” (28 Nov 2026): https://aniimotools.dev/systems/homeland/aniimo-at-work/
- AniimoTools, “Home Production Simulator: Best Setup per RV Level”: https://aniimotools.dev/systems/homeland/production-simulator/
- AniimoTools, “RV Levels: Costs, Materials and Aniimo Limit”: https://aniimotools.dev/systems/homeland/rv-levels/
- Aniimoplay, “Aniimo RV Levels 1–22” (updated 29 Oct 2026; cites game-data build 1.1.3846247): https://aniimoplay.com/homeland/rv-levels
- Aniimoplay, “Aniimo Homeland Workers and Jobs” (updated 29 Oct 2026): https://aniimoplay.com/homeland/workers
- Aniimoplay, “Aniimo Homeland Planner: Best Setup for Every RV Level”: https://aniimoplay.com/homeland
- Aniimo Field Guide, Homeland planner (labels facility requirements as in-game, decoded or single-source): https://aniimo.lin3.net/en/tools/homeland
- Existing repository capability census: data/homeland/work-abilities/all-assignments-585-2026-12-03.json
- Existing repository per-RV facility/capacity inventory: data/homeland/worker-suitability/rv-production-staffing-plan-2026-12-03.json
- Existing repository facility crosswalk: docs/homeland/work-abilities/worker-suitability-and-production-staffing-2026-12-03.md

## Supersession note

This research record supersedes the earlier interpretation of fixed hauling_target values as recommended headcounts and supersedes any rule that multi-suitability should be rewarded as a staffing efficiency advantage. Keep the old numeric targets only as historical heuristics until replaced by controlled observations. The 585 work-ability rows remain a capability census, not a staffing optimization result.

**Next milestone:** controlled task-selection and hauling tests, followed by a recipe-specific staffing optimizer for RV2, RV6, RV12, RV17, RV18 and RV22.
