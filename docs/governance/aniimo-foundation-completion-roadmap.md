# Aniimo Foundation Completion Roadmap

**Record:** ANI-FOUNDATION-ROADMAP-001  
**Baseline snapshot:** 2026-12-03 repository evidence  
**Status:** ACTIVE — version-locked foundation completion programme

## 1. Completion objective

Complete the research, documentation and cataloguing of **all content and gameplay systems available in the current playable Aniimo version**. The target is a comprehensive, evidence-backed snapshot of what can actually be played—not unreleased, announced, datamined-only or future-season content.

The foundation is complete only when every in-scope subject has an inventory and denominator (or an explicit reason why no reliable denominator exists), source-backed records, required fields populated or explicitly unknown, conflicts isolated, correct filing and cross-links, validation, and a version/build scope statement.

**Do not publish a single overall completion percentage until the inventory denominator and comparable exit criteria are established.** “Mapped”, “transcribed”, “cross-checked”, “catalogued”, “audited” and “complete” are distinct states.

## 2. Version boundary

**Baseline snapshot:** 2026-12-03, current playable Season 1 / Version 1.1 Part 2 (“Departure with the Wind: Part 2”). The official December 3 Season 1 wrap-up notice confirms that Europe Season 1 ends December 9 at 23:00 UTC and Season 2 begins December 10 after update maintenance. Americas and APAC have their own published local-server end times. The exact deployed client build is not independently confirmed; build 4047363 remains a community-attributed reference only.

Included in this baseline:
- Official November 26 Version 1.1 Part 2 update and its published changes.
- December 1 hotfix/improvements, published December 2: Sanctum guard spawn reduction in Operation: Egg Heist, shorter Nighttime Gathering turn-in cooldown, Giant Magmarex egg-size behavior adjustment, and listed Journey Quest/Lumin Marking fixes.
- December 3 official Season 1 wrap-up and carryover/closure rules. These rules are current operational facts and must be catalogued under the affected season, event, reward, item and progression records.

Season 2 “Echoes of the Singing Sea” was previewed on December 3 and is announced to begin December 10 after maintenance. It remains future/unreleased content at this snapshot and is excluded from current playable completion. Its preview belongs in the separate incoming-content watchlist until it becomes playable.

