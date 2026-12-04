# Season 1 Closure — Official Notice Impact Audit — 2026-12-03

**Record:** ANI-F11-S1-CLOSE-AUDIT-2026-12-03  
**Version scope:** Season 1 / Version 1.1 Part 2; pre-transition baseline  
**Primary evidence:** Official Season 1 wrap-up notice, published 2026-12-03  
**Evidence class:** E1 — official primary notice for announced transition rules. No live-client post-transition verification is possible before the season changes.  
**Status:** PRE-TRANSITION AUDIT; 25 impact items mapped to official notice passages. Canonical item-level joins and player/client checks remain open.

## Executive findings

The official notice establishes the Europe server's Season 1 end at **2026-12-09 23:00 UTC**, Americas at 2026-12-09 19:00 UTC-4, and APAC at 2026-12-10 07:00 UTC+8. Season 2 begins after update maintenance on December 10. The settlement window for Operation: Egg Heist is 30 minutes earlier in each region.

The notice is sufficiently detailed to resolve several important transition rules, but not every conversion rate, affected item ID, mail-expiry category, or post-launch implementation detail. Preserve these as unknown rather than extrapolating.

## Resolved from official notice

| Area | Officially stated rule | Audit implication |
|---|---|---|
| Season Achievement | Page closes at season end; rewards for completed but unclaimed objectives are mailed | Do not assume incomplete objectives are compensated |
| Stamp Shop | Closes at season end; unused Windchaser Stamps convert at **1:2,000 into Credits** and are mailed | Conversion is known; rounding and exact delivery timing are not stated |
| Stamp Shop stock | Purchase stock/limits reset after the Season 2 update | Distinguish reset from season-end closure |
| Wisptis Scythe | Removed from Stamp Shop at season end; exclusive accessories return in stages | No guaranteed return date |
| Prismana Ekrim Egg | Temporarily unavailable after Season 1 | Temporary unavailability, not permanent deletion |
| Season-exclusive Prismana / Handbook Aniimo | Unavailable during Season 2; return in stages after Season 3 | Preserve seasonal acquisition state separately from roster existence |
| Irisalis | Walking with Irisalis and Gift of Blessings close; Vow of Reunion starts in S2; existing Irisalis Petals carry over | Irisalis remains obtainable through the new event route |
| Irisalis crafting/capture | Uncrafted Legendary Aniipod: Irisalis can still be crafted; unused Legendary Aniipod: Irisalis and Departure with the Wind remain usable; unlocked Rift still permits capture | Separate event closure from loss of the Legendary acquisition chain |
| Companion Handbook | Closes with season; qualifying unclaimed progress rewards are mailed; unactivated paid/gifted editions remain usable | Claim completed rewards; do not activate an unused edition merely to preserve it |
| Homeland seasonal production | Current grow/process cycles may finish; production then stops | Existing cycle can finish; future cycles cannot be assumed |
| Nighttime Gathering | Unsubmitted seasonal orders are removed; Contribution and unclaimed event rewards are mailed | Submit orders before closure; contribution/rewards have mail handling |
| Operation: Egg Heist | Rank settlement is 30 minutes before season end; ranks reset and map to new starting ranks | Capture final rank before settlement; see rank mapping below |
| Egg Heist rank mapping | Pro Egg Snatcher I–IV / Rising Egg Scout I–III / Rookie Egg Hunter I–III → Rookie Egg Hunter III; Expert Egg Raider I–V / Elite Egg Seeker I–IV → Rising Egg Scout III; Egg Emperor / Egg Heist Master I–V → Pro Egg Snatcher IV | Preserve the three official rank bands exactly |
| Collectibles | S1 exclusive collectibles stop dropping in regular gameplay; limited-time returns planned; permanent route planned for S3 | Current normal-drop routes expire; future event timing unspecified |
| Holo-Battle Interlink | Screen inaccessible after season end, reopens in S2; unclaimed prior-period rewards mailed | Mail protection applies |
| Holo-Battle Sim | Screen inaccessible after season end, reopens in S2; unclaimed rewards **no longer available** | Claim before close; unlike Interlink, no mail recovery stated |
| Elite Training / exploration | Prismatic Energy, spawned uncaught Prismana, Breezy/Whisperwake Elite Training progress and unlocked Journey Journal entries carry over | These are explicitly persistent; do not reset them in a transition model |
| Sparkelf collaboration | Event ends; holders of Flame Cookie Formula retain cookie purchase/turn-in route; Sparkelf Prismana may be obtained through RV dispatches | Formula ownership is the post-event gate for Basic Sparkelf route |
| Sparkelf exclusives | Official notice says no current plan to return named accessory, furniture, profile card, avatar and avatar frame rewards | Record as “no plans to return” not an immutable forever guarantee |

