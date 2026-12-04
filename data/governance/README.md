# Governance Data

Machine-readable project-level registries and research management data live here.

- [Database placement inventory](database-placement-inventory-2026-12-04.json) — exact current GitHub and Dropbox paths, owner, record type, recommended destination and disposition.

## Current ownership notes

- The project foundation progress register is currently stored at `data/progression/foundation-progress-register.json`, but its canonical owner is this governance domain. It is explicitly classified as misfiled in the catalogue and progression guide.
- Do not move it until every inbound Markdown link, registry entry, schema mapping, workflow/script reference and external consumer has been checked. The move must preserve Git history and update all paths in one controlled change.
- Keep gameplay mechanics out of this directory. Player quest/reward progression belongs in `data/progression/`; source-monitor configuration/state belongs in `data/research-monitor/`; canonical domain data belongs in its owning domain.

A `REVIEW_RELOCATE` disposition is a recommendation for controlled migration, not permission to move/delete. Update links and verify the replacement before changing paths.
