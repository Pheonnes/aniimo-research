# Aniimo Research Register — 2026-12-02

## Current verified update baseline

Official source: https://www.aniimo.com/newslist/detail/100312 (published 2026-11-23; update deployed 2026-11-26).

- Whisperwake main quest “A Tale of Tide and Song”: Lv. 50 and Wayfarer III.
- “Rainbow of the Ground”: Lv. 45 and Wayfarer II.
- Starting area levels: Tideblossom Coast 52–57; Crescent Bay 50–55; Rosy Mirelands 56–58; Wildwater Gorge 57–59; Cloudreach Falls 58–60.
- Named Alpha/Omega levels: Infergon Omega 48; Glameep Alpha 55; Luminelle Alpha 57; Sugartini Alpha 58; Jabster Alpha 59; Jeburst Omega 60.
- Safari requirements reduced for levels 41–54; affected players receive in-game mail.
- Some Whisperwake Pathfinder Challenge levels and difficulty reduced; individual trainers and new levels are not named.
- Rain automatically waters Homeland crops; largest RV model and RV skin changes unlock at RV Lv. 16.

## Priority evidence gaps

| Research item | Status | Current evidence / limitation |
|---|---|---|
| Safari revised requirements, Lv. 41–54 | PARTIALLY VERIFIED | Provisional community-guide table recorded for Lv. 41–54; 116,900 pre-patch vs 90,300 post-patch, reduction 26,600; not client-verified |
| Exact Safari progression-compensation formula | BLOCKED | Exact per-level mail payout remains PENDING IN-GAME SCREENSHOT; 500 Glimmer is separate maintenance compensation |
| Whisperwake Pathfinder changed trainers and Round 1/2 levels | BLOCKED | Official notice does not name trainers or replacement levels |
| 13 map markers vs 14 named trainers | IN PROGRESS | Requires map-marker identity reconciliation |
| Three Crescent Bay Legendary challenges | IN PROGRESS | Need per-challenge identity, team, mechanics and rewards |
| 124 base + 141 variants = 265 catalogue | PARTIALLY VERIFIED | Community Aniidex reports these counts; row-level identity reconciliation outstanding |
| 18 guide-only records | IN PROGRESS | Keep separate until identity matching establishes inclusion/exclusion |
| Stats, skills, traits, mobility, evolution, habitats, Resonance Training | IN PROGRESS | Schema established; row-level extraction and provenance remain |
| Homeland recipes and production economy | IN PROGRESS | External sources disagree on formula totals and some RV material quantities |

## Source register

1. Official Nov 26 notice: https://www.aniimo.com/newslist/detail/100312
   - Type: official_notice; published 2026-11-23; accessed 2026-12-02.
   - Best source for patch scope and explicitly published values.
2. Aniimoplay Aniidex: https://aniimoplay.com/aniidex
   - Type: community_database; accessed 2026-12-02.
   - Reports 124 numbered base Aniimo plus 141 regional, Prismana and combat forms = 265 entries; updated 2026-11-02.
3. AniimoVerse database: https://www.aniimoverse.com/database
   - Type: community_database; accessed 2026-12-02.
   - Reports a 124-base catalogue; older snapshot, different scope.
4. AniimoGuide Pathfinder Challenge: https://aniimoguide.com/pathfinder-challenge
   - Type: community_guide; pre-Nov-26 snapshot (updated 2026-11-02).
   - Useful baseline only; post-patch Whisperwake values require new evidence.
5. Aniimo France recipes: https://aniimofrance.com/en/homeland/recettes/
   - Type: community_database; accessed 2026-12-02.
   - Reports 240 recipes across 22 facilities; reconcile against other sources.
6. AniimoVerse Homeland: https://www.aniimoverse.com/homeland
   - Type: community_database; accessed 2026-12-02.
   - Search metadata and detailed page expose conflicting formula counts (783 vs 640); record as conflict, do not choose arbitrarily.


7. AniimoVerse leveling guide: https://www.aniimoverse.com/guides/leveling
   - Type: community_guide; updated 2026-11-14.
   - Provides the pre-November-26 Safari requirement table and cumulative totals; used as the pre-patch baseline only.
