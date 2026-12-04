# Aniimo Research

## Governing core objective

Operate Aniimo as a controlled, continuously progressing research and knowledge-management project. Build one accurate, organized and maintainable foundation. Every finding must be sourced, classified, documented, filed in its correct subject/subsubject, linked to supporting evidence, audited and reflected in the roadmap. Do not treat collection as completion; unresolved matters stay explicit. After an objective passes its research and organizational completion gates, update the foundation, catalogues and progress register, then begin the next dependency-driven objective. Follow the [Master Research, Documentation & Knowledge Management Protocol](docs/governance/master-research-documentation-knowledge-management-protocol.md) as the binding project operating standard.

Structured, source-aware research for Aniimo. The repository is organized so that a facility, recipe family, worker profile, or mechanic can be updated without rewriting an entire audit.

## Current checkpoint — 2026-12-03

- [Main Story and progression gate reconciliation](docs/progression/main-story-and-progression-gate-reconciliation-2026-12-03.md) establishes the current official November 26 gates (Rainbow of the Ground at Lv.45/Wayfarer II; Whisperwake access after A New Journey at Lv.50/Wayfarer III), flags stale guide thresholds and records the Homeland unlock conflict without guessing.

- [Priority research sweep — 2026-12-03](docs/governance/priority-research-sweep-2026-12-03.md) records the current evidence boundary for post-November-26 Pathfinder levels, Safari requirements/compensation, Crescent Bay Legendary quest mapping, the 265-entry Aniidex count discrepancy, and the nine open Homeland crosswalks. The consolidated 585-row Homeland JSON's 222-pair metadata has since been audited and corrected: it was a stale partial-batch count, and the full recount confirms 261 unique profiles ([audit record](docs/homeland/work-abilities/profile-metadata-reconciliation-2026-12-03.md)).

## Weather-system research checkpoint — 2026-12-03

- Added a preliminary weather-system report and structured weather-linked spawn assignments. Secondary-source research supports region-local weather, 24-hour forecasts in four-hour blocks, Rainy / Thunderstorm / Snowy and a Whisperwake Tempest condition; exact Wind-versus-Storm terminology remains unresolved.
- Jabster Rainfall Form is listed at Wildwater Gorge under Rainy conditions by AniimoGuide and AniimoPlay. This supports a rain-linked spawn requirement; the separate Homeland Artisanship row remains distinct.
- Prismana Flow is modelled separately from ordinary weather. Snowfield roster discrepancy (six vs seven region-form assignments; five vs six distinct forms) and the complete Prismana roster remain open.
- No live-client verification is claimed. TinyFish browser automation is blocked until its negative wallet balance is replenished.
- Research: [Weather-system report](docs/systems/weather-system-and-weather-linked-forms-2026-12-03.md) · [Structured weather-linked spawn data](data/systems/weather/weather-linked-spawn-assignments-2026-12-03.json).

## Homeland work-ability catalogue checkpoint — 2026-12-03

