# Homeland Event Recipe Availability — 2026-12-01

## Why this dataset exists
A recipe catalogue can preserve historical rows after the game has disabled production. Permanent recipe counts and current production capacity must therefore be calculated separately. This dataset overlays event windows, recipe-note acquisition, region, event expiry, seed availability and production status.

## Confirmed event-limited Homeland recipe groups

### Harvest Moon Festival — ended October 28, 2026
Two seasonal Farmland crops and six event dishes were identified. The event guide reports four opening-quest notes; the other four cost 360 Moonray Wheat in total.

| Output | Facility | Main inputs | Unlock |
| --- | --- | --- | --- |
| Moondew Radish | Farmland | Moondew Radish Seeds ×1 | Event note / quest |
| Waxing Moon Pepper | Farmland | Waxing Moon Pepper Seeds ×1 | Event note / quest |
| Moondew Radish Slices | Blazing Stove | Moondew Radish ×8 + Rock Candy ×1 | Opening quest note |
| Umbral Hot Pot | Blazing Stove | Moondew Radish ×8 + Waxing Moon Pepper ×8 + Plain Fresh Water ×8 | 80 Moonray Wheat |
| Roasted Waxing Moon Pepper | Claw Game Cooker | Waxing Moon Pepper ×8 + Sea Salt ×23 | Opening quest note |
| Harvest Platter | Crafting Table | Roasted Waxing Moon Pepper ×1 + Moondew Radish Slices ×1 | 120 Moonray Wheat |
| Umbral Pickle | Pickling Jar | Moondew Radish ×8 + Waxing Moon Pepper ×8 + Cider Vinegar ×1 | 80 Moonray Wheat |
| Umbral Sweet Spicy Sauce | Simmering Pot | Moondew Radish ×8 + Waxing Moon Pepper ×8 + Sea Salt ×23 | 80 Moonray Wheat |

Current recipe data labels these as ended/limited-window. An archived planner says Harvest Moon cannot currently be selected and its recipes cannot be made after closure. Keep these eight entries in the historical archive, but exclude them from current production calculations. The official season-transition notice says Lunar Crops and the Harvest Moon Set will return in future season events; it gives no return date and does not explicitly promise that every recipe note or processed dish will return.

### Magical Wonder Night — active as of December 1, 2026
The season has two special Farmland crop formulas, Magic Pumpkin and Memory Lanternfruit. Each seed costs 4 Weird Jelly Beans and yields 8 crops. Both are unlocked by The Pumpkin God's Journey, Step 3, require Farmland T5 and Light. Growth time is conditional: MOANIIMO and Aniimoplay's game-data reading report a 30-minute base; AniimoTools and AniimoVerse report 40 minutes. Aniimoplay shows a 40-minute observed timer and says off-environment plots grow more slowly, so the 40-minute value may include an environment penalty. Plant Growth Tonic accelerates growth. Season access requires RV10 and the Home tutorial.

| Output | Facility | Inputs | Work / normal time | Electric time |
| --- | --- | --- | ---: | ---: |
| Honey-Glazed Pumpkin Cup | Blazing Stove | Sea Salt Roasted Pumpkin ×1 + Candied Lanternfruit ×1 | 338 / 6 min | 5 min |
| Magic Pumpkin Cake | Blazing Stove | Magic Pumpkin ×8 + Milled Rice ×1 | 135 / 2 min | 2 min |
| Gleam Fruit Nectar | Bouncy Brew Keg | Memory Lanternfruit ×8 + Plain Fresh Water ×8 | 135 / 2 min | 2 min |
| Sea Salt Roasted Pumpkin | Claw Game Cooker | Magic Pumpkin ×8 + Sea Salt ×23 | 135 / 2 min | 2 min |
| Glowfruit Lantern Set | Crafting Table | Memory Lantern ×1 + Magic Pumpkin Lantern ×1 | 243 / 4 min | 3 min |
| Magic Pumpkin Lantern | Crafting Table | Magic Pumpkin ×8 | 68 / 1 min | 54 sec |
| Memory Lantern | Crafting Table | Memory Lanternfruit ×8 + Cotton Thread ×1 | 135 / 2 min | 2 min |
| Candied Lanternfruit | Pickling Jar | Memory Lanternfruit ×8 + Rock Candy ×1 | 203 / 3 min | 3 min |
| Golden Lantern Pumpkin Soup | Simmering Pot | Magic Pumpkin ×8 + Memory Lanternfruit ×8 + Plain Fresh Water ×8 | 203 / 3 min | 3 min |

Seven processing formula notes are sold once each in the Whimsy Shop for a total of 600 Weird Jelly Beans (six at 80 and Glowfruit Lantern Set at 120). The other four notes are rewards from The Pumpkin God's Journey, Step 3: Magic Pumpkin, Remembrance Lampfruit (also called Memoryglow Fruit; unlocks Memory Lanternfruit), Salt-Roasted Pumpkin (unlocks Sea Salt Roasted Pumpkin), and Candied Lanternfruit. The quest step also grants 100 Weird Jelly Beans. This resolves the two previously missing processed-recipe unlock paths.