8. Wikily Safaris item page: https://wikily.gg/aniimo/items/safaris/
   - Type: community_guide; accessed 2026-12-01.
   - Confirms the Safaris progression-resource context. The post-patch per-level table is recorded from the project-supplied transcription attributed to Wikily; the retrieved item page did not independently expose those rows.

## Safari Lv. 41–54 provisional reconciliation

The feature-branch patch dataset records 14 level rows with pre-patch and post-patch requirements, per-level differences, and post-patch cumulative totals. The supplied table reconciles to 116,900 pre-patch Safaris and 90,300 post-patch Safaris, a reduction of 26,600. The formal status remains `PARTIALLY VERIFIED` under the repository's controlled status vocabulary; its display label is `PROVISIONAL (Community-Verified)`. Official notice 100312 confirms only that requirements were reduced for levels 41–54 and affected players receive in-game mail. The exact per-level progression-compensation formula remains `BLOCKED` / `PENDING IN-GAME SCREENSHOT`. The official 500 Glimmer reward is recorded separately as maintenance compensation.

## Scope and verification policy

Catalogue counts from external databases are source claims, not proof of complete coverage. Keep base forms, regional variants, Prismana forms, combat forms, and guide-only records separate. No record may be marked VERIFIED without required fields, traceable provenance, cross-checks, conflict resolution, and passing validation.

## Next work sequence

1. Build and validate schema + regression harness.
2. Create row-level source capture and identity matching for base and variant catalogue.
3. Extract Pathfinder pre-patch baseline, then isolate post-patch unknowns.
4. Collect client screenshots/mail evidence for Safari requirements and compensation.
5. Reconcile Homeland formula-count and RV-cost conflicts.


## Pathfinder post-November-26 audit — 2026-12-02

The full evidence audit is recorded in `docs/pathfinder-post-2026-11-26-audit.md` and `data/pathfinder-whisperwake-postpatch-audit.json`.

New source checks:
- AniimoGuide's detailed 14-trainer catalogue is explicitly dated 2026-11-02 and therefore remains a pre-patch snapshot.
- MOANIIMO's title-scaling article is dated 2026-11-05. It distinguishes 12 regular Whisperwake trainers from fixed-level Antara and Jieke.
- Daily Aniimo's article is dated 2026-11-14 and independently explains title-based scaling: regular opponents rise with title promotions, not character level. Its published ranges are historical pre-patch evidence only.
- At Trailblazer I, the pre-patch regular-trainer ranges were Round 1 Lv. 61–72 and Round 2 Lv. 67–75; at Trailblazer II, Round 1 Lv. 63–72 and Round 2 Lv. 67–75. These values must not be copied forward as post-patch values.
- The 14 named trainers include conditional/multi-location cases: Kiko has two round coordinates, Tito requires an Incredible Egg hand-in, Nicoletta is reported during storms, and Phoebe during daytime. This may explain part of the 14-name / 13-map-marker discrepancy, but does not resolve it.
- No trainer-specific post-patch values were located. The official notice confirms that some Whisperwake challenges were reduced, but does not name them. Keep the affected-trainer list and revised values null; status remains BLOCKED.

Additional sources:
9. MOANIIMO Pathfinder level scaling: https://aniimo.kr/en/systems/adventurer-challenge-level-2026-11-05
   - Type: community_guide; published 2026-11-05; accessed 2026-12-02.
   - Supports the 12 regular + Antara/Jieke fixed-level distinction and historical title-scaling ranges.
10. Daily Aniimo Pathfinder Challenges: https://dailyaniimo.com/guides/pathfinder-challenges
   - Type: community_guide; published 2026-11-14; accessed 2026-12-02.
   - Independently documents title-based scaling, Whisperwake ranges and reward categories; predates the Nov 26 patch.
11. AniimoGuide Pathfinder Challenge catalogue: https://aniimoguide.com/pathfinder-challenge
   - Type: community_guide; updated 2026-11-02; accessed 2026-12-02.
   - Detailed pre-patch trainer names, teams, levels, effects, elements and rewards.

## Crescent Bay Legendary challenge audit — 2026-12-02

