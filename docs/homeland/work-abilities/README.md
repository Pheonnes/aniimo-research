# Homeland Work-Abilities Catalogue

This catalogue records exact Aniimo species-form rows by Homeland work-ability level. Preserve each species-form pair as a distinct row; do not collapse counts to unique species.

- [RV ability demand and catalogue supply crosswalk — 2026-12-04](rv-ability-demand-crosswalk-2026-12-04.md)

## Catalogue protocol

- Capture the full category page and record its exact URL and capture date.
- Preserve species names and form labels exactly as rendered.
- Record the category total and level subtotals, then independently count all rows.
- Keep page-wide Homeland counters separate from category-specific totals.
- Classify evidence as page-observed, cross-source verified, or client verified. These are not interchangeable.
- Record unavailable comparison sources as unavailable; do not treat source absence as corroboration.
- Keep label variants and aliases unresolved until supported by direct evidence.

## Category coverage

| Work ability | Captured page rows | Current status |
| --- | ---: | --- |
| Artisanship | 56 | 38/38 AniimoTools assignments match; 18 additional forms; unavailable filter tested with no additions; Jabster label/URL mismatch documented |
| Dark | 50 | **38/38 AniimoTools assignments match** at exact species/form/level; 12 additional exact forms; unavailable-entry scope pending |
| Earth | 35 | Page capture verified; AniimoTools has 24 visible level assignments; exact row crosswalk and unavailable-entry scope pending |
| Fire | 34 | 34 rows reconciled against AniimoTools; 21 shared assignments match and 13 extra regional forms are AniimoVerse-only at current source granularity |
| Grass | 56 | Page capture verified; AniimoTools has 32 visible level assignments; exact row crosswalk pending |
| Hauling | 108 | Page capture verified; AniimoTools has 65 visible assignments plus 2 not yet in the Aniilog; exact row crosswalk pending |
| Ice | 32 | Page capture verified; unavailable filter tested with no additions; AniimoTools has 26 visible assignments; row crosswalk pending |
| Leisure | 61 | 32/32 AniimoTools assignments match; 29 additional AniimoVerse forms; row-level crosswalk verified |
| Light | 13 | Page capture verified; AniimoTools has 11 visible level assignments; exact row crosswalk and unavailable-entry scope pending |
| Lightning | 26 | Page capture verified; AniimoTools has 23 visible level assignments; exact row crosswalk pending |
| Perfumery | 2 | 2/2 exact species/form/level rows match AniimoTools; row-level crosswalk verified |
| Water | 60 | Page capture verified; AniimoTools has 44 visible level assignments; exact row crosswalk pending |
| Wind | 52 | Page capture verified; AniimoTools has 29 visible level assignments; exact row crosswalk and unavailable-entry scope pending |

The 13 AniimoVerse category pages contain **585 species-form ability assignments**, representing **261 unique species-form profiles** across **122 distinct species names**. The deduplicated 261-profile count exactly matches the AniimoVerse staffing guide's 261-profile headline. Aggregate level counts are Lv4 68, Lv3 265 and Lv2 84 and Lv1 168. The older AniimoGuide list has 96: 92 names are shared, 30 occur only in AniimoVerse, and four occur only in AniimoGuide (Cheekie, Malangel, Malevsera, Wavwal). These four remain absent after the unavailable-entry filter was tested on their relevant Ice, Artisanship and Hauling pages. Treat this as an unresolved source-coverage difference, not proof of new or deleted species.

The previously reported 222-pair metadata in the consolidated JSON was a stale partial-batch count. A full recount on 2026-12-03 confirms **261 unique species-form pairs**, matching the 261-profile census and the staffing-guide headline; the field is retired and the row data is unchanged. See [profile metadata reconciliation — 222 vs 261](profile-metadata-reconciliation-2026-12-03.md).

Artisanship and Ice were tested with the unavailable-entry checkbox both off and on; no additional rows appeared. Hauling was captured with the checkbox enabled (108 rows), but a before/after toggle comparison is pending. The remaining ten categories still need this filter test.

## Canonical exact-form rosters

All 13 AniimoVerse category pages have been transcribed into structured JSON. The 585 consolidated assignment records reconcile one-to-one with the 585 rows in the 13 source captures. Every consolidated row now has a deterministic `assignment_id` and a `source_ref` to its exact category file, source record ID and zero-based row index. The consolidated file is the lookup layer; the 13 category files remain the source captures.

