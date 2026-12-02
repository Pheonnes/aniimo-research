# Aniimo Research Reference Ledger — Evidence Tiers, Calculations & Stop Rules

As of 2026-12-02. This is the durable stopping point for completed evidence passes. Read it before repeating searches.

## Operating rules
- Use recent community evidence (normally updated within six months) as usable evidence when source identity, date/build and scope are recorded. Recency is relevance, not proof.
- Evidence tiers: official/game-client; current structured community database or game-data extraction; dated specialist guide; player report/client capture; derived calculation.
- Keep source-reported values distinct from calculated values. Preserve competing values when definitions differ.
- Publish provisional calculations where possible. A conflict should narrow the question, not halt unrelated work.
- Reopen only for a new source version, a new client observation, a material contradiction, or a specific missing row now obtainable.
- Do not rerun broad searches for a count already recorded here. Continue with row-level diffs or named evidence gaps.

## Confidence labels
- VERIFIED: directly supported by current official/client evidence or exact replicated data.
- HIGH CONFIDENCE: independent, recent, scope-compatible sources agree.
- PROVISIONAL: current community evidence or transparent derivation; further validation remains.
- LOW CONFIDENCE: single-source report, unclear scope, or indirect inference.
- CONFLICTING: sources use different or undefined scopes; retain values and explain the distinction.
- BLOCKED: a specific missing observation prevents an exact claim, not the whole workstream.

## Homeland — worked reconciliation (2026-12-02)

### Facility scope
- 23 is the recipe-bearing facility subset: 9 Materials Production + 12 Materials Processing + 2 Item Production. AniimoGuide and Metabot both report 23 recipe-making facilities. Confidence: HIGH.
- The 29 total is a functional-family count, but the named membership differs by source. AniimoVerse includes Storage Unit and groups Crackle Generator + Crackle Power Pole as one functional auxiliary family; AniimoGuide and Daily Aniimo list Generator and Power Pole separately and omit Storage Unit from their displayed 29-name catalogues.
- The source union therefore contains 30 named components: 23 recipe-bearing facilities plus Storage Unit, Heat Furnace, Cooling Unit, Sunlamp, Crackle Generator, Crackle Power Pole and Hatchinator. Do not treat 29 as a canonical list of 29 distinct physical objects. Confidence: HIGH that the source lists differ; exact in-client taxonomy remains unverified.

### Recipe count units
| Source | Reported count | Count unit / scope | Status |
| --- | ---: | --- | --- |
| AniimoGuide | 263 | Itemized count across 23 recipe-bearing facilities; overview total is 262 because Farmland summary understates 26 as 25 | HIGH |
| Metabot | 263 | Facility recipe rows; plus 39 hand-crafting recipes | PROVISIONAL |
| Wikily | 201 | Unique recipe cards; explicitly says each recipe appears once and methods are compared within the card | PROVISIONAL |
| AniimoVerse headline | 783 | Headline production-formula counter | CONFLICTING |
| AniimoVerse body | 640 | Descriptive production-formula count | CONFLICTING |

- 262 vs 263 is resolved: the AniimoGuide overview labels Farmland as 25, but its detail page lists 26. Its level additions total 26 (4+2+2+3+5+4+3+3), bringing the itemized overall count to 263 and matching Metabot. Confidence: HIGH.
- Wikily's 201 is not directly comparable to 262/263: it explicitly normalizes each recipe to one card while exposing Aniimo-work, Electric and Quick methods. A 201 unique-card catalogue can coexist with a larger count of method/facility rows, but the exact mapping is not yet proven.
- AniimoVerse's 783 vs 640: difference 143; 640/783 = 81.74%; 783 is 22.34% higher than 640. The page does not define the two counters, so neither should be silently selected as canonical.
- Metabot's 39 hand-crafting recipes are a separate category from its 263 facility recipe rows. Do not add unless the requested metric explicitly includes hand-crafting.
- Metabot's eight displayed job-group counts sum to 215 populated job memberships, not unique recipe rows or full game staffing coverage. Exact extraction-row arithmetic: 263 rows = 211 rows with a populated job field + 52 dash rows; 215 memberships = 211 populated rows +4 extra memberships from multi-job Farmland Wheat/Captain Spud/Quick Wheat. The 52 dashes are Farmland 5, Woodland 1, Well 10, Bouncy Brew Keg 20 and Phonolfactory Table 16. AniimoTools confirms Water/Perfumery and Farmland/Woodland abilities omitted by Metabot, so its 215 is incomplete game staffing evidence.

### Worker profiles and ability memberships
- AniimoVerse reports 261 exact-form worker profiles across 13 abilities.
- Nine elemental ability counts sum to 358 memberships: Fire 34, Grass 56, Water 60, Earth 35, Lightning 26, Ice 32, Wind 52, Dark 50, Light 13.
- Four general ability counts sum to 227 memberships: Hauling 108, Artisanship 56, Leisure 61, Perfumery 2.
- These are ability-membership counts, not unique Aniimo counts. Do not sum 358+227 and call the result unique workers. Normalize as a many-to-many relation keyed by exact form.
- The 261 profile count is the unique-form baseline; the 358 elemental memberships imply 97 memberships beyond a one-element-per-form model, so multi-element assignments/overlapping profiles must be represented rather than deduplicated away.

