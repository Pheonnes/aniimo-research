# Aniimo Weather System & Weather-Linked Forms

**Research status:** preliminary public-source reconciliation; not yet live-client verified  
**Research date:** 2026-12-03  
**Data build cited by newer sources:** 1.1.3846247 (AniimoGuide / AniimoPlay, October–November 2026)  
**Dataset scope:** 23 region-form assignments; 22 from the November AniimoGuide snapshot plus one older-source Pawney record retained as disputed. The 18 Prismana Flow region/form assignments are expanded in the separate `prismana_assignments` array.

## Executive findings

Aniimo weather is region-local rather than one global world state. Current community references describe a regional map/weather card with current conditions and a rolling 24-hour forecast presented in four-hour blocks. Players should use their own in-game forecast: a third-party tracker warns that weather differs between player worlds.

The current weather vocabulary is not perfectly consistent across sources. Aniimo Pocket lists **Sunny, Rainy, Thunderstorm, Snowy, and Wind**. AniimoGuide's 2 November 2026 data-file catalogue labels the Whisperwake Isles' Tempest condition **Storm**. Preserve both source-native labels; do not silently normalize Wind and Storm until a live map/weather-card capture establishes the current UI wording.

**Prismana Flow is separate.** It is an activatable rare-form phenomenon associated with Prismana energy, not one of the ordinary weather labels. Some guides loosely count it as a weather category; our data model stores it separately.

Weather-gated appearances are form-level conditions, not merely a species-level label. A single species can have Basic, Rainstorm/Rainfall, Thunderstorm, Snowfield, Tempest, and/or Prismana forms. Preserve exact form names, region, weather requirement, and any one-at-a-time/no-respawn rule as separate fields.

## Weather vocabulary and mechanics

| Source-native label | Meaning / spawn family | Coverage and notes |
| --- | --- | --- |
| Sunny | Clear/base condition | No dedicated weather-form family identified in reviewed catalogues. |
| Rainy | Enables Rainstorm and Rainfall forms; also several region-specific entries without a weather form suffix | Includes Jabster Rainfall Form in Wildwater Gorge. |
| Thunderstorm | Enables the Rainy roster in several shared regions and adds Thunderstorm forms | Scorchhowl and Sherro are listed as thunderstorm-only; some Rainstorm/Thunderstorm forms also appear during thunderstorms. |
| Snowy | Enables Snowfield forms | Regional coverage is concentrated in Russet Highlands, Driftwise Meadow and Rosetower Woods. |
| Wind (Aniimo Pocket) / Storm (AniimoGuide) | Whisperwake Isles condition associated with Tempest forms | Alias unresolved; retain both exact source labels until live UI evidence. |
| Prismana Flow | Separate Prismana-energy phenomenon that attracts Prismana forms | Not an ordinary weather state; activation and eligibility have separate progression/cost rules. |

## Rainy and Thunderstorm roster

AniimoGuide's build 1.1.3846247 catalogue (updated 2 November 2026) reports 11 rainy entries and 9 thunderstorm entries. These are source-native condition buckets, not unique-species totals.

| Region | Rainy entries | Thunderstorm entries |
| --- | --- | --- |
| Nimbus Fields | Nimbi Rainstorm Form; Turbo Rainstorm Form | Nimbi Rainstorm Form; Turbo Rainstorm Form |
| The Argent Strait | Tromber | Tromber |
| Sea of Flowers | Thornblade Thunderstorm Form | Thornblade Thunderstorm Form |
| Tideblossom Coast | Luminelle Rainstorm Form | Luminelle Rainstorm Form |
| Forest of Falling Stars | Stellarys Rainstorm Form; Tromber Beach Form | Stellarys Rainstorm Form; Tromber Beach Form |
| Crescent Bay | Reefish Rainstorm Form; Coraliz Rainstorm Form | Not listed in the Thunderstorm bucket |
| Rosy Mirelands | Scrubbit Rainfall Form | Not listed |
| Wildwater Gorge | Jabster Rainfall Form | Not listed |
| Echoback Landing | Not listed | Sherro Thunderstorm Form |
| Beast Fang Ridge | Not listed | Scorchhowl Thunderstorm Form |