- [Artisanship roster — JSON](../../../data/homeland/work-abilities/artisanship-1101-2026-12-03.json)
- [Dark roster — JSON](../../../data/homeland/work-abilities/dark-1007-2026-12-03.json)
- [Earth roster — JSON](../../../data/homeland/work-abilities/earth-1003-2026-12-03.json)
- [Fire roster — JSON](../../../data/homeland/work-abilities/fire-1000-2026-12-03.json)
- [Grass roster — JSON](../../../data/homeland/work-abilities/grass-1001-2026-12-03.json)
- [Hauling roster — JSON](../../../data/homeland/work-abilities/hauling-1100-2026-12-03.json)
- [Ice roster — JSON](../../../data/homeland/work-abilities/ice-1005-2026-12-03.json)
- [Leisure roster — JSON](../../../data/homeland/work-abilities/leisure-1102-2026-12-03.json)
- [Light roster — JSON](../../../data/homeland/work-abilities/light-1008-2026-12-03.json)
- [Lightning roster — JSON](../../../data/homeland/work-abilities/lightning-1004-2026-12-03.json)
- [Perfumery roster — JSON](../../../data/homeland/work-abilities/perfumery-1103-2026-12-03.json)
- [Water roster — JSON](../../../data/homeland/work-abilities/water-1002-2026-12-03.json)
- [Wind roster — JSON](../../../data/homeland/work-abilities/wind-1006-2026-12-03.json)

- [Consolidated 585-row assignment catalogue — JSON](../../../data/homeland/work-abilities/all-assignments-585-2026-12-03.json)
- [13-category census — JSON](../../../data/homeland/work-abilities/category-census-2026-12-03.json)
- [13-category source reconciliation report](category-census-and-source-reconciliation-2026-12-03.md)
- [Fire verification report](fire-worker-roster-2026-12-03.md)
- [Dark work-ability crosswalk](dark-worker-crosswalk-2026-12-03.md)

## Per-Aniimo work suitability and level lookup

The [Aniimo form identity and Homeland work suitability crosswalk — JSON](../../../data/homeland/work-abilities/aniimo-form-identity-crosswalk.json) now retains each individual work assignment for all 261 source-captured species/form profiles. Each assignment is an explicit **work ability + level** pair, with its original assignment ID and exact source-row provenance. This preserves whether a particular form has, for example, Hauling Lv2 and Fire Lv3 without incorrectly combining separate ability and level summary arrays.

- 585 individual work-ability assignments are linked to the 261 profiles.
- All 585 assignment IDs join exactly once; zero are missing, duplicated or unlinked.
- Every record retains the form-identity match status. Exact and suffix-normalized matches are distinguished; 54 profiles remain unmatched to the 225-form subset.
- A profile with no assignment row in this capture is not proof that it cannot perform that work. It means only that this source snapshot contains no assignment row.
- This dataset records work suitability and work level, not facility-specific efficiency, personality modifiers, job-slot capacity or output rates. Those remain separate linked systems.

## Per-Aniimo / per-form Homeland work suitability

Two linked lookup layers are maintained:

- [All 261 source-captured species/form profiles with individual ability + level assignments — JSON](../../../data/homeland/work-abilities/aniimo-form-identity-crosswalk.json). This preserves all 585 captured assignments, including source rows that cannot yet be joined to the 225-form AniimoVerse subset.
- [225-form Aniimo Homeland work suitability lookup — JSON](../../../data/homeland/work-abilities/aniimo-form-homeland-work-suitability.json). This gives every form in the current 225-row Aniimo subset a record, with its matched work assignments or an explicit unmatched status.

The 225-form lookup currently contains 207 matched profiles and 18 forms without a matched work profile. The matched rows carry 474 ability + level assignments; the remaining 111 source assignments belong to 54 source profiles that have not been matched to a form in the 225-row subset. Do not discard those assignments or interpret the 18 unmatched forms as ineligible.

Each assignment keeps the work ability and level together (for example, a specific form's Hauling level is not inferred from another ability's level). All 13 captured categories are retained under their source-native labels: Artisanship, Dark, Earth, Fire, Grass, Hauling, Ice, Leisure, Light, Lightning, Perfumery, Water and Wind. Artisanship remains the source label; it is not silently renamed to Crafting.

These records describe source-captured Homeland work suitability and levels. They do not yet encode facility-specific productivity, personality modifiers, station-level output, or job-slot efficiency. Those require separate joins to the facility and worker-efficiency models.

## Worker suitability and staffing

The ability rosters below are the input to staffing decisions, not the answer by themselves. Level, personality and slot scarcity interact, and every Hauling form in the catalogue also carries a production ability.

