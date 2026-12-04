# Downstream Recipe Expansion — Shared Mill Intermediates

**Snapshot:** 2026-12-04  
**Structured graph:** [Canonical items and dependency edges](../../../data/homeland/resources/canonical-items-and-dependency-edges.json)

## Scope added

Normalized 13 downstream formulas that consume shared Carousel Mill outputs:

| Intermediate | Normalized consumers |
|---|---|
| Wheatmeal | Bread, Premium Bread, Apple Tart, Rose Shortbread, Lavender Cookies |
| Milled Rice | Toasted Rice Green Tea, Plain Rice Porridge, Ginseng Porridge, Cherry Blossom Rice Ball, Soy Sauce Fried Rice, Magic Pumpkin Cake |
| Tofu | Soy Sauce Tofu |
| Coconut Oil | Strawberry Cream Puff |

Each formula now has a canonical output item, exact captured input quantities, workload, ability level, facility/tier gate and source path. Output quantity is recorded as one where the facility ledger explicitly states that all products yield ×1 per batch.

## Current graph totals

- Canonical item identities: 81
- Carousel Mill formulas: 14
- Newly normalized downstream formulas: 13
- Total normalized formula records: 27
- Total consumed-input edges: 43
- Total primary-output edges: 27

## Boundaries

This is a first downstream expansion, not complete ingestion of all 40 named consumers. Sweet Rice Drink, Premium Sweet Rice Wine, the other Milled Rice consumers and the remaining Coconut Oil consumers are still pending their own recipe-row normalization.

Strawberry Cream Puff's sale value remains null because the captured source excerpt did not provide it. Inputs with partially documented origins are not given invented upstream formulas. Workload is not elapsed time; sale value is not net profit. Recipe Notes, Kitchen Modules and seasonal gates remain explicit unlock conditions.

## Source records

- Claw Game Cooker recipe ledger: `docs/homeland/facilities/claw-game-cooker.md`
- Bouncy Brew Keg recipe ledger: `docs/homeland/facilities/bouncy-brew-keg.md`
- Simmering Pot recipe ledger: `docs/homeland/facilities/simmering-pot.md`
- Blazing Stove recipe ledger: `docs/homeland/facilities/blazing-stove.md`
- Cross-facility dependency crosswalk: `docs/homeland/recipes/recipe-method-normalization-dependency-crosswalk.md`
