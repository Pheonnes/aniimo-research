# Aniimo Foundation — Start Here

**Purpose:** A clear entry point for finding canonical game information without reading the research archive from beginning to end.

**Current baseline:** Use the current-playable-version boundary in the [Foundation Completion Roadmap](../governance/aniimo-foundation-completion-roadmap.md). Treat each record's own version/build and evidence status as authoritative for that fact.

## How to find an answer
1. Start with the relevant foundation below.
2. Open its landing page and follow the subpage/catalogue links.
3. Read the canonical record for the specific entity, mechanic, recipe, item or progression gate.
4. Check its evidence, version/build, conflicts and last-reviewed date.
5. Use a calculated record only when its input facts and formula are documented. Keep unresolved source scenarios separate.

**This is a navigation page, not a data table.** Full records belong in their subject catalogues; evidence belongs with or is linked from those records.

## The 11 game foundations

| ID | Foundation | Start here | Primary questions |
|---|---|---|---|
| F01 | Game & World | [Foundation guide](01-game-world.md) | Regions, maps, locations, world rules, weather |
| F02 | Aniimo Encyclopedia | [Aniimo index](../aniimo/README.md) | Species, forms, identity, stats, skills, traits, evolution |
| F03 | Combat | [Combat index](../combat/README.md) | Combat rules, elements, skills, teams |
| F04 | Player Progression | [Progression index](../progression/README.md) | Player levels, Wayfarer ranks, quests, unlocks, rewards |
| F05 | Capture & Collection | [Foundation guide](05-capture-collection.md) | Capture, eggs, habitats, acquisition, collection |
| F06 | Homeland | [Homeland index](../homeland/README.md) | RV, facilities, recipes, crops, resources, workers, logistics |
| F07 | Items & Economy | [Held items](../aniimo/held-item-catalog.md) · [Currency & economy](../progression/currency-economy.md) | Items, currencies, vendors, costs, value |
| F08 | Multiplayer & Social | [Foundation guide](08-multiplayer-social.md) | Parties, co-op, visits, social systems |
| F09 | Activities & Endgame | [Pathfinder index](../progression/pathfinder-challenges.md) | Challenges, events, badges, repeatable activities |
| F10 | Narrative & Quests | [Quest/progression reconciliation](../progression/main-story-and-progression-gate-reconciliation-2026-12-03.md) | Main story, side quests, NPCs, prerequisites |
| F11 | Live Operations & Version History | [Version history index](../version-history/README.md) | Patches, hotfixes, seasons, known issues, change impact |

## Structured data and schemas

- [Structured data directory](../../data/README.md) — domain ownership and canonical data entry points.
- [Schema catalogue](../../schemas/README.md) — current schema locations and validation boundaries.
- [Database placement audit](../governance/database-placement-audit-2026-12-04.md) — file-by-file ownership and migration candidates.

## Homeland quick navigation

- [Homeland overview](../homeland/README.md) — domain map and current priorities.
- [Facility catalogue](../homeland/facilities/README.md) — one page per facility family, with focused subpages for upgrades, recipes and timing.
- [System foundations](../homeland/foundations/README.md) — shared mechanics, resource lifecycle, logistics and milestones.
- [Recipe normalization and dependency model](../homeland/recipes/recipe-method-normalization-dependency-crosswalk.md) — canonical distinction between formula, execution method and item.
- [Homeland question-first lookup and data model](../homeland/data-model.md) — record types, relationships and unknown-value rules.
- [Homeland dataset registry](../../data/homeland/dataset-registry.json) — canonical data ownership, coverage and application consumers.
- [Homeland catalogue index](../homeland/catalogue-index.md) — categorized production and facility references.
- [Work-ability catalogue](../homeland/work-abilities/README.md) — category rosters and staffing crosswalks.
- [RV progression](../homeland/rv-progression/rv-upgrade-cost-ladder-1-22-2026-12-03.md) — RV1–22 upgrade ladder and disputed values.
- [Calculated staffing baseline](../homeland/work-abilities/calculated-rv-staffing-baseline-2026-12-04.md) — derived staffing scenarios, not raw source facts.

