# Recipe Note & Seasonal Formula Unlock Catalogue

Last updated: 2026-12-02
Evidence cutoff: 2026-12-02
Status: source-reconciled catalogue; unlock mappings and client permanence remain partially unverified.

## 1. Unlock model

A Recipe Note or Formula Note is an unlock item, not a recurring production ingredient. Keep one-time acquisition cost separate from per-batch ingredient cost. The acquisition channel varies:
- Dream Spark Exchange purchase.
- Quest/story reward.
- Seasonal event shop purchase using event currency.
- Other source, if directly verified.

Facility level, RV level, seasonal window and note ownership are independent gates. A formula can appear in the recipe index at T1 while remaining unavailable until its note is obtained. Never infer note acquisition from facility tier alone.

## 2. Dream Spark Exchange note snapshot

The captured Dream Spark Exchange catalogue lists seven recipe/formula-note entries at 1 Dream Spark each, one per item in that snapshot.

| Exchange note | Cost | Recipe mapping in current evidence | Confidence / open point |
| --- | ---: | --- | --- |
| Recipe Note: Rose Griddle Cakes | 1 Dream Spark | Rose Shortbread (AniimoTools label) | Name mismatch; verify exact client note/output |
| Recipe Note: Potato Kvass | 1 Dream Spark | Potato Kvass | Recipe table confirms note gate |
| Recipe Note: Ginseng Porridge | 1 Dream Spark | Ginseng Porridge | Recipe table confirms note gate |
| Recipe Note: Strawberry Candy | 1 Dream Spark | Strawberry Candy | Recipe table confirms note gate |
| Recipe Note: Flowers in a Bottle | 1 Dream Spark | Flowers in a Bottle | Facility recipe exists; verify exact mapping and current note stock |
| Recipe Note: Lotion | 1 Dream Spark | Lotion | Verify exact facility/output mapping |
| Formula Notes: Orange Flower Rice Drink | 1 Dream Spark | Orange Flower Rice Drink | Recipe table/season source mapping needs client confirmation |

This is a source snapshot, not proof of current shop rotation or availability. Do not assign one Spark to every note globally; only the seven listed entries have this exchange price in the cited snapshot.

## 3. Quest/story reward note gates

| Note / formula note | Unlock | Acquisition | Status |
| --- | --- | --- | --- |
| Recipe Note: Moondew Radish | Moondew Radish crop formula | Harvest Under the Moon quest | Community item-source listing; Harvest Moon season has ended |
| Recipe Note: Waxing Moon Pepper | Waxing Moon Pepper crop formula | Harvest Under the Moon quest | Community item-source listing; Harvest Moon season has ended |
| Formula Notes · Magic Pumpkin | Magic Pumpkin crop formula | The Pumpkin God's Journey | Seasonal crop gate; current season ends Dec 9 |
| Formula Notes - Remembrance Lampfruit | Memory Lanternfruit crop formula | The Pumpkin God's Journey | Source calls item Remembrance Lampfruit; recipe index calls output Memory Lanternfruit; preserve alias pending client confirmation |

The two Harvest Moon crop formulas and their downstream dishes are marked ended 28 October 2026 in the current recipe index. Keep them archived rather than active-production recommendations unless a future rerun is confirmed.

## 4. Magical Wonder Night — active seasonal formula notes

The current seasonal shop lists seven purchasable Formula Notes. Six cost 80 Weird Jelly Beans each; Glowfruit Lantern Set costs 120. Total for all seven = 600 Weird Jelly Beans.

| Formula Note | Unlocks | Facility | Event currency cost |
| --- | --- | --- | ---: |
| Honey-Glazed Pumpkin Cup | Honey-Glazed Pumpkin Cup | Blazing Stove Lv2 | 80 |
| Magic Pumpkin Lantern | Magic Pumpkin Lantern | Crafting Table Lv4 | 80 |
| Memory Lantern | Memory Lantern | Crafting Table Lv4 | 80 |
| Glowfruit Lantern Set | Glowfruit Lantern Set | Crafting Table | 120 |
| Magic Pumpkin Cake | Magic Pumpkin Cake | Blazing Stove Lv2 | 80 |
| Gleam Fruit Nectar | Gleam Fruit Nectar | Bouncy Brew Keg Lv2 | 80 |
| Lantern Pumpkin Soup | Golden Lantern Pumpkin Soup | Simmering Pot Lv3 | 80 |

