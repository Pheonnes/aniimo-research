# Aniimo Research Foundation

A version-scoped, source-aware reference system for the currently playable game. Use the navigation pages to find canonical records; do not treat the research archive as a single document to read linearly.

## Start here
- **[Aniimo Foundation — Start Here](docs/foundations/00-start-here.md)** — 11-domain navigation, Homeland quick lookup, data model and evidence labels.
- [Foundation completion roadmap](docs/governance/aniimo-foundation-completion-roadmap.md) — scope, status lifecycle, acceptance gates and patch maintenance.
- [Master research register](docs/governance/master-research-register.md) — inventory and work status.
- [Research filing map](docs/governance/research-record-filing-map.md) — canonical filing locations.
- [Research and documentation protocol](docs/governance/master-research-documentation-knowledge-management-protocol.md) — source handling and change control.

## Primary reference areas
- [Structured data directory](data/README.md) — canonical data ownership by domain.
- [Schema catalogue](schemas/README.md) — schema locations and validation boundaries.
- [Aniimo Encyclopedia](docs/aniimo/README.md)
- [Combat](docs/combat/README.md)
- [Player progression](docs/progression/README.md)
- [Homeland](docs/homeland/README.md)
- [Items and economy](docs/items-economy/held-items/README.md)
- [Systems and weather](docs/systems/README.md)
- [Version history](docs/version-history/README.md)

## Homeland optimization references
- [Facility catalogue](docs/homeland/facilities/README.md)
- [System foundations](docs/homeland/foundations/README.md)
- [Recipe normalization and dependency crosswalk](docs/homeland/recipes/recipe-method-normalization-dependency-crosswalk.md)
- [Work-ability catalogue](docs/homeland/work-abilities/README.md)
- [RV1–22 upgrade-cost ladder](docs/homeland/rv-progression/rv-upgrade-cost-ladder-1-22-2026-12-03.md)
- [Calculated RV staffing baseline](docs/homeland/work-abilities/calculated-rv-staffing-baseline-2026-12-04.md)
- [Homeland data model and lookup guide](docs/homeland/data-model.md)
- [Database placement audit](docs/governance/database-placement-audit-2026-12-04.md) — exact ownership and recommended placement for all current GitHub and Dropbox files.
- [Database redesign execution report](docs/governance/database-redesign-execution-report-2026-12-04.md) — measured status, remaining work and Floot integration gaps.
- [Homeland structured dataset registry](data/homeland/dataset-registry.json)
- [Homeland production graph schema](schemas/homeland-production-graph.schema.json)

## Platform roles
- **GitHub** is canonical for structured datasets, schemas, validation, calculation code and technical indexes.
- **Dropbox Research Library** holds permanent narrative documentation, source captures, evidence archive and audit history.
- **Notion is retired** and is not an active research or synchronization target.
- **Floot** is the interactive application layer and should consume canonical records, not replace them.

## Operating rules
- One canonical record per fact; indexes link rather than duplicate.
- Keep source values, normalized values, calculations and recommendations distinct.
- Preserve provenance, version/build, evidence class and conflicts.
- Mark only genuinely unlocated fields as unknown; do not infer values.
- Keep the complete game catalogue separate from a player's selected operating facilities.

The previous detailed README was preserved at [repository status and navigation snapshot — 2026-12-04](docs/governance/repository-status-and-navigation-snapshot-2026-12-04.md).
