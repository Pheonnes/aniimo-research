# Homeland production yield rules: facility levels, modules and recipe methods

As of 2026-12-02. This correction prevents facility level, RV module progression and recipe output from being conflated.

## Correct model

1. **Facility level is not a universal yield multiplier.** Facility upgrades add recipe options and increase output storage capacity. Record their actual listed effects; do not increase an existing recipe's output simply because the facility level rose.
2. **Recipe/method determines base output and timer.** Standard and Quick methods can use the same seed but produce different quantities and have different real-time timers.
3. **RV module upgrades are separate recipe unlock gates.** Ecological Module unlocks crop/tree Quick Formulas; Resource Detector unlocks selected quick recipes at other facilities; Crafting and Kitchen Modules unlock their own recipe families. A recipe can require both a minimum facility level and a module level.
4. **Environmental conditions and mutations are separate modifiers.** Store base recipe output, environmental suitability, mutation probability and actual mutated harvest separately.
5. **Storage capacity is not yield.** Facility levels can raise the amount stored before hauling, which changes blockage/haul timing, not the recipe's base output.

## Evidence example: Wheat

| Method | Facility level | RV level | Module gate | Seed cost | Base output | Timer |
|---|---:|---:|---|---:|---:|---:|
| Standard growing | 1 | 1 | None | 1 | 5 Wheat | 4 min |
| Quick Formula | 2 | 2 | Ecological Module Lv1 (RV3) | 1 | 42 Wheat | 20 min |

The in-game Act Two quest walkthrough explicitly describes upgrading Ecological Module Lv1 to enable higher-yield wheat, then instructs the player to select Quick Wheat. The formula table confirms 5 vs 42 output and 4 vs 20 minute timers.

## Evidence example: Potato

| Method | Facility level | RV level | Module gate | Seed cost | Base output | Timer |
|---|---:|---:|---|---:|---:|---:|
| Standard growing | 2 | 2 | None | 1 | 2 Potato | 10m 40s |
| Quick Recipe | 4 | 7 (module upgrade at RV8) | Ecological Module Lv3 | 1 | 46 Potato | 40 min |

This demonstrates why “Quick” must not be interpreted as a shorter real-time cycle. It is a separate formula with its own yield, timer and unlock gates.

## Facility level effects

Farmland facility levels increase output storage capacity (5 at Lv1, 10 at Lv2, 15 at Lv3, etc.) and add crops/formulas. The sources do not support a universal yield multiplier from upgrading a Farmland plot. Woodland must be audited the same way, recipe by recipe.

## RV module taxonomy

- **Ecological Module:** Quick Formulas for Farmland and Woodland; also environmental controls/climate support are described in the module's broader system.
- **Resource Detector:** quick recipes for certain other facilities, including Well recipes.
- **Crafting Module:** Premium/Advanced crafting recipes.
- **Kitchen Module:** Premium cooking recipes.
- **Plant Research Module:** unlocks crop mutation types and raises mutation chances; this is not the same as changing base recipe output.
- **Power Module:** enables powered production infrastructure; do not treat it as a yield multiplier without a specific formula/effect.

## Required data model fields

Every production method should separately store facility-level gate, RV gate, module name and level, recipe/method ID, method label, inputs, base output, real-time timer, work stages/ability levels, storage capacity, environmental requirements, mutation possibilities and evidence version.

## Sources

- [RV modules and level unlocks](https://www.aniimo.gg/homeland/rv/)
- [Act Two: A Richer Harvest — Ecological Module quest](https://www.aniimopocket.com/quests/act-two-a-richer-harvest/)
- [Wikily Quick Wheat formula](https://wikily.gg/aniimo/homeland-crafting/recipes/quick-formula-wheat-4020033)
- [Wikily standard Wheat formula](https://wikily.gg/aniimo/homeland-crafting/recipes/wheat-4001000)
- [Wikily Farmland facility levels](https://wikily.gg/aniimo/homeland-furniture/farmland/)
- [Aniimoplay Farmland data](https://aniimoplay.com/homeland/facilities/farmland)
- [Daily Aniimo module toolkit guide](https://dailyaniimo.com/guides/modification-toolkits)

Confidence HIGH for the Wheat/Potato examples and the separation of facility/module gates; complete all-facility module recipe mapping remains in progress.


## Module effects that are not base recipe yield

- **Plant Research Module:** unlocks crop mutation types and raises mutation chances. This changes the mutation system, not the base output quantity or timer of a standard recipe. Exact tier-to-mutation mapping remains open.
- **Power Module:** unlocks Crackle Generator levels and E-mode grid capacity. It changes the automation/power path, not the recipe's base output.
- **Rest Module and Incubation Reaction Module:** non-production utility modules; no recipe unlock is established in this research pass.

Keep module gates, facility-level gates, RV gates, Recipe Note/Dream Spark gates, Formula Note gates, event/season gates and quest gates as separate fields. The recipe/method determines batch quantity and timer. A Quick Formula may yield more per batch while taking longer; "Quick" is not a guaranteed shorter elapsed timer.


## Current module unlock coverage

The current crosswalk records **33 production-recipe module gates**:
- Ecological Module: 9 Quick Farmland/Woodland formula unlocks.
- Resource Detector: 10 Quick Well/family-resource formula unlocks.
- Kitchen Module: 6 Premium cooking recipe unlocks.
- Crafting Module: 8 Premium/Advanced crafting and perfumery unlocks.

The module tier and facility tier are independent gates. Example: Premium Mixed Perfume needs Crafting Module tier 7 (module gate RV19) and Phonolfactory Table level 7 (facility gate RV22), so the effective RV is 22.

Dream Spark exchange coverage records six one-time Recipe Notes at 1 Dream Spark each: Rose Shortbread, Potato Kvass, Ginseng Porridge, Strawberry Candy, Flowers in a Bottle and Lotion. Formula Notes are separate: Orange Flower Rice Drink costs 1 Dream Spark; Magic Pumpkin and Remembrance Lampfruit Formula Notes are Home Season quest rewards. Do not assign those seasonal notes a Dream Spark cost.