### Find a Homeland answer by question

| If the question is… | Open… |
|---|---|
| What unlocks at an RV level? | RV progression index and upgrade-cost ladder |
| What does a facility produce? | Facility catalogue → that facility's page |
| What are the recipe inputs and outputs? | Recipe catalogue / facility recipe page |
| How long does a crop take? | Farmland recipes and [watering/timing](../homeland/facilities/farmland/watering-timing.md) |
| How long does a production recipe take? | Facility recipe and timing/E-mode page; keep workload separate from real-time |
| Which Aniimo can work there? | Work-ability catalogue → facility ability requirement → worker suitability |
| What can I staff at my RV? | RV ability-demand crosswalk and calculated staffing baseline |
| What resources are needed for an upgrade? | RV cost ladder + resource producer/output pages |
| What if I do not operate a facility? | Exclude it from the active plan; facility catalogues remain available as reference |

## Data model: keep concepts separate

Store each fact once in its canonical catalogue and link it by stable IDs. Do not flatten unlike concepts into one oversized spreadsheet or duplicate records across indexes.

| Record type | What it represents |
|---|---|
| Entity | Aniimo, facility, item, resource, quest, RV level |
| Facility | Facility family, level, unlock, capacity, modules, utilities |
| Recipe formula | Inputs, outputs, variant, unlocks, workload or timer |
| Execution method | Staffed, Electric or another method-specific operation |
| Resource cycle | Growth/gathering duration, yield, co-outputs, collection |
| Work assignment | Aniimo form + ability + level + source |
| Modifier | Personality, environment, power, module or consumable effect |
| Progression gate | RV, quest, level, title, season or unlock requirement |
| Evidence record | Exact source, captured value, date/build, evidence class |
| Calculation | Formula, inputs, assumptions, result and scenario |

## Evidence and status labels

- **Source-reported:** faithfully transcribed from a named source.
- **Official:** stated by the publisher or official client.
- **Client-observed:** directly observed in the playable client with context.
- **Cross-source checked:** compared against another source; independence must be considered.
- **Calculated:** derived from documented inputs; show formula and input references.
- **Disputed:** sources disagree; preserve parallel values and scenarios.
- **Unknown / not located:** no value found in the reviewed sources. This is not permission to estimate.

Never turn a calculation into a source fact. Never promote a fan database value to official/client-verified status. For conflicting values, retain each source value and use parallel scenarios until evidence resolves the conflict.

## Platform roles

- **GitHub:** canonical structured datasets, schemas, validation, calculation code and technical indexes.
- **Dropbox Research Library:** permanent narrative documentation, source captures, evidence archive, migration and audit history.
- **Notion:** retired; preserved exports are historical evidence only.
- **Floot:** application and user-facing interface; consumes canonical structured records rather than becoming a separate source of truth.

## Filing rules

1. One canonical home per fact or entity; indexes link, they do not copy.
2. Separate raw source values, normalized values, calculations and recommendations.
3. Preserve source URL, source date/build, capture date and evidence class at field or record level.
4. Keep conflicts visible; do not silently select a preferred number.
5. Keep current, historical/superseded and future/unreleased content separate.
6. Record unknowns by specific field and reviewed source coverage; do not label an entire system missing because the app has not ingested it.
7. Update the narrowest affected canonical record after a patch, then update its index and impact record.
8. Keep the complete catalogue separate from a player's selected operating facilities.

## Project control

- [Foundation completion roadmap](../governance/aniimo-foundation-completion-roadmap.md) — scope, lifecycle, gates and patch maintenance.
- [Master research register](../governance/master-research-register.md) — research inventory and status.
- [Filing map](../governance/research-record-filing-map.md) — canonical placement of records.
- [Research protocol](../governance/master-research-documentation-knowledge-management-protocol.md) — evidence, capture and update rules.
- [Preserved detailed README snapshot](../governance/repository-status-and-navigation-snapshot-2026-12-04.md).

**Last reorganized:** 2026-12-04. This page is an index, not a completion claim.
