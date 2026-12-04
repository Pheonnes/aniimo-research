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

The first automated run completed successfully: [workflow run 47252843292](https://github.com/Pheonnes/aniimo-research/actions/runs/47252843292).

- Trigger: configuration push.
- Result: success.
- Source checks: 2/2 succeeded.
- Initial baselines stored: official Aniimo news page and AniimoGuide Aniidex.
- Content changes detected: 0. This was the initial baseline, not a claim that the sources had no recent changes.
- Remaining secondary sources will be baselined through the 15-minute rotation.

The workflow is active on the repository's default branch with the 15-minute cron (`*/15 * * * *`). As of the 2026-12-03 operations audit, push-triggered execution is verified, but no scheduled-event run had yet appeared in the Actions history. See [15-minute monitoring status](../../docs/governance/15-minute-monitoring-status-2026-12-03.md). Scheduled execution remains subject to GitHub's queueing and service availability.
