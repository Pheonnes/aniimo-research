# Homeland Structured Data

Use [dataset-registry.json](dataset-registry.json) before opening individual data files. It defines canonical ownership, coverage, intended consumers and update rules.

## Data groups

- [External source crosswalks](external-sources/README.md) — supporting identity joins to outside catalogues; never replace canonical item or facility records.

- [Resources](resources/) — canonical item/formula dependency graph with item-level source lineage, plus source-native Farmland, Mine, Well and Woodland production catalogue.
- [Facilities](facilities/) — [29-facility specification dataset](facilities/facility-specifications.json), navigation registry, documentation coverage, cross-facility operating constraints and resource lifecycle models.
- [RV progression](rv-progression/) — RV1–22 upgrade costs and material requirements.
- [Work abilities](work-abilities/) — 585 consolidated assignments with stable IDs and exact source-row links to 13 category captures, plus the 261-profile Aniimo form identity crosswalk.
- [Worker suitability](worker-suitability/) — source-reported work-unit rates by recipe requirement and worker level, efficiency mechanics, personality modifiers, RV staffing crosswalks, calculated baselines and optional empirical test records. Workload-priced steps and fixed-timer recipes remain separate.

## Rules

- IDs are project-local stable join keys unless a record explicitly identifies a game-provided ID.
- Use IDs for joins; display names are labels, not keys.
- Null is not zero.
- Keep source facts, normalized identities and calculated recommendations distinct.
- Preserve source paths, snapshot/build and evidence class.
- Never treat a derived planner output as a source fact.
- Full catalogues and a user's active facility configuration are separate layers.

For record semantics and relationship contracts, see [Homeland Data Model](../../docs/homeland/data-model.md).