### Other useful current mechanics
- AniimoVerse's November 14 Homeland guide reports 34 growables: 21 Farmland and 13 Woodland; five Farmland entries are seasonal.
- Its planting example (fed workers, no personality bonus) gives Lv.1=60, Lv.2=90, Lv.3=120, Lv.4=150 workload/minute. The guide explicitly cautions that other operations use different rates.
- Matching personality adds 20% speed where supported; the source reports 19 facility types with personality bonuses. Treat the bonus as facility/formula-specific, not universal.
- Workers assigned to Homeland leave the active combat/exploration roster. Hauling transfers capped facility output to Home storage.
- The AniimoVerse optimizer jointly models whole production chains, but labels estimates and exclusions. Its page says Starfall Hammock cooling and Tidewhisper Sandcastle environment rules are not yet applied; outputs remain modeled estimates, not observed guarantees.
- A September 18, 2026 player discussion (+251 votes) independently reports the +20% matching-personality effect and recommends ability levels 3–4 where available. This is corroborative player evidence, not primary proof.

## Sources already checked — avoid repeating general searches
1. AniimoGuide facilities — https://aniimoguide.com/homeland/facilities (updated 2026-10-31; data-file-derived; build 1.1.3846247); Farmland detail https://aniimoguide.com/homeland/facilities/farmland (itemized count 26 despite overview label 25).
2. Metabot facilities — https://metabot.gg/en/aniimo/homeland/facilities (updated 2026-11-05; retail data; build 1.0.3857679).
3. Wikily crafting — https://wikily.gg/aniimo/homeland-crafting (201 unique cards; each recipe appears once; methods compared).
4. AniimoVerse Homeland database — https://www.aniimoverse.com/homeland (783 headline vs 640 body; 1,414 furniture/facility entries; 22 RV levels; 13 abilities).
5. AniimoVerse Homeland guide — https://www.aniimoverse.com/guides/homeland (updated 2026-11-14; 29 functional facilities; 34 growables; workload mechanics).
6. AniimoVerse staffing guide — https://www.aniimoverse.com/guides/homeland-staffing (261 exact-form profiles; 13 abilities).
7. AniimoVerse optimizer — https://www.aniimoverse.com/homeland-optimizer (whole-chain model; explicit exclusions).
8. Reddit player discussion — https://www.reddit.com/r/Aniimo/comments/1wji3bi/optimal_farming_setup_homeland/ (September 18, 2026; +251 votes; player observation of personality and worker-level effects).

## Targeted next work — do not restart broad discovery
1. Enumerate Metabot's 263 facility rows and Wikily's 201 unique cards; diff normalized output, facility, inputs, unlock level and methods.
2. Inspect AniimoVerse's formula rows or data endpoint to establish whether 783 is a stale counter, a broader method count, or another scope.
3. Normalize Metabot job labels as many-to-many links to recipe rows, preserving multi-job requirements and rows with no displayed job.
4. Extract the 261 exact-form worker profiles and store ability memberships as many-to-many rows.

## Stop rule
A recorded source/count is not searched again unless its version changes or a named row-level gap can now be tested. Add a dated delta and update the confidence label; preserve earlier conclusions as history.


## Facility mechanics expansion — 2026-12-02

### Recipe totals corrected

The earlier statement that AniimoGuide's Farmland detail page contained 26 rows was incorrect. Its current page lists 25. Aniimoplay's page also lists 25 and both facility totals are 262. Metabot lists 26 Farmland rows, including Captain Spud, and 263 total. Current AniimoVerse lists Captain Spud among five seasonal Farmland growables. This strongly suggests a source-inclusion difference, not a one-row arithmetic error; all 23 facility tables still need row-level comparison.

AniimoCamp's 385 count is a method-row count: its page visibly separates normal and Electric versions of the same recipe. Metabot explicitly merges a powered copy into the same row. Wikily counts unique cards once. These are different units.

### Formula ability conflicts

AniimoTools' current in-game-checked station pages confirm Grass/Water/Earth/Dark for Farmland and Woodland, Water for Well and Bouncy Brew Keg, and Perfumery for Phonolfactory Table. Metabot's job column omits some of these, so the Metabot dashes are incomplete source fields. The exact per-recipe ability stages still require row-level mapping and client validation.

### Newly confirmed individual outputs

- Starfall Hammock: Star from Celestis and Gold-Speck Cap from Coinwisp.
- Tidewhisper Sandcastle: Sea Salt from Susuta, Pearl from Shelly, Sweet Cone from Sugarfish. Pearl and Sweet Cone have different reported temperature conditions.
- Nimbus Bed: Wool/Quick Wool from Nimbi and Petals from Iris.
- Dewy House: Aromathyst/Quick Aromathyst from Dewy.
- Floral Windmill: Scales/Quick Scales from Flutternym.

### Climate and power evidence

