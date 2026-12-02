# Aniimo skill-count reconciliation

**As of:** 2026-12-02  
**Formal status:** CONFLICTING EVIDENCE  
**Canonical combined total:** none — the sources count different units.

## Counting units

- **Named skill record:** one unique displayed skill name/catalogue row, potentially shared by multiple Aniimo.
- **Skill ID:** one distinct database identifier for a skill implementation; one name may have multiple element/form IDs.
- **Aniimo-skill assignment:** one skill attached to one Aniimo record/form.
- **School:** Physical, Magical or Support. This is separate from the skill-section labels Combat, Ultimate and Innate.

## Source claims

| Source | Displayed total | Unit and scope | Breakdown |
| --- | ---: | --- | --- |
| [AniimoVerse dedicated skills](https://www.aniimoverse.com/skills) | 355 | Distinct named catalogue rows | 282 Combat + 53 Ultimate + 20 Innate = 355 |
| [AniimoVerse home/Aniilog header](https://www.aniimoverse.com/) | 605 | 124 Aniimo; unit not explicitly defined, likely assignments | Not published |
| [AniimoTools](https://aniimotools.dev/db/skills/) | 384 | Ability records across 120 Aniimo | 189 Physical + 146 Magical + 49 Support |
| [AniimoWiki.dev](https://aniimowiki.dev/skills/) | 385 | Skill IDs across 120 Aniimo | 189 Physical + 146 Magical + 50 Support |
| [AniimoCodes historical skill table](https://aniimocodes.wiki/skills/) | 459 | Aniimo + Skill rows across 94 Aniimo; September 5, 2026 snapshot | 313 Combat + 146 Innate |
| [Aniimo.cc](https://aniimo.cc/legal/about-us) | 481 | Skill entries across 98 Aniimo roster records | No section breakdown published |

## Findings

### 355 versus 605 — likely different units

The AniimoVerse dedicated page explicitly shows 355 catalogued rows. Its visible section tabs are disjoint: 282 Combat, 53 Ultimate and 20 Innate. The previous interpretation that Ultimate might be a subset of Combat was incorrect; the tab counts sum exactly to 355, and sample rows are individually tagged as Combat, Ultimate or Innate.

The home page separately displays 605 skills alongside 124 Aniimo and 9 elements. The most likely interpretation is 355 distinct named skill rows versus 605 Aniimo-skill assignments. The historical AniimoCodes table gives 459 Aniimo-skill rows across 94 Aniimo.

- 605 / 124 = **4.879 assignments per Aniimo**.
- 459 / 94 = **4.883 assignments per Aniimo**.
- Difference between the averages = **0.004**.

This near-identical average supports the assignment interpretation, but it does not prove it. The direct test still outstanding is to sum the user counts printed on every one of the 355 AniimoVerse skill rows and compare the result with 605.

### 384 versus 385 — one Support ID remains unmatched

AniimoTools reports 384 ability records across 120 Aniimo; AniimoWiki.dev reports 385 skill IDs across 120 Aniimo. Physical (189) and Magical (146) match exactly. Support is 49 versus 50. The one-record discrepancy must be isolated by matching the row sets by ID, name, element, form and effect.

### 481 — another assignment-style count

Aniimo.cc reports 481 skill entries across 98 roster records, averaging 4.908 per Aniimo. This is closer to the assignment-style counts than to a unique-name catalogue, but the roster scope differs and no row-level crosswalk exists.

## Extraction rules

1. Never add named skill records, skill IDs and Aniimo-skill assignments into one total.
2. Keep Combat, Ultimate and Innate section labels separate from Physical, Magical and Support school labels.
3. Do not treat Ultimate as a Combat subset in the AniimoVerse 355-row page.
4. Preserve roster scope and source date when comparing assignment counts.
5. Do not collapse the 384/385 difference until the extra Support ID is identified.

## Canonical structured files

- `data/skill-count-reconciliation.json`
- `schemas/skill-count-reconciliation.schema.json`
- `data/aniimo-database-source-inventory.json`
- `scripts/validate_data.py` and `tests/test_validation.py` enforce the arithmetic and keep the unresolved units separate.
