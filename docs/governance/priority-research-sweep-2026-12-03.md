# Priority Research Sweep — Post-November 26 Progression, 265-Entry Aniidex and Homeland Crosswalks

**Record:** ANI-PRIORITY-SWEEP-2026-12-03  
**Checked:** 2026-12-03  
**Status:** Evidence sweep; no live-client capture supplied.

## 1. Whisperwake Pathfinder levels after November 26

**Result: still unresolved for all 14 named records.**

The official November 26 notice says that *some* Whisperwake Isles Pathfinder Challenges had their levels and difficulty reduced. It does not name affected Pathfinders, identify affected rounds, or publish replacement levels. MOANIIMO's November 26 update summary repeats the same non-specific statement and links to the 14-Pathfinder directory, but its patch summary does not give per-trainer replacement levels.

Consequently, retain the November 2 MOANIIMO level table in `whisperwake-pathfinder-census-and-post-patch-impact-2026-12-03.md` as a historical baseline only. Do not infer challenge levels from regional level ranges: those are separate game values.

| Evidence question | Result |
|---|---|
| Which of the 14 were changed? | Not named by official notice or reviewed update summary |
| Which rounds changed? | Not stated |
| New Round 1 / Round 2 levels | No exact values located |
| Reliable next evidence | Post-patch in-game challenge cards, player screenshots/video with visible trainer + round + level, or current client data |

## 2. Safari requirements and compensation, levels 41–54

**Result: change confirmed; exact old/new thresholds and compensation amount remain unresolved.**

The official notice confirms fewer Safaris are required to level from 41 through 54 and affected Pathfinders receive compensation by in-game mail. The notice publishes no per-level threshold table, total reduction, compensation quantity, or calculation/eligibility formula.

The 500 Glimmer maintenance compensation is a separate item and must not be used as the Safari adjustment amount. Secondary summaries and video descriptions reviewed in this sweep repeat the same absence of exact figures; none provides a verifiable before/after table.

Required evidence to close:
- screenshots of the level-up progress requirement at each affected level, ideally before and after the patch;
- affected player's in-game compensation mail with sender, subject, item name and quantity visible;
- if reconstructing totals, record whether the mail reimburses historical excess expenditure or uses a fixed formula. Do not assume.

## 3. Crescent Bay Legendary badge mapping

**Result: three exact quest candidates remain identified; badge connection remains probable, not directly confirmed.**

The three Crescent Bay quest records with the source-native `Legend:` prefix are:
1. `Legend: Whoa, What a Weird Reefish!`
2. `Legend: Dark Brown Aniimo Fur?`
3. `Legend: Squarrel-Tail Oil?`

The badge guide's requirement is phrased as completing three Legendary challenges in Crescent Bay. Aniimo Pocket's quest index lists the three `Legend:` records, and MOANIIMO's November 12 update summary independently enumerates the same three new Crescent Bay Legend/Clue quests. This is strong triangulation by count, region and naming, but it is not an explicit badge-to-quest join. Keep the mapping OPEN until a badge detail, quest completion counter, client data relation, or direct player test names the three.

Do not substitute the three Whisperwake Pathfinder challenges for Elite Training Chapter One; those are a separate progression gate.

## 4. 265-entry Aniimo encyclopedia — source-count audit

The 265 target is a **source-specific entry count**, not yet a settled canonical number of distinct collectible forms.

| Source / snapshot | Published count | What it counts | Evidence note |
|---|---:|---|---|
| AniimoGuide Aniidex, updated 2026-11-02 | 124 numbered Aniimo + 141 regional/Prismana/combat form entries = 265 entries | Displayed catalogue entries | Page separately displays 261 collection slots; do not treat 265 and 261 as interchangeable |
| AniimoVerse Homeland work-ability data, 2026-12-03 | 261 unique species-form profiles | Deduplicated profiles appearing in 585 work-ability assignments | Independent scope; not a full Aniilog census |
| GameVault wiki index, current fetched page | 88 species, 208 forms, 2 Aniimo | Wiki section index counters | Search index snapshot had previously surfaced 120 species / 259 forms / 2 Aniimo; the fetched page now differs. Treat counters as dynamic/inconsistent until section-level reconciliation |
| Existing project transcription | 225/225 rows across 74/74 species | Detailed multi-form subset | Not a complete identity/ability catalogue |

