# Cross-Source Audit: Official Wiki vs AniimoVerse — Entries 001–010

**Date:** 2026-12-03  
**Scope:** First ten numbered Basic Form pages  
**Sources:** [Official Aniimo Wiki](https://wiki.aniimo.com/) and [AniimoVerse Aniilog](https://www.aniimoverse.com/aniilog)  
**Evidence:** Direct TinyFish page extraction from both sources; local arithmetic and field comparisons

## Verified agreement

- All 10 identities/source numbers match.
- All 10 element sets, combat roles, trait names and base Magic Attack values match across sources.
- Official Wiki ATK equals AniimoVerse Base Magic Attack on all ten entries.
- All ten Official Wiki six-stat blocks sum exactly to the displayed Attributes total.
- Six pages expose comparable mobility labels in both sources; all six match.
- All 49 named skill rows were located in AniimoVerse. Forty-six descriptions match exactly after normalization.

## Explicit source disagreement

| Aniimo | Skill | Official Wiki | AniimoVerse |
| --- | --- | --- | --- |
| Chirpi | Tornado | Air vortex; Power 59 | Leaf vortex; Might 45 |
| Tromber | Tornado | Air vortex; Power 59 | Leaf vortex; Might 45 |
| Tubster | Tornado | Air vortex; Power 59 | Leaf vortex; Might 45 |

Both sources list EP cost 20 for these rows. This conflict remains unresolved and must not be silently normalized. It may reflect a stale/variant shared skill record or source version skew; current live-client truth is not established.

## Non-direct power comparisons

Six additional skill rows use segmented or multi-stage Might notation rather than a single comparable value (e.g. 7/Segment, 12/Segment, 84/105/126). These are preserved as non-direct comparisons rather than false mismatches.

## Scope and limitations

- AniimoVerse is secondary evidence, not an authority over the Official Wiki.
- Level-60 projected stat totals are not compared to the Official Wiki base attribute totals. Only the directly comparable Base Magic Attack value is checked against Official Wiki ATK.
- Four pages do not expose a directly comparable Mobility label in the Official Wiki extraction; those fields are not scored.
- Celestis has no matching Basic Form record in the current 225-row secondary-source subset.
- No live-client verification is claimed. The Tornado conflict remains open pending a current in-game capture or another authoritative source.

## Structured audit

See [cross-source audit JSON](../../../data/aniimo/forms/cross-source-audit-official-wiki-vs-aniimoverse-001-010.json).
