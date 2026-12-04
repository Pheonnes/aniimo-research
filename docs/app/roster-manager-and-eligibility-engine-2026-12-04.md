# Aniimo Roster Manager & Eligibility Engine

**Record:** APP-ANIIMO-ROSTER-2026-12-04  
**Status:** Implemented as a local-profile prototype; eligibility engine tests passing.  
**Build snapshot:** 2026-12-04

## User-facing files

- `app/roster.html` — add, edit, remove, import and export owned Aniimo instances.
- `app/optimizer.js` — conservative hard-constraint eligibility and distinct-worker assignment engine.
- `app/optimizer.test.js` — automated unit tests.
- `app/index.html` — dashboard entry point to the roster manager.

## Local roster record

Each entry stores:

- `id`: unique instance identifier, so duplicate forms remain separate Aniimo.
- `form`: exact in-game form name.
- `nickname`: optional instance label.
- `level`: current Aniimo level.
- `personality`: instance-specific personality; blank means unknown.
- `food`: `fed`, `empty`, or `unknown`.
- `owned`: whether the instance is currently owned/available.
- `abilities`: map of exact ability names to levels 1–4.
- `updated`: timestamp of last edit.

Browser storage key: `aniimo-optimizer-roster-v1`. Export creates a JSON backup; import replaces the local roster after confirmation. No roster data is sent to GitHub, Dropbox, or a server.

## Eligibility engine behavior

`findEligibleWorkers(roster, requirement, assignedIds)` filters for:
1. currently owned/available instances;
2. exact ability name (case-insensitive comparison);
3. ability level at or above the recipe/post requirement;
4. exclusion of any worker already assigned to a simultaneous post.

It reports personality match and food state as attributes, but deliberately does not calculate speed or a weighted score.

`findDistinctAssignments(roster, requirements)` searches for complete combinations with distinct worker IDs. A multi-ability Aniimo can satisfy alternative roles, but cannot fill two simultaneous roles in the same assignment.

## Important limits

- This is an eligibility/candidate engine, not yet a min-max ranking engine.
- Station-class work-rate tables must be normalized before speed scores can be calculated safely.
- Personality effects, food penalties, recipe step, Electric mode, supply, storage and hauling marginal value must be applied only where supported by the matching facility-class data.
- A candidate assignment is not `VERIFIED_FOR_BUILD`; only controlled in-game trials can establish that status.
- The user's roster is not inferred from the global Aniimo catalogue.

## Automated checks

GitHub Actions workflow: `.github/workflows/aniimo-app-tests.yml`.

Test coverage:
- ownership and ability-level filtering;
- personality match surfaced without a fabricated speed rank;
- already-assigned worker exclusion;
- no duplicate worker in simultaneous multi-role assignments;
- impossible role set returns no complete assignment.

Latest observed app test run: [Aniimo App Tests run #1](https://github.com/Pheonnes/aniimo-research/actions/runs/47300168839) — completed successfully.

## Next engineering gate

Normalize exact per-facility work-rate tables and recipe requirement steps into versioned JSON, then connect the eligibility engine to recipe selection. Do not introduce speed ranking until those inputs are traceable and tested.
