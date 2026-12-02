# Aniimo Foundation Architecture & Research Filing Standard

**Status:** Active organizational standard  
**Established:** 2026-12-02  
**Purpose:** Give every Aniimo fact, system, mechanic, catalogue, source record, calculation and version change one clear canonical home.

## 1. The hierarchy

All research must be organized in this order:

1. **Foundation** — a major domain of the game.
2. **Subpage** — a distinct system or subject area inside that foundation.
3. **Catalogue** — a structured collection of records belonging to that subpage.
4. **Subsubject** — a specific mechanic, field, rule, entity, interaction, dependency or question within a catalogue.
5. **Evidence record** — the source-specific observation or citation supporting a catalogue entry or subsubject.

Example:

`Homeland foundation → Production subpage → Recipe catalogue → Coconut Milk Lotion record → input/output, facility, unlock, method, workload and source evidence`

A subject may be cross-linked from multiple places, but it must have one canonical record. Do not duplicate the full authoritative record just to make it visible in another area.

## 2. Foundation map

The following is the initial top-level foundation taxonomy. These are domain containers, not claims that every subpage or catalogue is already complete.

| Foundation | Scope and initial subpages |
| --- | --- |
| 01. Game & World | Game structure; world map and regions; locations and landmarks; exploration; environment and world rules |
| 02. Aniimo Encyclopedia | Species and forms; roster and identity; attributes and types; abilities and traits; evolution/form changes; capture identity |
| 03. Combat | Battle rules; damage and elemental interactions; skills and status effects; team composition; enemies and bosses; combat modes |
| 04. Player Progression | Player/Safari progression; Wayfarer ranks; quests and unlocks; account progression; progression rewards and gates |
| 05. Capture & Collection | Capture mechanics; eggs and hatching; collection systems; rarity and acquisition; contracts and collection rewards |
| 06. Homeland | RV progression; facilities; production and recipes; primary resource gathering; workforce; power and environment; storage, hauling and logistics; Homeland economy |
| 07. Items & Economy | Item identity and aliases; currencies; materials and consumables; vendors and exchange; equipment and enhancement; costs and economic loops |
| 08. Multiplayer & Social | Co-op and parties; player interaction; shared-world systems; social features; multiplayer constraints |
| 09. Activities & Endgame | Seasonal activities; events; competitive modes; repeatable challenges; endgame reward loops |
| 10. Narrative & Quests | Main story; side quests; character/NPC records; quest chains; narrative collectibles and lore |
| 11. Live Operations & Version History | Official announcements; builds and patches; hotfixes; known issues; seasonal transitions; change impact and superseded facts |

**Coverage rule:** Add a new foundation only when a durable game domain does not fit the existing map. Do not create a new foundation for every audit, patch, source or milestone.

## 3. Required structure inside every foundation

Each foundation landing page must contain:

- Scope and exclusions.
- Subpage index.
- Catalogue index for each subpage.
- Subsubject index or taxonomy within each catalogue.
- Current research status and evidence quality.
- Open questions, conflicts and client-validation needs.
- Links to related foundations.
- Change history and last-reviewed date.

Each subpage must contain:

- Purpose and boundaries.
- One or more catalogues.
- A list of subsubjects and their canonical records.
- Sources and source scope.
- Dependencies and cross-links.
- Completion criteria.

Each catalogue must use a consistent record schema appropriate to its data type. At minimum, records should preserve:
- Canonical name and stable ID where available.
- Source-native name/ID and aliases.
- Foundation, subpage and catalogue placement.
- Exact source and URL, source date/build and retrieval date.
- Evidence class: official, client-observed, data-file-derived, community-reported, calculated or unverified.
- Current value, historical/superseded value and conflict status.
- Dependencies and related records.
- Verification state and outstanding questions.

Subsubjects are not miscellaneous notes. They should be named, searchable units such as a mechanic, rule, condition, stat, unlock gate, cost, timing, interaction or unresolved question.

## 4. Where existing HPF work belongs

HPF means **Homeland Production Foundation** and is a Homeland workstream, not a top-level Aniimo foundation.

Canonical placement:

- **Homeland foundation**
  - **Production & Recipes subpage**
    - Recipe catalogue
    - Production facility catalogue
    - Recipe method catalogue
    - Item input/output catalogue
    - Dependency graph catalogue
    - Subsubjects: recipe identity, facility assignment, unlocks, normal/electric method, workload, output quantity, environment/module/note gates.
  - **Primary Resource Systems subpage**
    - Farmland catalogue
    - Woodland catalogue
    - Mine catalogue
    - Well catalogue
    - Subsubjects: output identity, yield, co-output, gathering cycle, worker requirements, storage lifecycle and unlock gates.
  - **RV Progression subpage**
    - RV level catalogue
    - Upgrade-cost catalogue
    - Unlock catalogue
    - Subsubjects: per-level costs, material dependencies, conflicting source values and client confirmation.
  - **Workforce & Operations subpage**
    - Worker/ability catalogue
    - Personality modifier catalogue
    - Power and environment catalogue
    - Storage/hauling catalogue
    - Subsubjects: work rates, modifiers, electricity, climate, throughput and complete-cycle time.

