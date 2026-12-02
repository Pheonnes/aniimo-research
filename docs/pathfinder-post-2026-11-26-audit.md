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