**Jabster finding:** AniimoPlay's Jabster Rainfall Form page identifies Wildwater Gorge as its wild-catch location and Rainy as the weather that raises its chance. AniimoGuide independently places Jabster Rainfall Form under Rainy → Wildwater Gorge. This supports the rain-spawn hypothesis. It does not prove that every visible Jabster Artisanship entry or every regional form named Rainfall uses identical habitat rules; those are separate datasets.

**Important label boundary:** AniimoVerse's older September 2026 article does not include the later Whisperwake Isles Rainfall roster (Scrubbit/Jabster) in its 25-spawn snapshot. Do not use that older page to negate the newer entries.

## Snowy roster

AniimoGuide's 2 November catalogue lists five distinct Snowfield forms across six region-form assignments:
- Russet Highlands: Helmut Snowfield Form, Rookey Snowfield Form, Baleetle Snowfield Form, Waleetle Snowfield Form.
- Driftwise Meadow: Pomegg Snowfield Form.
- Rosetower Woods: Pomegg Snowfield Form.

AniimoVerse's 19 September article describes seven snow spawns across three regions, including Pawney in Russet Highlands. This is a source/version-scope discrepancy. Keep the two source snapshots separate until checked against current game data and client UI. Snow on the ground is not itself proof of an active Snowy spawn condition; read the exact form's spawn requirement.

## Storm / Wind / Tempest roster

AniimoGuide's November 2026 weather catalogue lists:
- Crescent Bay: Glameep Tempest Form (one at a time; no respawn).
- Cloudreach Falls: Jeglid Tempest Form (one at a time; no respawn), Jeburst Tempest Form.

Aniimo Pocket labels the relevant condition **Wind** and describes the swirl icon as the condition that brings out Tempest forms on Whisperwake Isles. AniimoGuide labels it **Storm**. This is an explicit unresolved naming conflict, not a confirmed synonym.

## Prismana Flow (separate system)

AniimoGuide lists 18 Prismana form entries across 18 regions in its build 1.1.3846247 snapshot. Prismana Flow is not to be merged into Rainy, Thunderstorm, Snowy, or Wind/Storm. AniimoVerse describes a Silver Badge / Ecosystem Intervention unlock at a region's Branch and a Prismana Crystal activation cost, with a stated daily cap. Exact costs, unlock requirements and caps should be revalidated against the current client before being used as operational instructions.


## Prismana Flow roster (separate phenomenon)

The November 2026 AniimoGuide snapshot lists 18 Prismana region/form assignments. These are separate from natural weather-gated Rainy, Thunderstorm, Snowy and Storm forms. The region/form pairings below are source-listed; several precise location descriptions are explicitly marked likely/possibly by the source.

| Region | Form | Location note |
| --- | --- | --- |
| Nimbus Fields | Turbo Prismana Form | Grassland near the Bloom |
| The Mistwoods | Hexxin Prismana Form | No precise location note |
| The Argent Strait | Cornet Prismana Form | White beach (likely) |
| Blitzwood | Blazen Prismana Form | Under lightning storm (likely) |
| Sea of Flowers | Thornblade Prismana Form | Collapsed ruins (likely) |
| Tideblossom Coast | Luminelle Prismana Form | West side |
| Russet Highlands | Pawney Prismana Form | South side of Rainbow Woods (likely) |
| Berylline Vale | Ignitis Prismana Form | Forest edge (likely) |
| Echoback Landing | Panpanta Prismana Form | Distant island (likely) |
| Beast Fang Ridge | Scorchhowl Prismana Form | Under westernmost giant tree (likely) |
| Forest of Falling Stars | Stellarys Prismana Form | Under the star tree |
| Driftwise Meadow | Glacy Prismana Form | Northwest of frozen lake |
| Zephyrus Landbridge | Magmarex Prismana Form | Scorched Rock of Mysterious Island (possibly) |
| Rosetower Woods | Grizbo Prismana Form | Snow mountains |
| Crescent Bay | Gachapus Prismana Form | Mountain top of hidden tidal land |
| Rosy Mirelands | Sugartini Prismana Form | Flat-top mesa |
| Wildwater Gorge | Jabster Prismana Form | Secret cave |
| Cloudreach Falls | Jeburst Prismana Form | No precise location note |

The source flags one-at-a-time/no-respawn for 16 entries; Hexxin and Jeburst are not marked with that warning in its table. This is source wording, not live-client verification.

## Forecast and player workflow