- Captured all 13 AniimoVerse Homeland work-ability category pages and structured **585 species-form ability assignments** into 13 category JSON files plus one consolidated assignment catalogue. Deduplicating by species + form yields **261 unique form profiles** across 122 species names, exactly matching the AniimoVerse staffing guide's 261-profile headline. Aggregate level totals reconcile: Lv4 68, Lv3 265, Lv2 84, Lv1 168.
- Completed row-level AniimoTools crosswalks for Artisanship (38/38 shared assignments), Fire (21/21), Leisure (32/32) and Perfumery (2/2). AniimoVerse lists additional exact regional forms beyond the AniimoTools grouped roster in the first three categories.
- Nine category row-level crosswalks remain open: Dark, Earth, Grass, Hauling, Ice, Light, Lightning, Water and Wind.
- Species coverage audit: 122 distinct species across AniimoVerse categories versus 96 in the older AniimoGuide roster; 92 shared, 30 AniimoVerse-only and four AniimoGuide-only. This is an unresolved source-scope difference, not proof of new/deleted species.
- Artisanship and Ice were toggled with the unavailable-entry checkbox off and on; neither gained rows. Hauling was captured with the checkbox enabled at 108 rows, but a before/after toggle comparison remains open. Ten category filters remain untested. Jabster's Artisanship row visibly says “Rainfall Form” while its detail URL slug says “rainstorm-form”; the visible label is preserved.
- Worker suitability and staffing: **108 of 108 Hauling rows also carry a second ability, and no form has Hauling alone**, so every dedicated hauler is a producer removed from a station. All 11 Lv4 haulers are dual or triple ability. Per-station best picks, the efficiency/personality math and a per-RV slot budget are in [Worker suitability and production staffing by RV](docs/homeland/work-abilities/worker-suitability-and-production-staffing-2026-12-03.md); structured records are [worker suitability model](data/homeland/worker-suitability/worker-suitability-model-2026-12-03.json) and [RV staffing plan](data/homeland/worker-suitability/rv-production-staffing-plan-2026-12-03.json).
- Consolidated assignment data: [585-row catalogue](data/homeland/work-abilities/all-assignments-585-2026-12-03.json). Catalogue index: [Homeland work-abilities](docs/homeland/work-abilities/README.md). [13-category census and source reconciliation](docs/homeland/work-abilities/category-census-and-source-reconciliation-2026-12-03.md).


- **RV progression ladder structured — 2026-12-03.** All 22 RV levels now have a machine-readable record of Home Coin cost, wood and ore materials, timer, Habitability and title gates, placement/quest prerequisites and rewards: [RV upgrade cost ladder](docs/homeland/rv-progression/rv-upgrade-cost-ladder-1-22-2026-12-03.md) and [JSON](data/homeland/rv-progression/rv-upgrade-costs-1-22-2026-12-03.json). Derived totals reconcile: 161,042,140 Home Coins, 7,437,738 raw Wood Block and 5,549,550 raw Mineral Sand for RV 2–22. RV 21/22 plate counts remain disputed; RV 15 rewards conflict between the two databases.
- Overall Aniimo foundation completion: **not yet calibrated**. The former 85% figure is retained as a historical project checkpoint only; it is not a defensible whole-game completion percentage until the foundation inventory and exit criteria are defined. Homeland facility coverage and HPF milestone gates remain separate branch-level measures.
- Homeland facility audits: **29 of 29** focused facility records complete; this measures facility-family coverage only.
- Active milestone: [HPF-1 — Complete Homeland Production Intelligence Foundation](docs/homeland/foundations/hpf-1-production-intelligence-milestone.md).
- Active submilestone: [HPF-1A — Canonical Recipe Catalogue & Dependency Graph](docs/homeland/foundations/hpf-1a-canonical-recipe-catalogue-dependency-graph-milestone.md), with 0/7 full exit gates closed.
- New focused submilestone: [HPF-1B — Primary Resource Systems Catalogue & Yield Baselines](docs/homeland/foundations/hpf-1b-primary-resource-systems-catalogue-milestone.md). Its first four-system AniimoTools/Aniimo Camp capture is 76 vs 68 visible execution rows (Farmland 25/21, Woodland 17/17, Mine 14/14, Well 20/16); the bounded +8 difference is reconciled, but the global 468/385 difference remains open.
- Source-native manifests: [Farmland, Woodland, Mine and Well — 2026-12-02](docs/homeland/foundations/primary-resource-systems-source-native-manifests-2026-12-02.md).
- New source reconciliation: [HPF-1 Source Reconciliation & First Dependency Cluster](docs/homeland/foundations/hpf-1-source-reconciliation-first-dependency-cluster.md). Current source scopes include AniimoTools 468/23 production stations, Aniimo Camp 385/23 stations, Aniimo.gg 615 shown, AniimoPlay 262 derived recipe rows, Metabot 263 facility + 39 hand-crafting, and AniimoVerse 783/640. The 83-row Tools/Camp net difference is now localized 83/83 by station and row identity; this is not the same as full row ingestion. The unique canonical formula denominator remains unknown.
- Latest reconciliation checkpoint: [83/83 source-row difference localized — formal ingestion still 0/468 and 0/385](docs/homeland/foundations/source-row-gap-localization-and-ingestion-status-2026-12-02.md).
- Last updated: **2026-12-03**.
- Remaining foundation work: full formula ingestion, canonical item catalogue, dependency graph, unlock/worker/environment crosswalk, complete-cycle timing, economics, hauling/storage, client validation, patch impact and cross-domain integration.