## Operation: Egg Heist rank settlement table

| Season 1 final rank | Season 2 starting rank |
|---|---|
| Pro Egg Snatcher I–IV | Rookie Egg Hunter III |
| Rising Egg Scout I–III | Rookie Egg Hunter III |
| Rookie Egg Hunter I–III | Rookie Egg Hunter III |
| Expert Egg Raider I–V | Rising Egg Scout III |
| Elite Egg Seeker I–IV | Rising Egg Scout III |
| Egg Emperor | Pro Egg Snatcher IV |
| Egg Heist Master I–V | Pro Egg Snatcher IV |

**Settlement times:** Europe 2026-12-09 22:30 UTC; Americas 2026-12-09 18:30 UTC-4; APAC 2026-12-10 06:30 UTC+8. The mode temporarily closes at those times.

## Remaining unknowns and evidence requirements

1. **Homeland conversions:** the notice identifies Wonder Sugar Crystals, Magic Pumpkin Seeds, Memory Lanternfruit Seeds and Weird Jelly Beans, but does not publish the exact conversion rates or destination-item quantities in the accessible text. Capture inventory before/after transition or an official detailed conversion table.
2. **Season Achievement:** exact list of completed-but-unclaimed reward cases and mail expiry/claim behavior need client evidence.
3. **Season 1 mail:** only “some” mail expires. The affected mail categories and timestamps are not enumerated; do not tell players all mail expires.
4. **Season 1 collectible pool:** exact collectible IDs and each regular drop source need joining to the Egg Heist catalogue.
5. **Season-exclusive Aniimo:** affected form/species IDs need joining against the canonical Aniimo roster; the official notice defines classes, not the complete list.
6. **Egg/item pools:** the notice says carried-over eggs and boxes do not include season exclusives. Exact pool membership must be sourced from item-level drop tables.
7. **Production/orders:** affected Homeland product and order IDs, plus the exact cycle cutoff behavior, require source/client records.
8. **Sparkelf:** exact formula item ID, vendor, dispatch probability and named non-return reward IDs require item/event joins.
9. **Post-transition verification:** after each regional update, record actual server accessibility, build/version, observed inventory conversion, mail delivery, mode closure and persistent progress. An announcement is not proof of implementation.

## 25-item checklist reconciliation

All 25 checklist IDs remain OPEN for canonical-record mapping and/or live-client verification. This audit resolves official notice wording for the following groups without closing the checklist tasks: S1-01–S1-10, S1-12–S1-13, S1-15–S1-25. S1-11 and S1-14 remain especially dependent on Homeland item-level conversion and exchange records. “Resolved from official notice” means the rule is stated by the publisher; it does not mean the underlying canonical dataset or live client has been updated.

## Sources

- Official Season 1 wrap-up notice (2026-12-03): https://www.aniimo.com/newslist/detail/100359
- Season 1 → Season 2 impact checklist: [season-1-closure-impact-checklist-2026-12-03.md](season-1-closure-impact-checklist-2026-12-03.md)
- Live Operations record: [2026-12-01 hotfix and 2026-12-03 wrap-up](2026-12-01-hotfix-and-2026-12-03-season-wrap-up.md)

**Last checked:** 2026-12-03.  
**Verification boundary:** Official announcement transcription and structured interpretation only; no post-season live-client observation.
