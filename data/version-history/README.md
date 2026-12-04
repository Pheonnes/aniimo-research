# Version History Data

This directory stores structured records describing dated game-version, patch and season changes and their impact.

## Current records

- [Season 1 closure impact](season-1-closure-impact-2026-12-03.json) — structured season transition scope, resolved rules, remaining open items and checklist status.

## Ownership rules

- Preserve effective dates and the version/build each value applies to.
- Keep historical values distinct from current canonical values.
- A change-impact record should link to the current domain record it affects; it should not become a competing current source of truth.
- Store long-form patch interpretation and evidence in `docs/version-history/`.

For the human-readable history, see [Version History Research](../../docs/version-history/README.md).
