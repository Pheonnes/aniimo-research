# Homeland Staffing Controlled-Test System

**Record:** HWA-STAFFING-CONTROLLED-TEST-SYSTEM-2026-12-03  
**Status:** Protocol and empty data-collection templates; no live-client measurements are implied.  
**Initial checkpoints:** RV2, RV6, RV12, RV17, RV18, RV22  
**Final coverage target:** RV2–RV22, with RV1 documented as the manual baseline.

## Objective
Produce reliable, recipe-specific staffing recommendations for each RV level. Optimize measured net completed output and delivered resources per unit time, subject to Home capacity, worker availability, task competition, input supply, output-buffer limits and player-selected priorities. A suitability catalog is a candidate generator only, not a staffing recommendation.

## Evidence and status rules
- E1: direct current-client observation, recording, screenshot or controlled measurement. Record game build and test conditions.
- E2: extracted game data with build identifier. Use for static recipe, facility, ability and capacity facts; not live scheduler claims.
- E3: in-game-checked secondary guide. Record source and date.
- E4: derived calculation or model.
- U: unverified hypothesis or player observation awaiting isolation.

Statuses: NOT_TESTED, IN_PROGRESS, PROVISIONAL, VERIFIED_FOR_BUILD, SUPERSEDED. Never mark a recommendation VERIFIED_FOR_BUILD based only on a suitability table, guide, simulation or one uncontrolled observation.

## Initial checkpoint selection

| RV | Capacity | Why it matters | Primary test emphasis |
|---:|---:|---|---|
| 2 | 8 | First worker automation; tight roster | Crop coverage, first hauling role, initial workshop posts |
| 6 | 20 | Broad early facility set; dispatch and plant research | Field vs workshop vs dispatch opportunity cost |
| 12 | 32 | Power module and Electric mode | Powered vs staffed station, power-grid efficiency, logistics |
| 17 | 42 | Mature roster and additional facilities | Multi-post competition, leisure and workshop staffing |
| 18 | 43 | Facility/post expansion | Marginal value of extra capacity; paired RV17 comparison |
| 22 | 47 | Current maximum and late-game facility tiers | Late-game recipe staffing and final capacity pressure |

Checkpoint testing does not replace intermediate RV research. Use results to identify phase changes, then cover every intervening RV.

## Experimental design

### Freeze the test context
For every run record client build/version, RV, Home capacity, exact facility level and post count, exact recipe and recipe step, selected Ability Distribution shown in the client, ingredient stock, storage free space, worker form/level/personality/food state, power state and relevant buffs or environmental conditions.

Keep recipe, facility level, input quantity, storage headroom, power mode and observation duration constant when comparing worker configurations. If a control changes, create a separate comparison condition.

### Controlled configurations
Compare applicable variants:
- A: facility unstaffed / baseline (or Electric mode baseline where available).
- B: one dedicated worker with the required ability.
- C: one multi-suitability worker eligible for competing jobs.
- D: dedicated worker plus additional eligible jobs/posts.
- E: alternative candidate with same work level but different personality.
- F: same candidate with matching personality.
- G: hauling allocation increments (0, 1, 2, 3…); stop when additional hauling no longer improves net output or costs more production value than it recovers.

Do not run irrelevant variants. At RV12+, compare eligible Electric mode against staffed mode under equivalent supply and power conditions.

### Repeats and validity
Run at least three valid repeats per configuration; use five when results vary materially. Alternate configuration order where possible. Reset input quantities and storage headroom between runs. Exclude a run only with a recorded reason (disconnect, interrupted test, missing inputs, full storage, unexpected player interaction).

### Scheduler observation
Record intended assignment and actual task at a consistent interval (recommended every 30 seconds), capturing every observed switch. Distinguish intended post, competing task, hauling, idle/waiting, missing-input block, full-output block and unknown/unobservable state.

Do not call switching random unless trials establish randomness. The working hypothesis is task competition/priority selection; deterministic priority, lock behavior and random selection remain separate questions.

### Required metrics
- completed recipe batches and items per hour;
- time to complete a fixed batch;
- station active/idle/blocked time;
- input starvation duration;
- output-buffer blockage duration and amount;
- delivered resources per hour;
- hauling trips and hauling time share;
- task switches per worker-hour;
- worker productive time by intended role;
- Aniimo capacity consumed and displaced alternatives;
- power consumed / power availability where relevant.

Calculate net output only from completed production, not theoretical facility speed. Keep raw observations and derived metrics separate.

## Recipe-specific recommendation rules
Each recommendation is keyed by game build + RV + facility + facility level + recipe ID/name + recipe step + operating mode.

A recommendation must include exact worker form (species and form/variant), work ability and level, personality match, food state, assigned post, competing eligible tasks, hauling allocation, measured outcome range, tested alternatives, capacity and opportunity cost, evidence references, repeat count and limitations.

Recommend the smallest tested roster that meets the stated throughput target without unacceptable blockage or task diversion. If configurations are indistinguishable, prefer lower capacity cost and simpler assignment. Do not optimize raw worker count or theoretical suitability count.

## Hauling policy
There is no approved fixed hauling target. Test hauling in increments and record marginal gain in delivered resources and net completed production. Haulers can incur production opportunity cost; a worker that can perform several tasks is not automatically an efficient dedicated hauler. Stop increasing hauling when buffers remain clear and further haulers reduce net output or add no measurable benefit.

## Multi-suitability policy
Treat multi-suitability as a capability set, not a quality score. A worker may be selected by competing tasks. Measure actual time allocation and switches. A dedicated single-suitability candidate may outperform a higher-level multi-suitability candidate if it reliably stays on the target recipe.

## Data files
- data/homeland/worker-suitability/controlled-test-schema-2026-12-03.json: canonical field definitions and record shape.
- data/homeland/worker-suitability/controlled-test-register-2026-12-03.json: six checkpoint records, test queue and empty trial arrays.
- Add one trial object per valid run; never overwrite raw observations with averages.
- Keep recipe recommendations in a separate derived dataset after sufficient trials exist.

## Initial execution queue
1. RV2: first crop + hauling + Carousel Mill / Dance Pad Polisher recipes actually in use.
2. RV6: active crop/woodland/mine supply plus Crafting Table, Woodworking Bench, Chimney Kiln, Phonolfactory Table and Bouncy Brew Keg recipes that can be supplied.
3. RV12: repeat relevant RV6 recipe tests and compare eligible Electric mode / staffed mode; include Crackle Generator power constraints.
4. RV17: test mature multi-post competition and additional leisure/workshop facilities.
5. RV18: paired RV17/RV18 comparison to isolate marginal facility and capacity effects.
6. RV22: late-game recipe/facility tiers and final 47-capacity allocation.

Populate exact recipes from the current client's recipe list and selected Ability Distribution, not inferred solely from facility names.

## Current limitations
No live-client test measurements are included in this initial system. User-observed task switching remains U until controlled tests identify scheduler behavior. Existing fixed hauling target values remain legacy/unverified and must not be used as recommendations.
