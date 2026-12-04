# Main Story and Progression Gate Reconciliation — 2026-12-03

**Record:** ANI-PROGRESSION-GATES-2026-12-03  
**Scope:** Main Story chapters, level/title gates, promotion sequence, feature unlocks, and conflicts caused by the November 26 update.  
**Evidence class:** Official patch notice + cross-source secondary quest/catalogue data. Not live-client verified.

## Executive finding

The project already records the two official November 26 gate reductions, but the wider progression documentation still risks inheriting pre-patch guide thresholds. This audit establishes the current published gate baseline and records where older guides conflict.

**The official November 26 notice supersedes older guide values for two gates:**
- `Rainbow of the Ground`: Pathfinder Lv.45 + Wayfarer II (not Lv.50 + Wayfarer III).
- Whisperwake Isles access: complete `A New Journey`, reach Lv.50 + Wayfarer III, then receive `A Song from the Sea` automatically (not Lv.55 + Trailblazer I).

The patch notice is authoritative for these changes. Older guides and current secondary databases that still state 50/Wayfarer III for Rainbow or 55/Trailblazer I for A Song from the Sea are stale on those gates unless independently updated.

## 1. Main Story structure

AniimoGuide's build 1.1.3846247 quest catalogue reports 206 total quest records, including 23 Main Story quests. AniimoVerse independently describes eight Main Story chapters and 23 quests. Preserve the distinction between quest-record totals and chapter totals.

| Order | Main Story chapter | Region scope | Quest count | Gate |
|---:|---|---|---:|---|
| 1 | Journey to Idyll | Starfall Valley, Nimbus Fields | 4 | None |
| 2 | Setting Out Again | Nimbus Fields | 2 | None |
| 3 | Journey to Bloomville | Nimbus Fields, Sea of Flowers | 3 | None |
| 4 | Flowers and Butterfly Shadows | Sea of Flowers | 3 | Pathfinder Lv.25 + Student II + Elite Training Chapter One |
| 5 | Rainbow of the Ground | Breezy Plains, Tideblossom Coast | 3 | **Current official: Lv.45 + Wayfarer II** |
| 6 | A Tale of Tide and Song | Breezy Plains / Whisperwake Isles | 2 | **Current official: Lv.50 + Wayfarer III, after A New Journey** |
| 7 | Secluded Seas | Crescent Bay | 3 | Sequential after A Song from the Sea |
| 8 | Challenge of the Roaring Rapids | Rosy Mirelands, Wildwater Gorge, Cloudreach Falls | 3 | Sequential after preceding story |

The 23-quest sequence recorded in AniimoGuide is:
1. An Idyllic Trip
2. Aniimo Catching Journey
3. The Mysterious Cavern
4. Institute Initiation
5. Setting Out Again
6. Chasing the Clouds
7. Go to Bloomville
8. Ceremony Preparations
9. The Unbegun Ceremony
10. Fragrant Colors
11. The Land of Dancing Illusions
12. The Land where Dreams Come True
13. Ancient Sacred Fragrance
14. Rainbow of the Ground
15. A New Journey
16. A Song from the Sea
17. A Strange Island
18. On White Sands, Inside Bubbles
19. Visit Mirrorsea Village
20. Where All Waters Converge
21. A Sweet, Sticky Adventure!
22. The Challenge of Fighting Upstream!
23. Land of Raging Currents

**Important source naming note:** AniimoVerse chapter labels place `Ancient Sacred Fragrance` within the Rainbow of the Ground chapter. Keep chapter grouping and quest record as separate fields.

## 2. Current published progression gates

