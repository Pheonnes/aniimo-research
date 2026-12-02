# Homeland Exact-Form Work Suitability & Progression

As of 2026-12-02. This is a form-level data layer, not a complete 261-form roster yet.

## Why exact form is the unit

A species-only staffing entry is unsafe. Regional, weather and Prismana forms can add, remove or change the level of Homeland abilities. The same species can therefore be suitable for different facilities, or work at a substantially different rate, depending on the exact form.

Examples currently transcribed into `data/homeland-form-work-suitability.json`:

| Aniimo | Exact form | Homeland abilities | Difference |
| --- | --- | --- | --- |
| Emberpup | Basic | Fire 1, Hauling 1 | Baseline |
| Emberpup | Highland | Fire 1, Earth 1, Hauling 1 | Adds Earth |
| Coraliz | Basic | Water 2, Earth 3, Hauling 3 | Strong Water/Earth/Hauling |
| Coraliz | Rainfall | Earth 1, Hauling 1 | Loses Water; Earth and Hauling fall to Lv 1 |
| Stellarys | Basic | Dark 3, Leisure 3 | Baseline |
| Stellarys | Rainfall | Water 2, Dark 3, Leisure 3 | Adds Water |
| Stellarys | Prismana | Ice 3, Dark 4, Leisure 4 | Adds Ice and raises two abilities |
| Luminelle | Basic | Lightning 3, Artisanship 3 | Baseline |
| Luminelle | Rainfall | Lightning 3, Water 2, Artisanship 3 | Adds Water |
| Luminelle | Prismana | Lightning 4, Artisanship 4, Light 3 | Adds Light and raises two abilities |

Coraliz is a particularly important example: its Rainfall form must not inherit the Basic Form's Water 2, Earth 3 and Hauling 3. It is reported as Earth 1 and Hauling 1 only. A species-level worker recommendation would be materially wrong.

Lunara and Helion are special opening-story starters, not Legendary-stage Aniimo. Both currently report Light 3 and Hauling 3. Irisalis is a separate Legendary Aniimo and has Grass 4 and Leisure 4 in current Homeland listings.

## Work eligibility and effectiveness

A valid worker candidate must pass these checks in order:

1. Exact form has the ability requested by the selected recipe/facility.
2. Exact form's ability level meets or is compared against that operation's required level.
3. The individual's personality is checked for the facility's matching bonus.
4. Current food/energy state and assignment capacity are checked.
5. The form is actually obtainable at the player's current progression snapshot.

Do not use combat level, combat stats, species name, or personality to compensate for a missing Homeland ability.

### Personality bonus

A matching personality letter adds +20% Work Efficiency at its matching facility. It is not a 20% item-yield bonus and does not grant missing work eligibility.

| Personality | Matching facilities |
| --- | --- |
| Energetic (E) | Bouncy Brew Keg, Woodworking Bench |
| Instinctive (I) | Phonolfactory Table, Dewy House |
| Practical (S) | Claw Game Cooker, Chimney Kiln |
| Nimble (N) | Jukebox Dryer, Blazing Stove, Floral Windmill |
| Tenacious (T) | Carousel Mill, Simmering Pot |
| Faithful (F) | Joy Wheel Loom, Well, Starfall Hammock |
| Judicious (J) | Crafting Table, Tidewhisper Sandcastle, Nimbus Bed |
| Playful (P) | Mine, Pickling Jar |

No personality match is listed for Farmland, Woodland, Aniipod Maker, Dance Pad Polisher, Hatchinator, Heat Furnace, Cooling Unit, Sunlamp, Crackle Generator or Power Pole. The individual's personality must be recorded separately from the species/form profile; it is not safe to assign one personality to every member of a species.

The common stage pattern is Lumin Lv 1, Gamma Lv 2, Nova Lv 3, with Prismana often reaching Lv 4. Treat that as a pattern only. Store actual ability levels per exact form; do not derive levels from stage.

## Progression-aware availability

RV level is only one dimension. Candidate availability must be checked against:
- RV level and whether Home staffing has unlocked;
- Pathfinder level/title and story quest completion;
- world-region access;
- weather/time/area spawn conditions;
- Prismana Flow, Pact, egg or event reward route;
- limited-time event dates and claim eligibility;
- whether the player has actually obtained the form.

### RV1 is not a staffed production stage

The RV1 guide describes the manual starter Wheat loop. The ability to assign Aniimo to Home work unlocks at RV2. Therefore, an RV1 plan must not allocate workers to production facilities. It may identify which early Aniimo to keep or prepare, but it must label the work plan as unavailable until RV2.

### Prismana are not universally RV10-locked

RV10 grants a specific Prismana Fenmane Egg. That is not a universal Prismana unlock threshold. Other Prismana forms may come from regional Prismana Flow, a Pact, an egg, a quest or an event. Some may be available before RV10 if the player's world progression and acquisition route permit it. Never assume a Prismana worker is present in a low-RV roster unless the acquisition route is verified.

### Legendary availability is also a separate gate

Irisalis's Legendary Journey requires Student I, 99 Irisalis Petals, crafting the Legendary Aniipod and completing its Rift encounter. Homeland unlocks at Student II. Thus Student I is below the title gate normally reached by RV1, but that does not mean every RV1 player owns Irisalis: the petals, pod and encounter are separate requirements, and the event's availability must be checked. Do not silently add Irisalis to a baseline roster.

### Special story starters

The opening story gives a one-time choice between Lunara and Helion. Both are special starters and provide Light 3 plus Hauling 3 in the launch data. They are not the same category as Irisalis or Prismana.

## Dataset design

`data/homeland-form-work-suitability.json` stores exact-form profiles and acquisition notes. `schemas/homeland-form-work-suitability.schema.json` validates the data shape. `data/aniimo-detail-records.json` now stores Homeland abilities inside each form record; species-level inheritance is being retired.

Unknown form ability data must remain null/unknown, not copied from the Basic Form. Conflicting names such as Emberpup Timberline vs Mountain Woods remain separate until reconciled.

## Source scope and conflicts

- AniimoVerse staffing guide (updated 2026-11-14): reports 261 exact-form worker profiles across 13 abilities and explicitly warns that regional forms can add/replace jobs.
- AniimoTools work guide (updated 2026-11-28): provides ability rosters and levels.
- MOANIIMO RV Home placement guide (updated 2026-11-16): describes ability eligibility, level effects, personality match and form differences.
- AniimoGuide Homeland tier list (updated 2026-11-30): reports 206 documented forms in a different scope. Do not equate its count with AniimoVerse's 261.
- RV1/RV2 progression: AniimoGame.wiki's RV table and AniimoVerse's staffing-by-RV guide.
- Irisalis: official September 23 update notice and official September 3 developer letter.

## Next research

1. Normalize all current form profiles across AniimoVerse, AniimoTools, AniimoGuide, Aniimo.gg and official Aniilog.
2. Add acquisition gates for every form (not just ability values).
3. Audit all evolutions and form variants for changes in ability type and level.
4. Record each personality bonus as an individual modifier, not an innate species property.
5. Build roster recommendations from a player snapshot: RV, title, story flags, regions, events and actual owned forms.
6. Validate exact work rates and ability distributions against the current in-game facility panels before staffing optimization.
