# Aniimo Roster Census & Dataset Reconciliation

**Audit date:** 2026-12-01  
**Purpose:** reconcile creature, form, skill and item counts without mixing different dataset scopes.

## Working baseline

Use **124 source-reported Aniimo/index entries** and **277 reported form records** as the current AniimoVerse page snapshot. Do not call the 124 entries 124 evolutionary families: the visible Aniilog list spans multiple ID namespaces and includes entries that may be stages or members of shared lineages. The family count is UNKNOWN until lineage matching is complete. Keep 277 forms provisional: Aniimo Play's November 2 page describes 141 alternate forms plus 124 numbered entries (265 total indexed entries), while Daily Aniimo's October 30 page reports 118 base entries and 252 forms. These counts are not interchangeable until each source's inclusion rules and identifiers are reconciled.

Do not call any single total a final official game total. The in-client Aniilog is the primary in-game authority for the current account/build; third-party databases are research indexes and may include inaccessible, special, combat, boss or historical variants differently.

## Source snapshots

| Source | Published/rechecked snapshot | Reported scope | Reconciliation note |
|---|---|---|---|
| AniimoVerse Aniilog | Current page; rechecked date varies by dataset | 124 Aniimo/index entries, 277 forms, 9 elements, 605 skills header counter | Current page observation; 124 is not yet a verified family count and 605 counter semantics are unexplained |
| AniimoVerse Game Data landing page | Re-checked 2026-08-26 | 124 Aniimo, 355 skills, 5,554 items, 72 traits | Separate landing-page snapshot; dedicated Skills page also lists 355 definitions |
| Aniimo Play Aniidex | Updated 2026-11-02 | 124 numbered Aniimo + 141 regional/Prismana/combat forms = 265 entries | Explicitly describes alternate forms separately |
| Daily Aniimo / Cozy Game Guides | Updated 2026-10-30 | 118 base Aniimo, 252 forms | Based on official wiki read 30 Oct; likely an earlier snapshot or different inclusion scope |
| Aniimo Database | Last verified 2026-09-16 | 86 base entries, 120 alternate forms, 1092 skills | Explicitly limited to creatures published in its official-wiki source; not a complete live roster count |
| Aniimo.run | Current indexed page | 98 base Aniimo, 235 all forms, 277 unique skill names, 56 traits | Stored reference snapshot; not live availability counts |
| Aniimo Index | Current indexed page | 227 Aniimo, 338 skills, 2,543 items | Count scope appears to include a broader creature/map index; do not merge without row-level audit |

## Why counts differ

Likely causes to test, not assume:
- Update timing: the sources were crawled or refreshed on different dates.
- Species versus form: one source may count numbered species, another may count every form as a separate record.
- Regional, Prismana, Sparkling, Shadow, Alpha/Omega, combat and boss forms may be included or excluded differently.
- Evolution stages may be counted as separate Aniimo records in one index and one family in another.
- Skills may count unique names, per-form learnable skills, combat skills only, innate skills, passives or separate skill variants.
- Some sources may include unreleased, historical, inaccessible or placeholder records.
- Data import methods may duplicate the same form under different aliases or regional labels.

## Canonical record model

Every canonical species should have a stable record with:
- Aniimo number / canonical family key
- Display name and aliases
- Classification, rarity and evolution line
- Base element(s), role and stage
- Base stats and stat-growth source
- Acquisition status: obtainable, limited, inaccessible, upcoming, historical or unknown
- First-seen / last-verified game version

Every form should be a linked child record with:
- Form key and parent family key
- Form label and classification
- Element(s), stats, traits and skills where different
- Habitat / acquisition / unlock condition
- Availability window and region
- Evidence type, source date and build
- Difference summary against base form

Skill totals must be maintained as separate counts:
1. Unique skill definitions.
2. Combat skill definitions.
3. Innate / field skill definitions.
4. Passive traits.
5. Per-form skill-learning associations.
6. Skill variants or upgraded descriptions.

Do not add these categories together into a single “total skills” figure unless the source explicitly defines that aggregate.

## Reconciliation workflow

1. Export or transcribe each source's complete numbered roster and form list.
2. Match species by stable Aniilog number and canonical name, not just display-name text.
3. Match forms by parent family + form label + element/stat/skill signature.
4. Record unmatched, duplicate, historical and inaccessible entries in separate buckets.
5. Compare skill definitions separately from creature-to-skill relationships.
6. Record source snapshot and version; do not overwrite older counts.
7. Use the live Aniilog to settle current account-visible names and availability; use official patch announcements for newly released content timing.
8. Recalculate totals from normalized records only after duplicate and inclusion rules are documented.

## Sources

