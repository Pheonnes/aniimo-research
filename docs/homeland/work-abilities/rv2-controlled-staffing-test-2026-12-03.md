# RV2 Controlled Staffing Test — Pre-registration

**Record:** HWA-RV2-STAFFING-TEST-PREREG-2026-12-03  
**Status:** PRE-REGISTERED; no live-client runs or final worker recommendations yet.  
**Home capacity:** 8 Aniimo  
**Facility context:** Farmland, Storage Unit/Hauling, Carousel Mill Lv1, Dance Pad Polisher Lv1. Woodland is unlocked; do not add its jobs unless the test is explicitly a resource-supply scenario.

## 1. Exact recipe queue

| Test ID | Facility | Recipe | Inputs / batch | Output / batch | Workload | Required ability | Recipe evidence |
|---|---|---|---|---|---:|---|---|
| RV2-MILL-WHEATMEAL | Carousel Mill Lv1 | Wheatmeal | Wheat ×50 | Wheatmeal ×1 | 54 | Wind Lv1 | Carousel Mill recipe catalogue |
| RV2-POLISHER-GROWTH-BUD | Dance Pad Polisher Lv1 | Growth Bud | Potato ×23 | Growth Bud ×3 | 1,200 | Lightning Lv1 | Dance Pad Polisher facility audit |

Growth Bud produces 3,000 Aniimo EXP per batch (3 × 1,000 EXP). It is an EXP item, not a Home Coin recipe. Wheatmeal is a processing intermediate; assess its value by downstream use and input opportunity cost rather than treating gross sale value as net profit.

## 2. Upstream crop supply queue

| Crop | Farmland gate | Growth snapshot | Reported tending jobs | Required validation |
|---|---:|---:|---|---|
| Wheat | Farmland Lv1 / RV1 | 4m | Grass Lv1, Dark Lv1 | Capture current Ability Distribution; separate reclaim/plant/reap jobs |
| Potato | Farmland Lv2 / RV2 | 10m40s | Earth Lv1, Grass Lv1, Dark Lv1 | Capture current Ability Distribution; verify post-26-Nov update |

The crop recipe/tending table is a 23-Nov-2026 source snapshot. The 26-Nov official update added automatic rain watering. The exact current in-client Ability Distribution and post-update cycle must be captured before assigning crop workers. Do not assume the old Water stage is still required or that every other tending stage changed.

## 3. Candidate pools — test candidates, not recommendations

Exact species-form-level candidates are taken from the repository's 2026-12-03 AniimoVerse ability census. Personality is per individual Aniimo and must be read from the player's actual instance; do not infer it from species.

### Carousel Mill — Wind Lv1
- Wind Lv1: Chirpi Basic, Chirpi Beach Form, Chirpi Highland Form, Nimbi Basic, Nimbi Rainfall Form, Nimbi Cloudmist Form, Nimbi Plateau Form, Flutternym Basic/Flowerfield/Nighttime/Timberline Form, Eko Basic, Hypnowl Basic, Jawling Basic/Mountain, Jeglid Tempest Form, Puffby Basic.
- Wind Lv3 candidates: Cornet Basic/Beach/Highland, Eklue Basic, Tromber Basic/Beach/Highland, Tubster Basic/Beach/Highland, and other exact-form rows in the Wind catalogue.
- Test a Wind Lv1 baseline against one Wind Lv3 candidate. Where available, compare a Tenacious individual against a non-Tenacious individual of the same ability level. Tenacious is the listed Carousel Mill +20% personality match.
- Prefer a single-suitability candidate for the scheduler control if one is available in the player's collection; record all other eligible tasks for each selected form.

### Dance Pad Polisher — Lightning Lv1
- Lightning Lv1 candidates: Bolty Basic/Timberline Form, Bulbly Basic, Fentuft Basic, Nimbi Rainfall Form.
- Higher-level comparison candidates include Blazen Basic/Timberline Form, Dazmand Basic, Fulmintis Basic, Besauce Basic, Jaguaraun Basic, and exact forms in the Lightning catalogue.
- No matching personality bonus is listed for Dance Pad Polisher. Compare by work level, actual scheduler behavior and opportunity cost.