The badge requirements are now separated from the individual Legendary challenge objectives. GameVault's Dreamfoam Ode record lists four badge requirements: unlock the Legendary Crescent Glow badge; own one Sparkling Prismana Gachapus; reach Prismatic research for Bubbeep; and reach Prismatic research for Popapus. The reward is the Poet title and Heart Bond player skill.

Aniimoplay's badge guide says the regional Legendary badge requires completing three Legendary challenges, but the public sources checked do not expose the three challenge names, objectives, teams, modifiers or rewards. The three individual challenge records therefore remain BLOCKED; do not infer them from Dreamfoam Ode's four badge prerequisites.

Crescent Bay's GameVault region page lists 18 collection forms and 31 forms in the wider region reference. It estimates 8, 13 and 18 forms for the 40%, 70% and 100% collection milestones, respectively. Treat these as guide estimates, not an independently verified client formula. The silver badge also requires defeating Alpha Glameep; the gold badge requires five Lumin Amber in Crescent Bay.

New sources:
12. GameVault Dreamfoam Ode badge: https://aniimo.gamevault.in/en/achievements/badges/dreamfoam-ode/
   - Type: community_database; accessed 2026-12-02.
   - Lists four Dreamfoam Ode requirements and the Poet / Heart Bond rewards.
13. Aniimoplay badge-system guide: https://aniimoplay.com/news/aniimo-badge-system-guide
   - Type: community_guide_with_attributed_gameplay_video; published 2026-10-23, updated 2026-10-29.
   - Says the Legendary regional badge requires three area Legendary challenges; does not enumerate Crescent Bay's three individual challenges in the retrieved article text.
14. AniimoTools achievement tracker: https://aniimotools.dev/achievements/
   - Type: community_tracker; accessed 2026-12-02.
   - Independently lists the Dreamfoam Ode badge prerequisites and Bubbeep/Popapus Prismatic targets.
15. GameVault Crescent Bay region: https://aniimo.gamevault.in/en/world/crescent-bay/
   - Type: community_database; accessed 2026-12-02.
   - Lists region levels, forms and four badge requirement cards; collection-form thresholds are explicitly estimates.

## Evidence-based research coverage baseline — 2026-12-02

A conservative, reproducible coverage measure is now stored in `data/research-completion.json`.

- Expanded catalogue target: 265 entries, based on Aniimoplay's reported 124 base forms plus 141 variants.
- Structured detailed Aniimo records: 2 (Coraliz and Emberpup).
- Detailed-record coverage: 2 / 265 = **0.75%**.
- Source-index transcription: 124 / 124 rows = 100%; these rows partition into 86 numbered main-roster, 29 Whisperwake and 9 special/additional rows.
- The 100% index-transcription figure is not 100% catalogue reconciliation. The 124 index rows have not yet been matched row-by-row to the 124-base / 141-variant scope.
- Both detailed records remain PARTIALLY VERIFIED. The 0.75% metric measures record existence, not full field verification or total project completion.
- Pathfinder, patch history, Homeland and other non-species datasets are tracked independently and are not folded into the 265-form denominator.

The headline metric will only increase when additional structured detailed records are added. Merely adding documentation, links or provisional source claims does not increase it.

Dataset: `data/research-completion.json`.
Crescent Bay challenge audit: `data/crescent-bay-legendary-audit.json`.

## Homeland facility and worker evidence audit — 2026-12-02

The prior Homeland totals are now split by source scope instead of being treated as one undifferentiated facility/recipe count.

