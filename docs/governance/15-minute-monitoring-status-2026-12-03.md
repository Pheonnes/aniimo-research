# Aniimo 15-Minute Monitoring Status — checked 2026-12-04

**Status:** Scheduled execution VERIFIED. The Aniimo source-watch workflow has completed a genuine `schedule`-triggered run successfully. The workflow configuration is now aligned with the working My Hero Academia research monitor.  
**Repository:** https://github.com/Pheonnes/aniimo-research  
**Workflow:** [Aniimo source watch](https://github.com/Pheonnes/aniimo-research/blob/main/.github/workflows/aniimo-source-watch.yml)  
**Workflow run history:** https://github.com/Pheonnes/aniimo-research/actions/workflows/aniimo-source-watch.yml

## Scheduled execution verified

- First confirmed scheduled run: [Run #11](https://github.com/Pheonnes/aniimo-research/actions/runs/47267073801)
- Event: `schedule`
- Started: 2026-12-04 04:30:33 UTC
- Result: `completed / success`
- Workflow ID: `440385240`
- Job inspection confirmed all steps succeeded: runner setup, checkout, Python setup, official news plus rotating source check, monitor-state commit step, and job completion.
- This is the first direct proof that GitHub automatically dispatched the Aniimo workflow. It is not a manual `workflow_dispatch` or a push-triggered run.

## Reference workflow comparison and alignment

The user's My Hero Academia repository provided a working reference:
- Repository: https://github.com/Pheonnes/My-Hero-Academia-Research
- Workflow: `.github/workflows/research-source-watch.yml`
- Confirmed scheduled run: [MHA run #17](https://github.com/Pheonnes/My-Hero-Academia-Research/actions/runs/47266410676), event `schedule`, completed successfully at 2026-12-04 04:25:03 UTC.
- Its job steps all succeeded, including checking out latest `main`, running the monitor and the commit step.

Aniimo's workflow has now been aligned with the proven MHA configuration:
- Cron restored to `*/15 * * * *` (every 15 minutes, UTC).
- Explicit checkout of `main` with `fetch-depth: 0`.
- Serialized concurrency with `cancel-in-progress: false`.
- Python 3.12, Ubuntu runner, three-minute timeout.
- `contents: write` only.
- State commits retain the `git pull --rebase origin main` safeguard.
- No paid APIs or external monitoring service.

The alignment update was committed to `main` in commit `c1197d3737106eb6ae64fab073369f39c168ebe1` and read back from GitHub. The workflow remains active.

## Manual and push-triggered test history

- Manual runs 7, 8 and 9 completed successfully.
- Push-triggered runs 1, 2, 3, 5, 6 and 10 completed successfully.
- An earlier push-triggered run 4 failed from a non-fast-forward state push; the rebase-before-push safeguard was added and later tested successfully.
- Run 11 is the confirmed scheduled execution and completed successfully.
- [Run 12](https://github.com/Pheonnes/aniimo-research/actions/runs/47267292908) was triggered by the workflow-alignment push and completed successfully at 2026-12-04 04:32:18 UTC. It is a push event, not a scheduled run.

## Source coverage baseline

The latest saved `state.json` readback still contains four baselines:
1. Official Aniimo news
2. AniimoGuide Aniidex
3. AniimoTools Homeland work abilities
4. AniimoVerse Aniilog

Three configured secondary sources still need baselines:
- AniimoPlay Aniidex
- AniimoVerse Skills
- AniimoVerse Traits

The schedule is working, but the rotating monitor has not yet completed initial coverage of all seven sources. A successful schedule run does not by itself mean all seven are baselined.

## Monitoring design and limitations

- The monitor stores SHA-256 fingerprints of extracted visible page text, not full page archives.
- HTTP ETag and Last-Modified validators are used when provided by a source.
- New or changed pages create unreviewed evidence events; they are not automatically promoted into canonical game data.
- Each run checks official Aniimo news plus one rotating secondary source.
- GitHub scheduled workflows are best-effort and may be delayed; this is a 15-minute target cadence, not a real-time alert SLA.

## Operational follow-up

1. Continue checking scheduled run history for recurring `schedule` events and successful conclusions.
2. Confirm all seven configured sources have a baseline in `state.json`.
3. Review every unreviewed change event against its source passage and independent evidence before updating canonical Aniimo data.
4. Keep the ChatGPT recurring research automation separate; it is not the 15-minute scheduler.

**Last checked:** 2026-12-04.  
**Verification classification:** Workflow configuration, manual execution, push execution, and at least one automatic scheduled execution verified. Ongoing long-term cadence and complete seven-source baseline coverage remain under observation.
