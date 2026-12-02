# Whisperwake Pathfinder — Post-November 26 Audit

**Audit date:** 2026-12-02  
**Repository branch:** `infra/foundation-2026-12-01`  
**Formal status:** `BLOCKED` for trainer-by-trainer post-patch values; pre-patch baseline remains `PARTIALLY VERIFIED`.

## Finding

The official November 26 notice confirms that **some Whisperwake Isles Pathfinder Challenges had their levels and difficulty lowered**, but it does not identify the affected trainers or publish replacement Round 1 / Round 2 values.

Source: https://www.aniimo.com/newslist/detail/100312 (published 2026-11-23; update deployed 2026-11-26).

A fresh source check found detailed public trainer data, but every detailed source located predates the update:

- AniimoGuide's full trainer/team/effect/reward catalogue is dated November 2, 2026: https://aniimoguide.com/pathfinder-challenge
- MOANIIMO's level-scaling guide is dated November 5, 2026: https://aniimo.kr/en/systems/adventurer-challenge-level-2026-11-05
- Daily Aniimo's Pathfinder guide is dated November 14, 2026: https://dailyaniimo.com/guides/pathfinder-challenges

These sources corroborate the historical baseline; they do **not** establish post-patch values. Search results that repeat the November 26 notice are not independent trainer-level evidence.

## Historical level-scaling clarification

The November 5 and November 14 guides explain that regular Pathfinder opponents scale with the player's **title**, not character level. A title promotion raises the minimum opponent level by five; an opponent whose base level is already higher remains at that level.

For the 12 regular Whisperwake trainers, the published pre-patch ranges are:

| Player title | Round 1 range | Round 2 range |
|---|---:|---:|
| Through Trailblazer I | 61–72 | 67–75 |
| Trailblazer II | 63–72 | 67–75 |

Antara and Jieke are separately described as fixed-level encounters, unaffected by title promotion. These are historical guide values only. They must not be presented as post-November-26 levels.

## Fourteen named trainers vs thirteen map markers

The detailed guide names 14 encounters: Kiko, Fina, Orso, Challenge Robot 1, Antara, Kaliga, Tito, Phoebe, Jieke, Nicoletta, Sandro, Challenge Robot 2, Ruggero and Renato.

The map layer has 13 Pathfinder Challenge markers, with two Elite markers reported separately. The difference remains unresolved. Conditional and multi-location cases complicate a direct count comparison:

- Kiko has separate Round 1 and Round 2 coordinates and an unlock condition.
- Tito's challenge appears after an Incredible Egg hand-in.
- Nicoletta is reported to appear during storms.
- Phoebe is reported to appear during daytime.

Do not infer that a named trainer is missing or that all 14 names should correspond one-to-one with the 13 map markers.

## Research decision

The pre-patch roster, teams, effects, reward groups, coordinates and unlock conditions remain preserved as historical community evidence. The post-patch trainer-level field stays blocked rather than copying stale numbers forward.

No post-patch trainer-specific screenshot, video, or reliable updated community table was located in this audit. To resolve it, the evidence must show trainer identity and current Round 1 / Round 2 screens, ideally with the player's title and capture date. Team/effect/reward changes should be recorded independently rather than assumed from level changes.

## Dataset

Structured audit: `data/pathfinder-whisperwake-postpatch-audit.json`.

## Sources

1. Official November 26 update notice: https://www.aniimo.com/newslist/detail/100312
2. AniimoGuide Pathfinder Challenge catalogue (2026-11-02): https://aniimoguide.com/pathfinder-challenge
3. MOANIIMO Pathfinder Challenge level scaling (2026-11-05): https://aniimo.kr/en/systems/adventurer-challenge-level-2026-11-05
4. Daily Aniimo Pathfinder Challenges (2026-11-14): https://dailyaniimo.com/guides/pathfinder-challenges


## Current map-marker cross-check — 2026-11-30 client extraction

A newer source is available than the pre-patch trainer catalogues: [AniimoGuide's Whisperwake Isles guide](https://aniimo.guide/en/guides/whisperwake-isles-what-to-do), updated 2026-11-30, says its 1.1 map markers were extracted from client files on November 30 and counted within each zone boundary. It reports **13 Pathfinder Challenge markers** distributed as:

| Zone | Pathfinder Challenge markers |
| --- | ---: |
| Crescent Bay | 8 |
| Rosy Mirelands | 2 |
| Wildwater Gorge | 2 |
| Cloudreach Falls | 1 |
| **Total** | **13** |

This independently corroborates the map-marker total previously found on Senseos and AniimoWiki. It does not list trainer identities or revised challenge levels, teams, effects or rewards. The 14 named encounters remain a pre-November-26 community roster. The count mismatch is therefore still **CONFLICTING EVIDENCE**, but the 13-marker side now has a current 1.1 client-file cross-check. Kiko's two locations and conditional visibility of Tito/Nicoletta/Phoebe remain hypotheses, not a proven mapping.

The official November 26 notice still does not name the trainers whose challenge levels/difficulty changed. The post-patch trainer-specific dataset remains **BLOCKED**; do not copy pre-patch values forward.