- AniimoGuide's facilities page (updated 2026-10-31; build 1.1.3846247, checked 2026-11-23) lists 29 functional facility families. Its list includes 23 recipe-bearing facilities and six auxiliary/Aniimo facility families without recipe counts. The 23 displayed per-facility recipe counts sum to 262.
- Metabot's retail-data page (updated 2026-11-05; build 1.0.3857679) reports 23 recipe-making facilities, 263 facility recipes and 39 hand-crafting recipes. Thus the 29-vs-23 facility scope difference is provisionally explained by the six additional functional facility families; the 262-vs-263 recipe difference remains unresolved.
- Metabot's displayed job-group totals (Fire 62, Dark 48, Artisanship 37, Wind 21, Grass 19, Leisure 14, Earth 8, Lightning 6) sum to 215, not 263. The source does not explain whether the displayed categories are incomplete, overlapping or exclude some recipes.
- AniimoVerse's Homeland page reports 783 formulas in its headline and 640 in its detailed description, with no definition reconciling the two. Preserve both.
- AniimoVerse's staffing guide reports 261 exact-form worker profiles across 13 abilities: nine elemental jobs plus Hauling, Artisanship, Leisure and Perfumery. It describes two ability axes per worker, recipe-specific Ability Distribution, 20% personality efficiency bonuses at 19 facility types, and Home-assigned Aniimo leaving the field roster.
- Important facility job examples: Chimney Kiln is Fire (smelting), Pickling Jar is Dark (marinating), Crafting Table is Artisanship, Phonolfactory Table is Perfumery, and Storage output movement uses Hauling.

New structured dataset: `data/homeland-facility-worker-audit.json`.
Source inventory now embeds the full reconciliation in `data/aniimo-database-source-inventory.json`.
Homeland workstream remains `CONFLICTING EVIDENCE`; the 29/23 scope explanation is provisional, not a final reconciliation.

Sources:
16. AniimoGuide facilities: https://aniimoguide.com/homeland/facilities
   - Community database extracted from game data files; updated 2026-10-31; build 1.1.3846247, checked 2026-11-23.
17. Metabot facilities and recipes: https://metabot.gg/en/aniimo/homeland/facilities
   - Community retail-data database; updated 2026-11-05; build 1.0.3857679.
18. AniimoVerse Homeland database: https://www.aniimoverse.com/homeland
   - Community database; accessed 2026-12-02; 783 headline vs 640 detailed formula counts.
19. AniimoVerse staffing guide: https://www.aniimoverse.com/guides/homeland-staffing
   - Community guide; updated 2026-11-14; accessed 2026-12-02; 261 worker form profiles and 13 work abilities.

## Coverage recalculation — 2026-12-02

The detailed Aniimo record numerator remains 2 and the expanded catalogue target remains 265: **2/265 = 0.75%**. No new detailed Aniimo species records were created in this batch, so the headline detailed-record coverage does not increase. The 124/124 Aniilog source-index rows remain transcribed, but identity reconciliation is still incomplete. Homeland research coverage improves in evidence and taxonomy, not in the 265-form numerator.

## Whisperwake Pathfinder independent baseline cross-check — 2026-12-02

A second community database now independently corroborates the historical Whisperwake roster. AniimoGuide's Pathfinder Challenge page, updated 2026-11-02, reports 14 Whisperwake Isles entries and publishes trainer cards with Round 1/Round 2 recommended levels, teams, arena effects, recommended elements and first-clear rewards. This corroborates the 14 named entries already stored in `data/pathfinder-whisperwake-roster.json`; it remains a pre-November-26 snapshot.

The count discrepancy is preserved rather than forced:
- Named trainer entries: 14 (MOANIIMO guide baseline and AniimoGuide category count).
- Pathfinder Challenge markers: 13 on the SenseOS map and 13 on the AniimoWiki map.
- Separate Elite markers: 2 on each map source.
- The guide's 14-entry category independently corroborates the 14-name roster, but it does not prove that each named trainer has a unique static map marker. Kiko has two battle locations, and Tito's challenge is conditionally unlocked at a leaf after an item hand-in. These are reconciliation leads, not proven explanations for the one-marker difference.

Post-patch boundary:
- Official notice published 2026-11-23 and effective 2026-11-26: some Whisperwake Pathfinder Challenges had their levels and difficulty lowered.
- The official notice names no affected trainers and gives no replacement levels, teams, effects or reward changes.
- AniimoGuide's 2026-11-02 values are pre-patch historical evidence only. They must not be displayed as current post-patch values.
- Affected trainer identities and revised values remain BLOCKED pending post-patch client evidence or a dated post-patch trainer-level source.

Sources:
20. AniimoGuide Pathfinder Challenge: https://aniimoguide.com/pathfinder-challenge
   - Community guide, updated 2026-11-02; accessed 2026-12-02.
   - Supports 14 Whisperwake category entries and historical trainer cards, teams, levels, effects, elements and rewards.
