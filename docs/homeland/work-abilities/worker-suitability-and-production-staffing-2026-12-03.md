# Worker Suitability and Production Staffing by RV Level

**Record:** HWA-STAFFING-2026-12-03
**Scope:** Which Aniimo to put in each Homeland production facility, by RV level; why a higher work-ability level or a longer ability list does not automatically make a better worker; and how hauling priority orders the whole assignment.
**Evidence classes:** E3 = source mechanics read from a dated page or dataset; E4 = derived arithmetic, plan or heuristic built on E3. No client-verified (E1) staffing observation exists yet for any row below.

## 1. The short answer

1. **Hauling is staffed first, before any optional station.** Without a Storage Unit no Aniimo hauls at all, and every facility has a small output buffer. If nothing clears that buffer the station stops, no matter how good the worker inside it is. Hauling is therefore a prerequisite of production, not a competing job.
2. **Match the ability level to the step level, not to the maximum.** A Lv4 worker on a Lv3 step runs at exactly the same rate as a Lv3 worker. The Lv4 premium only appears on Lv4 steps or when serving lower steps faster.
3. **Personality beats a level gap on equal steps.** Matching the facility's personality letter is +20%. At a Lv3 step, Lv3 + matching personality = 120% while Lv4 without it = 100%. The Lv3 worker is 20% faster than the higher-level one.
4. **Multi-ability is flexibility, not throughput.** No Aniimo holds two posts at once. Every one of the 108 Hauling rows in the catalogue also carries a second ability, so dedicating a hauler always takes a producer off a station.
5. **The real ceiling is slots, not levels.** From RV6 the sum of production worker slots exceeds Aniimo capacity once field crews are counted. Staffing decisions are triage decisions.

## 2. Efficiency is a two-dimensional table

Aniimo level is compared against the *step* level of the recipe or job, not against the facility level. From the AniimoTools production simulator (page 2026-11-28, in-game checked 2026-11-27):

**Processing stations** (Crafting Table, Woodworking Bench, Chimney Kiln, Carousel Mill, cookers, dryers, looms):

| Worker level | Step 1 | Step 2 | Step 3 | Step 4 |
| ---: | ---: | ---: | ---: | ---: |
| Lv1 | 100% | 75% | 50% | 25% |
| Lv2 | 300% | 100% | 75% | 50% |
| Lv3 | 400% | 300% | 100% | 75% |
| Lv4 | 500% | 400% | 100% | 100% |

**Field, leisure, item and generator stations** (Mine, Well, beds, hammocks, sandcastles, Crackle Generator):

| Worker level | Step 1 | Step 2 | Step 3 | Step 4 |
| ---: | ---: | ---: | ---: | ---: |
| Lv1 | 100% | 60% | 33% | 14% |
| Lv2 | 150% | 100% | 67% | 43% |
| Lv3 | 200% | 140% | 100% | 71% |
| Lv4 | 250% | 180% | 133% | 100% |

Three consequences that decide most assignments:

- **The Lv4-over-Lv3 gain is not uniform.** On processing work it is +25% at step 1, +33% at step 2, **0% at step 3** and +33% at step 4. On field and leisure work it is +25%, +29%, +33% and +41%. A Lv4 worker parked on a step-3 processing recipe produces exactly what a Lv3 produces.
- **Being one level short is brutal.** Processing drops to 50–75%; field and leisure drops to 33–71%. Under-levelling a station is the most expensive single mistake in the layout.
- **Step 1 is where levels pay off enormously** (Lv3 = 400% on processing). Cheap low-tier recipes run far faster with a high-level worker than a matched one, which is why high-level workers are usually wasted there: the station is input-limited instead.

**Personality** is per-instance, not fixed per species. Matching the facility's letter adds 20% speed. The simulator's map:

| Personality | Facilities |
| --- | --- |
| Energetic | Bouncy Brew Keg, Woodworking Bench |
| Faithful | Starfall Hammock, Well, Joy Wheel Loom |
| Instinctive | Dewy House, Phonolfactory Table |
| Judicious | Nimbus Bed, Tidewhisper Sandcastle, Crafting Table |
| Nimble | Floral Windmill, Jukebox Dryer, Blazing Stove |
| Playful | Mine, Pickling Jar |
| Practical | Claw Game Cooker, Chimney Kiln |
| Tenacious | Carousel Mill, Simmering Pot |