- [Controlled staffing test system](controlled-staffing-test-system-2026-12-03.md) — repeatable protocol, evidence gates, raw-run metrics and recommendation rules.
- [Raw trial template — JSON](../../../data/homeland/worker-suitability/raw-trial-template-2026-12-03.json) — reusable blank record for each immutable live-client run.
- [RV2 controlled staffing test](rv2-controlled-staffing-test-2026-12-03.md) — pre-registered Wheatmeal, Growth Bud, Wheat and Potato tests; candidate pools and live-client validation requirements.
- [Calculated RV staffing baseline — 2026-12-04](calculated-rv-staffing-baseline-2026-12-04.md) — E4 capacity arithmetic for all RV2–22, recipe-driven RV2 Wheatmeal/Growth Bud calculations, current source conflicts and the corrected marginal-hauling method.
- [Calculated RV staffing baseline — JSON](../../../data/homeland/worker-suitability/calculated-rv-staffing-baseline-2026-12-04.json) — machine-readable 21-level capacity table and worked recipe calculations.
- [Worker suitability and production staffing by RV — 2 to 22](worker-suitability-and-production-staffing-2026-12-03.md) — historical source-derived roster, efficiency and personality math, station coverage and phase plan. Its fixed hauling targets are legacy heuristics, not recommendations.
- [Worker suitability model — JSON](../../../data/homeland/worker-suitability/worker-suitability-model-2026-12-03.json) — efficiency matrices, personality map, assignment rules, ability rosters by level, hauling overlap counts.
- [Per-RV production staffing plan — JSON](../../../data/homeland/worker-suitability/rv-production-staffing-plan-2026-12-03.json) — 21 RV rows with capacity, production slots, field plot caps, legacy hauling heuristic and station lists.

## Fire evidence provenance

- AniimoVerse category: https://www.aniimoverse.com/homeland/work-abilities/fire-1000
- AniimoTools dated staffing guide: https://aniimotools.dev/systems/homeland/aniimo-at-work/ (updated 2026-11-28)
- AniimoGuide historical worker roster: https://aniimoguide.com/homeland/workers (updated 2026-11-23; eight shared Fire base species match; four base species in the newer AniimoTools roster are absent from this older snapshot)
- TinyFish AniimoVerse Fire capture run: `5d217d66-c0e1-476d-a6dd-45e1e1cac968`
- TinyFish AniimoTools Fire comparison run: `c4cdb9cd-0fba-4ecc-a393-df1abc768e9e`
- The AniimoTools guide's 21 level-specific Fire assignments match the corresponding AniimoVerse species/level records; 13 additional regional-form rows are enumerated only by AniimoVerse.
- Live-client verification remains open.

Last updated: 2026-12-04.


## Cross-domain identity joins

The [Aniimo form identity crosswalk](../../../data/homeland/work-abilities/aniimo-form-identity-crosswalk.json) groups the 585 assignment rows into 261 unique species-form pairs, links every profile to its exact stable `assignment_ids`, and links to the 225-record Aniimo form catalogue where possible. The 261 profiles contain all 585 assignment IDs exactly once.

| Match status | Profiles |
|---|---:|
| Exact species/form label match | 57 |
| Suffix-normalized candidate (source label + " Form") | 150 |
| Unmatched in the current 225-record catalogue | 54 |
| Ambiguous | 0 |

The 150 suffix-normalized matches are explicit candidates, not independently verified identity claims. The 54 unmatched profiles remain in the crosswalk with null form IDs. This prevents missing forms from disappearing or being assigned invented IDs.


### Official Wiki species-index joins

The identity crosswalk also joins the 261 unique species-form profiles against the 130-row Official Wiki index:
- 235 profiles have one unique species-name match.
- 24 profiles have duplicate-name candidates in the Official Wiki index; all candidate entry IDs are retained and no single entry is selected.
- 2 names, Fennelun and Soleon, are not present in the current index.

These are species-level joins only. They do not prove a specific form-level identity or resolve the 54 profiles outside the 225-form catalogue.


## Exact-form Hauling suitability

- [225-form Hauling suitability lookup](../../../data/homeland/work-abilities/aniimo-form-hauling-suitability.json)

This derived lookup retains all 225 forms and links captured Hauling assignment levels and source row references. Current coverage: 85 forms with a captured Hauling assignment in the 225-form subset (21 Lv1, 9 Lv2, 44 Lv3, 11 Lv4); 122 matched work profiles have no Hauling row in this capture; 18 forms remain unmatched to a work profile. The full 108-row source Hauling roster is accounted for: 23 additional assignments belong to 23 source profiles with no match in the 225-form catalogue. Those 23 identities and source assignment references are preserved in `unmatched_source_profiles` in the lookup. Missing rows are not proof of ineligibility. The lookup does not infer carrying capacity, item-per-trip limits, transfer speed or trip count.
