# Aniimo 15-Minute Monitoring Status — checked 2026-12-04

**Status:** Workflow deployed and active; offset 15-minute schedule configured; scheduled execution not yet independently confirmed by the Actions run history.  
**Repository:** https://github.com/Pheonnes/aniimo-research  
**Workflow:** [Aniimo source watch](https://github.com/Pheonnes/aniimo-research/blob/main/.github/workflows/aniimo-source-watch.yml)  
**Workflow run history:** https://github.com/Pheonnes/aniimo-research/actions/workflows/aniimo-source-watch.yml

## Configuration verified

- Workflow file: `.github/workflows/aniimo-source-watch.yml`
- Current cron: `7,22,37,52 * * * *` (every 15 minutes, UTC; offset away from the start of the hour)
- The previous `*/15 * * * *` schedule was changed to the offset minute list to avoid the top-of-hour load window documented by GitHub and to refresh the cron registration on the default branch.
- Triggers: schedule, manual `workflow_dispatch`, and targeted pushes to the monitor workflow/script/source-list files on `main`
- Default branch: `main`; repository is public, enabled, and not archived
- GitHub workflow state: `active`
- Job: Ubuntu runner, Python 3.12, three-minute timeout
- Scope per run: official Aniimo news page plus one rotating secondary source
- Permissions: `contents: write` only, to persist monitor state and change events
- Dependencies: Python standard library only; no paid API, browser automation, or secrets

## Deployment and manual test history observed

- Initial push-triggered runs 1, 2, 3, 5 and 6 succeeded; run 4 failed during a non-fast-forward state push.
- The current workflow includes `git pull --rebase origin main` before pushing. Run 6 succeeded after this safeguard was introduced.
- Subsequent manual `workflow_dispatch` runs 7, 8 and 9 all completed successfully. Run 9's job inspection confirmed every step passed, including source checking and the state-commit step.
- A fresh Actions API query for `event=schedule` returned `total_count: 0` both before and immediately after the cron offset update. Manual runs prove the workflow job works; they do not prove the scheduler is dispatching it.
- The schedule update was committed to `main` in commit `22bfa090fdf7579585b79abd7c8b1aa488d5cd13`, and the workflow file was read back to verify the new cron.

## Source coverage baseline

The current `state.json` contains four successful baselines:
1. Official Aniimo news
2. AniimoGuide Aniidex
3. AniimoTools Homeland work abilities
4. AniimoVerse Aniilog

Three configured secondary sources have not yet appeared in the saved state:
- AniimoPlay Aniidex
- AniimoVerse Skills
- AniimoVerse Traits

No change-log file was present at the time of review, consistent with no page-text changes being detected by the successful runs examined. This is not evidence that the game or sources have had no changes outside the monitor's capture window.

## Monitoring design and limitations

- The monitor stores SHA-256 fingerprints of extracted visible page text, not full page archives.
- HTTP ETag and Last-Modified validators are used when provided by a source.
- New or changed pages create unreviewed evidence events; they are not automatically promoted into canonical game data.
- The script chooses the secondary source by the current 15-minute epoch slot. If GitHub skips or delays scheduled runs, source coverage can lag or skip expected wall-clock slots.
- GitHub documents that scheduled events can be delayed during high load and, in sufficiently high load, dropped. Scheduling is best-effort, not a real-time alert SLA.

## Operational follow-up

1. Check for a run with event `schedule` after the next offset quarter-hour boundaries (UTC minutes 7, 22, 37 and 52).
2. Confirm all seven configured sources have a baseline in `state.json`.
3. Investigate any further non-fast-forward failures; preserve the current rebase-before-push safeguard.
4. Review every `UNREVIEWED` change event against the source passage and independent evidence before updating canonical Aniimo data.
5. Keep the ChatGPT recurring research automation separate: its automation service does not support 15-minute recurrence. Its currently listed daily research and weekly infrastructure tasks are paused, so they are not a substitute for this GitHub monitor.

**Last checked:** 2026-12-04.  
**Verification classification:** Configuration, manual execution and state-commit path verified; scheduled cadence pending verification.