21. Official November 26 update notice: https://www.aniimo.com/newslist/detail/100312
   - Official notice, published 2026-11-23; effective 2026-11-26.
   - Confirms an unspecified subset of Whisperwake Pathfinder Challenges had levels and difficulty reduced; no trainer names or revised values.
22. MOANIIMO November 26 update guide: https://aniimo.kr/en/systems/update-2026-11-26
   - Community update digest, updated 2026-11-27; accessed 2026-12-02. Corroborates official patch scope, not trainer-specific revisions.
23. AniimoTools November 26 patch guide: https://aniimotools.dev/guides/november-26-update/
   - Community patch digest; accessed 2026-12-02. Explicitly notes that affected Pathfinder Challenges are not named in the official notice.

The formal Pathfinder workstream remains PARTIALLY VERIFIED overall; the post-November-26 affected-trainer mapping remains BLOCKED. No current values have been inferred from the old snapshot.

## Bubbeep detailed record and source-conflict ledger — 2026-12-02

Added the third structured detailed Aniimo record: Bubbeep Basic Form (local Whisperwake No.009; AniimoVerse global No.088). The record contains six base stats, a separate Level-60 projection, three skills with Might/EP/cooldown/effects, trait, mobility, Swim Lv.1, Homeland Grass/Water Lv.1, evolution, Crescent Bay habitat, and all seven Resonance Training stages/21 training levels.

The current 450 base-stat block is supported by AniimoGuide's build 1.1.3846247 transcription and AniimoWiki.dev. A 2026-09-21 AniimoVerse-derived snapshot reports 467; retained as historical conflict, not silently overwritten. Additional conflicts preserved: Bubble Energy tick 4s versus 3s; Bubble Drift versus Cloud Float; current skill labels versus older Baa-Baa Healbubb/Baa-Baa Sweetbubb; Crescent Bay spawn counts 105 versus 97; and different Resonance gates across per-Aniimo profiles. No client verification is claimed.

Bubbeep's profile-specific Resonance gates are 25/35/45/50/55/60. Coraliz and Emberpup each show 35/35/40/50/60/65. The data model must store Resonance requirements per Aniimo; the general table must not be applied universally.

