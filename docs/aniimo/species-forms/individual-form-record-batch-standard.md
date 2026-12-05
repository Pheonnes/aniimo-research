# Individual Form Record Batch Standard

**Parent:** Aniimo Encyclopedia → Species & Forms  
**Status:** ACTIVE DOCUMENTATION STANDARD  
**Reviewed:** 2026-12-04

## Purpose

This standard keeps the 18 historical detailed multi-form batch documents readable and structurally consistent without rewriting source observations or silently changing their evidence. New batches and any future replacement captures should use the full record layout below.

## Required row fields

Use this column order:

| Field | Meaning and rule |
| --- | --- |
| `#` | Row number within the batch; not a stable identity key |
| Census position | Position in the cited source census; preserve the source scope |
| Source entry label | Exact source-native number or label, including namespace/prefix and anomalies |
| Parent Aniimo | Parent/family display name exactly as captured |
| Exact form label | Exact source form label; do not normalize away source wording |
| Morphology type | Normalized category used for grouping; keep distinct from exact form label |
| Stage shown | Source-displayed stage only; use `NOT STATED` when the row does not show one |
| Element(s) | Source-displayed element set and order; use `NOT STATED` or `UNKNOWN` rather than infer |
| Source description / notes | Concise transcription/paraphrase of the source's form-specific description |
| Evidence | Direct URL to the exact source page supporting the row |

## Evidence and normalization rules

- The row identity is the parent Aniimo plus exact form label within its source namespace. The row number and census position are not stable IDs.
- Preserve source entry labels verbatim. A repeated number, Whisperwake prefix, or page-navigation anomaly is evidence metadata, not permission to merge records.
- Keep the exact form label separate from normalized morphology type. Similar labels such as Mountain and Mountain Woods must not be silently equated.
- Preserve dual-element order as displayed. Do not infer element inheritance from a Basic form or family.
- Use `NOT STATED` when the source page omits a value; use `UNKNOWN` when the value is not established after review. These are not interchangeable.
- Keep form description, habitat, acquisition, evolution route, form-change cost, stats, skills, traits and availability as separate linked facts where possible.
- Every evidence URL must occupy the Evidence column. Do not leave the Evidence column blank by shifting the URL into the description field.
- A Markdown table row must contain exactly the same number of cells as its header and separator rows. Validate cell counts before committing.
- Source transcription status does not imply publisher certification or current-client verification. Record source, retrieval date, build/version and evidence class separately where known.

## Legacy batch handling

Batches 01–04 use an earlier eight-column layout; batches 05–13 add the source-entry label; batches 14–18 use the full ten-column layout. This historical progression is retained to avoid destructive bulk rewriting. Where an older batch is next substantively revised, migrate it to the ten-column order above and preserve all existing values and evidence. Do not invent a census position or source entry label to fill a newly added column; use an explicit not-stated marker only if the source was checked and omitted it.

## Audit checklist

- [ ] Header, separator and every data row have equal cell counts.
- [ ] Each row has a non-empty parent name and exact form label.
- [ ] Stage and element values are source-backed or explicitly marked not stated/unknown.
- [ ] Evidence URL points to the individual source page, not only a general index, where available.
- [ ] Duplicate parent/form keys and source-label collisions are reviewed.
- [ ] Batch row totals and cumulative counts agree with the source-defined census scope.
- [ ] Any conflicts or tracker omissions remain explicit and unresolved until evidence resolves them.

## Relationship to canonical structured data

Batch documents are narrative evidence records. They are not a substitute for the normalized form catalogue or its schema. Promote structured values only with row-level provenance and retain the original source observation. See the [Aniimo Identity & Capability Data Model](../identity-domain-model.md), [form record schema](../form-record-schema.md), and [structured Aniimo data directory](../../../data/aniimo/README.md).