- [AniimoVerse Aniilog / database](https://www.aniimoverse.com/database) — 124 Aniimo, 355 skills and 5,554 items on the landing page, re-checked 2026-08-26; its Aniilog dataset reports a different forms/skills summary.
- [Aniimo Play Aniidex](https://aniimoplay.com/aniidex) — 124 numbered entries plus 141 alternate forms; updated 2026-11-02.
- [Daily Aniimo / Cozy Game Guides Aniilog](https://cozygameguides.com/aniimo/aniilog/) — 118 base entries and 252 forms; updated 2026-10-30.
- [Aniimo Database](https://aniimodatabase.com/) — 86 base entries and 120 alternate forms; last verified 2026-09-16.
- [Aniimo.run creature index](https://aniimo.run/aniimo) — 98 base entries and 235 all-form records.
- [Aniimo Index](https://aniimoindex.com/) — broad indexed roster and map database.

**Status:** source-specific entry/form observations recorded; evolutionary family count and full row-level reconciliation remain open. See [ANI-001 catalogue plan](aniimo-encyclopedia-catalogue-plan.md) and [Aniilog numbered-entry register](species-forms/numbered-entry-register.md).


## Fresh roster and matchup audit — 2026-12-01

### Current crawl recheck

The AniimoVerse Aniilog page crawled on 2026-12-01 still advertises **124 numbered Aniimo, 277 forms, 9 elements and 605 skills**. The separately indexed AniimoVerse Game Data landing page still advertises **124 Aniimo, 355 skills, 5,554 items, 72 traits (28 exclusive)** and a recheck date of 2026-08-26. The 605 vs 355 skill discrepancy is therefore still present across the provider's own surfaces. It is not safe to treat either as a deduplicated count of distinct skill definitions until the data schema is compared row by row.

Cozy Game Guides' 30 Oct snapshot remains 118 base Aniimo / 252 forms. Its roster is explicitly based on the official wiki as read on 30 Oct and includes 104 regional plus 30 Prismana forms. Keep it as an earlier independent comparison, not a correction to the 124/277 index.

### Elemental matchup baseline

AniimoVerse's Type Chart lists all 81 attacker/defender pairs across Fire, Water, Grass, Lightning, Ice, Earth, Wind, Light and Dark. It reports ×1.6 super-effective, ×1.0 neutral and ×0.625 resisted, with no immunities; same-element attacks are resisted except Dark vs Dark, which is neutral. It also reports 17 dual-type Aniimo and states that both matchup multipliers are multiplied together. Full matrix and calculated examples are in `docs/combat/elemental-matchup-matrix.md`.

The chart page says it was verified 10 Aug 2026. Treat the matrix as a community-source transcription with medium-high confidence, not as a fresh live-client test. Dual-type multiplication is a medium-confidence source claim pending client damage checks.

### Form roster note

The AniimoVerse chart's any-element census reports counts by element that include primary and secondary typing; those counts overlap for dual-element Aniimo and must not be summed as unique species. Form typing must be stored on each form record, not inferred from a species' base form.

### Outstanding reconciliation tasks

- [ ] Export/match all 124 AniimoVerse numbered entries against the official Aniilog and the 118-entry Cozy snapshot.
- [ ] Match all 277 AniimoVerse form records to regional, Prismana, special and combat/boss classifications.
- [ ] Reconcile the 605 Aniilog skill headline against the 355 distinct-skill index (282 Combat, 53 Ultimate, 20 Innate); separate skill definitions from learner associations and form variants.
- [ ] Reconcile dual-type roster membership at form level and validate product-of-matchups behavior in the client.
- [ ] Capture current live-client type multiplier tests with same Aniimo/skill/target and defense conditions, including a dual-type defender.

### Sources

- [AniimoVerse Aniilog](https://www.aniimoverse.com/aniilog) — current crawl: 124 / 277 / 9 / 605.
- [AniimoVerse Game Data](https://www.aniimoverse.com/database) — 124 / 355 / 5,554; 72 traits; page states rechecked 2026-08-26.
- [AniimoVerse Type Chart](https://www.aniimoverse.com/type-chart) — 81 matchups; chart page verified 2026-08-10.
- [Cozy Game Guides Aniilog](https://cozygameguides.com/aniimo/aniilog/) — 118 / 252; updated 2026-10-30.


## Current source recheck — 2026-12-02

The AniimoVerse Aniilog page currently advertises 124 Aniimo, 277 forms, 9 elements and 605 skills. Its tier-board page, updated 1 Dec 2026, independently describes 277 votable forms representing 124 Aniimo. This supports treating 124/277 as a current AniimoVerse index scope, but it does not settle whether 277 means all form listings inclusive of base forms or a count of alternate forms. The separate AniimoVerse Game Data landing page still reports 355 skills (282 Combat, 53 Ultimate, 20 Innate) and says it was rechecked 26 Aug 2026. The 605 vs 355 skill discrepancy remains unresolved.

Aniimo Play's Aniidex continues to state 124 numbered entries plus 141 regional/Prismana/combat forms = 265 entries, updated 2 Nov 2026. This is not arithmetically reconcilable with AniimoVerse's 277 without row-level inclusion and identity matching. Keep both as source-specific observations.

Newly checked comparison: Aniimo.run explicitly describes 98 base /235 all-form records as a stored reference snapshot, and includes client-file portraits whose availability is unconfirmed. This is not a live release roster and must not be used to subtract or challenge the current 124-family baseline.

### Updated source references
- AniimoVerse Aniilog (current crawl, 2026-12-02): https://www.aniimoverse.com/aniilog — 124 /277 /9 /605.
- AniimoVerse tier board (updated 2026-12-01): https://www.aniimoverse.com/tier-list — 277 votable forms across 124 Aniimo.
- AniimoVerse Game Data (rechecked 2026-08-26): https://www.aniimoverse.com/database — 124 /355 /5,554; 72 traits.
- Aniimo Play Aniidex (updated 2026-11-02): https://aniimoplay.com/aniidex — 124 numbered +141 alternate =265 entries.
- Aniimo.run stored reference: https://aniimo.run/aniimo — 98 base /235 all forms; availability of client-file portraits unconfirmed.

**Disposition:** source count claims remain CORROBORATED as reports of what each index displays, but the universal roster/form total and skill total remain DISPUTED/UNKNOWN pending row-level reconciliation. Do not mark the canonical census complete.
