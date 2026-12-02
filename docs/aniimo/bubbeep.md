# Bubbeep — Basic Form

**Record ID:** `aniilog-bubbeep-basic-2026-12-02`  
**Formal status:** CONFLICTING EVIDENCE  
**Coverage contribution:** 1 structured detailed record (the record-existence metric only)

## Identity and role

- Local Whisperwake Aniilog index: No.009.
- AniimoVerse global roster: No.088.
- Basic Form only in the current profile sources; Grass / Water; Lumin; Heal role.
- Habitat: Crescent Bay.
- Homeland abilities: Grass Lv.1 and Water Lv.1.
- Pathfinding: Swim Lv.1.

The local index number and the global roster ordinal are different source scopes. They are retained together, not normalized into one number.

## Six base stats

| Source snapshot | Total | HP | ATK | P.DEF | M.DEF | REGEN | BREAK |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| AniimoGuide build 1.1.3846247; corroborated by AniimoWiki.dev | 450 | 100 | 85 | 78 | 66 | 81 | 40 |
| AniimoVerse-derived snapshot reviewed 2026-09-21 | 467 | 104 | 85 | 78 | 75 | 82 | 43 |

The 450 block is the newer dated community transcription and is the current working value, not a client-verified fact. The older 467 block is preserved as historical conflicting evidence. AniimoVerse's Level-60 projection is a different measurement: total 6,509 at Level 60 with zero Capability Awakening and zero entered potential; it must not be copied into base stats. AniimoVerse separately reports Base Magic Attack 85.

## Skills

| Skill | Section | Type | Might | EP | Cooldown | Evidence |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Ripples of Floating Duckweed | Combat | Grass Physical (AniimoWiki.dev) / Grass Support (AniimoGuide) | 0 | 15 | 20s | CONFLICTING EVIDENCE |
| Baa Bubble Wave | Combat | Water Magical / shield support | 50 | 20 | 10s | CONFLICTING EVIDENCE |
| ATK | Innate | Grass Magical ranged | 6 | 0 | 0.3s (0.1s historical) | CONFLICTING EVIDENCE |

- Ripples of Floating Duckweed heals allies in its moving area over 6s; Energy Full doubles the listed healing from 12% to 24% of caster Max HP.
- Baa Bubble Wave damages targets and shields allies along its path for 10s; Energy Full doubles the listed shield from 7% to 14% of caster Max HP.
- The older AniimoVerse label set calls these two skills **Baa-Baa Healbubb** and **Baa-Baa Sweetbubb**. The newer names are retained as current working labels because AniimoGuide and AniimoWiki.dev agree on them.
- BREAK units conflict: AniimoGuide prints raw BREAK values (25 for Baa Bubble Wave and 0.8 for ATK), while older AniimoVerse data prints percentage values. The record leaves `break_percent` null rather than converting unlike units. Ripples is classified as Grass Physical by AniimoWiki.dev but Grass Support by AniimoGuide. ATK cooldown is 0.3s in the newer sources versus 0.1s in the 2026-09-21 snapshot.

## Trait and mobility conflicts

- **Bubble Energy:** current AniimoGuide and AniimoWiki.dev describe one Bubble Energy every 4s and +3 on skill damage, with a 10-point cap; the 2026-09-21 AniimoVerse-derived snapshot says the passive tick is every 3s. The record retains 4s as the newer working value and marks the field CONFLICTING EVIDENCE.
- **Swim Lv.1:** independently listed by the September 5 official-index transcription.
- **Bubble Drift:** listed by AniimoVerse and AniimoWiki.dev.
- **Cloud Float:** listed by AniimoGuide with a different description. No equivalence is assumed; both labels remain as alternatives until client capture resolves whether this is a rename, a separate ability, or a source error.

## Evolution and habitat

- Evolution: Bubbeep → Glameep.
- Requirements reported: Aniimo level 57, defeat Alpha Glameep, Sprout Stone ×1.
- Crescent Bay spawn counts differ: AniimoGuide lists 105 points; AniimoVerse lists 97 exact spawns. These are source-specific map counts, not merged into one total.
- AniimoGuide lists a 32% base catch rate; this remains guide-transcribed, not client-tested.

## Resonance Training — per-species profile table