HPF-1A maps primarily to **Production & Recipes → Recipe catalogue / Dependency graph catalogue**. HPF-1B maps primarily to **Primary Resource Systems → resource catalogues and yield baselines**. The HPF labels remain project milestones/work packages; they do not define the entire Homeland foundation.

## 5. Where build 4047363 belongs

Build **4047363** is a game-build identifier. It belongs under:

**Live Operations & Version History → Build and Patch Register → Build 4047363 change record.**

Its change record should list the affected foundation, subpage, catalogue and exact records. For example, the four Homeland facility-attribution corrections are version-history evidence that updates the relevant item/recipe records in Homeland. The build record itself is not a foundation and should not become a catch-all content catalogue.

Preserve previous values as superseded history. Do not infer a formula rebalance from a version stamp or page-record count without row-level evidence.

## 6. Filing and change-control rules

1. Identify the correct foundation before researching or writing.
2. Identify the exact subpage, catalogue and subsubject before creating a record.
3. Keep one canonical record per subject; cross-link instead of duplicating.
4. Separate source facts, calculations, interpretations and recommendations.
5. Preserve provenance, dates, build numbers, scope and confidence.
6. When sources disagree, record each value and its lineage; mark unresolved until evidence resolves it.
7. A patch updates the affected current record and creates/updates a version-history entry. Preserve the old value and its effective period.
8. Do not label a catalogue complete because its index page exists. Completion requires defined record-level acceptance criteria.
9. Report completion separately at foundation, subpage, catalogue and subsubject levels.
10. Never convert the completion of one branch (for example, 29/29 Homeland facility audits) into a percentage for the entire game.

## 7. Status and completion measurement

The former **85% overall foundation** figure is not a defensible overall-game completion metric because the complete foundation inventory and acceptance criteria had not yet been established. It is therefore **retired as an overall Aniimo foundation percentage**. Preserve it only as a historical project checkpoint.

Until each foundation has an agreed inventory and measurable exit criteria, report:
- foundations mapped;
- subpages defined;
- catalogues inventoried;
- records ingested;
- records verified;
- unresolved conflicts;
- client-validation gates closed.

Do not publish a new overall percentage until these denominators are defined and comparable. Homeland's 29/29 facility-audit coverage remains a valid narrow metric, but not a whole-game completion measure.

## 8. Initial implementation sequence

1. Establish all foundation landing pages and their subpage/catalogue indexes.
2. Refile existing Aniimo, Combat, Progression, Homeland and Version History research into this hierarchy without deleting source detail.
3. Build missing foundation areas from authoritative and traceable sources.
4. Create catalogue schemas and canonical IDs before bulk ingestion.
5. Add cross-foundation links for shared entities and mechanics.
6. Recalculate status only after scope and acceptance criteria are stable.

**This document defines the filing architecture. It does not claim that all listed pages, catalogues or records have already been populated or verified.**


## Canonical foundation landing pages

- [01. Game & World](01-game-world.md) — mapped; catalogues and records remain to be populated.
- [02. Aniimo Encyclopedia](02-aniimo-encyclopedia.md) — existing roster and held-item records assigned; full identity/ability catalogue open.
- [03. Combat](03-combat.md) — elemental matrix and team optimization assigned; formula and skill coverage open.
- [04. Player Progression](04-player-progression.md) — progression route, Pathfinder and currency records assigned; threshold and quest graph work open.
- [05. Capture & Collection](05-capture-collection.md) — foundation mapped; canonical catalogues not yet populated.
- [06. Homeland](06-homeland.md) — existing HPF, facility, recipe, resource, RV and logistics records assigned; source ingestion and client validation remain open.
- [07. Items & Economy](07-items-economy.md) — currency and held-item records assigned; unified item/vendor catalogue open.
- [08. Multiplayer & Social](08-multiplayer-social.md) — foundation mapped; canonical catalogues not yet populated.
- [09. Activities & Endgame](09-activities-endgame.md) — Pathfinder and season-transition records assigned; complete activity census open.
- [10. Narrative & Quests](10-narrative-quests.md) — foundation mapped; quest and lore catalogues remain open.
- [11. Live Operations & Version History](11-live-operations-version-history.md) — official patch, season and build records assigned; build 4047363 filed here.

These landing pages are navigation and classification layers. They do not claim that their catalogues are complete. Existing source records remain in their current detailed paths and are linked from the relevant foundation page; future restructuring must preserve source history and cross-links.