## 3. Why hauling comes first

- **Hard prerequisite.** Without a Storage Unit no Aniimo hauls. Each facility buffers a small amount of output (20 storage on most workshop tiers); once full, further batches cannot start.
- **Hauling is cheap per unit of coverage.** In the simulator's RV12 reference plan, haulers spend about 16 minutes per hour walking — roughly 4% of their time — and 4 hauling positions served a 37-position layout that asked for 7. That means hauling is a small but non-negotiable headcount, not a big one.
- **Every hauler is also a producer.** The catalogue has 108 Hauling assignment rows across 108 distinct species-form profiles, and **zero** forms whose only ability is Hauling. All 11 Lv4 Hauling forms carry a second ability:

  Glacy (Water), Glynsera (Ice), Grizbo (Earth), Infergon (Fire), Inferlupa (Dark), Jeburst (Water), Magmarex (Fire), Pawney (Dark), Scorchhowl (Fire), Sugartini (Ice, Leisure), Waleetle (Earth).

  This is the concrete form of "more suitability is not better": the best haulers are also the best kiln, stove and loom workers. Parking Scorchhowl on hauling duty empties a Fire station; parking Sugartini empties Ice and Leisure at once.

**Staffing rule used in this record:** staff hauling to its target with **Lv2–Lv3** haulers whose second ability is redundant in the current layout, and keep Lv4 haulers on the station that is the current bottleneck. Only promote a Lv4 hauler when the layout genuinely has spare Lv4 producers.

## 4. Multi-ability is time-sharing, not parallel work

No Aniimo holds two posts at once. A dual-ability worker is shared between jobs and shows up as partial busy time. In the RV12 reference plan the shared workers read:

| Worker | Posts | Busy share |
| --- | ---: | ---: |
| Fragrancier | 2 | 76% |
| Magmarex | 1 | 59% |
| Hoptail | 1 | 17% |

Low busy share is a warning in both directions: a worker at 17% busy is over-provisioned and should be moved or the post merged; a worker at 76% across two posts is a queue risk, and the second post is effectively throttled.

Other assignment rules that override level math:

- **A free Aniimo can take a facility without the matching ability** and will be assigned automatically. A faster free Aniimo can take over a post. To hold a specific worker in place, assign it in the facility's Manage tab.
- **An empty food bowl multiplies every worker by ×0.2**, working or idle. This dominates any level or personality gain; no staffing plan survives a starved Home.
- **E-mode** runs a facility without a worker at up to ×1.2 and starts at RV12. For low-value stations it is strictly better than spending a worker.
- **Crop environment** multiplies field output ×1.0 / ×0.8 / ×0.5 / ×0.2 and is set per crop, before any worker is considered.

## 5. Slot budget: where staffing actually binds

Production slots below are the sum of worker slots of every workshop facility unlocked at that RV, if every station were staffed. Aniimo capacity is from the RV progression table. Field plots are placement caps, not worker counts; a small crew covers many plots.

