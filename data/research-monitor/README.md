# Aniimo Research Monitor

## Purpose

This is a low-cost, every-15-minute **change-detection** service for the Aniimo research project. It checks the official Aniimo news page every run and rotates through one secondary source per run. It does not claim that a changed page is a verified game fact.

## Schedule

- Scheduled every 15 minutes at :00, :15, :30 and :45 UTC.
- Every run checks the official news page plus one rotating secondary source.
- Secondary sources rotate once per 15-minute slot.
- A manual run is available through GitHub Actions → Aniimo source watch → Run workflow.

## What it does

1. Fetches the selected pages with a descriptive User-Agent and a 20-second timeout.
2. Uses ETag / Last-Modified validators when the source provides them.
3. Normalizes visible page text and compares a SHA-256 fingerprint with the last stored baseline.
4. Stores a first-seen baseline without creating a research finding.
5. Appends a change event to `change-log.jsonl` when visible page text changes.
6. Commits state only when a baseline or detected change actually changes; unchanged every-15-minute checks do not create commits.

## What it deliberately does not do

- It does not use a paid AI API, browser automation service, secret token or third-party action.
- It does not scrape behind logins, bypass access controls, or download full page archives.
- It does not automatically alter the Aniimo encyclopedia, progression values, skill data or other canonical game records.
- It does not treat page changes as evidence that a specific game mechanic changed.
- It does not automatically resolve contradictions or close research objectives.

## Review workflow

Change events are appended to `change-log.jsonl` with source URL, detection time, old/new fingerprints, page title and a short visible-text excerpt. Each event starts as `UNREVIEWED`.

A researcher must open the source, identify the actual changed passage, capture dated evidence, compare it with independent or primary evidence, assign the project's verification classification, and update the narrowest canonical record. Only then should the event be marked reviewed in a separate audit or follow-up commit.

## State and provenance

- `sources.json`: monitored source list and purpose.
- `state.json`: latest successful content fingerprints and HTTP validators.
- `change-log.jsonl`: append-only detected-change queue.
- Git history: baseline and change history.

The source list is derived from URLs already cited in the project's current GitHub research records. Source priority is an operational ordering, not a reliability endorsement.

## Cost and limits

The repository is public. The monitor uses standard GitHub-hosted runners and Python's standard library; no paid API or third-party automation service is required. GitHub may delay scheduled runs during periods of high platform load.

Scheduled GitHub Actions runs can be delayed or dropped during periods of high platform load. This is a monitor, not a real-time alerting guarantee.

## Security

The workflow requests only `contents: write` so it can commit monitor state and change events. No external secrets are required. The workflow does not execute content retrieved from monitored websites.

## Initial deployment verification

## Current operational verification — 2026-12-04

- Workflow: [Aniimo source watch](../../.github/workflows/aniimo-source-watch.yml), active with cron `*/15 * * * *`.
- First confirmed automatic scheduled run: [run #11](https://github.com/Pheonnes/aniimo-research/actions/runs/47267073801), event `schedule`, completed successfully at 2026-12-04 04:30:33 UTC. All job steps passed.
- The later workflow-alignment push run #12 also completed successfully; it is not counted as a scheduled run.
- Latest checked state contains four baselines: official news, AniimoGuide Aniidex, AniimoTools Homeland work abilities and AniimoVerse Aniilog.
- Three configured sources remain unbaselined: AniimoPlay Aniidex, AniimoVerse Skills and AniimoVerse Traits.
- Only one `schedule` event was visible in the latest run-history query. Automatic dispatch is proven; sustained recurring cadence is still under observation.
- No `change-log.jsonl` file exists yet. Do not interpret that alone as proof that no upstream changes occurred.

See [15-minute monitoring status](../../docs/governance/15-minute-monitoring-status-2026-12-03.md). GitHub scheduled execution is best-effort and may be delayed; the workflow is a 15-minute target monitor, not a real-time alert guarantee.