AniimoVerse's Bubbeep page lists seven stages and 21 training levels. Training material: Whisperwake Isles Dewdrop Crystal. Stage material: Loam Stone. Substitute: Flux Crystal.

| Stage | Aniimo level gate | Stage bonus as displayed | Stage material cost | Training levels |
| ---: | ---: | --- | --- | ---: |
| 1 | Open from start | — | — | 1 |
| 2 | 25 | ATK/BREAK/HP +2% | Loam Stone ×1 | 2 |
| 3 | 35 | REGEN/P.DEF/M.DEF +2% | Loam Stone ×2 | 3 |
| 4 | 45 | ATK/BREAK/HP +1 (unit not stated) | Loam Stone ×3 | 4 |
| 5 | 50 | REGEN/P.DEF/M.DEF +1 (unit not stated) | Loam Stone ×4 | 5 |
| 6 | 55 | Six Potentials +1 | Loam Stone ×5; Phenomena Crystal ×1 | 6 |
| 7 | 60 | Six Potentials +2 | Loam Stone ×6; Phenomena Crystal ×2 | 0 |

The 21 training-level rewards repeat the same ladder within each stage: ATK +10/BREAK +5; P.DEF +5/M.DEF +5; HP +320/REGEN +8; P.DEF +5/M.DEF +5; ATK +10/BREAK +5; HP +320/REGEN +8. Dewdrop Crystal costs by level are ×20, ×25, ×30, ×40, ×50 and ×60.

**Do not apply a universal Resonance gate table.** Coraliz and Emberpup profiles each list gates 35/35/40/50/60/65, while Bubbeep's profile lists 25/35/45/50/55/60. AniimoWiki.dev's abbreviated Bubbeep summary gives Stage 6/7 gates 60/65, so the per-species values remain conflicting pending in-client confirmation.


## Aniilog research goals and Field Notes

AniimoWiki.dev reports **16 research milestones worth 160 points**. Research levels 1–4 each grant one additional accessory slot.

| Research goal | Milestone thresholds | Points per milestone | Total |
| --- | --- | ---: | ---: |
| Defeat Bubbeep | 5, 10, 20, 40 defeats | 10 | 40 |
| Defeat Bubbeep using a Lightning skill | 1, 2, 5, 10 defeats | 10 | 40 |
| Complete the evolution of Bubbeep | 1, 2, 4, 8 evolutions | 10 | 40 |
| Catch Bubbeep | 2, 5, 10, 20 catches | 10 | 40 |

Field Notes listed on the profile:

| Clue | Unlock task | Field Note title |
| --- | --- | --- |
| Where Do Those Drifting Bubbles Come From? | Take a photo of Bubbeep blowing bubbles | Bubble Maker |
| Let’s Soak Up the Sun Together! | Blend in among sun-bathing Bubbeep | Photosynthesis |

These progression and Field Note values are single-source community transcription, PARTIALLY VERIFIED; no in-client capture was available.

## Provenance

1. [AniimoGuide — Bubbeep](https://aniimoguide.com/aniidex/bubbeep) — community database; reports build 1.1.3846247 and an October 29, 2026 update; supports the 450 stat block, current skill labels, 4s trait tick, Cloud Float and 105 spawn points.
2. [AniimoWiki.dev — Bubbeep](https://aniimowiki.dev/aniimo/bubbeep/) — community database; supports 450 stats, current skill labels, 4s trait tick, Bubble Drift and evolution requirements.
3. [AniimoVerse — Bubbeep](https://www.aniimoverse.com/aniilog/bubbeep) — community Aniilog; supports No.088, Level-60 projection, Homeland abilities, legacy skill labels, Bubble Drift, Swim Lv.1, the seven-stage per-species Resonance table and 97 exact spawns.
4. [Aniimo.cc — Bubbeep snapshot](https://aniimo.cc/aniimo/bubbeep) — historical community snapshot reviewed 2026-09-21; supports the 467 stat block, 3s trait tick and legacy labels.
5. [AniimoCodes — pathfinding index](https://aniimocodes.wiki/pathfinding/) — September 5, 2026 official-index transcription; lists Bubbeep under Swim Lv.1.

**Evidence boundary:** all current fields are community database transcriptions. No direct client screenshot or controlled in-game measurement was available in this batch.