| RV | Aniimo capacity | Production slots if all staffed | Field plots (farm / wood / mine) | Hauling target | Verdict |
| ---: | ---: | ---: | --- | ---: | --- |
| 2 | 8 | 2 | 6 / 3 / 0 | 2 | Room to over-staff everything |
| 3 | 11 | 4 | 8 / 4 / 2 | 2 | Room to over-staff everything |
| 4 | 14 | 6 | 10 / 5 / 2 | 2 | Comfortable |
| 5 | 17 | 8 | 12 / 6 / 3 | 2 | Comfortable |
| 6 | 20 | 13 | 14 / 7 / 3 | 2 | First squeeze: 13 stations + 2 haulers leaves 5 for all field work |
| 7 | 22 | 14 | 16 / 8 / 4 | 3 | Triage begins |
| 8 | 24 | 16 | 18 / 9 / 4 | 3 | Triage begins |
| 9 | 26 | 16 | 20 / 10 / 5 | 3 | Stable if Leisure is partly on E-mode |
| 10 | 28 | 20 | 22 / 11 / 5 | 4 | Two Crafting Table and two Bench/Kiln slots added at once |
| 11 | 30 | 22 | 24 / 12 / 6 | 4 | Shortfall against all-staffed |
| 12 | 32 | 25 | 26 / 13 / 6 | 5 | Simulator reference layout (22 of 32 used, 72 facilities) |
| 13 | 34 | 27 | 28 / 14 / 7 | 5 | Shortfall |
| 14 | 36 | 31 | 30 / 15 / 7 | 6 | Third Bench/Kiln slots land together |
| 15 | 38 | 34 | 32 / 16 / 8 | 6 | Shortfall |
| 16 | 40 | 35 | 34 / 17 / 8 | 7 | Shortfall |
| 17 | 42 | 36 | 36 / 18 / 9 | 7 | Near parity |
| 18 | 43 | 41 | 38 / 19 / 9 | 8 | Fourth Bench/Kiln and Floral Windmill arrive together |
| 19 | 44 | 41 | 40 / 20 / 10 | 8 | Near parity |
| 20 | 45 | 41 | 40 / 20 / 10 | 8 | Capacity growth stops |
| 21 | 46 | 41 | 40 / 20 / 10 | 8 | Capacity growth stops |
| 22 | 47 | 41 | 40 / 21 / 10 | 8 | Capacity growth stops |

The capacity curve flattens after RV19 (+1 per level, and zero new production stations until Floral Windmill at RV18) while field plots keep expanding to 71. Late-game Homeland is field-heavy, and production is expected to run partly on E-mode.

**Hauling target** is a heuristic of roughly one hauler per five staffed stations with a floor of two, calibrated against the simulator's 37-position / 7-asked plan. It is E4 and should be replaced by a live measurement when one is available.

## 6. Best pick per station

"Top pick" means a Lv4 form of the matching ability; "fallback" a Lv3 form. **Personality must be checked on the individual Aniimo, not the species** — a Lv4 with the wrong personality (100%) is beaten by a Lv3 with the right one (120%) on a step-3 processing recipe. All Lv4 forms in the catalogue are Prismana, whose acquisition is not verified in this repository (E4 gap).

