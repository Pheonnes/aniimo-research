# Crafting Table — Timing, Staffing & E-mode

Crafting Table is an Artisanship job; Judicious personality is matching trait, source-reported +20% speed. Recipes list ability levels 1–3. Premium Rose Freshener is a known source conflict: recipe table lists Perfumery 2 and notes game files differ; verify live formula.

Source-listed Artisanship Lv3 forms: Blazen, Dazmand, Eklue, Fulmintis, Gachapus, Ignitis, Luminelle, Malevsera, Melloblum, Pomawk, Popapus and Thornblade. Match exact form, not species only.

| Workload | Batch time | Recipes |
| ---: | --- | --- |
| 54 | 54s | Wood Sculpture, Bamboo Ware |
| 68 | 54s | Magic Pumpkin Lantern |
| 81 | 54s | Rubber Duck, Woven Toy |
| 108 | 1m48s | Premium River-Washed Stones, River-Washed Stones |
| 135 | 1m48s | Pottery, Bouquet, Lavender Sachet, Shell Ornament, Memory Lantern |
| 162 | 1m48s | Dream Catcher, Star Wish Lantern, Pearl Necklace, Porcelain, Advanced Gemstone Dust, Dye, Gemstone Dust, Star Diamond, Premium Quicksilver Springstone, Quicksilver Springstone |
| 203 | 2m42s | Premium Rose Freshener, Rose Freshener |
| 243 | 2m42s | Advanced Wind Chime, Wind Chime, Glowfruit Lantern Set, Flowers in a Bottle, Pearl Face Cream, Glitter Powder, Orange Flower Scented Mat |
| 324 | 3m36s | Doll |
| 405 | 4m30s | Harvest Platter |

E-mode unlocks at RV12 with Crackle power, runs without Aniimo at listed batch time and is reported up to 20% faster at full efficiency. Verify exact countdown and power supply in client.

Power draw by level 1–9: 15, 30, 45, 60, 75, 90, 105, 120, 135. Track generator/pole network and interruptions separately.

Source: https://aniimoguide.com/homeland/facilities/crafting-table and https://aniimoguide.com/homeland/recipes — build 1.1.3846247, checked 23 Nov 2026. Community-maintained.


## 2026-12-02 source reconciliation update

Premium Rose Freshener's required work ability is disputed: AniimoPlay and Aniiland list Perfumery Lv2; AniimoTools lists Artisanship Lv2. Use Perfumery Lv2 provisionally on two-source agreement and verify the live recipe panel before assigning a worker.

AniimoTools Artisanship work rates:
- Recipe recommends Lv1: Artisanship Lv1/2/3/4 = 60/180/240/300 work/min.
- Recipe recommends Lv2: 45/60/180/240 work/min.
- Recipe recommends Lv3: 30/45/60/180 work/min.
- Judicious personality multiplies staffed work by 1.2; empty food bowl multiplies it by 0.2.
- Player assistance adds 120 work/min on most steps and is separate from Aniimo Work Efficiency.

The Crafting Table source set contains 32 active formulas plus archived Harvest Platter; current season formula facility-tier conflicts are documented in the Recipes & Processing Chains branch.

Last updated: 2026-12-02.


## Crafting Table — station-level source-native row reconciliation — 2026-12-02

| Source | Recipe identities / method rows | Interpretation |
|---|---:|---|
| AniimoTools facility detail | 32 current recipes / 64 method rows | Nine levels, RV3→RV22; power 15→135 |
| AniimoPlay facility detail | 33 identities | 32 current + 1 archived Harvest Platter; nine levels, power 15→135 |
| AniimoCamp Home Recipes | 24 visible identities / 48 method rows | 23 current + 1 archived Harvest Platter; captured section ends at Doll (Lv8), top power120 |

### Nine current formulas absent from the captured AniimoCamp section

1. **Magic Pumpkin Lantern** — Lv1, Magical Wonder Night seasonal Formula Notes.
2. **Memory Lantern** — Lv1, Magical Wonder Night seasonal Formula Notes.
3. **Glowfruit Lantern Set** — Lv1, Magical Wonder Night seasonal Formula Notes.
4. **Star Diamond** — Lv8.
5. **Pearl Face Cream** — Lv8.
6. **Quicksilver Springstone** — Lv9 / RV22.
7. **Glitter Powder** — Lv9 / RV22.
8. **Orange Flower Scented Mat** — Lv9 / RV22.
9. **Premium Quicksilver Springstone** — Lv9 / RV22, Crafting Module Lv8.

Each missing identity has Normal and Electric execution rows, accounting for **18 method rows**. The 23 current Camp identities visible in the captured section otherwise match the current list; its one archived Harvest Platter row is preserved as historical. The 120-vs-135 top power ceiling independently corroborates the missing Level9 tier.

This is a bounded source-section coverage gap and contributes 18 to the 468-vs-385 net method-row reconciliation.

Sources:
- AniimoTools Crafting Table, checked 27 Nov 2026: https://aniimotools.dev/systems/homeland/stations/crafting-table/
- AniimoPlay Crafting Table, build 1.1.3846247, checked 31 Oct 2026: https://aniimoplay.com/homeland/facilities/crafting-table
- AniimoCamp Home Recipes: https://aniimocamp.com/library/system-recipes/

Last updated: 2026-12-02.
