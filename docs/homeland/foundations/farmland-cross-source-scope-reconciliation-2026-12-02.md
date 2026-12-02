# Farmland Cross-Source Scope Reconciliation — 2026-12-02

**Status:** Farmland source-row coverage reconciled across accessible current sources; full canonical ingestion remains incomplete  
**Scope:** AniimoTools, Aniimo Camp, Aniimo.gg/Beskor and Metabot  
**Parent:** HPF-1B Primary Resource Systems Catalogue & Yield Baselines

## Result

The earlier statement that Beskor's Farmland section was only partially visible (16 rows) is superseded. The current Beskor recipe index exposes two Farmland groups: Level 5 (16 rows) and Level 8 (10 rows), for **26 visible rows total**. The full Farmland group is therefore available in the current page capture.

| Source/view | Visible Farmland rows | Interpretation |
| --- | ---: | --- |
| AniimoTools recipe index | 25 | 23 current rows plus two ended Harvest Moon rows retained in the index |
| AniimoTools Farmland detail page | 23 | Current level-by-level formula table; two ended Harvest Moon rows are not listed in the detail table |
| Aniimo Camp | 21 | Includes two Harvest Moon rows and Captain Spud; omits five current Tools formula identities |
| Aniimo.gg/Beskor | 26 | Level 5: 16 + Level 8: 10; includes the 23 current Tools detail rows, two Harvest Moon rows and Captain Spud |
| Metabot | 26 | Retail-data facility count; consistent with the 26-row Beskor visible Farmland grouping |

## Row-set reconciliation

The 23 current AniimoTools detail rows comprise the active level 1–8 Farmland table. The 25-row recipe-index count retains the two Harvest Moon rows (Moondew Radish and Waxing Moon Pepper), which the detail page labels ended on 28 October 2026.

Aniimo Camp's 21 visible rows include the two Harvest Moon rows and Captain Spud. Compared with the Tools 25-row index:
- Five current formula identities are Tools-only in the Camp station section: Magic Pumpkin, Memory Lanternfruit, Premium Potato, Quick Agave and Sorghum.
- Captain Spud is Camp-only relative to the Tools index.
- Moondew Radish and Waxing Moon Pepper remain present in the Camp list even though the current Tools detail table no longer includes them.
- Net difference: 5 Tools-only minus 1 Camp-only = **+4 Tools rows**, consistent with 25 vs 21.

Beskor's 26 rows can be understood as the 23 current Tools detail rows + the two ended Harvest Moon rows + Captain Spud. This is a much stronger coverage cross-check than the earlier Level5-only 16-row capture. Metabot's published 26-recipe Farmland count independently matches the same total, although its full row-level definitions and build metadata remain distinct evidence.

## Data-quality cautions

- Do not collapse the 25-row Tools index and 23-row Tools detail count into one number; they represent different page scopes.
- Beskor lists Farmland under Level5 and Level8 groups, but its displayed row text does not consistently show output quantities. Preserve its native group and row labels; use AniimoTools/Camp for quantities where those sources explicitly expose them.
- Beskor displays two Agave rows at Level8 with identical visible label/input/time text. AniimoTools distinguishes the current Agave ×6 and Agave ×10 formulas by level (Lv7 and Lv8). Treat the Beskor duplicate-looking rows as a presentation ambiguity, not proof of a duplicate game formula.
- The two Harvest Moon rows are season-ended, not deleted from all databases. Keep availability status separate from historical formula identity.
- A source's count is not automatically a count of unique active formulas, unique outputs, or execution methods.

## Sources and provenance

- AniimoTools Farmland detail, dated 28 Nov 2026 and marked in-game checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/farmland/
- AniimoTools full recipe index (25 Farmland rows): https://aniimotools.dev/systems/recipes/
- Aniimo Camp Home Recipes (21 Farmland rows): https://aniimocamp.com/library/system-recipes/
- Aniimo.gg/Beskor Production Recipes (Level5 16 + Level8 10): https://aniimo.gg/homeland/recipes/
- Metabot Homeland Facilities (26 Farmland recipes; retail data build 1.0.3857679, updated 5 Nov 2026): https://metabot.gg/en/aniimo/homeland/facilities

All sources are community-maintained secondary databases. AniimoTools labels its Farmland values as in-game checked; this pass did not perform a new live-client test.

## Milestone impact

- HPF-1B Gate C: the Beskor Farmland visibility gap is CLOSED. AniimoPlay Mine detail remains inaccessible via current retrieval; its index count is available and Mine rows are independently exposed by AniimoTools and Metabot.
- HPF-1B Gate D: the Farmland item/alias map is better bounded, but full canonical IDs and all downstream dependency edges across the 23 production stations remain IN PROGRESS.
- HPF-1B Gate E: remains OPEN pending full operational timing, environmental, storage, power, hauling and live-client verification.
- HPF-1A remains ACTIVE; full 468/385 structured row ingestion is not complete merely because the 83-row count difference has been localized.
- Overall foundation estimate remains 85% qualitative and unchanged.

Last updated: 2026-12-02.