| Station | Unlock | Ability | Slots (RV) | Personality | Top pick (Lv4, any Prismana) | Reliable Lv3 fallback | Staffing verdict |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| Carousel Mill | 2 | Wind | 1 | Tenacious | Cornet, Hypnyto, Royalby, Turbo | Tromber, Tubster, Buffby | Low priority; E-mode eligible |
| Dance Pad Polisher | 2 | Lightning | 1 | — | Blazen, Fenmane, Fulmintis, Luminelle | Besauce, Dazmand, Jaguaraun | Single slot, cheap; Lv2 fine |
| Aniipod Maker | 3 | Lightning | 1 | — | as above | as above | Same worker pool as Dance Pad, two posts |
| Crafting Table | 3 | Artisanship | 1 → 2 at RV10 | Judicious | Blazen, Ekrim, Fenmane, Fulmintis, Gachapus, Hexxin, Ignitis, Jabster, Luminelle, Melloblum, Royalby, Thornblade | 25 Lv3 forms including Thornblade, Pomawk, Melloblum | Core chain station; staff early |
| Claw Game Cooker | 4 | Fire | 1 → 2 at RV11 | Practical | Infergon, Magmarex, Scorchhowl, Sparkelf | Flamerion, Ignitis, Inferlupa | Food line; keep staffed |
| Jukebox Dryer | 4 | Dark | 1 → 2 at RV11 | Nimble | Ekrim, Hexxin, Ignitis, Inferlupa, Pawney, Pouchwisp, Stellarys | Rookey, Pawney, Fragrancier | Staff when drying is the bottleneck |
| Tidewhisper Sandcastle | 5 | Leisure | 1 → 2 at RV14 | Judicious | Irisal, Irisalis, Panpanta, Pouchwisp, Sherro, Somniwing, Stellarys, Sugartini, Turbo | Sherro, Turbo, Piopiota | Coin station; E-mode viable |
| Simmering Pot | 5 | Fire | 1 → 2 at RV12 | Tenacious | Infergon, Magmarex, Scorchhowl, Sparkelf | Flamerion, Ignitis | Food line; second slot competes with Kiln |
| Woodworking Bench | 6 | Artisanship | 1 → 2 RV10 → 3 RV14 → 4 RV18 | Energetic | Blazen, Ekrim, Fenmane, Fulmintis, Gachapus, Hexxin, Ignitis, Jabster | Thornblade, Pomawk, Hoptail | **Highest priority production station** |
| Chimney Kiln | 6 | Fire | 1 → 2 RV10 → 3 RV14 → 4 RV18 | Practical | Infergon, Magmarex, Scorchhowl, Sparkelf | Flamerion, Scorchhowl | **Highest priority production station** |
| Dewy House | 6 | Leisure | 1 → 2 at RV17 | Instinctive | Irisal, Irisalis, Panpanta, Pouchwisp, Sherro, Somniwing, Stellarys, Sugartini, Turbo | Sherro, Turbo, Dreaple | Leisure filler; E-mode viable |
| Phonolfactory Table | 6 | Perfumery | 1 → 2 at RV13 | Instinctive | **None exists** | Fragrancier (L3) — the only Lv3 Perfumery form | **Hard bottleneck.** Second slot can only be Dewy (Lv1) or an off-ability worker |
| Bouncy Brew Keg | 6 | Water | 1 → 2 at RV13 | Energetic | Gachapus, Glacy, Jeburst, Panpanta, Sherro, Whirlbite | Dewlop, Erlath, Popapus | Staff if brewing is on the critical path |
| Joy Wheel Loom | 7 | Wind | 1 → 2 at RV14 | Faithful | Cornet, Hypnyto, Royalby, Turbo | Tromber, Tubster, Gracewing | Staff for cloth chains |
| Pickling Jar | 8 | Dark | 1 → 2 at RV15 | Playful | Ekrim, Hexxin, Ignitis, Inferlupa, Pawney, Pouchwisp, Stellarys | Rookey, Pawney | Preservation chain |
| Blazing Stove | 8 | Fire | 1 → 2 at RV15 | Nimble | Infergon, Magmarex, Scorchhowl, Sparkelf | Flamerion, Ignitis | Food line; Nimble is the rare Fire match |
| Nimbus Bed | 10 | Leisure | 1 → 2 at RV16 | Judicious | Irisal, Irisalis, Panpanta, Pouchwisp, Sherro, Somniwing, Stellarys, Sugartini, Turbo | Sherro, Turbo | Leisure coin; E-mode viable |
| Starfall Hammock | 12 | Leisure | 1 → 2 at RV18 | Faithful | as Leisure above | Sherro, Turbo, Piopiota | E-mode viable |
| Crackle Generator | 12 | Lightning | 1 → 2 RV15 → 3 RV18 | — | Blazen, Fenmane, Fulmintis, Luminelle | Besauce, Dazmand | Power support; staff at 3 slots only if power-bound |
| Floral Windmill | 18 | Leisure | 1 | Nimble | as Leisure above | Sherro, Turbo | Single late slot |

Two structural notes from the roster data:

- **Perfumery is the thinnest ability in the game.** The entire 585-row catalogue contains two Perfumery rows: Fragrancier at Lv3 and Dewy at Lv1. There is no Lv4 Perfumery form. The Phonolfactory Table's second slot cannot be filled at full rate by any catalogue form.
- **Light has no Lv4 form at all** (13 Lv3 rows only), so any Light station is capped at Lv3 rates by construction. Lightning is a separate ability and does have Lv4.

## 7. Phase plan, RV 2–22

Hauling headcount comes out of capacity first in every row.