| Gate | Current published condition | Why it matters | Evidence |
|---|---|---|---|
| Fragrant Colors | Lv.25 + Student II + Elite Training Chapter One | Opens Flowers and Butterfly Shadows story | Secondary guides agree; verify client UI |
| Ancient Sacred Fragrance, first stage | Lv.35 + Student III + Elite Training Chapter 2 | First part of the multi-stage spice quest | Secondary sources agree |
| Ancient Sacred Fragrance, second stage | Lv.45 + Wayfarer II + four required Chapter 4 Elite Training quests | Same quest re-gates mid-chain | AniimoVerse detailed walkthrough |
| Rainbow of the Ground | **Lv.45 + Wayfarer II** | Official November 26 reduction | Official patch notice |
| A Song from the Sea | Complete A New Journey + **Lv.50 + Wayfarer III** | Official Whisperwake entry gate; quest auto-granted to eligible players | Official November 26 patch notice |
| Secluded Seas | Sequential after A Song from the Sea | Crescent Bay story | Quest catalogue |
| Challenge of the Roaring Rapids | Sequential after Where All Waters Converge | Final Whisperwake story arc | Quest catalogue |

Do not propagate the pre-patch 50/Wayfarer III Rainbow gate or 55/Trailblazer I Whisperwake gate into current route recommendations.

## 3. Promotion ladder — secondary-source baseline

AniimoVerse records the following progression ladder. Treat it as a working reference, not a fully client-verified post-patch table.

| Current title band | Level ceiling | Promotion assessment | Opponent |
|---|---:|---|---|
| Student I | 25 | Dewdrop Crystal's Resonance | Wally |
| Student II | 35 | Legacy's Protection | Jilly |
| Student III | 40 | Stardust's Blessing | Loulla |
| Wayfarer I | 45 | Core's Nurture | Aster |
| Wayfarer II | 50 | Ancient Lumin | Wendell |
| Wayfarer III | 55 | Meaning of Exploration | Senior Cecelia |
| Trailblazer I | 60 | Elemental Surge | Kyle |
| Trailblazer II | 65 | Mastery of Rhythm | Lainey |
| Trailblazer III | 70 | No further promotion in reviewed build | Lita holds Glory Badge |

The title sets the hard character/Aniimo training ceiling; experience alone does not raise it. Promotion requires the applicable Core Course / Elite Training conditions and assessment. Exact course requirements should be retained per chapter, not reduced to a generic “four tasks” rule where later chapters have special required courses.

## 4. Feature unlock dependency register

| Feature | Published unlock | Notes / evidence boundary |
|---|---|---|
| Character management | Institute enrollment, Chapter 1 | AniimoVerse |
| Aniilog | Chapter 1 after first catch-results upload | AniimoVerse |
| Elite Training Program | Student I | AniimoVerse |
| Companion Handbook | Student I | AniimoVerse |
| Events, Shop, Team, Mail | Student I | AniimoVerse |
| Mailbox access | After Chasing the Clouds | Daily Aniimo reports this; conflicts with the broad Student I feature table; exact client UI needs checking |
| Homeland | Student II per AniimoVerse; level 20 / Prologue: The Wondrous RV per Daily Aniimo | **Conflict unresolved.** Could reflect separate first access vs full system/home quest unlock; do not collapse into one gate |
| Resonance Star-Up | Student II | AniimoVerse |
| Held Items | Student III | AniimoVerse |
| Capability Awakening | Wayfarer I | AniimoVerse |
| Holo-Battle Sim | Lv.45 + Wayfarer II | AniimoVerse |
| Operation: Egg Heist | Lv.50 + Wayfarer III | AniimoVerse; verify post-patch |
| Holo-Battle Interlink | Lv.55 + Trailblazer I | AniimoVerse; verify post-patch |

### Homeland unlock conflict — do not silently resolve

- AniimoVerse's feature table says Homeland opens at Student II, earned through the Dewdrop Crystal promotion at Lv.25.
- Daily Aniimo's story guide says Homeland opens at Lv.20 through `Prologue: The Wondrous RV`, followed by `Act 1: Together with Aniimo` to unlock the rest.
- AniimoGuide's quest database lists `Prologue: The Wondrous RV` as a Home Quest that starts when Homeland is unlocked, which does not by itself establish the unlock condition.

