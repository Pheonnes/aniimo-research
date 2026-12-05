# Aniimo Identity & Capability Data Model

**Parent:** Aniimo Encyclopedia  
**Status:** Architecture baseline; canonical species master and complete relationship ingestion remain in progress  
**Last reviewed:** 2026-12-04

## Purpose

Define where identity, form, evolution, skill, trait and cross-domain capability facts belong. This document is the routing contract for Aniimo records; it is not a replacement catalogue and does not certify source values as correct.

## Core entities

| Entity | Meaning | Owns | Must not absorb |
|---|---|---|---|
| Source entry | One row or page identity in a named source and namespace | Source-native ID, exact source label, source URL, source order, capture metadata | Assumed universal species identity |
| Aniimo family | A lineage/grouping supported by explicit lineage evidence | Stable internal family ID, evidenced lineage membership | Every source entry sharing a display name by assumption |
| Form | A source-indexed or evidenced distinct morphology/configuration | Stable form ID, exact form label, parent family link when evidenced, form-specific attributes | Evolution stage unless source models it as a form |
| Evolution stage | A stage/node in a lineage | Stage label/code and directed evolution edges | A new family merely because its stage differs |
| Mutable state | A state that can change without a distinct indexed form | State type, conditions and observed effects | A permanent form record without source evidence |
| Skill definition | A reusable named ability definition | Stable skill ID, class, source description and mechanics fields | Learner lists or per-form ownership |
| Skill association | A relationship between a form and a skill | Form ID, skill ID, context/slot, source and version | A duplicate skill definition |
| Trait definition | A reusable passive/effect definition | Stable trait ID, exact effect and mechanics fields | Which Aniimo carries it |
| Trait association | A relationship between a form and a trait | Form ID, trait ID, source and version | A duplicate trait definition |
| Capability assignment | A form's work, Home, mobility or exploration capability | Form ID, capability ID/category, level and source | Homeland facility operating rules or generic combat skills |

## Relationship model

- A source entry may map to a family, form, both, or neither until reconciled.
- A family may contain multiple forms and multiple evolution-stage nodes; do not assume one-to-one relationships.
- A form belongs to at most one family in a given reconciled lineage model. Conflicting candidate parents remain in reconciliation records until resolved.
- A form may have many skill and trait associations; each association points to a reusable definition.
- Form-specific differences are explicit overrides/associations. Never infer inheritance from a family relationship.
- Homeland work abilities are linked by stable capability IDs and maintained in the Homeland workforce domain. Aniimo pages may link to them but must not duplicate their facility requirements or operating rules.

## Data ownership and source authority

| Information | Canonical destination | Supporting evidence |
|---|---|---|
| Source-native index rows and IDs | Source index capture / source-entry register | Original source page or captured export |
| Family identity and lineage | Species/family master and lineage graph (target structure) | Source-entry captures and reconciliation audits |
| Form identity and attributes | Form catalogue | Official Wiki and other source detail captures |
| Skill definitions | Skill definition catalogue | Source list/detail captures |
| Form-to-skill links | Skill association dataset | Form detail captures and reconciliation |
| Trait definitions | Trait definition catalogue | Source list/detail captures |
| Form-to-trait links | Trait association dataset | Form detail captures and reconciliation |
| Evolution prerequisites and routes | Evolution route / requirement datasets | Source-native route captures |
| Home/work/mobility capabilities | Owning cross-domain capability dataset | Form detail captures and capability source pages |
| Disagreements and count differences | Reconciliation audit | All compared source records |
| Calculated totals or derived classifications | Derived dataset with explicit inputs and method | Never treated as source evidence |

A source capture is evidence, not automatically canonical truth. A normalized record is a structured representation, not proof of independent verification. Keep source-specific values and namespaces intact where sources disagree.

## Identity and key rules

1. Preserve each source-native identifier with its source and namespace; a number alone is not a globally unique key.
2. Use stable internal IDs for normalized family, form, skill and trait entities. Do not regenerate IDs from mutable display labels.
3. Keep exact source labels alongside normalized display labels. Aliases belong in a separate alias mapping with provenance.
4. Resolve relationships by explicit source IDs or reviewed crosswalks. Exact-name matching may propose a link but must not silently establish identity where duplicates or ambiguity exist.
5. Do not use row order, count arithmetic or matching names alone as proof of identity.
6. Unknown, not stated, not applicable and unresolved are distinct states. Never convert unknown to zero or infer a missing value.
7. Retain out-of-scope records (for example forms outside the 225-row subset) in their source capture; do not force them into that subset.

## Evidence and verification vocabulary

- **Observed source transcription:** faithfully captured from a named source; not independently verified.
- **Observed official wiki:** captured from the Official Wiki; not equivalent to current-client verification.
- **Client verified:** directly checked in a named game build with reproducible context.
- **Cross-source agreement:** compared sources agree on the specified field; this does not establish which source is authoritative.
- **Disputed:** sources conflict; retain both values and the comparison.
- **Calculated:** derived from documented inputs and a reproducible method.
- **Unknown / not located:** no supported value is available in reviewed material.

Verification status applies to the claim/field being assessed, not automatically to every field in the record.

## Current structured assets

| Asset | Current role | Boundary |
|---|---|---|
| `multi-form-catalogue-225.json` | 225-row AniimoVerse source-defined form subset | Not the complete form universe; 36 element values are missing in source rows |
| `source-census-reconciliation-2026-12-03.json` | Cross-source count and index-scope audit | Counts are source-specific and unresolved |
| `official-wiki-index-entries-2026-12-03.json` | Source-native Official Wiki index capture | 130 rows include repeated numbers and names |
| `skill-definitions-355.json` | 355 source-list skill definitions | 273 descriptions truncated; learner names and detailed mechanics absent |
| `trait-definitions-72.json` | 72 source-list trait definitions | 56 descriptions truncated; per-trait shared/exclusive and learner assignments absent |
| `form-skill-trait-identity-crosswalk.json` | Derived relationship layer for 50 form-detail captures | 39 form links, 11 outside the 225 subset; links do not replace source captures |

## Known limitations — do not conceal

- The AniimoVerse, AniimoPlay and Official Wiki roster counts describe different scopes and are not reconciled into a single universal total.
- The 225-form catalogue is a source-defined subset, not the complete roster.
- The 124-entry numbered register and provisional family mappings are not yet a fully reconciled species master.
- The 355 skill and 72 trait catalogues are list transcriptions; truncated descriptions and missing association detail remain explicit gaps.
- The current form-skill-trait crosswalk uses exact normalized display-name matching for definition links. It is a relationship aid, not proof of source identity.
- Some Official Wiki form-detail captures exist only for a sample of entries; do not extrapolate their coverage to the full roster.

## Completion sequence

1. Complete the source-entry identity register with source namespace and stable source-native key.
2. Reconcile source entries to family and form IDs, recording ambiguous and unmatched rows.
3. Establish the family/lineage graph with explicit evidence for every edge.
4. Separate form-specific skill and trait associations from reusable definitions; audit the current crosswalk.
5. Link Home/work/mobility capabilities to their owning cross-domain catalogues.
6. Publish a single query/navigation index that routes users to the canonical record and its evidence.
7. Only then consider bulk relocation, merging or deprecation of overlapping documents.

## Maintenance contract

When adding or revising a record, update the owning dataset first, preserve source evidence, update its schema and catalogue metadata where needed, then update the relevant landing page. Do not copy full canonical tables into narrative pages. Every navigation link must resolve; every relationship must point to a stable ID; every derived result must name its inputs and method.