## Foundation completion programme

- [Version-locked foundation completion roadmap](docs/governance/aniimo-foundation-completion-roadmap.md) — defines the current-playable-version target, eleven foundation exit gates, lifecycle states, patch regression loop and six programme phases.
- [Machine-readable foundation progress register](data/progression/foundation-progress-register.json) — active phase, per-foundation status, known gaps and dependency-ordered priority queue. Overall percentage remains uncalibrated until denominators are stable.

## Foundation navigation

- [01. Game & World](docs/foundations/01-game-world.md) — mapped; catalogues and records remain to be populated.
- [02. Aniimo Encyclopedia](docs/foundations/02-aniimo-encyclopedia.md) — existing roster and held-item records assigned; ANI-001 active. Detailed multi-form subset transcription: 225/225 rows across 74/74 species; full identity/ability catalogue remains open. Existing skill and trait list catalogues: [355 skill definitions](data/aniimo/skills/skill-definitions-355.json) and [72 trait definitions](data/aniimo/traits/trait-definitions-72.json); full detail and Aniimo/form association joins remain open.
- [03. Combat](docs/foundations/03-combat.md) — elemental matrix and team optimization assigned; skill detail coverage and skill-to-Aniimo association joins remain open. [Fresh AniimoVerse Skills/Traits/Aniilog counter checkpoint](docs/catalogues/aniimoverse-skills-traits-aniilog-catalogue-baseline-2026-12-03.md).
- [04. Player Progression](docs/foundations/04-player-progression.md) — progression route, Pathfinder and currency records assigned; threshold and quest graph work open.
- [05. Capture & Collection](docs/foundations/05-capture-collection.md) — foundation mapped; canonical catalogues not yet populated.
- [06. Homeland](docs/foundations/06-homeland.md) — existing HPF, facility, recipe, resource, RV and logistics records assigned; source ingestion and client validation remain open.
- [07. Items & Economy](docs/foundations/07-items-economy.md) — currency and held-item records assigned; unified item/vendor catalogue open.
- [08. Multiplayer & Social](docs/foundations/08-multiplayer-social.md) — foundation mapped; canonical catalogues not yet populated.
- [09. Activities & Endgame](docs/foundations/09-activities-endgame.md) — Pathfinder and season-transition records assigned; complete activity census open.
- [10. Narrative & Quests](docs/foundations/10-narrative-quests.md) — foundation mapped; quest and lore catalogues remain open.
- [11. Live Operations & Version History](docs/foundations/11-live-operations-version-history.md) — official patch, season and build records assigned; build 4047363 filed here.

## Governance and filing audit

- [Research Record Filing Map](docs/governance/research-record-filing-map.md) — GOV-001's initial inventory classified 131 tracked paths and checked 129 Markdown files with zero broken relative Markdown links. The expanded Master Research Register now expects 158 tracked files (156 Markdown); a fresh recursive GitHub tree audit remains pending. See the [2026-12-03 Platform Reconciliation Audit](docs/governance/platform-reconciliation-audit-2026-12-03.md).
- [GOV-001 Completion Record](docs/governance/gov-001-completion-record-2026-12-02.md) — filing audit closed; Notion remains unsynchronized due workspace block allowance.
- [Homeland RV Unverified & Disputed Findings](docs/homeland/rv-progression/unverified-disputed/README.md) — disputed RV costs are segregated from confirmed progression data.

## Research navigation

- [Aniimo Foundation Architecture & Research Filing Standard](docs/foundations/aniimo-foundation-architecture-and-filing-standard-2026-12-02.md) — defines the Foundation → Subpage → Catalogue → Subsubject → Evidence hierarchy, maps the 11 initial game foundations, and locates HPF-1A/1B and build 4047363 correctly.

