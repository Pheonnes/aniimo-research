# Aniimo Research Operations

**Purpose:** turn detected source changes and research gaps into traceable, reviewable updates without allowing unverified findings to alter canonical game data.

## Current operating boundary

- GitHub is the canonical home for structured records, schemas, validation and research-operation metadata.
- Dropbox remains the revisioned evidence and long-form research archive.
- Notion is retired; do not create new research workflows or source-of-truth records there.
- The source monitor detects visible-page text changes. It does not identify semantic game changes, prove a mechanic changed, or reliably capture JavaScript-rendered content.
- No monitor event may be promoted automatically into canonical Aniimo data.

## Research intake pipeline

| Stage | What happens | Required output |
|---|---|---|
| 1. Detect | Scheduled monitor records a page-text fingerprint change | Append-only event in `data/research-monitor/change-log.jsonl` |
| 2. Triage | Researcher opens the source and identifies the exact changed passage | Event status and a linked research case |
| 3. Capture | Save dated evidence, source/build scope, relevant excerpt or screenshot, and source locator | Evidence record in Dropbox or a durable repository capture |
| 4. Reconcile | Compare the claim with the current canonical record and other relevant sources | Affected record IDs, comparison notes and conflicts |
| 5. Decide | Classify as no game-data change, confirmed change, unresolved conflict, duplicate, or insufficient evidence | Explicit disposition with rationale |
| 6. Propose | Prepare the smallest possible record change, retaining old value and evidence links | Reviewable change proposal |
| 7. Validate | Run schema, relationship, provenance and calculation checks affected by the change | Validation result and impacted dependency list |
| 8. Publish | Update canonical records only after review; retain history and update navigation if needed | Commit/PR and closed research case |

A page-text change is not itself a change proposal. The exact passage and game-data implication must first be established.

## Event status vocabulary

- `UNREVIEWED`: detected and awaiting triage.
- `IN_REVIEW`: source passage is being examined.
- `NEEDS_EVIDENCE`: passage identified, but evidence or scope is insufficient.
- `CONFLICTED`: credible sources disagree; preserve candidates and do not choose silently.
- `NO_GAME_DATA_CHANGE`: page changed, but no relevant game fact changed (layout, navigation, counters, advertising, editorial text, etc.).
- `CHANGE_CONFIRMED`: the underlying game-data change is supported, but canonical records have not yet been updated.
- `CANONICAL_RECORD_UPDATED`: the reviewed change has been applied and validated.
- `DUPLICATE`: the event is already represented by another reviewed event/case.

The current monitor writes new events as `UNREVIEWED`. Reviewers must not rewrite or delete historical event lines. Record review decisions in a linked case/audit record; a later automation may append a status-transition event, but must preserve the original detection.

## Research case minimum fields

Every nontrivial event or manually discovered research gap should have a case containing:

1. Stable case ID and status.
2. Trigger: monitor event ID, manual research question, patch/update, or audit finding.
3. Source URL, source name, source locator, capture date and game/build scope.
4. Exact changed passage or claim, separated from interpretation.
5. Existing canonical record path and stable record ID(s), if known.
6. Prior value, newly reported value, unit and conditions, where applicable.
7. Independent/primary corroboration and source limitations.
8. Conflict record or explicit statement that no conflict was found.
9. Proposed disposition and rationale.
10. Required schema, relationship, calculation and navigation checks.
11. Reviewer decision, date and resulting commit/PR, if published.

Use [the research case template](research-case-template.md). The template is a working document, not a canonical game-data record.

## Priority rules

- **P0 — Official patch/hotfix:** investigate first; identify affected domains and version/build boundary.
- **P1 — New or changed game entities/systems:** Aniimo/forms, skills, traits, facilities, work abilities, items, formulas, progression and unlocks.
- **P2 — Missing fields and cross-source reconciliation:** especially source coverage gaps and unresolved identities.
- **P3 — Editorial, navigation and low-impact corrections:** retain when useful, but do not displace game-data integrity work.

Priority indicates review order, not source reliability or factual confidence.

## Homeland review requirements

For Homeland cases, capture the affected facility family and the complete operational context. Do not flatten distinct measures into one timer or one suitability label.

- Facility identity, level, unlock condition, upgrade state, placement cap, power and environmental conditions.
- Aniimo exact form identity, work category, suitability/ability level and source-native assignment.
- Distinguish hauling, crafting/production, leisure and every other documented work category.
- Record what each work-ability level changes at each relevant station; do not assume level 2 is a universal multiplier over level 1.
- Separate workload, fixed processing duration, crop growth, watering effects, harvest timing, worker transfer/hauling, storage and operating waits.
- Preserve source-reported values and conditions separately from normalized values and calculated results.
- If the source does not state a value, leave it unknown; do not estimate it to fill a table.

## Current intake queue

The monitor's saved state currently contains baselines for all seven configured sources. The append-only change log contains one unreviewed event:

- Event: `4e5269a3346cc2cc7a28`
- Source: AniimoTools — Aniimo at Work
- Detected: 2026-12-04 16:29:40 UTC
- Status: `UNREVIEWED`
- Interpretation: page text changed; affected passage and game-data significance are not yet verified.

This event should be reviewed against the exact changed page passage and the canonical 585-row work-ability assignment catalogue. Do not infer that any assignment or work level changed from the page fingerprint alone.

## Acceptance criteria for a completed case

A case is complete only when its disposition is explicit, evidence is retained, affected records are identified (or explicitly none), conflicts are resolved or preserved as open, and all required validations have passed. A confirmed source change is not considered published until the canonical record and its lineage have been updated and read back.

## Human contribution

The highest-value contributions are:
- Exact in-game observations for a named facility, Aniimo form, station level or mechanic.
- Screenshots or source captures showing the full relevant labels, values and conditions.
- Patch notes or official announcements not yet in the monitored source list.
- Reproducing a disputed value under clearly stated conditions.
- Pointing out when a source page has changed layout rather than game data.

When providing an observation, include the game version/build if visible, exact Aniimo form, facility/station and level, operating conditions, and what was measured. Never spend time reformatting the repository; send the evidence and context.
