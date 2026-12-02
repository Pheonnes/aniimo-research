# Economy & Logistics Model

## Value types
- Raw sale value: gross Co-op Store sale of unprocessed output.
- Processed sale value: gross sale of finished output.
- Input opportunity cost: value of all consumed ingredients, including ingredients that could be sold.
- Unlock investment: one-time facility/module/Recipe Note/Dream Spark cost; separate from per-batch costs.
- Byproduct value: separately recorded output, credited only if saleable and not reserved for construction/crafting.
- Power/environment cost: generator supply, heating/cooling/light and speed penalties.
- Logistics cost: worker time, storage caps, hauling, transfer delay and blocked production.

For each batch calculate gross finished sale minus opportunity cost of inputs. Add byproduct value only when not double-counted or reserved. Divide by full end-to-end time for throughput comparison. Compare against selling the raw inputs.

Track raw production, facility stockpile, hauling, warehouse inventory, processor queue, processing timer, finished stock and sale/order demand separately. A full facility store can block production; missing Hauling coverage can reduce output without changing workload.

Recipe Note/Dream Spark costs are a separate unlock investment unless client evidence shows recurring consumption. Unknown costs are not zero.

Sources: https://aniimo.guide/en/guides/homeland-beginners-guide and https://www.aniimoverse.com/guides/homeland. Prices must be tied to current item/recipe source and client build.
