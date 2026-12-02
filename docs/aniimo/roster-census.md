# Aniimo Roster Census & Dataset Reconciliation

**Audit date:** 2026-12-01  
**Purpose:** reconcile creature, form, skill and item counts without mixing different dataset scopes.

## Working baseline

Use **124 numbered Aniimo families** and **277 reported form records** as the current working reference because AniimoVerse's Aniilog and Aniimo Play's November 2 Aniidex both report 124 numbered entries. Keep 277 forms provisional: Aniimo Play's November 2 page describes 141 alternate forms plus 124 numbered entries (265 total indexed entries), while Daily Aniimo's October 30 page reports 118 base entries and 252 forms. These counts are not interchangeable until each source's inclusion rules and identifiers are reconciled.

Do not call any single total a final official game total. The live Aniilog is the best in-game authority for the current account/build; third-party databases are research indexes and may include inaccessible, special, combat, boss or historical variants differently.

## Source snapshots

| Source | Published/rechecked snapshot | Reported scope | Reconciliation note |
|---|---|---|---|
| AniimoVerse Aniilog | Current page; rechecked date varies by dataset | 124 numbered Aniimo, 277 forms, 9 elements, 605 skills (Aniilog dataset) | Working baseline; inspect the definition of “form” and “skill” |
| AniimoVerse Game Data landing page | Re-checked 2026-08-26 | 124 Aniimo, 355 skills, 5,554 items | Separate landing-page dataset; skill count differs from Aniilog index |
| Aniimo Play Aniidex | Updated 2026-11-02 | 124 numbered Aniimo + 141 regional/Prismana/combat forms = 265 entries | Explicitly describes alternate forms separately |
| Daily Aniimo / Cozy Game Guides | Updated 2026-10-30 | 118 base Aniimo, 252 forms | Based on official wiki read 30 Oct; likely an earlier snapshot or different inclusion scope |
| Aniimo Database | Last verified 2026-09-16 | 86 base entries, 120 alternate forms, 1092 skills | Explicitly limited to creatures published in its official-wiki source; not a complete live roster count |
| Aniimo.run | Current indexed page | 98 base Aniimo, 235 all forms, 277 unique skills | Counts unique skill names and stored reference snapshot; its own scope note explains profile-level and form-level distinctions |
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

**Status:** provisional roster baseline established; full row-level reconciliation remains open.