Sources: [AniimoGuide Bubbeep](https://aniimoguide.com/aniidex/bubbeep) (build 1.1.3846247; updated 2026-10-29); [AniimoWiki.dev Bubbeep](https://aniimowiki.dev/aniimo/bubbeep/); [AniimoVerse Bubbeep](https://www.aniimoverse.com/aniilog/bubbeep); [Aniimo.cc historical snapshot](https://aniimo.cc/aniimo/bubbeep) (reviewed 2026-09-21); [AniimoCodes pathfinding](https://aniimocodes.wiki/pathfinding/) (2026-09-05).

## Skill count unit reconciliation — 2026-12-02

The previous 355-versus-605 interpretation is corrected. AniimoVerse's dedicated page shows 355 unique named catalogue rows, with disjoint tabs of 282 Combat + 53 Ultimate + 20 Innate = 355. The 605 figure appears separately on the AniimoVerse home page with 124 Aniimo and 9 elements; its most likely unit is per-Aniimo skill assignments, not unique named records.

This interpretation is provisionally supported by the historical AniimoCodes table: 459 Aniimo+Skill rows across 94 Aniimo. The average is 4.883 assignments per Aniimo, compared with 605/124 = 4.879 for the current header (difference 0.004). Direct summation of the 355 skill rows' user counts is still required to confirm 605.

A separate identifier discrepancy remains: AniimoTools lists 384 ability records across 120 Aniimo (189 Physical, 146 Magical, 49 Support), while AniimoWiki.dev lists 385 skill IDs across 120 Aniimo (189 Physical, 146 Magical, 50 Support). The extra Support ID is unresolved. Aniimo.cc's 481 entries across 98 roster records are retained as another assignment-style source scope.

New files: `data/skill-count-reconciliation.json`, `schemas/skill-count-reconciliation.schema.json`, and `docs/skill-count-reconciliation.md`. The validator now tests category arithmetic, assignment averages, the unresolved Support ID, and the prohibition on collapsing distinct counting units.

Sources: [AniimoVerse skills](https://www.aniimoverse.com/skills); [AniimoVerse home](https://www.aniimoverse.com/); [AniimoTools skills](https://aniimotools.dev/db/skills/) (updated 2026-11-26); [AniimoWiki.dev skills](https://aniimowiki.dev/skills/); [AniimoCodes skills](https://aniimocodes.wiki/skills/) (2026-09-05); [Aniimo.cc about](https://aniimo.cc/legal/about-us).

## Coverage recalculation — 2026-12-02 (current)

Detailed Aniimo records: **3/265 = 1.13%**. This is detailed-record coverage only, not overall project completion. Record status counts: 2 PARTIALLY VERIFIED and 1 CONFLICTING EVIDENCE. Aniilog source-index transcription remains **124/124 = 100%**, while identity reconciliation remains IN PROGRESS. The 18 guide-only records remain separately tracked and are not added to the 265 denominator.

## CI validator correction — 2026-12-02

A failing Actions run exposed non-research operational labels stored under generic `status` keys in the Homeland production/economy dataset (for example, sale availability, recipe-note listing and time-bounded gate state). These are not research verification statuses. The dataset now uses semantic keys `availability_status`, `gate_status` and `listing_status`; formal `status` values remain restricted to the research evidence vocabulary. Regression tests cover the correction. CI rerun is pending after this batch.

## Bubbeep Aniilog research progression — 2026-12-02

AniimoWiki.dev's Bubbeep profile adds Aniilog progression detail that was not previously represented in the structured record: 16 milestones worth 160 points; research levels 1–4 each add one accessory slot; four research goals each have four thresholds and 10 points per milestone (40 points per goal); and two Field Notes:
- “Where Do Those Drifting Bubbles Come From?” → photograph Bubbeep blowing bubbles → **Bubble Maker**.
- “Let’s Soak Up the Sun Together!” → blend in among sun-bathing Bubbeep → **Photosynthesis**.

This is single-source community transcription and remains PARTIALLY VERIFIED. The record schema now supports `research_progression` and `field_notes`. Skill classification/cooldown conflicts were also made explicit: Ripples is Grass Physical vs Grass Support across sources; ATK cooldown is 0.3s in newer sources vs 0.1s in the 2026-09-21 AniimoVerse-derived snapshot. ATK and Ripples remain CONFLICTING EVIDENCE.

Source: [AniimoWiki.dev — Bubbeep](https://aniimowiki.dev/aniimo/bubbeep/) (accessed 2026-12-02).


## Gachapus detailed record and cross-source mechanics audit — 2026-12-02

Added the fourth structured detailed Aniimo record: **Gachapus Basic Form**, Whisperwake No.012. The Aniilog index already contained this identity, so the 124-row transcription remains unchanged. The new record captures six base stats, a separate Level-60 projection, Water/DPS role, Basic and Prismana forms, exact-form Homeland abilities, evolution, habitat and weather condition, trait, mobility, six skill entries, Resonance Training and Aniilog research progression/Field Notes.

The current six base stats total **506** (HP 96, ATK 124, P.DEF 68, REGEN 95, M.DEF 72, BREAK 51), corroborated by the publisher-hosted official Aniimo Wiki, AniimoGuide and AniimoWiki.dev. A historical Aniimo.cc snapshot reviewed 2026-09-21 reports 519; it is preserved as a pre-Whisperwake-era conflict, not silently replaced.

### Mechanics and taxonomy conflicts retained

- **Bubble Gachapon:** official Aniimo Wiki and AniimoWiki.dev say Jackpot increases Basic Attack damage by 60%; AniimoGuide and AniimoVerse say 80%.
- **Rigged Draw:** official Wiki/AniimoWiki.dev say +125% additional damage; AniimoGuide/AniimoVerse say +200%.
- **Super Jackpot:** official Wiki/AniimoWiki.dev say +25% Basic Attack damage; AniimoGuide/AniimoVerse say +30%. Cost differs (official Wiki Cost 0 versus 100 Ultimate/SP in the community databases), and section classification differs (official Wiki/AniimoGuide place it in an Innate-area listing; AniimoWiki.dev/AniimoVerse call it Ultimate).
- **Mobility:** official Wiki, AniimoWiki.dev and AniimoVerse list Swim Lv.3 and Spit; AniimoGuide lists Gust instead.
- **Stage and field data:** AniimoWiki.dev labels Gachapus Gamma, while AniimoGuide/AniimoVerse label it Nova. Weight differs substantially: 23.4–34.93 kg (AniimoGuide) versus 42.85–288.68 kg (AniimoVerse).
- **Resonance Training:** AniimoVerse gives seven stages/21 levels and gates 35/35/40/50/60/65. Its page header labels the stage material Freeze Stone, while the individual stage cost rows list Wave Stone; preserve this unresolved source-internal mismatch.
- **Research progression:** AniimoVerse reports 15 milestones/180 points across six topics; AniimoGuide/AniimoWiki.dev report 14 milestones/160 points across five goals. AniimoVerse's Basic Form skill list shows five named skills and omits Shadow Bubble; AniimoWiki.dev marks Shadow Bubble as a Prismana Form unlock, while the publisher-hosted Wiki also displays it on the Basic Form page. Form scope is not forced.

The record is formally **CONFLICTING EVIDENCE**. It counts as an existing structured record for coverage, not as a verified species profile. No in-client screenshot or direct client replication was available.

### Current coverage recalculation

- Detailed Aniimo records: **4/265 = 1.51%** (2 PARTIALLY VERIFIED; 2 CONFLICTING EVIDENCE; 0 VERIFIED).
- Aniilog source-index transcription: **124/124 = 100%**; identity reconciliation remains IN PROGRESS.
- The 18 guide-only records remain separate and are not added to the 265 denominator.
- This is detailed-record coverage only, not overall project completion.

### Files and validation

- Added `data/aniimo-detail-records.json` Gachapus record and `docs/aniimo/gachapus.md` dossier.
- Updated `data/research-completion.json` to 4/265 and recalculated verification counts/workstream evidence.
- Added `official_wiki` to `schemas/source-record.schema.json`; normalized legacy source-type labels in detailed records and made the validator reject unclassified detail-source types.
- Added regression coverage for Gachapus stats, six skill entries, section taxonomy, source conflicts, Resonance Training and the 4/265 metric.

Sources:
1. [Official Aniimo Wiki — Gachapus Basic Form](https://wiki.aniimo.com/item/012/basic-form/300301) (accessed 2026-12-02).
2. [AniimoWiki.dev — Gachapus](https://aniimowiki.dev/aniimo/gachapus/) (accessed 2026-12-02).
3. [AniimoGuide — Gachapus](https://aniimoguide.com/aniidex/gachapus) (build 1.1.3846247; updated 2026-10-29; accessed 2026-12-02).
4. [AniimoVerse — Gachapus](https://www.aniimoverse.com/aniilog/gachapus) (accessed 2026-12-02).
5. [Aniimo.cc — historical Gachapus snapshot](https://aniimo.cc/aniimo/gachapus) (2026-09-21 snapshot; accessed 2026-12-02).


## Whisperwake marker and Crescent Bay Legendary challenge cross-check — 2026-12-02

### Pathfinder marker count

A newer [AniimoGuide Whisperwake Isles map guide](https://aniimo.guide/en/guides/whisperwake-isles-what-to-do), updated 2026-11-30, says its 1.1 map markers were extracted from client files on November 30 and counted inside each zone boundary. It reports **13 Pathfinder Challenge markers**: Crescent Bay 8, Rosy Mirelands 2, Wildwater Gorge 2, Cloudreach Falls 1. This independently corroborates the 13-marker total previously present in Senseos/AniimoWiki map layers.

The 14 named trainer entries remain a separate pre-November-26 community roster. The newer map source does not map markers to names or publish revised trainer values. Kiko's two locations and conditional visibility of Tito, Nicoletta and Phoebe remain possible explanations, not established mappings. Marker reconciliation remains **CONFLICTING EVIDENCE**; post-patch trainer-specific levels/teams/effects/rewards remain **BLOCKED**.

### Crescent Bay's three Legendary challenges

The [Sargeeva Aniimo badge guide](https://github.com/sargeeva/aniimo-guides/blob/main/badges/index.html), whose embedded badge data identifies the Dreamfoam Ode entry as badge ID 102014 and notes a 2026-10-30 game-data snapshot, says: unlock the Gold Crescent Glow badge, then complete Crescent Bay's **three Legendary challenges**; the individual names are listed on the in-game badge detail page.

This confirms the count of three at PARTIALLY VERIFIED quality, but not the individual names or objectives. The four top-level Dreamfoam Ode requirements remain separate: the three challenges are nested within the first requirement (unlock the Legendary Crescent Glow badge); they are not the other three badge requirements. Individual challenge names, objectives, enemy teams, levels, modifiers and rewards remain **BLOCKED** pending the in-game detail cards.

Sources:
- [AniimoGuide — Whisperwake Isles, updated 2026-11-30](https://aniimo.guide/en/guides/whisperwake-isles-what-to-do) (1.1 client-file map extraction dated 2026-11-30).
- [Sargeeva — Aniimo badge guide source data](https://github.com/sargeeva/aniimo-guides/blob/main/badges/index.html) (badge data from 2026-10-30 build).
- [Official Nov 26 update notice](https://www.aniimo.com/newslist/detail/100312) (published 2026-11-23; deployed 2026-11-26).
## Reefish base-form dossier — 2026-12-02

Added the fifth structured detailed Aniimo record: Whisperwake No.001 Reefish. The record captures Earth/Water, Lumin, REGEN; base stats HP83, ATK82, DEF/P.DEF75, M.DEF79, REGEN84, BREAK50 (total 453); separate AniimoVerse Level-60 projection; Base Magic Attack 66; two forms; Earth/Water Homeland Lv1; Swim Lv1; two combat skills plus innate ATK; habitats; evolution; seven Resonance stages/21 Star-Ups; 16 Aniilog research milestones/160 points; and one Field Note.

The record remains **CONFLICTING EVIDENCE**. Key source differences retained rather than flattened:
- 453 current six-stat model versus AniimoRun's historical 486 P.ATK/M.ATK model.
- Coral Cluster Reef (fixed 4 EP per Earth teammate) versus Overcharged Coral (4–6 EP, REGEN scaling).
- Coral Thicket / Quicksand Trap (Stun 3s, 18s cooldown) versus Coral Trap / Quicksand Slam (Imprisonment 2s, 10s cooldown).
- Coraliz evolution at Lv53 versus Lv57.
- Rainstorm versus Rainfall form naming.
- Reefish profile Resonance gates 25/35/45/50/55/60 versus the generic guide example 35/35/40/50/60/65.
- AniimoVerse profile numbering No.084 versus Whisperwake roster No.001.

AniimoGuide and AniimoWiki.dev independently report the 453 base-stat total. AniimoVerse's Level-60 projection is stored separately and not treated as a base-stat table. No direct client capture was available. The individual dossier includes all 21 Star-Up rows, stage costs and per-source conflicts.

Sources: [AniimoGuide — Reefish](https://aniimoguide.com/aniidex/reefish) (build 1.1.3846247; checked 2026-10-29); [AniimoWiki.dev — Reefish](https://aniimowiki.dev/aniimo/reefish/); [AniimoVerse — Reefish](https://www.aniimoverse.com/aniilog/reefish); [AniimoRun historical snapshot](https://aniimo.run/aniimo/reefish) (2026-09-21); [AniimoVerse Resonance guide](https://www.aniimoverse.com/guides/resonance) (updated 2026-09-19).

### Coverage recalculation — 2026-12-02

Detailed Aniimo record coverage is now **5/265 = 1.89%** (2 PARTIALLY VERIFIED; 3 CONFLICTING EVIDENCE; 0 VERIFIED). This remains a detailed-record existence metric only, not overall project completion. Aniilog index transcription remains **124/124 = 100%**, while row-level identity reconciliation remains IN PROGRESS. The 18 guide-only records remain separately tracked and excluded from the 265 denominator.

### Validation invariant

The repository validator now cross-checks the actual structured record count, denominator, rounded percentage and per-status counts against data/research-completion.json. Regression tests fail if the coverage tracker drifts from the record dataset.
