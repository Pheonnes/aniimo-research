# Aniimo Research Monitor

## Purpose

A low-cost, every-15-minute change-detection service. It checks the official Aniimo news page every run and rotates through one secondary source per run. A page-text change is a research lead, not a verified game fact.

## Schedule and execution

- Scheduled target: every 15 minutes at :00, :15, :30 and :45 UTC.
- Each run checks the official news page plus one rotating secondary source.
- GitHub Actions workflow: [Aniimo source watch](../../.github/workflows/aniimo-source-watch.yml).
- Manual run: GitHub Actions → Aniimo source watch → Run workflow.
- Scheduled execution has been confirmed; recurring runs are best-effort and may be delayed.

## What it does

1. Fetches selected pages using a descriptive User-Agent and a 20-second timeout.
2. Uses ETag / Last-Modified validators when supplied.
3. Extracts visible HTML text and compares a SHA-256 fingerprint with the saved baseline.
4. Stores first-seen baselines without creating findings.
5. Appends detected text changes to `change-log.jsonl` with status `UNREVIEWED`.
6. Commits only when monitor state or the change log changes.

## What it does not do

- It does not detect semantic game changes or reliably parse JavaScript-rendered application content.
- It does not preserve full page archives or prove what passage changed.
- It does not automatically alter canonical Aniimo records, resolve conflicts or close research objectives.
- It does not use paid AI APIs, browser automation services or external secrets.

## Current operational state — 2026-12-04

- All **7 of 7** configured sources currently have saved baselines in `state.json`.
- The append-only change log contains **1** detected change event.
- The event is `4e5269a3346cc2cc7a28`, source AniimoTools — Aniimo at Work, detected at 2026-12-04 16:29:40 UTC, status `UNREVIEWED`.
- A linked review case is open: [CASE-2026-12-04-001](../../docs/research-operations/cases/CASE-2026-12-04-001.md).
- Baseline coverage does not mean each source is accurate, complete or authoritative.

## Review workflow

Use the [Research Operations guide](../../docs/research-operations/README.md) and [research case template](../../docs/research-operations/research-case-template.md).

For each event:
1. Open the source and identify the exact changed passage.
2. Capture dated evidence, source locator and build/version scope.
3. Determine whether the change affects game data or only page presentation.
4. Compare against canonical records and relevant independent sources.
5. Record conflicts and unresolved identities explicitly.
6. Update canonical records only after evidence review; run affected schema, relationship, provenance and calculation checks.
7. Preserve the original event line. Record decisions in a linked case/audit trail.

## Files

- `sources.json`: monitored source list, purpose and priority.
- `state.json`: latest successful content fingerprints and HTTP validators.
- `change-log.jsonl`: append-only detected-change queue.
- [Research Operations](../../docs/research-operations/README.md): triage, evidence, reconciliation and publication rules.
- Git history: state and event history.

## Security and cost

The monitor uses GitHub-hosted runners and Python's standard library. The workflow requests `contents: write` only to commit monitor state and events. Retrieved page content is not executed. The repository is public; no paid API or third-party monitoring service is required.