### Hauling
- Hauling Lv1 candidates include Budclaw Basic and its regional forms, Fentuft Basic, and other exact forms in the Hauling roster.
- Hauling Lv3 candidates include Bouldus Basic/Snowfield, Grizbo Basic, Jaguaraun Basic, Shrubclaw Basic/regional forms and Waleetle Basic/Snowfield.
- Hauling Lv4 candidates are Prismana forms and are not assumed available or appropriate at RV2. Every Hauling form also has another production ability in the census; no hauling-only form was found. Hauling therefore has a measurable production opportunity cost.

Do not assign an exact candidate to the user's roster without confirming they own that exact form and instance.

## 4. Controlled configurations

### A. Wheatmeal
1. Record baseline with no Wind worker; measure whether station remains idle and output-buffer state.
2. Assign one Wind Lv1 candidate; measure actual time for one complete batch and at least three repeats.
3. Assign one Wind Lv3 candidate; measure the same.
4. For same-level candidates, compare Tenacious vs non-Tenacious instances if available.
5. Observe task assignment at 30-second intervals; log task switches and hauling interruptions.
6. Record Wheat input stock, Wheatmeal output stock, delivered Home Storage count, and time from batch completion to pickup.

### B. Growth Bud
1. Record baseline with no Lightning worker.
2. Assign one Lightning Lv1 candidate; measure at least three complete batches.
3. Compare with one higher-level Lightning candidate, keeping inputs and facility conditions constant.
4. Log Potato stock, Growth Bud output, station active/idle time, and delivery time.
5. No personality comparison is required unless the live client reveals a Polisher bonus not present in the current facility audit.

### C. Hauling increments
1. Start with zero assigned dedicated haulers; measure output-buffer blockage and delivery.
2. Add one Hauling worker; repeat under equivalent production demand.
3. Add a second only if the first produces a measurable improvement and Home capacity allows.
4. Compare net production and crop/processor idle time, not just number of trips.
5. Record whether a worker intended for production is diverted to Hauling and quantify the lost target-task time.

### D. Eight-slot capacity budget
At RV2, record all eight slots and every competing use (field, workshops, hauling, dispatch, Homebuilding/Wishstar or other active assignment). Do not assume every unlocked station should be staffed simultaneously. The test goal is a recipe-specific allocation under a stated workload, not a universal eight-worker roster.

## 5. Required run observations

For each run record:
- build/version, RV, facility level, recipe and exact selected Ability Distribution;
- exact worker species/form/ability level/personality/food state;
- intended post and actual task at each observation;
- duration, completed batches and items;
- start/end ingredient stock and storage free space;
- output buffer occupancy and blocked seconds;
- hauling trips, delivery time and resources received in Home Storage;
- worker time share by target task, competing task, hauling, idle and blocked states;
- excluded-run reason if any.

Use at least three valid repeats per configuration; use five if variation is material. Keep raw run records immutable. No average or best-run result replaces raw observations.

## 6. Provisional RV2 decision gates

A recipe-specific recommendation cannot be published until:
1. Current in-game Ability Distribution is captured for Wheat, Potato, Wheatmeal and Growth Bud.
2. At least three valid repeats exist for the competing worker configurations.
3. Actual task switching is observed and quantified.
4. Hauling allocation is tested against buffer blockage and production opportunity cost.
5. The selected roster fits within the eight-slot capacity under the declared workload.

## 7. Evidence and source boundaries

- Repository: `docs/homeland/facilities/carousel-mill/recipes.md` and `timing-emode.md` — source-reconciled formula and workload data.
- Repository: `docs/homeland/facilities/dance-pad-polisher.md` — current recipe, EXP, work-level, timing and crop-chain audit; source-checked 19-Nov-2026.
- Repository: `docs/homeland/facilities/farmland/recipes.md` and `watering-timing.md` — crop recipe/tending snapshot and post-update verification gaps.
- Repository: `data/homeland/work-abilities/hauling-1100-2026-12-03.json`, `wind-1006-2026-12-03.json`, `lightning-1004-2026-12-03.json`, plus Grass/Dark/Earth catalogues — exact form candidates.
- Official 26-Nov update: https://store.steampowered.com/news/app/4126040/view/686396970470736784

**Evidence boundary:** Static recipe and ability records are source-reconciled but not live-client proof of scheduler behavior or current formula panels. No live test has been performed by this document.
