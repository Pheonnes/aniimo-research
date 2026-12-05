# Aniimo Form × Facility Work Suitability Index

This facility-centric index maps captured Aniimo work abilities and levels to all registered Homeland facility staffing requirements and formula-level requirements.

- [Structured facility suitability index](../../../data/homeland/facilities/aniimo-form-facility-work-suitability-index.json)
- [Source Aniimo work assignments](../../../data/homeland/work-abilities/aniimo-form-homeland-work-suitability.json)
- [Facility and formula requirements](../../../data/homeland/facilities/facility-work-requirements.json)
- [Calculated staffed work times by worker level](formula-staffed-work-times-by-aniimo-level.md)
- [Formula worker-level efficiency matrix](../../../data/homeland/facilities/formula-worker-level-efficiency-matrix.json)

## Coverage

- 225 forms: 207 with matched work profiles; 18 unmatched.
- 29 facility families and 29 staffing ability groups.
- 198 formula-specific requirements and 7150 form/formula suitability rows.

## Interpretation

Facility staffing requirements and recipe requirements are separate. A form may meet a facility's general staffing minimum but be below the level requested by a particular formula. Below-level forms remain visible; they are not automatically incapable. Where available, source efficiency matrices provide relative work rate and time compared with a worker matching the formula level.

This is an ability-only index. It does not apply family, personality, modules, environment, RV, facility upgrade, E-mode, power, storage or Hauling restrictions. Relative efficiency is not absolute time. No-match forms remain listed and are not classified as unsuitable. Artisanship remains the source-native label.


## Operational restrictions

The ability-only index does not apply family, personality, environment or Resource Detector restrictions. For the 14 Leisure formula variants where these are source-reported, use the [Leisure formula operational suitability crosswalk](leisure-formula-operational-suitability.md). Do not treat ability-level eligibility as complete operational eligibility.


## Personality modifier layer

Each of the 29 facility records now carries a `personality_efficiency` object. Nineteen facilities have a source-reported matching letter and +20% work-efficiency modifier; the remaining ten are marked `NO_BONUS_DOCUMENTED`. This does not make personality a work-eligibility gate and does not assert an individual form's personality. See the [facility personality mapping](facility-personality-efficiency-mapping.md) and [conditional adjusted work-time scenarios](formula-staffed-work-times-with-conditional-personality-bonus.md).