- [Progression research index](docs/progression/README.md)
- [Stage-based progression and min-max route](docs/progression/stage-based-progression.md)
- [Pathfinder Challenges and reward optimization](docs/progression/pathfinder-challenges.md)
- [Currencies and resource economy](docs/progression/currency-economy.md)
- [Combat foundations and team optimization](docs/combat/combat-foundations-team-optimization.md)
- [Elemental matchup matrix — all 81 interactions](docs/combat/elemental-matchup-matrix.md)
- [Held Items, Contracts and investment](docs/aniimo/held-items-contracts-investment.md)
- [Complete Held Item catalogue — 28 equipment types](docs/aniimo/held-item-catalog.md)
- [Homeland — research index](docs/homeland/README.md)
- [Homeland foundations](docs/homeland/foundations/README.md)
- [Complete facility index](docs/homeland/facilities/README.md)
- [HPF-1 production intelligence milestone](docs/homeland/foundations/hpf-1-production-intelligence-milestone.md)
- [HPF-1A canonical recipe catalogue & dependency graph milestone](docs/homeland/foundations/hpf-1a-canonical-recipe-catalogue-dependency-graph-milestone.md)
- [HPF-1B primary resource systems catalogue & yield baselines](docs/homeland/foundations/hpf-1b-primary-resource-systems-catalogue-milestone.md)
- [Primary resource systems source-native manifests](docs/homeland/foundations/primary-resource-systems-source-native-manifests-2026-12-02.md)
- [Primary resource co-output classification correction — Woodland and Mine](docs/homeland/foundations/primary-resource-co-output-classification-correction-2026-12-02.md). Wood Block and Mineral Sand are co-outputs of the same resource batches, not separate timed jobs; calculations unchanged, graph semantics corrected.
- [Farmland cross-source scope reconciliation — 2026-12-02](docs/homeland/foundations/farmland-cross-source-scope-reconciliation-2026-12-02.md). Beskor's previously partial section is now captured across Level 5 and Level 8 (26 rows); Tools/Camp/Metabot counts are reconciled by page scope and seasonal status.
- [AniimoPlay primary-resource recipe index crosswalk — 2026-12-02](docs/homeland/foundations/primary-resource-aniimoplay-recipe-index-crosswalk-2026-12-02.md). Its recipe index supplies all seven Mine outputs and co-output quantities; separate Wood Block/Mineral Sand index rows are not extra timed jobs.
- [Farmland 30-versus-40-minute growth-time conflict — 2026-12-02](docs/homeland/foundations/farmland-30-vs-40-minute-growth-time-conflict-2026-12-02.md). Five affected formulas; AniimoTools reports 40 min, AniimoPlay/Aniiland report 30 min for the three Lv8 recipes, and Aniiland reports 30 min for the two Magical Night crops. Keep parallel scenarios pending client timing.
- [RV processing execution semantics & calculator scope audit — 2026-12-02](docs/homeland/foundations/rv-processing-execution-and-calculator-scope-audit-2026-12-02.md). Separates workload, staffed time and E-mode timers; reconciles the 264-row AniimoPlay index and 208/202/6 AniimoHomeland calculator scope.
- [Aniimax six unverified output-row register — 2026-12-02](docs/homeland/foundations/aniimax-six-unverified-output-row-register-2026-12-02.md). Names the six blocked rows across Nimbus Bed, Starfall Hammock and Floral Windmill; source fields retained as unverified.
- [HPF-1 source reconciliation and first dependency cluster](docs/homeland/foundations/hpf-1-source-reconciliation-first-dependency-cluster.md)
- [Recipe scope, raw-output economics and timing integration](docs/homeland/foundations/recipe-scope-production-economics-integration.md)
- [Recipe method normalization & dependency crosswalk](docs/homeland/recipes/recipe-method-normalization-dependency-crosswalk.md)
- [Homeland source-scope and build 4047363 attribution audit](docs/homeland/foundations/homeland-source-scope-and-build-4047363-attribution-audit-2026-12-02.md)
- [RV21/RV22 Microcrystalline Ore Plate cost conflict](docs/homeland/foundations/rv21-rv22-microcrystalline-ore-plate-cost-conflict-2026-12-02.md)
- [Facilities and focused audits](docs/homeland/facilities/README.md)
- [Aniimo encyclopedia foundation](docs/aniimo/README.md)
- [Aniimo roster census and dataset reconciliation](docs/aniimo/roster-census.md)
- [Recipe Notes and Dream Spark unlocks](docs/homeland/recipes/recipe-notes-dream-sparks.md)
- [26 November 2026 patch impact](docs/version-history/2026-11-26-patch-impact.md)
- [Season 1 → Season 2 transition and December 1 hotfix delta](docs/version-history/2026-12-02-season-transition-and-hotfix.md)

