

## 2026-12-01 research addendum — currency taxonomy and current patch cautions

### Currency catalog schema correction

The September 19 currency guide is a useful broad index, but its terminology is not a current canonical taxonomy. For each token/resource record, maintain separate fields for:
- displayed in-game name and localization;
- classification (wallet currency, premium currency, stamina, training material, shop token, event token, recipe unlock, or resource);
- source activities and whether each is repeatable;
- daily/weekly/season cap and reset clock;
- shop sink, stock limit and exchange ratio;
- expiry/conversion behavior;
- whether acquisition is first-clear, recurring, account-wide or character-specific;
- latest verified version and evidence class.

Do not merge similarly named seasonal stamps. Season 1 Part I used Windborn Stamps; they converted at 1:2,000 Credits when Part II opened on 29 October. Part II uses Windchaser Stamps; the official 2 December Season 1 wrap-up states that any unused Windchaser Stamps will convert at 1:2,000 Credits by mail at the start of Season 2. These are two separate season-boundary conversions, not one continuous balance. Confirm the live Stamp Shop balance and final mail execution in-client.

### Primegy arithmetic and decision model

The September 19 community guide reports natural regeneration of 1 point per 6 minutes and a base cap of 300. If those values still apply, the arithmetic is:
- 10 Primegy/hour;
- 240 Primegy per 24 hours;
- 30 hours to refill from 0 to 300;
- at a full cap, 10 hours of regeneration are lost over each additional day spent capped (the first 10 hours fill the remaining 100 points; after reaching cap, later regeneration is wasted).

This is a model from dated guide values, not a live-client confirmation. The same guide reports the Monthly Pass doubles the cap, but this is paid-plan information and must not be assumed for a free account. Do not recommend buying paid currency or a pass; compare only the in-game opportunity costs when the user explicitly asks for spending analysis.

**Free-player efficiency rule:** avoid overflow when a useful, already-needed reward claim is available. Spend Primegy on the material bottleneck of the active team rather than indiscriminately claiming the most difficult activity. A high-tier reward is not efficient if it consumes stamina but does not advance the current build.

### Glimmer and Credits — dated guide values, not timeless prices

The September 19 guide lists examples including Aniipod Ultra 200 Glimmer, 60 Primegy for 50 Glimmer, Capafruit 1,000, Psyche Fruit 100 and 10 Sparkling Crystals for 15. It also reports Daily Activity 30 Glimmer/day, first Alpha 50, first Omega 100, Aniilog levels 100 and Core Course rewards. These values need a live shop and reward-screen recheck before being used in a current purchase plan.

The same guide reports Elective Courses at 6,000 Credits and Pathfinder first clears at 50,000 Credits. Treat both as guide snapshots pending per-activity verification. The Pathfinder first-clear credit value is independently repeated by its November 14 Pathfinder guide.

### Voxel Coin and new mode tokens

The existing research note records a combined weekly cap of 1,000 Voxel Coins from Catch Reporting and Star-Crossed Tea Party, based on the prior Notion audit. Keep this as a **source-limited cap claim**, not a universal Voxel Coin weekly ceiling. The official patch timeline includes a November 13 notice specifically titled “Voxel Coin cap”; inspect that notice and current in-client counters before adjusting the number or its covered activities.

The official November 25 development feedback reports weekly quests added to Aniimo Dash solo mode for a steady supply of Racing Coins in update 1.1.2. Add Racing Coins as a separate mode token with an Aniimo Dash source and its own shop/sink record; do not combine it with Credits, Voxel Coins or seasonal stamps.

### Time-sensitive event currencies and rewards

The official November 26 update notice describes Fantasy Tokens for Fantasy Resonance: one token is earned for the designated task in each round, and one token can be exchanged at the Event Vendor for an Offering Recipe from a past round. This is a limited event-token exchange, distinct from Dream Sparks and Recipe Notes used in Homeland recipe unlocks.

The December 10 Season 2 announcement previews new content. Do not record any unreleased Season 2 token, shop price or cap as current until the event is live and its UI/source data is checked.

### Sources rechecked 2026-12-01

- [Daily Aniimo — Currencies explained](https://dailyaniimo.com/guides/currencies), updated 2026-09-19; broad token taxonomy, Primegy arithmetic inputs and example Glimmer prices.
- [Daily Aniimo — Pathfinder Challenges](https://dailyaniimo.com/guides/pathfinder-challenges), updated 2026-11-14; 50,000 Credit first-clear reward and fixed/limited fragment route.
- [Official November 26 update notice](https://aniimo.com/newslist/detail/100312); Fantasy Token rules and current event window.
- [AniimoTools update timeline](https://aniimotools.dev/patch-notes/); November 13 Voxel Coin cap notice and November 25 development feedback summary of Racing Coins.

**Open verification:** inspect the full November 13 Voxel Coin cap notice; confirm current Primegy cap/regeneration, Glimmer shop prices and daily reward limits; identify exact current Part II stamp name and expiry; catalogue all activity tokens with their current sinks and reset clocks.


## 2026-12-03 correction — base catch-report Credit reward

The prior imported currency snapshot lists the ordinary catch-report reward as 1,200 Credits. This is outdated. Official Aniimo Team Dev Feedback dated 2026-11-25 states that the base report reward increases from 1,200 to **1,600 Credits** in version 1.1.2, delivered with the 2026-11-26 update. Retain 1,200 only as the historical pre-1.1.2 value. Do not infer changes to Wild Surge, Alpha, Perfect, Umbral or Prismana report tiers from this adjustment; those tiers require separate evidence.

**Currentness:** OFFICIALLY ANNOUNCED for the 1.1.2 patch value; confirm in the current client if calculating exact route yield. Source: [Official Aniimo Team Dev Feedback, 2026-11-25](https://steamcommunity.com/app/4126040/announcements/) (Q9).


## 2026-12-03 official season-end currency ruling

- **Windchaser Stamps:** unused balances convert to Credits at 1:2,000 at the start of Season 2; converted Credits are sent by in-game mail.
- **Stamp Shop:** closes when Season 1 ends. The Wisptis Scythe is removed at the same boundary; stock and purchase limits reset after the Season 2 update.
- **Voxel Coin:** the 13 November Known Issues & Fixes notice says the Voxel Coin cap issue was fixed. It does not publish the numeric cap or list the covered activities; keep the amount and scope unverified until the current client counter is checked.

Sources: [Official Season 1 Wrap-Up, 2 December 2026](https://steamcommunity.com/app/4126040/announcements/) and [Official Known Issues & Fixes, 13 November 2026](https://aniimo.com/newslist/detail/100275).