AniimoPocket reports 9×9 climate coverage, 11×11 Generator coverage, 7×7 Power Pole coverage, climate penalties at 80%/50%/20% when one/two/further climate steps off target, and power-grid linking. AniimoFrance documents overlap outcomes (Scorching + Cool → Warm; Warm + Freezing → Cool; Scorching + Freezing → no climate). AniimoVerse says out-of-band formulas stall; AniimoCamp distinguishes enforced from other environmental requirements. Keep this conflict open.

MOANIIMO's 2026-11-12 power guide reports Generator output 600/800/1000/1200/1500 W by level, processing draw = facility level ×15 W, and Mine/Well/Aniipod Maker/Dance Pad Polisher draw = facility level ×30 W. Treat as community-reported and provisional pending in-game verification.


## E-mode and raw-material dependency expansion — 2026-12-02

MOANIIMO's [RV Home E-mode guide](https://aniimo.kr/en/systems/camper-home-electric-mode-guide) (2026-11-12) documents the 16 E-mode facilities, fixed timers, per-facility draw, generator output, Lightning level, and comparison with staffed work. At RV 12 the Power Module unlocks E-mode. Generator output by level is 600/800/1000/1200/1500 W; full output requires Lightning Lv.1/2/3/3/3. Generator placement limits are 1 at RV12–14, 2 at RV15–17 and 3 at RV18–20. Processing facilities draw facility level ×15 W; Mine, Well, Aniipod Maker and Dance Pad Polisher draw level ×30 W. Only switched-on E-mode facilities with a recipe set draw power. Supply rate is output/draw, capped at 120%; output still requires Hauling.

E-mode fixed timers can outperform a worker of exactly the required level, but a worker one level above the required level is reported at 3× speed in processing facilities. Mine, Well, Aniipod Maker and Dance Pad Polisher draw twice as much power and are only 1.2× an exact-level worker at 120%. Do not recommend E-mode universally; compare the exact facility/recipe, worker level, grid load and available slots.

AniimoPocket's [Home builder](https://www.aniimopocket.com/homeland/builder/) reports 9×9 climate coverage, 11×11 Generator range, 7×7 Power Pole range, overlap-based grid links, and graded off-target climate speed (80% one step off, 50% two steps, 20% further away). It says some light-gated recipes can stop without light. AniimoVerse's guide says out-of-band formulas stall; AniimoCamp distinguishes enforced requirements from other conditions. Retain source-specific rule types until formula rows are mapped.

Metabot's Mine page lists seven primary recipe outputs: Rock, Clay, Shell, Copper Ore, Quartz Ore, Gem and Silver Ore. AniimoTools' current Mine table confirms Mineral Sand as a secondary output/byproduct of every recipe; it is also obtainable from Dirt Mounds. It is not an eighth recipe.


## AniimoTools in-game station source added — 2026-12-02