The reviewed sources describe:
1. Open the world map and select a region's weather/sun icon.
2. Read that region's current weather and the next 24 hours of special weather.
3. Forecast windows are presented in four-hour blocks.
4. Follow/track the relevant weather in-game where supported.
5. Use the player's own world forecast; do not rely on another player's schedule or a static online rotation.

A fixed global weather rotation is not established. AniimoGuide says the schedule is server-set and is not present in the game data files it reviewed. Treat any claimed fixed timetable as unverified.

## Evidence and source reconciliation

| Source | Snapshot / scope | Use in this report | Limit |
| --- | --- | --- | --- |
| AniimoGuide Weather | Updated 2026-11-02; build 1.1.3846247; 39 forms across 18 regions; source-native counts Rainy 11 / Thunderstorm 9 / Snowy 5 / Storm 3 / Prismana Flow 18 | Current broad weather-to-region roster; includes Jabster Rainfall and Whisperwake Tempest entries | Community-maintained extraction; exact UI label Storm conflicts with Aniimo Pocket's Wind |
| AniimoPlay Jabster Rainfall | Checked 2026-10-29; build 1.1.3846247 | Jabster form, Wildwater Gorge, Rainy chance boost, element and stats | Same data-build family as AniimoGuide; useful form-specific page, not wholly independent client verification |
| Aniimo Pocket Weather | Live page read 2026-12-03 | Five ordinary weather labels, player-specific forecasts, 24-hour / four-hour blocks, Wind→Tempest mapping | Community tracker; no direct client access in this research pass |
| AniimoVerse Weather | Updated 2026-09-19 | Core weather mechanics, weather-gated forms, Snowy/Rainy/Thunderstorm roster, Silver Badge / Branch system | Older snapshot predates the expanded Whisperwake Isles weather forms; its 25-spawn total is not directly comparable with November data |

## Open verification gates

- [ ] Capture current in-game map/weather card showing the exact Whisperwake condition label: Wind, Storm, or another label.
- [ ] Capture current map/weather card for Wildwater Gorge and confirm the Rainy wording and four-hour schedule.
- [ ] Verify Jabster Rainfall Form's exact habitat marker and whether its spawn is guaranteed, chance-raised, or both; preserve the source's exact mechanic wording.
- [ ] Reconcile Snowfield roster discrepancy: AniimoVerse's seven region-form assignments / six distinct forms versus AniimoGuide's six region-form assignments / five distinct forms.
- [ ] Verify the 18 catalogued Prismana region/form assignments and their precise locations in the current client; do not count them as natural weather forms.
- [ ] Verify whether weather is per-player/per-world, per-region, or session-scoped in the live client; current third-party sources indicate per-player and region-local.
- [ ] Check whether weather conditions alter combat/environmental effects, or only spawn availability. Do not repeat unsourced claims such as rain weakening Fire abilities.
- [ ] Obtain current client or client-data evidence for the complete weather enum and any regional restrictions.
- [ ] Reconcile exact form names across updates: Rainstorm vs Rainfall, Thunderstorm, Snowfield, Tempest.

## Canonical modelling rules

- One record per species + exact form + region + condition spawn assignment.
- Store form_label, weather_label_source_native, weather_label_normalized (nullable until reconciled), region, spawn_point, condition_text, availability_rule, respawn_rule, source, source_snapshot, and verification_status.
- Never merge Rainstorm and Rainfall form labels.
- Never merge Storm and Wind labels until confirmed by a live client or authoritative game data.
- Keep Prismana Flow records in a separate phenomenon family.
- Keep night/day gates separate from weather gates.
- Retain source-native category totals and counting units; do not add overlapping condition buckets and call the result unique forms.
- Current status for every row in this report: **secondary-source corroborated; live-client verification pending**.

## Sources

- AniimoGuide, [Weather: Which Aniimo Each Weather Brings, Region by Region](https://aniimoguide.com/weather) — updated 2026-11-02; build 1.1.3846247.
- AniimoPlay, [Jabster Rainfall Form](https://aniimoplay.com/aniidex/jabster-rainfall) — checked 2026-10-29; build 1.1.3846247.
- Aniimo Pocket, [Weather tracker and weather types](https://www.aniimopocket.com/weather/) — accessed 2026-12-03.
- AniimoVerse, [Weather spawns, forecast and changing weather](https://www.aniimoverse.com/guides/weather) — updated 2026-09-19.