| Phase | Capacity | What to staff, in order | Leave unstaffed / on E-mode | Best worker archetype |
| --- | ---: | --- | --- | --- |
| RV2–5 | 8–17 | Haulers (2) → Crafting Table → Claw Game Cooker → Simmering Pot (from 5) → Jukebox Dryer | Carousel Mill, Dance Pad Polisher, Aniipod Maker, Tidewhisper Sandcastle | Lv2–Lv3 with matching personality; the level gap is not yet the constraint |
| RV6–9 | 20–26 | Haulers (2–3) → Woodworking Bench → Chimney Kiln → Crafting Table → Phonolfactory Table (Fragrancier only) → Bouncy Brew Keg → Joy Wheel Loom | Carousel Mill, Dance Pad, Aniipod, Dewy House, Tidewhisper | Lv3 + personality. Do not spend Lv4 Prismana on step-3 recipes |
| RV10–13 | 28–34 | Haulers (4–5) → Bench ×2 → Kiln ×2 → Crafting Table ×2 → Claw Cooker ×2 → Jukebox ×2 → Simmering Pot ×2 → Joy Wheel ×2 | Leisure beds, Carousel Mill, generators | Lv4 only on Bench, Kiln and Crafting Table; elsewhere Lv3 + personality |
| RV14–17 | 36–42 | Haulers (6–7) → Bench ×3 → Kiln ×3 → Tidewhisper ×2 → Joy Wheel ×2 → Pickling Jar ×2 → Blazing Stove ×2 → Nimbus Bed | Floral Windmill (not yet), Starfall (RV12, low value), Carousel Mill | Lv4 on Bench/Kiln; Lv4 Haulers only if the ore/wood chain is idle |
| RV18–22 | 43–47 | Haulers (8) → Bench ×4 → Kiln ×4 → Crackle Generator ×3 if power-bound → Floral Windmill | Leisure cluster (E-mode), Carousel Mill, Dance Pad | Full Lv4 Bench/Kiln grid; Lv3 + personality for the rest |

**Field crew.** Field plots expand from 9 at RV2 to 71 at RV22 but are worked by a small crew — the simulator's RV12 reference used 8 field Aniimo for 45 field facilities. Field workers should be chosen on Grass/Earth/Water level for crop and ore yield, with Playful for the Mine, and are the correct home for Lv3 forms that have no production match.

## 8. Assignment checklist

1. Fill the food bowl. Everything else is multiplied by ×0.2 without it.
2. Build a Storage Unit and staff hauling to target before adding any optional station.
3. Read the step level of the recipe the station is actually running. Put the worker whose level meets it, not the highest-level worker you own.
4. Check the personality of the individual Aniimo against the facility letter; prefer Lv3 + match over Lv4 without it on step-3 work.
5. Lock important workers in the facility Manage tab so a faster free Aniimo does not displace them.
6. Keep Lv4 Haulers off permanent hauling duty; they are also the only Lv4 Fire, Water, Ice, Earth and Dark producers.
7. Put low-value Leisure and single-slot stations on E-mode from RV12 rather than spending a worker.
8. Record the busy share of any dual-post worker; below ~30% means the post should be merged or dropped.

## 9. Sources and confidence

- AniimoTools — Home production simulator, "best Home at every RV", page 2026-11-28, in-game checked 2026-11-27: https://aniimotools.dev/systems/homeland/production-simulator/ (E3; efficiency tables, personality map, assignment rules, RV12 reference plan)
- AniimoTools — Aniimo at work, page 2026-11-28: https://aniimotools.dev/systems/homeland/aniimo-at-work/ (E3; hauling prerequisites, staffed timers)
- AniimoTools — Shrubclaw record, page 2026-07-04: https://aniimotools.dev/creatures/shrubclaw/ (E3; personality is per-instance, not species-fixed)
- AniimoVerse 13-category catalogue, 585 rows: `data/homeland/work-abilities/all-assignments-585-2026-12-03.json` (E3; all ability-level rosters and overlap counts in this record)
- Facility unlock, cap and personality rows: `docs/homeland/facilities/*` (E3, source-native per facility)
- RV capacity per level: `docs/homeland/foundations/rv-progression-modules.md` (E3)
- Derived totals, slot budget, hauling target and phase plan: this record, E4.

**Open items.** Lv4 Prismana acquisition and availability are unverified; facility placement caps for Carousel Mill and the exact second-slot timing for Bouncy Brew Keg and Phonolfactory Table come from single-source notes; the hauling target is a heuristic and needs a live measurement; no busy-share or slot measurement exists from a client run. Live-client verification of one fully staffed mid-game layout would convert most of Section 7 from E4 to E3.

Last updated: 2026-12-03.
