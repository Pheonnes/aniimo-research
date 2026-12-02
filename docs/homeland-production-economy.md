# Homeland production economy — raw output, processing, time and Home Coin value

As of 2026-12-02. Status: IN PROGRESS. This dataset starts the source-row transcription for Farmland (23), Woodland (17), Mine (7) and Well (10), plus one processing-chain example. It is not yet the full 263-row facility recipe catalogue.

## Required distinction: cycle time, work time and full chain time

- Farmland and Woodland have a crop/tree cycle duration, worker tasks, environmental conditions, storage capacity and hauling. These must not be collapsed into one timer.
- Mine and Well expose workload units. AniimoTools derives completion time from workload divided by the effective work rate. For example, Mine Rock costs 900 work; a level-1 Earth worker takes 15 minutes, while a level-4 worker takes 6 minutes. The E-mode batch is instead a fixed timer (15 minutes at 100% power supply, 12m30s at 120%).
- Well Water costs 1,800 work; a level-1 Water worker takes 30 minutes and a level-4 worker 12 minutes. Quick Well Water outputs 15 rather than 10 units for the same 1,800 workload; its higher yield does not mean a shorter worker completion time.
- Worker rate must be matched to exact ability type and required ability level. Food, personality, player assistance, and E-mode are separate modifiers.
- Full-chain elapsed time includes raw input availability, processing work, shared station queues, startup delay, storage blockages and hauling.

## Economic comparison rules

- Record batch output, per-unit sale value, batch sale value, seed/input cost and byproducts separately.
- Processing value added = processed output sale value minus the sale value of raw inputs consumed and any additional costs.
- Raw-input opportunity cost is not zero just because the player grew or mined the item themselves.
- Compare raw Coin/hour and processed net Coin/hour using the actual elapsed time and number of parallel facilities.
- Do not include byproduct value unless the byproduct's own sale price is established.
- Facility purchase/upgrade cost is not a recipe ingredient. If needed, amortize it in a separate ROI model.

## Initial source-checked coverage

| Facility | Rows transcribed | Important output/economy details |
| --- | ---: | --- |
| Farmland | 23 | Crop quantities, seed inputs, base cycle durations, source batch sale values, worker roles, environment and Ecological Module gates |
| Woodland | 17 | Tree/plant quantities, seed inputs, Wood Block byproducts, base cycle durations, source batch sale values, environment and Ecological Module gates |
| Mine | 7 | Rock, Clay, Shell, Copper Ore, Quartz Ore, Gem, Silver Ore; Mineral Sand byproducts; workload, worker completion and E-mode times |
| Well | 10 | Well Water, Plain Fresh Water, Deep Rock Spring Water, Natural Mineral Spring and Snowmelt Cold Spring; standard/Quick outputs, workload, worker completion and E-mode times |
| Processing | 1 sample | Wheatmeal: 50 Wheat → 1 Wheatmeal; workload 54; sell value 70 Home Coins |

## Important Recipe Note finding

AniimoTools' current Farmland page explicitly lists Magic Pumpkin and Memory Lanternfruit as Recipe Note-gated seasonal formulas. The note sources are Home Season Quests. The exact Dream Spark costs and whether the note consumption action is one-time or repeatable are not confirmed in this transcription; those values remain null until directly evidenced. Recipe Notes/Dream Sparks are a separate unlock gate from facility level, RV modules, production ingredients and seasonal production windows.

## Early raw-vs-processed example: Wheatmeal

The recipe index reports 50 Wheat → 1 Wheatmeal, workload 54 and sale value 70. Workload 54 is not 54 seconds or a five-minute fixed timer. The raw Wheat opportunity cost must be calculated from the current Wheat sale value and its actual supply cycle before deciding whether processing is profitable.

## Sources

- [AniimoTools Farmland — in-game checked 27 Nov 2026](https://aniimotools.dev/systems/homeland/stations/farmland/)
- [AniimoTools Woodland — in-game checked 27 Nov 2026](https://aniimotools.dev/systems/homeland/stations/woodland/)
- [AniimoTools Mine — in-game checked 27 Nov 2026](https://aniimotools.dev/systems/homeland/stations/mine/)
- [AniimoTools Well — in-game checked 27 Nov 2026](https://aniimotools.dev/systems/homeland/stations/well/)
- [AniimoFrance recipe index](https://aniimofrance.com/en/homeland/recettes/)
- [AniimoVerse Homeland guide](https://www.aniimoverse.com/guides/homeland)
- [AniimoVerse Homeland production optimizer](https://www.aniimoverse.com/homeland-optimizer)

## Outstanding work

1. Complete the remaining 262+ facility recipe rows, reconcile source-specific recipe counts and method variants.
2. Capture every processor's input quantities, output quantities, workload, exact worker stages, sale value and unlock gates.
3. Establish the exact sale value of Wood Blocks and Mineral Sand separately from the primary outputs.
4. Complete seed costs and all raw material buy-back values.
5. Calculate worker completion times for every workload-based recipe at each relevant worker level, with personality, food, assistance and power cases kept separate.
6. Build full production chains and compare raw sale against processed sale using opportunity cost, cycle time and bottlenecks.
7. Verify Recipe Note Dream Spark costs, note acquisition, one-time/repeatable unlock behavior and post-season producibility.