[AniimoTools Home stations](https://aniimotools.dev/systems/homeland/stations/) was published 2026-11-28 and says its data was checked in-game 2026-11-27. It reports 27 staffed stations: 23 recipe-bearing stations plus Crackle Generator, Heat Furnace, Cooling Unit and Sunlamp. It excludes Storage Unit, Power Pole and Hatchinator from that staffed-station count, so its 27 is a staffing scope, not the 29 functional-family count or 30-name union.

The 23 station overview counts sum to 254 recipe rows. This is 9 below Metabot's 263: Farmland -3, Crafting Table -1, Claw Game Cooker -1, Simmering Pot -1, Blazing Stove -2 and Pickling Jar -1. AniimoTools individual level tables use plus notation (for example Farmland 23+3 at max level), whose meaning is not defined on the page. Preserve the 254 overview sum and the raw level notation separately.

This source confirms facility work types that Metabot's recipe job column omitted: Farmland and Woodland Grass/Water/Earth/Dark; Well and Bouncy Brew Keg Water; Phonolfactory Table Perfumery. Therefore Metabot's 215 memberships/52 dash fields reconcile its extraction only, not the game's complete staffing requirements. The 215 total must not be used to decide that Water or Perfumery workers are unnecessary.

Farmland page: 8 levels, RV1/2/5/7/9/12/16/21 unlocks, output storage 5/10/15/20/25/30/35/40, level-1 recipe work rate 60/90/120/150 per minute for Aniimo levels 1–4, food-empty multiplier 0.2. Recipe requirements vary: Wheat uses Grass/Water/Dark; Potato uses Earth/Grass/Water/Dark; Soybean uses Earth/Grass/Water. Environment examples include Rose/Strawberry Cold −1 at 80% without cooling, Cranberry Cold −2 at 50%, Sugarcane/Agave Warmth +2 at 50%, and mandatory light for Lavender/Grapes/Sorghum and certain seasonal formulas.

Woodland page: 6 levels, RV2/4/7/11/14/18 unlocks, output storage 8/12/16/20/24/28, 17 listed recipe rows, and Wood Block byproducts. Its recipes use combinations of Grass/Water/Earth/Dark. Walnut requires Sunlamp; other tree outputs have specific Heat/Cooling modifiers.

Individual page sources: https://aniimotools.dev/systems/homeland/stations/farmland/ and https://aniimotools.dev/systems/homeland/stations/woodland/.


### Mine byproduct and worker-rate data

AniimoTools' Mine page (in-game data checked 2026-11-27) confirms seven primary outputs plus Mineral Sand as a secondary output: Rock×6 + Sand×3, Clay×10 + Sand×16, Shell×6 + Sand×32, Copper Ore×5 + Sand×56, Quartz Ore×4 + Sand×86, Gem×2 + Sand×122, Silver Ore×2 + Sand×165. Facility levels unlock at RV3/6/9/12/15/18/21; storage capacity is 120 at level 1 and 200 at levels 2–7. Earth requirements are 1/2/2/3/3/3/3; work amounts 900/2250/2250/2700/2700/2700/2700; power draw 30/60/90/120/150/180/210 W. The source lists Playful personality (+20%).

AniimoTools reports worker work rates (work units/minute) by required ability level for Aniimo levels 1–4: Lv.1 requirement 60/90/120/150; Lv.2 45/75/105/135; Lv.3 30/60/90/120. An empty food bowl multiplies work by 0.2. Player assistance adds 120 work units/minute on most steps; do not assume this applies to every station or to E-mode timers.


### Facility-specific worker-rate anomaly

AniimoTools' Phonolfactory Table and Bouncy Brew Keg pages display required-Lv.2 work rates of 45/60/180/240 and required-Lv.3 rates of 30/45/60/180 (Aniimo worker levels 1–4). The same source's Well/Mine/general progression is 45/75/105/135 and 30/60/90/120. Preserve the facility-specific values as a source conflict; do not apply the generic rate formula to those facilities until tested in-client.


### Staffed support facilities and storage scope

AniimoTools' current pages show four staffed support stations beyond the 23 recipe-bearing stations: Crackle Generator (5 levels, 600–1500 W, Lightning Lv.1–3), Heat Furnace (Fire Lv.1, RV7, 9×9), Cooling Unit (Ice Lv.1–2, RV7, 9×9), and Sunlamp (Light Lv.1, RV9, 9×9). Heat/Cooling/Sunlamp provide their climate only while staffed. Power Pole is distribution and is not a separate staffed station. Placement limits: Generator 1/2/3 at RV12/15/18; Heat 1/2/3 at RV7/12/17; Cooling 1/2/3 at RV7/13/17; Sunlamp 1/2/3 at RV9/13/19.

AniimoTools' 27 staffed-station count is 23 recipe-bearing stations plus these four. It excludes Storage Unit, Power Pole and Hatchinator. AniimoVerse associates Storage Unit with Hauling; whether Hauling is a station assignment or global transport role remains unresolved. Hatchinator is module-driven.

AniimoTools' reported work-type pool sizes include Water 50, Wind 47, Artisanship 47, Dark 46, Fire 25, Lightning 24, Perfumery 2, Ice 30 and Light 11. No pool count is inferred for Grass, Earth or Leisure.


### Sunlamp placement limit conflict

AniimoVerse's 2026-11-14 guide says one Sunlamp per Homeland. AniimoTools' page checked in-game 2026-11-27 reports placement limits of 1 at RV9, 2 at RV13 and 3 at RV19. Preserve both source values and require a current client check before using a Sunlamp cap in a layout or optimization model.


### Sunlamp and facility staffing corrections

The AniimoTools source is newer than the AniimoVerse staffing guide for station work types. Use it to correct the interpretation of Metabot's dashes: they are missing work-type fields, not proof that no worker is needed. Keep the 215 total as a source-specific extraction count only. The Sunlamp placement limit remains conflicting: AniimoVerse says one, AniimoTools reports up to three at RV19.


## Recipe-level unlock progression added — 2026-12-02

New structured file: `data/homeland-recipe-unlock-progression.json`. It records the 23 recipe-bearing facilities' facility-level-to-RV crosswalk, RV module gates for Quick/Premium variants, E-mode RV12 + Power Module requirement, and initial exact recipe unlock examples.

Key correction: facility construction RV is not the same as a recipe's minimum RV. A recipe's listed Lv N means facility level N; translate it using that facility's own level-to-RV progression, then apply any separate module gate. Example: Quick Wheat requires Farmland Lv2 (available at RV2) plus Ecological Module tier1 (RV3), so effective minimum RV is RV3. Quick Potato requires Farmland Lv4 (RV7) plus Ecological tier3 (RV8), so RV8. Premium Mixed Perfume has Crafting Module tier7 at RV19 but Phonolfactory Table Lv7 only at RV22; effective minimum RV is RV22.

Module gates captured from the RV source: Ecological tiers 1–9 unlock Quick Wheat/Bamboo/Potato/Lemon/Rice/Maple Syrup/Strawberry/Coconut/Agave at RV3/7/8/11/12/14/17/18/21. Resource Detector tiers 1–10 unlock Quick Well Water/Sea Salt/Aromathyst/Fresh Water/Wool/Deep Rock Spring Water/Natural Mineral Spring/Scales/Pearl/Snowmelt Cold Spring at RV5/8/11/12/13/15/17/19/20/22. Kitchen tiers 2–7 unlock Premium Bread/Potato Soup/Sweet Rice Wine/Salted Lemon/Jello/Berry Chocolate Coconut Pudding at RV4/8/10/13/16/19. Crafting tiers 1–8 unlock Premium River-Washed Stones/Rose Freshener/Advanced Lemon Incense/Wind Chime/Soap/Gemstone Dust/Mixed Perfume/Quicksilver Springstone at RV5/7/10/12/17/18/19/22.

Source counts remain different scopes: Metabot 263 facility rows; Wikily 201 unique recipe cards with methods compared; AniimoTools 254 overview rows. Do not collapse these into one total. The full row-level normalization is still open.

Sources: [AniimoGuide facilities](https://aniimoguide.com/homeland/facilities), [Beskor RV modules](https://aniimo.gg/homeland/rv/), [Metabot recipe table](https://metabot.gg/en/aniimo/homeland/facilities), [Wikily crafting](https://wikily.gg/aniimo/homeland-crafting).


## Event-limited Homeland recipe availability — 2026-12-01

A separate availability overlay is now recorded in `data/homeland-event-recipe-availability.json` and `docs/homeland-event-recipe-availability.md`. Do not treat historical recipe rows as currently producible recipes.

### Confirmed event recipe groups

- **Harvest Moon Festival (ended 2026-10-28):** 2 seasonal Farmland crops (Moondew Radish, Waxing Moon Pepper) + 6 event dishes (Moondew Radish Slices, Umbral Hot Pot, Roasted Waxing Moon Pepper, Harvest Platter, Umbral Pickle, Umbral Sweet Spicy Sauce). Current AniimoTools data labels these rows ended/limited-window; Aniiland's archive page says the event cannot currently be selected; Hideout's optimizer says festival recipes cannot be made after event end. Player reports corroborate that unlocked recipes were removed. Exclude all eight from current production optimization while retaining their historical records.
- Harvest Moon's opening quest is reported to grant four recipe notes. Four additional notes cost 80/120/80/80 Moonray Wheat, total 360. This is a one-time unlock economy during the event, not a permanent production entitlement.
- **Magical Wonder Night (active as of 2026-12-01):** 2 seasonal Farmland crops (Magic Pumpkin, Memory Lanternfruit) + 9 Season Formula outputs: Honey-Glazed Pumpkin Cup, Magic Pumpkin Cake, Gleam Fruit Nectar, Sea Salt Roasted Pumpkin, Glowfruit Lantern Set, Magic Pumpkin Lantern, Memory Lantern, Candied Lanternfruit and Golden Lantern Pumpkin Soup.
- Seven formula notes are sold in the Whimsy Shop for 600 Weird Jelly Beans total (six ×80 and Glowfruit Lantern Set ×120). Sea Salt Roasted Pumpkin and Candied Lanternfruit are not among those seven; exact unlock route remains unresolved.
- Official Steam notice gives a server-local end of 2026-12-10 03:59 (Europe UTC+0, Americas UTC-4, APAC UTC+8). MOANIIMO reports 2026-12-10 09:00 KST for the season/seed window; AniimoTools labels formulas through Dec 9 without a time. Keep cutoff as CONFLICTING and check the in-client countdown.
- The Nov 5 patch permits Season Recipes in Level 1 facilities. This is facility upgrade level, not RV1, not worker ability level, and not removal of the RV10 season entry/tutorial gate. Electric mode remains separately gated.
- **Starflash Event, Spud Buddies Assemble (collaboration):** Captain Spud is a limited Farmland output: Sweet Potato Seed ×1 → Captain Spud ×5 in about 13m20s. The recipe note comes through RedNote/Xiaohongshu collaboration participation, approved post and redemption code; seeds cost 1 Home Coin in the Seed Shop while active. Sources use both “Recipe Note: Sweet Potato” and “Recipe Note: Little Sweet Potato.” APAC closes Dec 9; Europe/Americas Dec 10.

### Modelling consequences

- Keep permanent recipes, active event recipes and archived/disabled event recipes in separate availability classes.
- Do not include archived/disabled rows in current producible totals, permanent supply capacity, or year-round staffing optimization.
- Track event status, recipe status, note acquisition, seed/input availability, server region, facility level and worker ability level separately.
- Standard and Electric methods are methods of one recipe identity; do not count them as separate unique recipes.

Sources: [AniimoTools current recipes](https://aniimotools.dev/systems/recipes/); [official season transition notice](https://steamcommunity.com/app/4126040/announcements/detail/1849827110423030); [Magical Wonder Night guide](https://aniimo.kr/en/systems/magical-wonder-night-guide-2026-11-04); [November 5 Season Recipe patch](https://www.aniimoverse.com/blog/aniimo-november-5-progress-fixes); [Harvest Moon archive](https://aniiland.wintira.win/field-library/harvest-moon); [Spud Buddies event archive](https://aniimo.gamevault.in/en/season/archive/starflash-event-spud-buddies-assemble/).

Confidence: HIGH for Harvest Moon closure/disabled production and current Magical Wonder Night recipe identities/inputs; PROVISIONAL for post-event note persistence, the two Magical Wonder Night non-shop unlocks and exact regional cutoff reconciliation.

## Event recipe unlocks and source-coverage reconciliation — 2026-12-02

The event availability overlay is now expanded in `data/homeland-event-recipe-availability.json` and `docs/homeland-event-recipe-availability.md`.

### Magical Wonder Night note acquisition resolved

- The Pumpkin God's Journey, Step 3 grants four formula notes: Formula Notes · Magic Pumpkin; Formula Notes - Remembrance Lampfruit (also called Memoryglow Fruit; unlocks Memory Lanternfruit); Formula Notes - Salt-Roasted Pumpkin (unlocks Sea Salt Roasted Pumpkin); Formula Notes - Candied Lanternfruit. The same step grants 100 Weird Jelly Beans.
- The other seven processing formula notes are one-time Whimsy Shop purchases: six ×80 and Glowfruit Lantern Set ×120, total 600 Weird Jelly Beans.
- Therefore the two formulas previously not listed among the seven shop notes are not unavailable; they are quest-unlocked. The two seasonal crop formulas are also quest-note gated.
- Current AniimoTools rows show the nine processing Season Formula recipes at T1 and the two Farmland crop formulas at T5. The November 5 patch says Season Recipes can run at Level 1; do not generalize that statement to overwrite the two crop rows' T5 tier.
- The crop formulas require Light and Farmland T5. AniimoTools and AniimoVerse both list 40-minute growth; MOANIIMO reports 30 minutes. Retain the conflict pending client timer verification. Plant Growth Tonic accelerates growth.

### Source coverage boundary

- AniimoTools' current 468-row recipe index visibly contains 19 unique event-limited identities: 2 Harvest Moon crops, 6 Harvest Moon dishes, 2 Magical Wonder Night crops and 9 Magical Wonder Night processing formulas. Counting standard and Electric methods separately yields 34 method rows.
- Captain Spud is a 20th event-limited output in AniimoCamp, Metabot and item/recipe records, but is absent from the current AniimoTools Farmland table. Across reviewed sources the event set therefore has 20 unique outputs and 35 methods when standard/Electric rows are counted separately.
- AniimoVerse reports five seasonal Farmland growables; they reconcile to Moondew Radish, Waxing Moon Pepper, Magic Pumpkin, Memory Lanternfruit and Captain Spud.
- Official season-transition notice says Lunar Crops and the Harvest Moon Set will return in future season events, but provides no return date and does not guarantee every processed recipe/note returns.

Sources: [Pumpkin God's Journey quest](https://aniimo.gamevault.in/en/quests/the-pumpkin-gods-journey/); [Salt-Roasted Pumpkin note](https://aniimo.gamevault.in/en/items/formula-notes-salt-roasted-pumpkin/); [Candied Lanternfruit note](https://aniimo.gamevault.in/en/items/formula-notes-candied-lanternfruit/); [Remembrance Lampfruit note](https://www.aniimopocket.com/items/formula-notes-remembrance-lampfruit/); [Magical Wonder Night crop guide](https://www.aniimoverse.com/guides/wonder-night-home-season); [official season transition](https://steamcommunity.com/app/4126040/announcements/detail/1849827110423030).

Confidence: HIGH for quest Step 3 note rewards, seven shop notes and the current AniimoTools event rows; CONFLICTING for crop growth time and Magical Wonder Night cutoff; PROVISIONAL for full completeness across every historical event archive.

### Magical Wonder Night facility-tier history — 2026-12-02

Aniimoplay's guide published 2026-10-31 (based on 2026-10-30 footage/data) lists the nine processing Season Order recipes at facility levels 2–5: Sea Salt Roasted Pumpkin T4; Candied Lanternfruit T2; Magic Pumpkin Lantern T4; Memory Lantern T4; Magic Pumpkin Cake T2; Gleam Fruit Nectar T2; Honey-Glazed Pumpkin Cup T2; Golden Lantern Pumpkin Soup T3; Glowfruit Lantern Set T5. The November 5 patch says Level 1 facilities can use Season Recipes. The current AniimoTools index lists all nine processing formulas at T1. Keep the October values as pre-patch history and T1 as current catalogue data; do not use the old levels as current requirements without a new client observation.

The two Magical Wonder Night Farmland crop formulas are an exception: both remain T5, require Light, and have 40-minute growth in AniimoTools and AniimoVerse. MOANIIMO reports 30 minutes; retain that timing conflict. Plant Growth Tonic accelerates the crop cycle.

Sources: [Aniimoplay Oct 31 guide](https://aniimoplay.com/news/aniimo-magical-wonder-night-guide); [Nov 5 patch](https://www.aniimoverse.com/blog/aniimo-november-5-progress-fixes); [current AniimoTools recipe index](https://aniimotools.dev/systems/recipes/); [AniimoVerse crop guide](https://www.aniimoverse.com/guides/wonder-night-home-season).

### Magical Wonder Night cutoff time models — 2026-12-02

The event cutoff has two published time models and must remain CONFLICTING until the client timer is checked. The official 2026-10-27 notice, Aniimoplay and AniimoGuide list 2026-12-10 03:59 on each server's own clock (Europe UTC+0, Americas UTC-4, APAC UTC+8). MOANIIMO instead lists 2026-12-10 09:00 KST and says the UTC+8 game screen shows 07:59:59. AniimoVerse lists 2026-12-09 23:59 UTC as one worldwide instant. AniimoTools gives only the date 2026-12-09. The APAC/UTC models differ by four hours. Use the in-client countdown for the player's server as operational authority.

Sources: [official season notice](https://www.aniimo.com/newslist/detail/100244); [Aniimoplay schedule](https://aniimoplay.com/news/aniimo-magical-wonder-night-guide); [AniimoGuide event page](https://aniimoguide.com/events/magical-night); [MOANIIMO schedule](https://aniimo.kr/en/systems/magical-wonder-night-guide-2026-11-04); [AniimoVerse schedule](https://www.aniimoverse.com/guides/wonder-night-home-season).

### Captain Spud event timing evidence boundary — 2026-12-02

The Spud Buddies event archive lists four planned UTC end slots: 2026-12-09 19:59 twice, 2026-12-10 03:59 and 2026-12-10 07:59. It explicitly says these are planned dates, not a live schedule, and that the slots are probably server regions but the mapping is unconfirmed. AniimoPocket's Sweet Potato Seed page says the seed disappears on December 9 but does not specify server/time. The dataset therefore stores the four slots without assigning them to APAC/Europe/Americas. Use the in-client countdown for the player's server.

Sources: [Spud Buddies event archive](https://aniimo.gamevault.in/en/season/archive/starflash-event-spud-buddies-assemble/); [Sweet Potato Seed](https://www.aniimopocket.com/items/sweet-potato-seed/); [Recipe Note: Sweet Potato](https://www.aniimopocket.com/items/recipe-note-sweet-potato/).

### Exact-form Homeland work suitability and progression — 2026-12-02

Staffing eligibility is form-specific, not species-specific. Regional, weather and Prismana forms can add, remove or change Homeland ability levels. The new dataset `data/homeland-form-work-suitability.json` records 13 illustrative profiles and the progression model; it is not yet the complete 261-profile roster. The schema is `schemas/homeland-form-work-suitability.schema.json`, and the detailed Aniimo records now store work abilities inside each exact form. Coraliz Basic is Water 2 / Earth 3 / Hauling 3, while Coraliz Rainfall is only Earth 1 / Hauling 1. Emberpup Highland adds Earth 1 while retaining Fire 1 / Hauling 1. Stellarys Rainfall adds Water 2; its Prismana profile adds Ice 3 and raises Dark/Leisure to 4. Luminelle Rainfall adds Water 2; Prismana adds Light 3 and raises Lightning/Artisanship to 4.

The RV1/RV2 gate matters: RV1 is the manual starter loop; Home worker assignment starts at RV2. RV1 optimization must not assign facility workers. Prismana is not universally RV10-locked: RV10 grants a specific Prismana Fenmane Egg, while other Prismana forms use region/Flow, Pact, eggs, quests or events. Irisalis is a separate Legendary Journey chain requiring Student I, 99 Irisalis Petals, the Legendary Aniipod and Rift encounter; Student I is below Homeland's Student II unlock, but ownership is not automatic and event availability matters. Lunara/Helion are special opening-story starters, not Legendary-stage Aniimo; both have Light 3 / Hauling 3.

A matching personality gives +20% Work Efficiency only at its mapped facility; it does not replace an ability or raise yield. The eight personality-to-facility mappings and ten no-bonus facilities are documented in the dataset. Personality is an individual Aniimo attribute, not a species default. Keep exact form, individual personality, acquisition route, RV, title, story, region, weather, event and egg/Pact flags as separate filters.

Sources: [AniimoVerse exact-form staffing](https://www.aniimoverse.com/guides/homeland-staffing); [AniimoTools work ability index](https://aniimotools.dev/systems/homeland/aniimo-at-work/); [MOANIIMO form/personality mechanics](https://aniimo.kr/en/systems/camper-home-aniimo-assignment); [RV progression](https://aniimogame.wiki/homeland); [Prismana acquisition](https://www.aniimopocket.com/prismana/); [official Irisalis notice](https://www.aniimo.com/newslist/detail/100145); [official developer letter](https://www.aniimo.com/newslist/detail/100064); [starter guide](https://aniimotools.dev/guides/starters/).


## Homeland plot progression — 2026-12-02

The RV1–RV22 maximum placement series is now normalized in `data/homeland-plot-progression.json`, with schema `schemas/homeland-plot-progression.schema.json` and explanatory reference `docs/homeland-plot-progression.md`.

- Farmland: 4 plots at RV1; +2 per RV from RV2 through RV19; 40 at RV19; no increase at RV20 or RV21; +2 to 42 at RV22.
- Woodland: unavailable at RV1; 3 plots at RV2; +1 per RV from RV3 through RV19; 20 at RV19; no increase at RV20 or RV21; +1 to 21 at RV22.
- Combined Farmland + Woodland capacity: 4 at RV1, 9 at RV2, 12 at RV3, 58 at RV19, 60 at RV20/RV21 and 63 at RV22.
- Facility level unlocks are separate: Farmland levels unlock at RV1, 2, 5, 7, 9, 12, 16, 21; Woodland levels at RV2, 4, 7, 11, 14, 18.
- Upgrade requirements are a third layer. Example: RV22 asks for 40 Farmland plots at Lv8 and 4 Wells before the RV22 capacity is granted; the post-upgrade cap is 42 Farmland and 21 Woodland. RV20/RV21 plateaus are intentional in the current tables.

The complete placement series is supported by Aniiland Planner 3.1.7 (reviewed 2026-10-31), AniimoGuide (updated 2026-11-23, build 1.1.3846247), and Aniimoplay (updated 2026-10-29, same build). AniimoTools independently corroborates the late-game RV19–RV22 deltas and gates. Confidence HIGH for the published capacity series; this project has not yet performed a fresh in-client replication. The sampled gate records are not a complete gate-by-gate audit.

Do not equate max placements with actual owned/placed plots or simultaneous production. Facility level, recipe, workers, food/energy, inputs, climate, sunlight, power and hauling can bind first.

Sources: [Aniiland facility unlocks](https://aniiland.pages.dev/field-library/facility-unlocks); [AniimoGuide RV levels](https://aniimoguide.com/homeland/rv-levels); [Aniimoplay RV levels](https://aniimoplay.com/homeland/rv-levels); [AniimoTools RV levels](https://aniimotools.dev/systems/homeland/rv-levels/).


### RV plot-capacity and worker-capacity distinction — 2026-12-02

The RV1–RV22 capacity series has been cross-checked against the early-game production model. Plot count is not worker count and does not guarantee active production. AniimoVerse's Nov 14 free-player guide says RV2 raises Home Aniimo capacity to 8, and a Farmland plot draws on four of the five early job roles: Grass (sowing), Water (watering), Dark (harvesting), Earth (reclaiming) and Hauling (warehouse transfer). One Aniimo can carry multiple abilities, so do not multiply the number of plots by four and infer four separate workers per plot. Ability coverage, concurrent task availability, food/energy and storage/hauling all affect throughput. The same guide warns that a facility with no worker assigned produces nothing while still consuming placement capacity.

A source-internal Woodland discrepancy was also found. AniimoGuide's Woodland detail page says “How many you can place RV 1: 3”, but the same page says Woodland unlocks at RV2, its RV1–22 capacity table marks Woodland unavailable at RV1 and gives 3 at RV2, and Aniiland's full table agrees. Use RV2=3; retain the RV1:3 wording as a likely page indexing/label error. Do not propagate the isolated line as an RV1 unlock.

Sources: [AniimoVerse Homeland priorities](https://www.aniimoverse.com/guides/homeland-priorities); [AniimoGuide Woodland detail](https://aniimoguide.com/homeland/facilities/woodland); [AniimoGuide RV levels](https://aniimoguide.com/homeland/rv-levels); [Aniiland facility counts](https://aniiland.pages.dev/field-library/facility-unlocks).


## Production yield model correction — 2026-12-02

Do not treat facility level as a universal yield multiplier. Facility upgrades add recipe options and increase storage capacity; each recipe/method owns its own inputs, output quantity and timer. RV module levels are independent recipe gates. Ecological Module unlocks crop/tree Quick Formulas; Resource Detector unlocks selected quick recipes at facilities such as Well; Crafting and Kitchen Modules unlock their own recipe families; Plant Research Module unlocks mutations and raises mutation odds. Store base recipe output, environmental conditions, mutation outcomes and storage capacity separately.

Verified example: standard Wheat = 5 per Wheat Seed, 4 minutes, Farmland Lv1/RV1. Quick Formula Wheat = 42 per seed, 20 minutes, Farmland Lv2/RV2 plus Ecological Module Lv1 (RV3). Act Two quest text explicitly says the Ecological Module enables higher-yield wheat and then instructs the player to select Quick Wheat. Standard Potato = 2 per seed/10m40 at Farmland Lv2; Quick Potato = 46 per seed/40 minutes at Farmland Lv4 plus Ecological Module Lv3 (module upgrade at RV8). Therefore “Quick” is a distinct recipe/method label and does not guarantee a shorter timer. Farmland level also increases storage capacity (5 at Lv1, 10 at Lv2, 15 at Lv3, etc.); storage is not recipe yield.

Structured record: `data/homeland-production-yield-rules.json`; reference: `docs/homeland-production-yield-rules.md`. Full module-to-recipe mapping across all facilities remains incomplete. Sources: [RV modules](https://www.aniimo.gg/homeland/rv/), [Act Two: A Richer Harvest](https://www.aniimopocket.com/quests/act-two-a-richer-harvest/), [Quick Wheat](https://wikily.gg/aniimo/homeland-crafting/recipes/quick-formula-wheat-4020033), [standard Wheat](https://wikily.gg/aniimo/homeland-crafting/recipes/wheat-4001000), [Farmland levels](https://wikily.gg/aniimo/homeland-furniture/farmland/).