Two additional event products are identified as starter formulas rather than part of the seven-note purchase list:
- Sea Salt Roasted Pumpkin — Claw Game Cooker Lv4; Magic Pumpkin ×8 + Sea Salt ×23.
- Candied Lanternfruit — Pickling Jar Lv2; Memory Lanternfruit ×8 + Rock Candy ×1.

Season dates: Magical Wonder Night began 29 October 2026 and runs through 9 December 2026 (some regional schedule references express the cutoff as 10 December 09:00 KST). Phase 3 / Pumpkin God's Thank-You Gift begins 3 December 2026 at 15:00 KST (06:00 UTC), which is 2 December at 23:00 in Phoenix (MST, UTC−7). The season ends 9 December 23:59 UTC / 10 December 09:00 KST. The game UI uses UTC+8, one hour earlier than KST. Verify the server-local cutoff before planning the final submission window.

## 5. Seasonal production dependency map

### Magic Pumpkin branch
- Magic Pumpkin ×8 → Magic Pumpkin Lantern (Crafting Table; Formula Note).
- Magic Pumpkin ×8 + Milled Rice ×1 → Magic Pumpkin Cake (Blazing Stove; Formula Note).
- Magic Pumpkin ×8 + Sea Salt ×23 → Sea Salt Roasted Pumpkin (Claw Game Cooker; starter formula).
- Magic Pumpkin ×8 + Memory Lanternfruit ×8 + Plain Fresh Water ×8 → Golden Lantern Pumpkin Soup (Simmering Pot; Formula Note).

### Memory Lanternfruit branch
- Memory Lanternfruit ×8 + Cotton Thread ×1 → Memory Lantern (Crafting Table; Formula Note).
- Memory Lanternfruit ×8 + Plain Fresh Water ×8 → Gleam Fruit Nectar (Bouncy Brew Keg; Formula Note).
- Memory Lanternfruit ×8 + Rock Candy ×1 → Candied Lanternfruit (Pickling Jar; starter formula).

### Combined event outputs
- Memory Lantern + Magic Pumpkin Lantern → Glowfruit Lantern Set (Crafting Table; Formula Note).
- Sea Salt Roasted Pumpkin + Candied Lanternfruit → Honey-Glazed Pumpkin Cup (Blazing Stove; Formula Note).

All seasonal outputs above are time-gated. The seven note purchases unlock production but do not themselves supply crop inputs, processed intermediates or event currency for seeds.

## 6. Seasonal order and currency implications

The current event source lists nine season-order dishes; two orders are offered per day. Rewards vary by dish: 300 or 500 Weird Jelly Beans plus Home Coins, Credits and Windborn Stamps. Do not model each order as a guaranteed 500-bean reward.

The seven Formula Notes cost 600 Weird Jelly Beans total. Seeds cost 4 Weird Jelly Beans each and yield eight crops per seed in the source tables. Budget notes before optional furniture if the goal is to unlock all seven event formulas. The two starter formulas are useful because they can supply season orders without buying a note, but their processing inputs still have opportunity costs.

The event currency and Whimsy Point tracks are distinct:
- Weird Jelly Beans buy seeds, notes and shop items.
- Whimsy Points are earned by collecting/producing seasonal goods and buying/placing eligible seasonal items.
- Dream Sparks are separate account progression currency; do not conflate them with Weird Jelly Beans.

## 7. Timing and source conflict log

