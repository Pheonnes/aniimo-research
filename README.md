# Aniimo Research

Structured, source-aware research for Aniimo. The repository is organized so that a facility, recipe family, worker profile, or mechanic can be updated without rewriting an entire audit.

## Current checkpoint — 2026-12-02

- Foundation completion: **85%** (qualitative project-management estimate; not a measured fraction of all possible game data).
- Homeland facility audits: **29 of 29** focused facility records complete; this measures facility-family coverage only.
- Active milestone: [HPF-1 — Complete Homeland Production Intelligence Foundation](docs/homeland/foundations/hpf-1-production-intelligence-milestone.md).
- New source reconciliation: [HPF-1 Source Reconciliation & First Dependency Cluster](docs/homeland/foundations/hpf-1-source-reconciliation-first-dependency-cluster.md). Current source scopes include AniimoTools 468/23 production stations, Aniimo Camp 385/23 stations, Aniimo.gg 615 shown, AniimoPlay 262 derived recipe rows, Metabot 263 facility + 39 hand-crafting, and AniimoVerse 783/640. The counts are not directly comparable; the unique formula denominator remains unknown. The 262/263 AniimoPlay/Metabot facility-row difference is now localized to Captain Spud in Farmland; AniimoTools' 23-row Farmland list also excludes the two Harvest Moon crops.
- Last updated: **2026-12-02**.
- Remaining foundation work: full formula ingestion, canonical item catalogue, dependency graph, unlock/worker/environment crosswalk, complete-cycle timing, economics, hauling/storage, client validation, patch impact and cross-domain integration. HPF-1A is the current measurable submilestone; the 468/385 row gap remains unresolved pending station-level comparison.

## Research navigation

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
- [Complete facility index](docs/homeland/foundations/facility-index.md)
- [HPF-1 production intelligence milestone](docs/homeland/foundations/hpf-1-production-intelligence-milestone.md)
- [HPF-1A canonical recipe catalogue & dependency graph milestone](docs/homeland/foundations/hpf-1a-canonical-recipe-catalogue-dependency-graph-milestone.md)
- [HPF-1 source reconciliation and first dependency cluster](docs/homeland/foundations/hpf-1-source-reconciliation-first-dependency-cluster.md)
- [Recipe scope, raw-output economics and timing integration](docs/homeland/foundations/recipe-scope-production-economics-integration.md)
- [Recipe method normalization & dependency crosswalk](docs/homeland/recipes/recipe-method-normalization-dependency-crosswalk.md)
- [Facilities and focused audits](docs/homeland/facilities/README.md)
- [Aniimo encyclopedia foundation](docs/aniimo/README.md)
- [Aniimo roster census and dataset reconciliation](docs/aniimo/roster-census.md)
- [Recipe Notes and Dream Spark unlocks](docs/homeland/recipes/recipe-notes-dream-sparks.md)
- [26 November 2026 patch impact](docs/version-history/2026-11-26-patch-impact.md)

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

- [Current Dropbox Sync Index — 2026-12-02](https://www.dropbox.com/scl/fi/rbkzqg3jjmwq3g9yat3fp/Aniimo-Research-Current-Dropbox-Sync-Index-2026-12-02.paper?rlkey=ksihc78y592rz8j5x900jrscp&dl=0)
- Current Notion hub: https://app.notion.com/p/429201aef335816bb346c1404400f387

Substantive research changes must be mirrored across GitHub, Notion and Dropbox in the same work pass. If any store write fails, mark the record UNSYNCED and do not report it as synchronized.


## Farmland source correction — 2026-12-02

Current AniimoTools recipe page lists Farmland as 25 rows, not the older 23-row count: it includes Moondew Radish and Waxing Moon Pepper, excludes Captain Spud, and includes Magic Pumpkin and Memory Lanternfruit seasonal Formula rows. AniimoPlay also lists 25 without Captain Spud; Metabot lists 26 with Captain Spud. The 262/263 difference remains localized to Captain Spud. Aniimo Camp's current list includes Captain Spud and the two Harvest Moon crops; its exact row set remains to be fully transcribed.