## Evidence and change-control policy

- Keep source facts separate from derived calculations and recommendations.
- Label evidence as official, client-observed, data-file-derived, community-reported, calculated, or unverified.
- Every time-sensitive record should carry a source date/build and last-checked date.
- Never turn a model estimate into a claim of in-client verification.
- Update the narrowest affected page; preserve prior states in Git history.
- Keep workload, growth, preparation, hauling, storage transfer and total cycle time separate.

## Repository conventions

Use one subject per file. Use index pages for navigation only; avoid copying large source tables into multiple locations. Facility source data belongs in facility pages; recipe rows belong in the recipe catalogue; cross-facility profitability belongs in economy/optimization pages.

## Research synchronization

- [15-minute Aniimo source monitor](data/research-monitor/README.md) — checks official announcements on each scheduled run, rotates through secondary sources, and records unreviewed change events without promoting them to verified facts.
- [Current Dropbox Sync Index — 2026-12-02](https://www.dropbox.com/scl/fi/rbkzqg3jjmwq3g9yat3fp/Aniimo-Research-Current-Dropbox-Sync-Index-2026-12-02.paper?rlkey=ksihc78y592rz8j5x900jrscp&dl=0)
## Platform authority

- **Dropbox `/Aniimo Research/Research Library`:** authoritative permanent Aniimo knowledge foundation, narrative documentation, source/evidence archive, migration records and audit history.
- **GitHub `Pheonnes/aniimo-research`:** structured datasets, schemas, validation rules, code, scripts, technical documentation and version-controlled history. It is not a competing narrative master.
- **Notion:** RETIRED. Do not access, search, update, synchronize or depend on Notion. Preserved Notion-derived Dropbox snapshots are historical evidence only.

Synchronize a substantive change only to the active destination(s) appropriate to that record. Dropbox remains authoritative for permanent narrative knowledge; GitHub remains authoritative for structured and technical artifacts. Verify every write by read-back and mark failures UNSYNCED.

## Farmland source correction — 2026-12-02

Current AniimoTools recipe page lists Farmland as 25 rows, not the older 23-row count. AniimoPlay also lists 25, Metabot 26, and the newly transcribed Aniimo Camp list 21. The AniimoTools/Camp set difference is explicit in the source-native manifest; the AniimoPlay/Metabot/Camp comparisons remain in progress. This correction supersedes older Farmland counts where applicable.


## Project governance

- [Master Research Protocol](docs/governance/master-research-documentation-knowledge-management-protocol.md) — authoritative research lifecycle, evidence classification, filing and platform rules.
- [Dropbox Master Research Governance Protocol](https://www.dropbox.com/scl/fi/ocx0yy1n3483y3flzka8j/Aniimo-Master-Research-Documentation-Knowledge-Management-Protocol-2026-12-03.paper?rlkey=ojghksg5xwo3eu5f4gvxmzn8h&dl=0) — canonical permanent narrative copy in the Aniimo Research Library.
- [Master Research Register](docs/governance/master-research-register.md) — active objective, controlled roadmap, statuses, blockers and completion gates.


## Season 1 closure impact audit — 2026-12-03

- [Official-notice impact audit](docs/version-history/season-1-closure-official-notice-impact-audit-2026-12-03.md) and [structured transition data](data/version-history/season-1-closure-impact-2026-12-03.json) map the 25 closure items, regional end times, Egg Heist rank settlement and carryover rules. The checklist remains open for canonical item joins and post-transition client verification.
