# Aniimo Optimization Companion — Product & Technical Blueprint

**Record:** APP-ANIIMO-OPT-2026-12-04  
**Status:** MVP foundation; calculations remain provisional where source data is incomplete.

## Product goal

A mobile-first progression and min-max companion that answers:
- What can I efficiently produce at my current RV?
- Which facility/recipe should I run, and what inputs/workers does it need?
- Which Aniimo from my owned roster should fill each post?
- What is the bottleneck: workers, crop supply, facility throughput, power, storage or hauling?
- What should I unlock, upgrade, farm or capture next?

## Core product areas

1. **Progression dashboard** — RV1–22, capacity, unlocked facilities, next unlocks and current progression goals.
2. **Homeland optimizer** — recipe-specific production plans, staffing, field supply, hauling and Electric-vs-staffed comparison.
3. **Aniimo roster** — owned exact forms, work ability levels, personality, food state, unlock/acquisition status; prevent one Aniimo being assigned to multiple simultaneous posts.
4. **Recipe planner** — input/output quantities, batch time, target quantity, required crop cycles and production-chain dependencies.
5. **Upgrade planner** — target upgrade, material deficits, production chain, estimated time and recommended order.
6. **Evidence browser** — source, patch/build, evidence class (E1–E4/U), last verified date and unresolved conflicts.
7. **Test lab** — controlled staffing trials, compare actual outcomes with model predictions and promote only repeatable results.

## MVP delivered in this repository

The first browser app is a static, mobile-first dashboard served from `app/index.html`. It reads the repository's JSON records directly. It includes:
- RV selector and capacity/slot-pressure summary
- ability demand view for the selected RV
- recipe arithmetic for the existing RV2 Wheatmeal and Growth Bud examples
- explicit warning that all-stations-staffed is a stress-test ceiling, not a roster recommendation
- links to source records

No account, server, database service or paid hosting is required for this static MVP. GitHub Pages can serve it. User-owned Aniimo roster storage is intentionally not implemented yet; a later local profile layer can use browser storage/export, with optional cloud sync only if explicitly configured.

## Architecture

- **Canonical research:** GitHub JSON/Markdown in this repository.
- **Narrative/evidence archive:** Dropbox, not an app runtime dependency.
- **Frontend:** static HTML/CSS/JavaScript; no framework/build step for the first release.
- **Calculation engine:** separate pure JavaScript module; calculations consume source JSON and user inputs.
- **Validation:** schema/data checks in GitHub Actions; unit tests for formulas before recommendations are enabled.
- **Hosting:** GitHub Pages from repository root, path `/app/` (or Pages artifact deployment later).

## Optimizer design (next releases)

The optimizer must model:
- Recipe-specific required ability step and station class.
- Station-class efficiency, work level, personality bonus and food multiplier.
- Exact owned form and individual personality, not species-wide assumptions.
- One worker = one simultaneous post; multi-ability workers are assignment alternatives, not extra workers.
- Resource supply rates, crop plots and recipe dependencies.
- Facility batch time and output-buffer headroom.
- Hauling as a marginal logistics role with production opportunity cost, never a fixed universal target.
- Electric mode from RV12 with grid capacity and supply constraints.
- Capacity budget including field crews, utilities and logistics, not just workshops.

### Recommendation labels

- **VERIFIED_FOR_BUILD:** repeated controlled in-client evidence for matching build and conditions.
- **PROVISIONAL_CALCULATED:** derived from documented rates/recipes; no direct controlled confirmation.
- **CANDIDATE:** plausible form or route; insufficient inputs to rank.
- **BLOCKED_BY_DATA:** source conflict or missing required parameter.

Never present a candidate pool or all-stations-staffed stress test as a recommendation.

## Data contracts required

- `game_version`, `record_updated`, `source_refs`, `evidence_class` on every optimizer input.
- Exact recipe ID, station ID, ability level, workload, inputs, output and known timer.
- Worker form ID, owned flag, ability profile, instance personality, level, food state.
- RV capacity and facility unlock/placement/worker-slot constraints.
- Explicit unknown/null values; do not silently fill from assumptions.

## Release roadmap

- **MVP 0.1:** RV dashboard, ability demand and two worked recipe calculators (implemented).
- **0.2:** importable owned Aniimo roster and exact-form worker ranking.
- **0.3:** recipe catalog browser, target quantity planner and crop supply planner.
- **0.4:** assignment optimizer with worker uniqueness, personality and facility efficiency.
- **0.5:** Electric/power and hauling marginal analysis.
- **0.6:** upgrade gate planner across RV2–22.
- **0.7:** controlled-test capture and model-vs-observation comparison.
- **1.0:** evidence-aware recommendations across the complete current game build.

## Known limitations at MVP

- Wheatmeal timer and source gross/hour conflict remains unresolved.
- Farmland tending ability distributions may be stale after the rain-watering patch.
- No player-owned roster has been entered.
- No controlled staffing trials are populated.
- Therefore the MVP displays calculated facts and input arithmetic, not an authoritative personalized min-max roster.
