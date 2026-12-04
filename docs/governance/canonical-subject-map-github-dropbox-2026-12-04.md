# Aniimo Canonical Subject Map — GitHub ↔ Dropbox

**Date:** 2026-12-04  
**Purpose:** One lookup map between the structured repository and the narrative/evidence archive. This is a navigation aid; it does not replace either source record.

## Source roles

- **GitHub:** canonical machine-readable data, schemas, formulas, application logic, subject indexes and current normalized records.
- **Dropbox Research Library:** detailed narrative research, source captures, migration evidence, reconciliation history and supporting records.
- **Notion:** retired. Preserved exports are historical source evidence, not active reference pages.
- **Floot:** consumes GitHub records and exposes user-selected planning scenarios; it is not a parallel database.

## High-priority canonical crosswalk

| Subject | GitHub canonical lookup | GitHub structured records | Dropbox narrative/evidence |
|---|---|---|---|
| Overall foundation and filing rules | [Start Here](../foundations/00-start-here.md) · [Foundation roadmap](aniimo-foundation-completion-roadmap.md) · [Filing map](research-record-filing-map.md) | [Progress register](../../data/progression/foundation-progress-register.json) | [Foundation Architecture & Research Filing Standard](https://www.dropbox.com/scl/fi/ra02w5437kgl547k9w78u) · [Start Here & Filing Guide](https://www.dropbox.com/scl/fi/tfgsx0dyxbyglx8rehf7j/Aniimo-Research-Library-Start-Here-Filing-Guide.paper?rlkey=drlwbqvxrjzydspxrhp1ejp3b&dl=0) |
| Aniimo species/forms | [Aniimo index](../aniimo/README.md) · [Species & Forms](../aniimo/species-forms/README.md) | [225-form catalogue](../../data/aniimo/forms/multi-form-catalogue-225.json) · source detail records under `data/aniimo/forms/` | Dropbox folder: `02 - Aniimo Encyclopedia`; retain source-native individual snapshots as evidence, not as the primary index |
| Homeland overview | [Homeland index](../homeland/README.md) · [Facility index](../homeland/facilities/README.md) · [System foundations](../homeland/foundations/README.md) | [RV1–22 costs](../../data/homeland/rv-progression/rv-upgrade-costs-1-22-2026-12-03.json) | Dropbox folder: `03 - Homeland Infrastructure` |
| Facility records | [Facility catalogue](../homeland/facilities/README.md) and individual facility pages | [Facility navigation registry](../../data/homeland/facilities/facility-navigation-registry.json) provides 29 stable IDs; it is navigation-only. Numeric facility specifications (levels, unlocks, slots, power, storage and upgrades) are not yet consolidated into one canonical dataset. | Dropbox folder: `03 - Homeland Infrastructure`; facility audits and source-native manifests are supporting evidence |
| Farmland/crop cycles | [Farmland](../homeland/facilities/farmland.md) · [Crop recipes](../homeland/facilities/farmland/recipes.md) · [Watering/timing](../homeland/facilities/farmland/watering-timing.md) · [30-vs-40-minute conflict](../homeland/foundations/farmland-30-vs-40-minute-growth-time-conflict-2026-12-02.md) | [Resource production source catalogue](../../data/homeland/resources/resource-production-source-catalogue.json) includes the 59 source-native Farmland, Mine, Well and Woodland rows. Some field conflicts and downstream lifecycle stages remain unresolved. | Dropbox folder: `03 - Homeland Infrastructure`; keep the 30/40-minute source conflict visible |
| Recipes and production | [Recipe/method/dependency crosswalk](../homeland/recipes/recipe-method-normalization-dependency-crosswalk.md) · [Facility recipe indexes](../homeland/catalogue-index.md) | [Canonical item and dependency graph](../../data/homeland/resources/canonical-items-and-dependency-edges.json) currently contains 240 items, 198 normalized formulas, 327 consumed-input edges, 198 output edges and 40 downstream consumer links; 59 source-native resource formula links are stored separately. Facility coverage is still incomplete. | [Recipe Method Normalization & Dependency Crosswalk](https://www.dropbox.com/scl/fi/2aol06ychrk7wvlg2wqxa) |
| Work abilities and Aniimo eligibility | [Work-ability index](../homeland/work-abilities/README.md) | [585 assignments](../../data/homeland/work-abilities/all-assignments-585-2026-12-03.json) · [13-category census](../../data/homeland/work-abilities/category-census-2026-12-03.json) · [RV demand crosswalk](../../data/homeland/worker-suitability/rv-ability-demand-crosswalk-2026-12-04.json) | [13-Category Work-Abilities Census & Source Reconciliation](https://www.dropbox.com/scl/fi/frvf80bv4lcd9yw7ofw4b) |
| RV staffing calculations | [Calculated staffing baseline](../homeland/work-abilities/calculated-rv-staffing-baseline-2026-12-04.md) · [Worker suitability model](../homeland/work-abilities/README.md) | [Staffing baseline](../../data/homeland/worker-suitability/calculated-rv-staffing-baseline-2026-12-04.json) · [Production staffing plan](../../data/homeland/worker-suitability/rv-production-staffing-plan-2026-12-03.json) | Dropbox folder: `05 - Workers and Staffing` and `06 - Economy and Optimization` |
| Resource lifecycle and logistics | [Resource completion/collection/hauling register](../homeland/foundations/homeland-resource-completion-collection-hauling-register-2026-12-02.md) · [Economy/logistics](../homeland/foundations/economy-logistics.md) | Source-native growth/gathering formulas are in the 59-row resource catalogue. Full acquisition routes, collection, hauling, storage and transfer stages are not yet unified in one structured lifecycle model. | Dropbox folder: `03 - Homeland Infrastructure` and `06 - Economy and Optimization` |
| Version/currentness | [Version history index](../version-history/2026-12-02-season-transition-and-hotfix.md) · [Completion roadmap](../governance/aniimo-foundation-completion-roadmap.md) | [Season 1 impact](../../data/version-history/season-1-closure-impact-2026-12-03.json) | Dropbox folders: `08 - Version History and Audits` and `10 - Currentness Review` |

## Database normalization targets

The existing research should be normalized into the following linked record types. These are organization targets, not claims that all data has already been extracted.

| Record type | Primary key concept | Required relationships |
|---|---|---|
| Aniimo form | Stable form ID | Species/family, abilities, skills, traits, source records |
| Facility | Facility ID + level | RV unlock, slots, modules, power/environment, supported recipes |
| Recipe formula | Recipe ID + variant | Facility, input item IDs, output item IDs, unlock gates |
| Execution method | Method ID + recipe ID | Staffed/Electric method, workload/timer, method-specific inputs/outputs |
| Resource cycle | Producer ID + resource ID + state | Growth duration, watering/climate, yield, harvest and storage stages |
| Work assignment | Form ID + ability ID + level | Facility role requirements, source roster, modifiers |
| Progression gate | Gate ID | RV/quest/level prerequisite, costs and unlock targets |
| Item/resource | Item ID | Producers, consumers, recipe inputs/outputs, costs and storage |
| Evidence | Evidence ID | Exact source, source date/build, capture date, claim/field supported |
| Calculation | Calculation ID + scenario | Input record IDs, formula version, scope, result and assumptions |

## Current structural priorities

1. **Facility specification layer:** extend the 29-ID navigation registry with source-backed level, RV unlock, placement, slot, power, storage, environment and upgrade records. Keep recipe formulas and work-ability rosters as separate linked datasets.
2. **Recipe coverage:** expand the normalized graph to the remaining facility families; retain source-native formula variants, execution methods, workload and elapsed timers as separate concepts.
3. **Resource lifecycle completion:** connect the 59 source-native resource rows to acquisition, harvest/collection, hauling, storage and transfer stages without inventing undocumented transitions.
4. **Aniimo/worker joins:** preserve exact form IDs and connect them to work-ability levels, facility requirements and staffing modifiers.
5. **Progression joins:** connect RV levels and upgrade costs to required items, producers and processing chains.
6. **Application ingestion:** make Floot consume these normalized datasets; keep the player's active-facility selection separate from the complete game catalogue.

## Duplication and archive policy

- A subject page is the current explanatory reference; a dated audit is evidence/history.
- A structured JSON record is the app-facing data source; prose tables should link to it where practical.
- Source snapshots and Notion migration exports remain in Dropbox's evidence/archive folders.
- Similar titles are only duplicate candidates. Compare full text, source lineage and version scope before merging.
- Keep explicit placeholders and superseded versions in the historical area; never promote them to current facts.
- Do not delete source captures after extraction. The normalized record must retain provenance back to them.

**Last updated:** 2026-12-04. The crosswalk reflects the structured work completed through the current repository snapshot; all partial coverage and unresolved boundaries remain explicit.
