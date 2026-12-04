# Aniimo Research Monitor

## Purpose

This is a low-cost, every-30-minute **change-detection** service for the Aniimo research project. It checks the official Aniimo news page every run and rotates through one secondary source per run. It does not claim that a changed page is a verified game fact.

## Schedule

- Scheduled every-30-minute at minute 17 UTC (rather than at the top of the hour, when GitHub reports higher scheduling load).
- Every run checks the official news page plus one rotating secondary source.
- Each secondary source is checked approximately once every six hours.
- A manual run is available through GitHub Actions → Aniimo source watch → Run workflow.

## What it does

1. Fetches the selected pages with a descriptive User-Agent and a 20-second timeout.
2. Uses ETag / Last-Modified validators when the source provides them.
3. Normalizes visible page text and compares a SHA-256 fingerprint with the last stored baseline.
4. Stores a first-seen baseline without creating a research finding.
5. Appends a change event to `change-log.jsonl` when visible page text changes.
6. Commits state only when a baseline or detected change actually changes; unchanged every-30-minute checks do not create commits.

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

The repository is private. GitHub-hosted runner usage therefore draws on the repository owner's included private-repository compute allowance; usage beyond that allowance may be billed. The job is intentionally short and uses only Python's standard library. Check the GitHub billing dashboard before expanding the schedule or adding heavier jobs.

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
- Remaining secondary sources will be baselined through the every-30-minute rotation.

The workflow is enabled on the repository's default branch. The every-30-minute cron is set for minute 17 UTC; scheduled execution reliability remains subject to GitHub's queueing and service availability.
