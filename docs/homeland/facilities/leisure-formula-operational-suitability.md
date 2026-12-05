# Leisure Formula × Aniimo Operational Suitability

This lookup adds formula-level operational gates that the ability-only facility index does not apply. It evaluates every captured form against each of the 14 formula IDs with source-reported Leisure family restrictions.

- [Structured 225-form × 14-formula lookup](../../../data/homeland/facilities/leisure-formula-operational-suitability.json)
- [JSON Schema](../../../schemas/homeland-leisure-formula-operational-suitability.schema.json)
- [Source constraints](../../../data/homeland/facilities/facility-operating-constraints.json)
- [Form-level work abilities](../../../data/homeland/work-abilities/aniimo-form-homeland-work-suitability.json)
- [Formula staffed work-time model](formula-staffed-work-times-by-aniimo-level.md)

## Coverage

- 225 forms × 14 Leisure formula IDs = 3,150 form/formula rows.
- Each row carries the Leisure ability requirement and linked assignment IDs/levels, eligible family list, required matching personality, environmental gate and Resource Detector unlock where applicable.
- Family matching uses exact parent Aniimo name only. Aliases and fuzzy equivalence are not inferred.
- The form catalogue does not contain per-form personality, so personality remains unassessed.
- The 18 forms without a matched work profile remain unknown for Leisure ability; they are not treated as level zero or ineligible.

## Reading the result

Ability level, family eligibility, personality, environment and detector unlock are independent gates. A form may have sufficient Leisure level and still fail the family restriction. A form that matches the family may still lack a captured Leisure assignment. Do not treat a row as fully operationally eligible when any required gate is unknown or unmet.

NO_EXACT_NAME_MATCH means the source family list does not contain the exact parent Aniimo label; this is an exclusion under the captured source rule, not an alias-resolution result. NOT_ASSESSED means the form's actual personality cannot yet be joined. Environmental and detector requirements are copied from the source operating-constraints record and are not newly client-tested here.

This is a Leisure operational-gate integration, not a complete all-facility operational model. It does not add hauling capacity/time, facility placement, RV progression, stock limits, power-grid state, or actual per-form personality. Source work-profile identity status remains attached to each row.
