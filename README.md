# Aniimo Research

Structured, source-aware research for Aniimo. The repository is organized so that a facility, recipe family, worker profile, or mechanic can be updated without rewriting an entire audit.

## Current checkpoint — 2026-12-02

- Foundation completion: **85%** (qualitative project-management estimate; current milestone reached after completion of the 29/29 focused Homeland facility audits and cross-store synchronization).
- Homeland facility audits: **29 of 29** focused facility records complete; no facility families remain unaudited in the current working index. This is a separate count from overall foundation completion.
- Complete facility navigation: [Homeland Facilities Index](docs/homeland/facilities/README.md) — all 29 facility families now have focused records, including the six consolidated production-facility records and all processing, item-production and auxiliary facilities.
- Active next milestone: [HPF-1 — Complete Homeland Production Intelligence Foundation](docs/homeland/foundations/hpf-1-production-intelligence-milestone.md) — row-level source reconciliation, canonical items, full formula ingestion, dependency graph, unlock/worker/environment crosswalk, complete-cycle timing, economics and client validation.
- Last updated: **2026-12-02**. Substantive revisions refresh the current document date while original source/creation dates remain in version history.
- Remaining foundation work: live-client validation of open source conflicts, exact timing/output measurements, full recipe-chain economics, hauling/storage throughput, patch impact review, and cross-domain integration with Aniimo roster, combat, progression and endgame optimization.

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
- [Recipe scope, raw-output economics and timing integration](docs/homeland/foundations/recipe-scope-production-economics-integration.md)
- [Recipe method normalization & dependency crosswalk](docs/homeland/recipes/recipe-method-normalization-dependency-crosswalk.md) — canonical item/formula/method model, 468-row source scope, 31 environment-affected rows, method deduplication rules and validation queue.
- [Facilities and focused audits](docs/homeland/facilities/README.md)
- [Aniimo encyclopedia foundation](docs/aniimo/README.md)
- [Aniimo roster census and dataset reconciliation](docs/aniimo/roster-census.md)
- [Recipe Notes and Dream Spark unlocks](docs/homeland/recipes/recipe-notes-dream-sparks.md) — seven Dream Spark exchange entries, quest/story gates and seven current seasonal Formula Notes with dependency chains.
- [26 November 2026 patch impact](docs/version-history/2026-11-26-patch-impact.md)

## Evidence and change-control policy

- Keep source facts separate from derived calculations and recommendations.
- Label evidence as official, client-observed, data-file-derived, community-reported, calculated, or unverified.
- Every time-sensitive record should carry a source date/build and last-checked date.
- Never turn a model estimate into a claim of in-client verification.
- Update the narrowest affected page; preserve the previous state in Git history and record material changes in a dated change log.
- Keep workload, growth, preparation, hauling, storage transfer and total cycle time as separate fields.

## Repository conventions

Use one subject per file. Use index pages for navigation only; avoid copying large source tables into multiple locations. Facility source data belongs in facility pages; recipe rows belong in the recipe catalog; cross-facility profitability belongs in economy/optimization pages. Combat team recommendations reference canonical Aniimo/form/skill records rather than duplicating full skill datasets.

## Research synchronization

- [Current Dropbox Sync Index — 2026-12-02](https://www.dropbox.com/scl/fi/rbkzqg3jjmwq3g9yat3fp/Aniimo-Research-Current-Dropbox-Sync-Index-2026-12-02.paper?rlkey=ksihc78y592rz8j5x900jrscp&dl=0) — active Dropbox mirror map and cross-store synchronization rule.
- Current Notion hub: https://app.notion.com/p/429201aef335816bb346c1404400f387

Substantive research changes must be mirrored across GitHub, Notion and Dropbox in the same work pass. If any store write fails, mark the record UNSYNCED and do not report the update as fully synchronized.
