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
