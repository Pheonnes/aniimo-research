# Facility Work Requirements

This reference keeps two separate layers of work requirements for every registered Homeland facility.

- **Facility staffing eligibility** is transcribed from `facility-specifications.json`: ability, minimum ability level when stated, and source references.
- **Formula-specific requirements** are transcribed from the canonical production graph: the ability and level required by each individual formula.

## Canonical lookup

- [Structured 29-facility work-requirements dataset](../../../data/homeland/facilities/facility-work-requirements.json)
- [JSON Schema](../../../schemas/homeland-facility-work-requirements.schema.json)
- [Facility specification source layer](../../../data/homeland/facilities/facility-specifications.json)
- [Canonical formula and dependency graph](../../../data/homeland/resources/canonical-items-and-dependency-edges.json)
- [Aniimo form × facility suitability index](aniimo-form-facility-work-suitability-index.md)
- [Aniimo form-level work suitability and levels](../../../data/homeland/work-abilities/aniimo-form-homeland-work-suitability.json)

## Interpretation rules

- Facility upgrade level and Aniimo work-ability level are different dimensions.
- A facility minimum level of `null` means the source did not state a minimum. It is not level zero and does not prove that every level qualifies.
- `unknown_or_formula_specific` is not an eligibility rule. Consult the individual formula requirements where present.
- Formula requirements must not be copied onto the facility as a universal staffing threshold.
- Artisanship remains the source-native ability label. It is not silently renamed Crafting.
- This dataset does not contain productivity multipliers, station speed effects, output changes by Aniimo level, or facility upgrade effects. Those require their own source-backed records.

## Coverage snapshot — 2026-12-04

- 29 of 29 registered facilities are represented.
- 26 facilities have a source-reported facility-level staffing requirement.
- 1 facility has a requirement recorded as unknown or formula-specific.
- 2 facilities are documented as having no worker requirement.
- 198 formula-specific requirement rows are linked from the production graph; 0 formula records have no explicit ability field in that graph.

These are structural coverage counts, not a claim that source facts are independently client-verified.