Potential distinction: initial RV/Homeland access, tutorial/prologue quest availability, and full Homeland feature unlock may be separate states. This remains an explicit open question until the in-game unlock prompt or client data resolves it.

## 5. Progression reward and route implications

- Main Story quest rewards are separately catalogued in AniimoGuide's 206-quest dataset. Do not copy aggregate reward totals from AniimoVerse into the canonical economy without a row-level sum.
- The 12 Irisalis Petals reported for the main story are a distinct collection/progression resource; retain first-clear Alpha reward bonuses separately from quest rewards.
- The title ladder and story gates are coupled but not identical: a character can meet a level threshold and still be blocked by title or required Elite Training progress.
- Current optimal route logic: clear sequential/ungated story quests; when a level/title gate appears, advance the relevant Elite Training chapter and promotion; return to the story after satisfying the gate. Do not grind story rewards before a gate if the quest itself remains unavailable.
- The November 26 patch deliberately allows earlier Rainbow of the Ground completion and earlier Whisperwake access. Any progression guide that still routes the player to Level 50/Wayfarer III before Rainbow or Level 55/Trailblazer I before Whisperwake is outdated.

## 6. Open verification tasks

1. Capture current in-client requirement text for Fragrant Colors and both Ancient Sacred Fragrance checkpoints.
2. Verify whether Homeland has separate first-access and full-feature unlock stages (Lv.20 Prologue vs Student II).
3. Confirm whether Holo-Battle Sim, Egg Heist and Holo-Battle Interlink unlock gates were affected by 1.1.2 or remain as in the secondary feature table.
4. Record the exact current Elite Training chapter requirements per promotion, especially the two Whisperwake Required Course chapters.
5. Sum all 23 Main Story quest rewards from source-native rows and compare with AniimoVerse's aggregate totals before using the totals in economy planning.
6. Verify post-patch story gates against the client after any future progression update.

## Sources

- Official November 26 update notice: https://aniimo.com/newslist/detail/100312
- Steam mirror of official November 26 update notice: https://store.steampowered.com/news/app/4126040/view/686396970470736784
- AniimoGuide quest catalogue, build 1.1.3846247, updated 2026-12-01: https://aniimoguide.com/quests
- AniimoVerse main story walkthrough, updated 2026-11-14: https://www.aniimoverse.com/guides/story-walkthrough
- Daily Aniimo main story guide, updated 2026-11-02: https://dailyaniimo.com/guides/story-chapters

**Last checked:** 2026-12-03.  
**Verification boundary:** Officially confirmed gate reductions are separated from secondary-source progression details. No live-client screenshot was available for this audit.


## 7. Superseding Elite Training structure update — 2026-12-03

The promotion-ladder section above is a baseline summary and is incomplete for the current post-Part-2 build. See the new [Elite Training dependency matrix and Whisperwake extension](elite-training-dependency-matrix-and-whisperwake-extension-2026-12-03.md) for the corrected structure.

Key corrections:
- Breezy Chapters 1–6 form the original promotion path through Trailblazer I.
- Breezy Chapter 7 (Windwild Finale) is not the Trailblazer II promotion chapter; it is a non-title badge/point progression stage.
- The later Chapter of Whisperwake has two stages: **Land of Tides: The Call of Crescent Bay** feeds Trailblazer II, and **All Out: The Torrents of Skytear Rift** feeds Trailblazer III.
- Each chapter's promotion gate is reported as four of five required Core Course objectives; the two challenge objectives are separate.
- The official Part 2 notice says Chapter of Whisperwake requires Trailblazer I and advanced Whisperwake story progression, and gives a return-to-Breezy-Chapter-6 instruction for players whose title-promotion flow is not yet complete.
- Trailblazer II raises the Aniimo cap from 60 to 65; Trailblazer III raises character and Aniimo caps from 65 to 70.

Do not use the older shorthand ladder in Section 3 as a complete description of current Elite Training chapter flow. It remains a useful title-band reference only.