| Item | Source A | Source B | Working treatment |
| --- | --- | --- | --- |
| Magical crop cycle | AniimoTools and Daily Aniimo: about 40 min | MOANIIMO: 30 min | Use 40 min provisionally; timed in-client test required |
| Event end | AniimoVerse: Dec 9 23:59 UTC | MOANIIMO: Dec 10 09:00 KST | Same instant expressed in different zones; UI UTC+8 shows 07:59:59 on Dec 10 |
| Phase 3 start | AniimoVerse: Dec 3 06:00 UTC | MOANIIMO: Dec 3 15:00 KST | Same instant; Phoenix local time is Dec 2 23:00 MST |
| Phase 3 daily beans | AniimoVerse: up to 1,100/day | MOANIIMO Nov 12 snapshot: gift task reward unknown | Treat 1,100 as source-reported upper estimate pending client check |
| Crop unlock label | Remembrance Lampfruit | Memory Lanternfruit | Preserve source alias; verify exact client item label |
| Note acquisition | Dream Spark exchange snapshot vs seasonal/quest shops | Different currencies and channels | Keep channels and currency fields separate |

AniimoTools marks seasonal formulas as available until 9 December 2026. AniimoVerse gives the phase-3 start as 3 December 06:00 UTC and season end as 9 December 23:59 UTC; MOANIIMO expresses the same end as 10 December 09:00 KST and the phase-3 start as 3 December 15:00 KST. Phoenix local phase-3 start is 2 December 23:00 MST. AniimoVerse reports up to 1,100 Weird Jelly Beans/day in phase 3, while MOANIIMO's earlier snapshot did not confirm a bean reward for the Thank-You Gift task; keep this as an unresolved payout conflict. Older Harvest Moon recipes are explicitly marked ended 28 October 2026. Do not merge archived Harvest Moon formulas into the active Magical Wonder Night set.

## 8. Dream Spark source inventory — non-recipe sources

Current community references identify Dream Spark rewards from the Homeland Index, RV level-up rewards, Bubble Gachapon and Home Tilling Chest; seasonal milestone rewards can add further Sparks. Record each source with one-time/repeatable status, cap, exact trigger and date. The Homeland Index source specifically lists Sparks at 2,000, 7,500 and 16,000 collection grade, while Magical Wonder Night's mutation index and Whimsy track also provide Sparks at their listed milestones. These are account reward sources, not recipe-note prices.

## 9. Validation queue

P0:
1. Open current client Dream Spark Exchange and confirm the seven listed note names, one-Spark prices and purchase limits.
2. Confirm Rose Griddle Cakes note → Rose Shortbread output mapping.
3. Confirm exact Orange Flower Rice Drink, Flowers in a Bottle and Lotion output/facility mappings.
4. Confirm seasonal shop stock, event cutoff timezone and all seven Formula Note prices.
5. Record whether each note unlock is permanent account-wide or has restrictions.

P1:
1. Time Magical crop growth over three cycles and resolve 30 vs 40 minute conflict.
2. Verify the four seasonal crop/note item labels in the live client.
3. Verify starter formula status for Sea Salt Roasted Pumpkin and Candied Lanternfruit.
4. Verify exact order pool, order frequencies and per-dish rewards.

P2:
1. Add all note-gated formulas to the normalized 468-row recipe catalogue.
2. Attach each note gate to dependency graph and cost model.
3. Include event-only ingredient supply and event currency shadow price in net-return analysis.

## Sources

- AniimoTools Home Recipes (updated 20 Nov 2026): https://aniimotools.dev/systems/recipes/
- AniimoTools Magical Wonder Night: https://aniimotools.dev/systems/homeland/home-season/
- MOANIIMO Magical Wonder Night guide (updated 12 Nov 2026): https://aniimo.kr/en/systems/magical-wonder-night-guide-2026-11-04
- AniimoPocket Magical Wonder Night guide: https://www.aniimopocket.com/blog/magical-wonder-night-guide/
- Daily Aniimo Homeland Part 2 (updated 14 Nov 2026): https://dailyaniimo.com/guides/homeland-part-2
- Daily Aniimo event dates: https://dailyaniimo.com/events/magical-night
- AniimoVerse Wonder Night phase schedule and crop guide: https://www.aniimoverse.com/guides/wonder-night-home-season
- AniimoVerse Homeland Index (updated 14 Nov 2026): https://www.aniimoverse.com/guides/homeland-index
- Dream Spark Exchange snapshot: https://metaforge.app/aniimo/database/shops/dream-spark-exchange
- Dream Spark item: https://www.aniimopocket.com/items/dream-spark/

Evidence classification: third-party recipe extraction, community event/shop databases and source-reported event schedules. Not a live-client confirmation.