### What the fresh source review adds

- AniimoGuide's page explicitly claims the 265 entries contain base stats, skills, traits, habitats and evolution lines. It also distinguishes Lumin, Gamma and Nova as evolution stages and notes that some lines branch by evolution material.
- AniimoTools publishes a separate 384-ability database (120 Aniimo) with Might, EP cost, BREAK, cooldown, tags and wielders; its skills guide distinguishes 70 core skills and 160 family skills, plus form and hidden skills. Do not merge this skill count model with AniimoGuide's entry count.
- GameVault's wiki index separately exposes Aniimo catalog, skills, traits, natures, elements, regions, mobility/world mechanisms and Homeland ability records. Its live index counters are not stable across the two observations captured on 2026-12-03.
- Mobility needs its own source join: AniimoTools' in-game help transcription enumerates Climb, Swim and Fly as Pathfinding mechanics. Do not assume every form has all mobility capabilities.

### Canonicalization rules

1. Preserve the source-native entry count and the collection-slot count in separate fields.
2. Keep base species, regional forms, Prismana forms, combat forms, evolution stages and mutable states as separate dimensions.
3. Store stable source IDs where present; do not manufacture IDs from display order.
4. Store stats, skills, traits, habitats, evolution requirements and mobility with per-field provenance/build.
5. Keep skill definitions separate from Aniimo-to-skill learnset edges.
6. Reconcile source counts before declaring 265 canonical records; current evidence demonstrates differing catalogue scopes, not a single agreed denominator.

## 5. Homeland work-ability crosswalks — nine remaining

The current 13-category census and aggregate data are captured. Four exact row-level joins are complete: Artisanship, Fire, Leisure and Perfumery. The nine remaining joins are:

| Category | AniimoVerse rows | AniimoTools visible level rows | Status |
|---|---:|---:|---|
| Dark | 50 | 38 | Exact species + form + level join open |
| Earth | 35 | 24 | Exact join open |
| Grass | 56 | 32 | Exact join open |
| Hauling | 108 | 65 (+2 noted but not yet in Aniilog) | Exact join open; source scope needs special handling |
| Ice | 32 | 26 | Exact join open; unavailable-entry toggle already tested, no additions |
| Light | 13 | 11 | Exact join open |
| Lightning | 26 | 23 | Exact join open |
| Water | 60 | 44 | Exact join open |
| Wind | 52 | 29 | Exact join open |

The 585 AniimoVerse assignment rows and level subtotals reconcile internally (Lv4 68, Lv3 265, Lv2 84, Lv1 168). However, the consolidated JSON currently declares only 222 unique species-form pairs in its metadata while the project census reports 261; this metadata discrepancy must be audited before using the JSON header as a canonical unique-profile total. The 585 row count is the assignment denominator, not the unique form denominator.

### Recommended crosswalk sequence

Start with Dark, then Earth and Grass; process Hauling separately because AniimoTools explicitly notes two not-yet-in-Aniilog assignments. For every category, compare normalized exact species + exact form + ability level. Preserve aliases and missing rows as explicit exceptions. Then test the unavailable-entry checkbox independently; the existing census records Artisanship and Ice as tested with no added rows, while Hauling was captured with the checkbox enabled but lacks a paired off/on test.

## Sources reviewed

- Official November 26 update notice: https://aniimo.com/newslist/detail/100312
- MOANIIMO November 26 update summary: https://aniimo.kr/en/systems/update-2026-11-26
- AniimoGuide Aniidex: https://aniimoguide.com/aniidex
- GameVault wiki index: https://aniimo.gamevault.in/vi/wiki/
- AniimoTools Aniimo at Work: https://aniimotools.dev/systems/homeland/aniimo-at-work/
- AniimoTools skills guide: https://aniimotools.dev/systems/skills/
- AniimoTools 384-ability catalogue: https://aniimotools.dev/db/skills/
- AniimoTools in-game Help transcription: https://aniimotools.dev/help/

**Verification boundary:** This is cross-source web research and repository audit. No live-client values or player-mail quantities are claimed.