The October 31 Aniimoplay guide lists pre-patch facility levels 2–5 for the nine Season Order dishes: Sea Salt Roasted Pumpkin T4; Candied Lanternfruit T2; Magic Pumpkin Lantern T4; Memory Lantern T4; Magic Pumpkin Cake T2; Gleam Fruit Nectar T2; Honey-Glazed Pumpkin Cup T2; Golden Lantern Pumpkin Soup T3; Glowfruit Lantern Set T5. The November 5 patch then states Level 1 facilities can use Season Recipes, and the current AniimoTools index lists all nine processing formulas at T1. Retain the October levels as historical pre-patch values, not current requirements. The two crop formulas remain Farmland T5 and require Light. Facility tier is not RV level or worker ability level. The event still requires RV10/tutorial access. Electric methods remain separately gated by RV12, Power Module, Generator and a functioning grid.

Cutoff: the official 2026-10-27 notice explicitly gives December 10 at 03:59 on each server's own clock (Europe UTC+0, Americas UTC-4, APAC UTC+8); Aniimoplay and AniimoGuide agree. MOANIIMO instead shows 07:59:59 on the UTC+8 game screen (09:00 KST), a four-hour conflict. AniimoVerse gives December 9 23:59 UTC as one worldwide instant, but may be confusing the overall Season 1 Part 2 end with the Home Season end—the official notice lists those separately. AniimoTools only labels the date as December 9. Use the official Home Season time unless the in-client countdown differs.

### Starflash Event, Spud Buddies Assemble — collaboration
Captain Spud is a separate Farmland output, not a permanent crop and not a normal RV-module unlock:
- Sweet Potato Seed ×1 → Captain Spud ×5, about 13 minutes 20 seconds.
- Seed Shop price: 1 Home Coin while the collaboration is active.
- The recipe requires a collaboration note obtained via RedNote/Xiaohongshu participation, post approval and a redemption code.
- Sources use both Recipe Note: Sweet Potato and Recipe Note: Little Sweet Potato; retain both aliases until client text is checked.
- Event archive lists four planned UTC end slots (Dec 9 19:59 twice, Dec 10 03:59 and Dec 10 07:59) but explicitly says the slot-to-region mapping is unconfirmed and the dates are not a live schedule. AniimoPocket says the seed disappears Dec 9 without a server/time. Check the in-client timer; do not assign the slots to regions by guess.

## Current catalogue coverage boundary

The current AniimoTools 468-row recipe index contains 19 unique event-limited recipe identities: 2 ended Harvest Moon crops, 6 Harvest Moon dishes, 2 Magical Wonder Night crops and 9 Magical Wonder Night processing formulas. Counting standard and Electric as separate methods yields 34 rows for those identities. Captain Spud is a 20th unique event output found in AniimoCamp, Metabot and item records, but it is absent from the current AniimoTools Farmland table. AniimoVerse reports five seasonal Farmland growables; those five reconcile to the two Harvest Moon crops, two Magical Wonder Night crops and Captain Spud. Treat these as source-specific counts, not one canonical catalogue total.

## Availability model
Store event status, recipe production status, recipe-note availability/ownership, seed/input availability, region and server-local end timestamp separately. Keep facility level and worker ability level separate. Standard and Electric methods are variants of one recipe identity.

Do not count archived/disabled event rows as current producible recipes. Do not delete them from the historical catalogue.

## Sources and confidence
- [AniimoTools Home Recipes](https://aniimotools.dev/systems/recipes/) — current recipe/method catalogue.
- [Official season transition notice](https://steamcommunity.com/app/4126040/announcements/detail/1849827110423030)
- [Magical Wonder Night guide](https://aniimo.kr/en/systems/magical-wonder-night-guide-2026-11-04)
- [November 5 Season Recipe patch explanation](https://www.aniimoverse.com/blog/aniimo-november-5-progress-fixes)
- [Harvest Moon archive guide](https://aniiland.wintira.win/field-library/harvest-moon)
- [Harvest Moon end checklist](https://aniimo.kr/en/systems/season1-part1-end-checklist)
- [Spud Buddies event archive](https://aniimo.gamevault.in/en/season/archive/starflash-event-spud-buddies-assemble/)
- [Sweet Potato Seed item record](https://www.aniimopocket.com/items/sweet-potato-seed/)

Confidence: HIGH for Harvest Moon closure and current Magical Wonder Night recipe identities/inputs; PROVISIONAL for post-event note persistence, the two Magical Wonder Night non-shop unlocks, and regional cutoff reconciliation.

## Remaining work
- Audit the full 468-row AniimoTools recipe/method catalogue and all event archives for additional event-limited Homeland rows.
- Reconcile each event output to its event, note, input availability, facility, standard/Electric method and exact server cutoff.
- Test current client behaviour for previously unlocked but expired notes and inventory remaining at event transition.
- Keep this availability overlay separate from permanent recipe totals and production optimizer inputs.