# Homeland Work-Abilities — 13-Category Census & Source Reconciliation

**Record:** HWA-CENSUS-2026-12-03  
**Capture date:** 2026-12-03  
**AniimoVerse directory:** https://www.aniimoverse.com/homeland/work-abilities  
**AniimoTools comparison guide:** https://aniimotools.dev/systems/homeland/aniimo-at-work/ (updated 28 November 2026)

## Directory census

TinyFish inspected the AniimoVerse work-abilities directory and confirmed all **13 categories** on one page (page 1 of 1). Each category page was then inspected separately. The 13 category pages contain **585 species-form ability assignments**.

A single species-form can appear in multiple abilities, so 585 is not the unique form count. Deduplicating the 585 assignments by exact species + form yields **261 unique form profiles** across **122 distinct species names**. The AniimoVerse staffing guide, updated 14 November 2026, independently states that its 13 abilities cover 261 form profiles; the counts match exactly. This is a strong internal source-consistency check, not live-client verification.

## Category totals and level badges

| Work ability | AniimoVerse rows | Lv4 | Lv3 | Lv2 | Lv1 | AniimoTools visible level rows |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Artisanship | 56 | 12 | 25 | 4 | 15 | 38 |
| Dark | 50 | 7 | 25 | 6 | 12 | 38 |
| Earth | 35 | 2 | 13 | 5 | 15 | 24 |
| Fire | 34 | 4 | 14 | 11 | 5 | 21 |
| Grass | 56 | 6 | 21 | 6 | 23 | 32 |
| Hauling | 108 | 11 | 56 | 12 | 29 | 65 |
| Ice | 32 | 3 | 9 | 11 | 9 | 26 |
| Leisure | 61 | 9 | 27 | 3 | 22 | 32 |
| Light | 13 | 0 | 13 | 0 | 0 | 11 |
| Lightning | 26 | 4 | 11 | 6 | 5 | 23 |
| Perfumery | 2 | 0 | 1 | 0 | 1 | 2 |
| Water | 60 | 6 | 23 | 16 | 15 | 44 |
| Wind | 52 | 4 | 27 | 4 | 17 | 29 |
| **Total** | **585** | **68** | **265** | **84** | **168** | **385** |

Each AniimoVerse category's level counts were independently summed and matched its displayed total. The aggregate level sum is 68 + 265 + 84 + 168 = **585**, matching the sum of all 13 category totals.

## Source counting-model distinction

AniimoVerse lists exact species-form rows on each ability page. AniimoTools groups base Aniimo entries and explicitly named alternate forms by work ability, with a dated guide updated 28 November 2026. Its visible row totals are therefore not directly interchangeable with AniimoVerse's exact-form totals.

The difference column is a discovery aid only. It does not prove that every additional AniimoVerse row is a unique missing species or a conflicting assignment. Each category requires a species + form + ability-level join before its discrepancy can be classified.

### Current row-level crosswalk status

The following four category joins are now complete:

- **Artisanship:** 38/38 AniimoTools visible assignments match AniimoVerse; AniimoVerse lists 18 additional exact forms (10 Lv3, 1 Lv2, 7 Lv1). The current AniimoTools split is 12/15/3/8 (Lv4→Lv1). Retire the earlier expected split 6/24/13/13; it is not supported by the dated guide.
- **Fire:** 21/21 AniimoTools species-level/explicit-form assignments match AniimoVerse at the same ability level. AniimoVerse enumerates 13 additional exact regional-form rows. See [Fire roster audit](fire-worker-roster-2026-12-03.md).
- **Dark:** 38/38 AniimoTools assignments match AniimoVerse at exact species + form + level; 12 additional AniimoVerse form rows are fully localized. See [Dark crosswalk](dark-worker-crosswalk-2026-12-03.md).
- **Leisure:** 32/32 AniimoTools visible assignments match AniimoVerse; AniimoVerse lists 29 additional exact forms (15 Lv3, 1 Lv2, 13 Lv1).
- **Perfumery:** both sources show two exact rows, Fragrancier Basic Lv3 and Dewy Basic Lv1; 2/2 species/form/level rows match.
- **AniimoGuide historical Fire check:** its 23 November 2026 species-level roster lists eight base Fire species; all 8/8 shared base species match the newer AniimoTools levels. Four base species present in AniimoTools (Sparkelf, Squashel, Lavazar, Squarrel) are absent from that older snapshot. Treat these as dated coverage differences, not current-client conflicts.
- **Other eight categories:** count comparison captured; exact row-level crosswalk remains open.
- **Hauling:** AniimoTools shows 65 visible level rows and notes two more not yet in the Aniilog; header is 56 Aniimo · 11 forms. Keep the two unlisted entries unresolved.

## Unavailable-entry filter boundary

Artisanship and Ice were explicitly inspected with the "Include unavailable entries" checkbox both unchecked and checked; neither gained additional rows (56 and 32 remained unchanged). Hauling was captured with the checkbox enabled and 108 rows visible, but a before/after toggle comparison was not performed. The other ten category pages were captured in their default visible state; unavailable-entry coverage remains untested for those categories.

## Species coverage comparison: AniimoVerse vs AniimoGuide

The 13 AniimoVerse category rosters contain **122 distinct species names** across 585 exact-form rows. The older AniimoGuide worker roster (updated 23 November 2026) lists **96 species**. A name-level comparison finds 92 shared names, 30 names present only in AniimoVerse, and four names present only in AniimoGuide.

**AniimoVerse-only names (30):** Buffby, Coinwisp, Crocobask, Dewlop, Dewple, Ekrim, Hoptail, Hypnowl, Hypnyto, Jabster, Jaguaraun, Jeburst, Jeglid, Lilipole, Mesmerowl, Pouchwisp, Prawnch, Puffby, Royalby, Salabask, Saws, Scrubbit, Soleon, Sparkelf, Squarrel, Squashel, Sugarfish, Sugarslime, Sugartini and Whirlbite.

**AniimoGuide-only names (4):** Cheekie, Malangel, Malevsera and Wavwal. AniimoGuide assigns these to Ice and/or Hauling/Artisanship. The relevant AniimoVerse pages were tested with "Include unavailable entries" enabled: Ice, Artisanship and Hauling totals did not change, and these four names remained absent. This is an unresolved source-coverage discrepancy; do not label the 30 names as new or the four as deleted without build/client evidence.

## Evidence and validation

- AniimoVerse directory census: TinyFish run `ae9fe87e-83db-42f4-ad12-9fcfa926f9cb`.
- AniimoTools Fire cross-check: TinyFish run `c4cdb9cd-0fba-4ecc-a393-df1abc768e9e`.
- AniimoVerse category pages were each inspected using TinyFish. Source URLs are recorded in the structured JSON.
- This is secondary-source research, not live-client verification.

## Next gates

1. Preserve the verified aggregate level totals (Lv4 68, Lv3 265, Lv2 84, Lv1 168) in downstream summaries.
2. Complete exact species-form-level joins for Dark, Earth, Grass, Hauling, Ice, Light, Lightning, Water and Wind.
3. Test "Include unavailable entries" on the remaining ten categories; Artisanship, Ice and Hauling have already been tested with no additions.
4. Verify disputed or variant labels and work levels against current client data.

