# Aniimo structured data

This directory contains canonical structured records for ANI-001. GitHub is the version-controlled source of truth for structured data; Dropbox holds narrative research, source evidence, revision history and audit records.

## Current catalogue

- [225-row multi-form source transcription](forms/multi-form-catalogue-225.json) — 225 unique parent/form records transcribed from the 18 GitHub detailed-form batches. Scope is 74 multi-form species only, not the complete 265/277 universe.
- [Form record schema](schemas/form-record.schema.json) — common form-record shape.

- [Form–skill–trait identity crosswalk](forms/form-skill-trait-identity-crosswalk.json) — links 50 Official Wiki detail records to 39 form IDs, 253 skill IDs and 50 trait IDs; 11 details remain outside the 225-form subset.

## Evidence and status

Every record retains its source URL, source batch, source blob SHA, raw Markdown row, evidence class and verification status. All 225 records are secondary-source transcriptions and remain NOT_INDEPENDENTLY_VERIFIED. The 36 rows whose source tables omit an element value keep `elements: null` and identify that gap; no value is inferred.

## Next ingestion gates

1. Reconcile all 225 forms against official Wiki IDs and the AniimoPlay 141 alternate-form list.
2. Add remaining full-roster records only after source-native identity mapping.
3. Populate form-level stats, skills, traits, habitat, acquisition and mobility as linked records; never inherit fields without evidence.
4. Build separate species/family, numbered-entry, skill-definition, learner-association and trait catalogues.

- [Official Wiki detail samples](forms/official-wiki-detail-samples-2026-12-03.json) — five form-context page records with six-stat blocks, skills, traits, mobility/Home abilities and Resonance Training. Four match records in the 225-row subset; Somniwing is outside that subset. See also the official detail schema.

- [355 skill definitions](skills/skill-definitions-355.json) — five source-list pages, unique skill names and reported learner counts; 273 descriptions are truncated excerpts.
- [72 trait definitions](traits/trait-definitions-72.json) — all listed trait names and reported user counts; 56 descriptions are truncated excerpts; 44 shared / 28 exclusive remains a source-level aggregate.
- [Skill source-record schema](schemas/skill-definition-source-record.schema.json) and [trait source-record schema](schemas/trait-definition-source-record.schema.json).

- [Official Wiki index rows](roster/official-wiki-index-entries-2026-12-03.json) — 130 rendered number/name rows with duplicate-number/name flags.
- [Source census reconciliation](roster/source-census-reconciliation-2026-12-03.json) — preserves the 130/120/91 Official Wiki index counts, AniimoPlay 265 vs 261 discrepancy, and AniimoVerse 124/277 plus four additional discovery matches.
- [Official Wiki index entry schema](schemas/official-wiki-index-entry.schema.json).

- [AniimoPlay live Aniidex browser audit](../../docs/aniimo/species-forms/aniimoplay-aniidex-live-browser-audit-2026-12-03.md) — 265 headline vs 261 tracker; only 126 grid rows rendered; four-entry hypothesis remains unresolved.

- [Official Wiki base-form details 001–010](forms/official-wiki-base-form-details-001-010.json) — ten direct page captures with stats, elements, role, raw habitat/Home Ability text, mobility, traits, skills and visible Resonance Training.
- [Official Wiki base-form detail schema](schemas/official-wiki-base-form-detail.schema.json).

- [Official Wiki vs AniimoVerse cross-source audit 001–010](forms/cross-source-audit-official-wiki-vs-aniimoverse-001-010.json) — ten-entry identity/stat/skill/trait cross-check; preserves the three Tornado source conflicts.

- [Official Wiki base-form details 011–020](forms/official-wiki-base-form-details-011-020.json) — direct captures for Iris through Hummin.
- [Cross-source audit 011–020](forms/cross-source-audit-official-wiki-vs-aniimoverse-011-020.json) — paired Official Wiki/AniimoVerse verification.

- [Official Wiki form details 021–030](forms/official-wiki-form-details-021-030.json) — entries 021–029 Basic Form and Somniwing 030 Prismana Form.
- [Cross-source audit 021–030](forms/cross-source-audit-official-wiki-vs-aniimoverse-021-030.json) — preserves Rock/Earth, Hexxin ATK and Verdant Beam conflicts.
- [Generalized Official Wiki form detail schema](schemas/official-wiki-form-detail.schema.json).

- [Official Wiki base-form details 031–040](forms/official-wiki-base-form-details-031-040.json) — direct records for Eko through Wisptis.
- [Cross-source audit 031–040](forms/cross-source-audit-official-wiki-vs-aniimoverse-031-040.json) — paired source check; preserves Arc Strike description conflict.

- [Paired source audit summary 001–040](forms/cross-source-audit-summary-001-040.json) — aggregate coverage, agreement rates and five unresolved source-conflict groups.

- [Official Wiki base-form details 041–050](forms/official-wiki-base-form-details-041-050.json) — direct records for Ignitis through Popota.
- [Cross-source audit 041–050](forms/cross-source-audit-official-wiki-vs-aniimoverse-041-050.json) — paired verification; preserves Blazen base-attack discrepancy.

- [Paired source audit summary 001–050](forms/cross-source-audit-summary-001-050.json) — aggregate coverage, 50 paired pages and six unresolved conflict groups.
