# Aniimo Research Repository Architecture

## Purpose

This repository is the canonical, version-controlled home for normalized Aniimo research datasets, schemas, validation code, regression tests, and technical documentation.

## Source-of-truth boundaries

- **GitHub:** canonical structured datasets, schemas, validation scripts, tests, and change history.
- **Dropbox:** source captures, screenshots, evidence archives, research exports, and backups.
- **Notion:** human-readable project hub, research queue, decisions, and progress tracking.
- **ChatGPT and Python:** research assistance, extraction, reconciliation, calculations, and validation preparation.

Do not maintain competing canonical copies of normalized datasets in Dropbox or Notion. Link supporting evidence from the repository records where practical.

## Data quality rules

- Preserve source attribution and the date/version for every material claim.
- Distinguish verified facts from provisional values, conflicts, and unknowns.
- Never silently overwrite conflicting historical values; retain provenance and record the resolution.
- Validate required fields, identifiers, references, enumerations, and cross-dataset relationships.
- Add regression tests for known extraction and normalization defects.

## Research status vocabulary

Use only these status values: `NOT STARTED`, `IN PROGRESS`, `PARTIALLY VERIFIED`, `VERIFIED`, `CONFLICTING EVIDENCE`, and `BLOCKED`.

A record is `VERIFIED` only when its required fields are complete, sources are traceable, relevant independent checks are complete, conflicts and gaps are recorded, and applicable validation passes.

## Branch and review policy

Work on feature branches. Do not commit research changes directly to `main`. Changes should be reviewed and validated before a pull request is merged. Do not merge to `main` without explicit project-owner approval.

## Dataset scope

Keep base-form records distinct from regional, Prismana, combat, and other variant records. Catalogue counts from external sources are evidence to reconcile, not assumed ground truth. Every dataset must document its scope, schema, provenance, and known limitations.