Official evidence: [Aniimo Season 1 wrap-up notice (2026-12-03)](https://www.aniimo.com/newslist/detail/100359); [Known Issues & Fixes (2026-12-02; December 1 changes)](https://www.aniimo.com/newslist/detail/100275); [Season 2 preview (2026-12-03)](https://www.aniimo.com/newslist/detail/100372).

Refresh this boundary whenever a patch, hotfix, maintenance update, season transition or server-side change becomes playable. The latest playable release—not the latest announcement—is the active target. No comprehensive live-client verification is claimed.

### Inclusion and exclusion

Include all features, regions, quests, forms, items, systems, activities and rewards accessible in the playable baseline; patch-changed records with current and previous values; and temporarily unavailable current-season content with its availability clearly labelled.

Exclude future/unreleased features, speculative/leaked/datamined-only content, wishlists and predictions from current-completion totals. Preserve removed or superseded values in version history, not as current facts. Future information may be kept in a separate incoming-content watchlist, but it does not count as a foundation gap until playable.

## 3. Research lifecycle

Every research item moves through:
1. **UNSCOPED** — not yet defined.
2. **INVENTORIED** — identity and expected fields/relationships known; denominator assigned where possible.
3. **RESEARCHING** — evidence collection active.
4. **TRANSCRIBED** — source captured faithfully; not verification.
5. **CROSS-CHECKED** — primary/independent evidence compared; conflicts recorded.
6. **CATALOGUED** — canonical structured record stored with provenance.
7. **AUDITED** — completeness, schema, links and duplicates checked.
8. **COMPLETE** — all acceptance criteria passed for the stated version.
9. **REGRESSION-REVIEW** — later patch may have affected the record.
10. **SUPERSEDED / OUT-OF-SCOPE** — no longer current or not part of this playable baseline.

No item can jump from source discovery to COMPLETE. Source page counts, scraped rows and index headlines do not prove a complete canonical catalogue.

### Evidence classes

- **E1 — Official primary:** official patch notes, in-game text/UI, official website or official game data.
- **E2 — Direct client/player evidence:** dated screenshot, recording or repeatable in-game test with context.
- **E3 — Independent secondary:** reputable guides, databases or community documentation.
- **E4 — Derived/inferred:** calculated or inferred; derivation required.

Store exact source URL, capture date, build/version scope, source-native identity, raw value/text where useful, evidence class, verification state and conflicts. Important gameplay claims should normally have E1/E2 evidence or independent E3 corroboration. E4 must never be presented as direct observation.

## 4. Eleven foundation workstreams and exit gates

| ID | Foundation | Required catalogue scope | Exit gate |
|---|---|---|---|
| F01 | Game & World | Regions, areas, landmarks, environmental systems, weather, traversal and interactions | Every accessible region and relevant world mechanic indexed, evidenced and cross-linked |
| F02 | Aniimo Encyclopedia | Species/forms, IDs, aliases, stats, elements, skills, traits, evolution, habitats, acquisition, mobility and Homeland abilities | Reconciled source-native roster; every in-scope form has identity and field-level provenance; definitions separated from associations |
| F03 | Combat | Combat rules, elemental interactions, stats/formulas, skills, costs, cooldowns, roles, status effects and encounters | Mechanics/formulas sourced or explicitly unresolved; skill/learner links and encounter rules catalogued |
| F04 | Player Progression | Player/Safari levels, XP, Wayfarer ranks, Elite Training, quests, gates, rewards, currencies and unlock dependencies | Current thresholds and quest/reward catalogues reconciled; dependency graph and patch-sensitive values audited |
| F05 | Capture & Collection | Capture methods, spawn conditions, habitats, eggs, incubation, collection indexes, Prismana and acquisition routes | Current acquisition methods mapped; form acquisition/habitat links populated or explicitly unknown |
| F06 | Homeland | Facilities, recipes, resources, work abilities, workers, RV, orders, crops, logistics, yields, timing, storage and economy | Source rows reconciled; recipe/resource/worker/facility relationships audited; gameplay-critical values validated where feasible |
| F07 | Items & Economy | Items, held items, equipment, currencies, vendors, shops, costs, exchange rates and drops | Current item/vendor/currency census with acquisition/use/cost links; seasonal availability version-scoped |
| F08 | Multiplayer & Social | Parties, friends, co-op, visits, social permissions and shared activities | Every currently playable social feature and its limits documented; unreleased features excluded |
| F09 | Activities & Endgame | Pathfinders, Safaris, Elite challenges, events, modes, badges, repeatable rewards and endgame loops | Current activity census with unlocks, difficulty, rewards, reset cadence and availability |
| F10 | Narrative & Quests | Main/side/hidden/Legendary quests, chapters, NPCs, dialogue/lore, objectives and prerequisites | Current playable quest census and prerequisite graph complete; linked to regions, characters and rewards |
| F11 | Live Operations & Version History | Official announcements, builds, patches, hotfixes, seasonal transitions, known issues and impact links | Every relevant live change logged and routed to affected records; current and superseded values reconciled |

Store each fact once in its canonical subject location and link elsewhere. Definitions and entity associations are separate records. Patch history belongs in F11, while affected current values must be updated in their subject catalogues.

## 5. Programme phases

### P0 — Baseline and inventory control (ACTIVE)
Freeze the current playable version boundary; audit GitHub and Dropbox inventories; identify duplicate, orphaned, unlinked and missing records; establish canonical schemas, IDs, evidence rules and per-domain denominators; separate current, historical, disputed and future content.

**Exit:** all known existing material mapped to F01–F11; each workstream has a measurable queue and acceptance criteria.

### P1 — Close high-impact identity and structure gaps
Complete Aniimo roster/form identity reconciliation; complete quest, progression, region and activity censuses; establish canonical item, skill, trait, resource, recipe and facility identities.

**Exit:** core entity inventories and stable relationships reconciled; count discrepancies resolved or explicitly bounded.

### P2 — Populate field-level catalogues
Populate required fields and relationships; capture acquisition, unlock, reward, cost, habitat, mobility, evolution and dependency edges; keep definitions separate from associations.

**Exit:** every in-scope record is catalogued or has a specific documented evidence gap.

### P3 — Mechanics and progression verification
Research exact formulas, thresholds, timers, costs, requirements and behavior. Prioritize direct in-game verification for values that change player decisions. Record controlled test methods and sample sizes.

**Exit:** critical mechanics verified or explicitly unresolved with concrete evidence requirements.

### P4 — Cross-foundation integration
Join Aniimo ↔ skills/traits ↔ habitat/acquisition ↔ Homeland abilities; quests ↔ regions/NPCs/rewards; items ↔ vendors/recipes/economy; activities ↔ progression/badges. Validate referential integrity, aliases, duplicates and conflicts.

**Exit:** cross-links resolve and orphaned IDs are explained.

### P5 — Foundation audit and release
Run schema, JSON, link, duplicate, denominator and evidence audits; recheck high-risk facts against the current playable version; publish a dated release note and per-domain completion report.

**Exit:** all F01–F11 domains pass their gates for the named version snapshot. Only then declare Current Playable Foundation Complete.

## 6. Patch and hotfix maintenance loop

When an update becomes playable:
1. Create a version event in F11 with official announcement, deployment date/time, affected servers/regions and build identifier if known.
2. Parse stated changes into an impact queue. A source-monitor alert is only a lead, not a confirmed change.
3. Map each change to affected records and mark them REGRESSION-REVIEW.
4. Preserve old values as superseded history; never overwrite provenance.
5. Verify the new value/behavior from official evidence and, where needed, current client/player evidence.
6. Update canonical records, schemas/catalogues, indexes and Dropbox narrative/evidence archive.
7. Run validation and cross-link audits; close the impact item only after read-back and audit.
8. Recalculate affected workstream measures only.

Distinguish additions, changed values, removed availability and bug fixes. A patch creates a new snapshot and targeted regression work; it does not restart the entire foundation.

## 7. Progress measurement rules

Use data/progression/foundation-progress-register.json as the machine-readable register. Track per domain: inventory count and denominator confidence; lifecycle counts; unresolved conflicts/evidence gaps; patch-review queue; active milestone and dependencies; last reviewed version/date.

Never compare unlike counts (source entries vs collection slots, assignment rows vs unique forms). Never treat transcription as verification. Never count future content as current missing work. If the denominator is unreliable, report status and evidence coverage, not a percentage. Unknown values must be explicitly labelled and assigned a resolution path.

## 8. Immediate dependency-driven sequence

1. **F11/P0:** verify current playable version boundary and reconcile official notices, hotfixes and season state.
2. **F02:** finish roster identity/count reconciliation before expanding detailed attributes across an unstable denominator.
3. **F04 + F10:** close progression and quest inventories and prerequisite links, prioritizing post-patch gates.
4. **F09:** complete current activity/Pathfinder/seasonal availability census and badge/reward mapping.
5. **F01 + F05:** finish region, weather, habitat, spawn and acquisition crosswalks.
6. **F03:** complete skill definitions, learner links, combat mechanics and formula research.
7. **F06:** finish Homeland row-level crosswalks, recipe/resource ingestion and system integration.
8. **F07:** unify item, vendor, currency and economy catalogues.
9. **F08:** complete multiplayer/social feature census.
10. **All domains:** perform integration and final release audit.

Independent patch-impact work may proceed in parallel, but must not displace prerequisites without recording why.

## 9. Known starting gaps

The repository already contains substantial form, skill, trait, Homeland, weather, progression, quest and version-history research. Known open issues include:
- Aniimo roster source-count conflicts (including 265 vs 261 and distinct index/collection counters); canonical denominator unsettled.
- 225 multi-form records transcribed for a 74-species subset; secondary-source transcriptions, not independently verified.
- Official Wiki index and base-form detail batches exist, but full identity/attribute/association catalogue remains incomplete.
- Skill and trait definitions exist, but learner/form associations and descriptions remain incomplete.
- Four Homeland work-ability category crosswalks complete; nine remain open. The 585 assignment rows vs 261 unique profiles must not be conflated; consolidated JSON metadata discrepancy (222 vs 261) needs audit.
- Exact post-patch levels for 14 Whisperwake Pathfinders and Safari 41–54 thresholds/compensation remain unresolved.
- Crescent Bay Legendary badge-to-quest mapping remains probable, not directly confirmed.
- Main-story gates have been reconciled from official November 26 information, but wider quest dependency and live-client validation remain incomplete.
- Season 2 is future content at this baseline and excluded from playable foundation completion.

These are known gaps, not an exhaustive inventory. P0 must reconcile the full repository and Dropbox records before the master queue is considered complete.

## 10. Completion declaration

Declare **Current Playable Foundation Complete** only when all eleven foundations pass their exit gates; all known current playable entities/systems are inventoried; critical records have adequate provenance; unresolved matters are bounded; patch-impact reviews are current; catalogues, schemas, indexes, cross-links and evidence archive pass audit; and the release names the exact version/build confidence and cutoff date.

After release, the project enters continuous maintenance. Later patches create new snapshots and targeted regression work without invalidating the historical completion record.
