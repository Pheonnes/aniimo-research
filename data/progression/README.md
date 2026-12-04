# Player Progression Data

This directory is for player-facing progression facts and structured rewards—not the research project's own completion status.

## Current records

- [Main Story quest rewards — 23 quests](main-story-quest-rewards-23-2026-12-03.json) — source-backed reward rows and aggregate totals.
- [Foundation progress register](foundation-progress-register.json) — **misfiled project-governance record** retained at its current path for compatibility. It tracks research-project completion, not player progression. Its canonical owner should be `data/governance/`; relocate only after updating all references and preserving history.

## What belongs here

- Player level and rank progression.
- Quest prerequisites, rewards and progression gates.
- Unlock requirements and player-facing progression dependencies.

## What does not belong here

- Research task completion, project milestones or filing status.
- Homeland RV production calculations (owned by `data/homeland/rv-progression/`).
- Patch history without a player-progression data relationship.

For narrative interpretation and progression routes, use [Progression Research](../../docs/progression/README.md).
