# Homeland Research

A question-first entry point for the Homeland knowledge base. This page is deliberately short: it routes you to the right catalogue or data record instead of repeating every research finding.

## Find an answer

| I need to know… | Go to |
|---|---|
| Which Aniimo forms can staff each facility or meet each formula work level? | [Aniimo form × facility suitability index](facilities/aniimo-form-facility-work-suitability-index.md) |
| Which exact Aniimo families can staff Leisure outputs, and what other gates apply? | [Leisure formula operational suitability](facilities/leisure-formula-operational-suitability.md) |
| Which facility personalities grant the work-efficiency bonus? | [Facility personality efficiency mapping](facilities/facility-personality-efficiency-mapping.md) |
| Which exact forms have captured Hauling levels? | [Form-level Hauling suitability](work-abilities/README.md) |
| Which facilities exist and where is their documentation? | [Facility catalogue](facilities/README.md) |
| What are a facility's RV unlock, levels, slots, power, storage and placement cap? | [Facility specifications](facilities/specifications.md) |
| What can a facility produce? | [Production catalogue index](catalogue-index.md) |
| What does a recipe consume, produce or depend on? | [Canonical production graph](data-model.md#canonical-production-graph) |
| Which Aniimo can tend crops, work Mine/Well or support Woodland and Hauling? | [Resource production × Aniimo suitability](resources/resource-production-form-worker-suitability.md) |
| How do resource production, growth and gathering work? | [Primary resource catalogue](resources/resource-production-catalogue.md) |
| What are the RV unlocks and upgrade material costs? | [RV progression](rv-progression/rv-upgrade-cost-ladder-1-22-2026-12-03.md) |
| Which Aniimo forms can staff a facility? | [Exact-form work-ability catalogue](work-abilities/README.md) |
| How do Homeland work-ability forms join to the Aniimo form catalogue? | [Aniimo form identity crosswalk](../../data/homeland/work-abilities/aniimo-form-identity-crosswalk.json) |
| What is the staffed work time for each formula at worker levels 1–4? | [Formula staffed work times](facilities/formula-staffed-work-times-by-aniimo-level.md) |
| How should staffing be calculated? | [RV staffing baseline](work-abilities/calculated-rv-staffing-baseline-2026-12-04.md) |
| How do production chains, storage and hauling interact? | [System foundations](foundations/system-foundations.md) and [economy/logistics](foundations/economy-logistics.md) |
| Which values are disputed or incomplete? | [Research audit index](foundations/README.md) |

## Canonical data

- [Homeland dataset registry](../../data/homeland/dataset-registry.json) — what each structured dataset owns and who consumes it.
- [Data model and lookup guide](data-model.md) — record types, relationships, null rules and application contracts.
- [Production graph JSON Schema](../../schemas/homeland-production-graph.schema.json) — structural contract for the normalized item/formula/edge graph.
- [Canonical item and dependency graph](../../data/homeland/resources/canonical-items-and-dependency-edges.json) — item identities, formula records and dependencies.
- [Resource production source catalogue](../../data/homeland/resources/resource-production-source-catalogue.json) — source-native crop, Mine, Well and Woodland rows.
- [Formula worker-level efficiency matrix](../../data/homeland/facilities/formula-worker-level-efficiency-matrix.json) — relative work-rate comparisons for each formula and worker level.
- [Facility work requirements](../../data/homeland/facilities/facility-work-requirements.json) — facility-level and formula-specific ability/level requirements.
- [Facility navigation registry](../../data/homeland/facilities/facility-navigation-registry.json) — facility IDs and canonical document paths.
- [RV upgrade-cost data](../../data/homeland/rv-progression/rv-upgrade-costs-1-22-2026-12-03.json).
- [Worker-suitability model](../../data/homeland/worker-suitability/worker-suitability-model-2026-12-03.json).

## Operating boundaries

- GitHub structured data is the canonical machine-readable layer.
- Markdown is for explanations, navigation, source audits and unresolved conflicts; it should not duplicate large data tables unnecessarily.
- Dropbox Research Library remains the narrative/evidence archive.
- Floot is a consumer of canonical data, not a second source of truth.
- Notion is retired.
- The full facility catalogue remains separate from the user's selected active operating facilities.

## Current production graph coverage

- **240** canonical item identities
- **59** source-native resource formula links
- **198** formula records in the normalized graph
- **327** consumed-input edges
- **198** primary-output edges
- **40** named downstream consumer links
- **29** facility families in the navigation registry

Counts are snapshot values, not proof that every field is complete or independently verified. See [data model](data-model.md) for exact count semantics and known boundaries.

## External references and comparisons
- [OPIEST calculator integration register](external-sources/opiest-calculator-integration-register-2026-12-04.md) — versioned external claims, facility/worker references, RV20 benchmark, v6.5 optimizer changes and reconciliation queue.

## Catalogue and research
- [All production catalogues, facility groups, progression and audits](catalogue-index.md)
- [Facility documentation index](facilities/README.md)
- [Work-ability index](work-abilities/README.md)
- [System foundations index](foundations/README.md)

Last reorganized: 2026-12-04.
