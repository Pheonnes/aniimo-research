# Crafting Table — Upgrades, Storage & Power

RV3 unlock; nine levels; Artisanship; 4×4 footprint; Habitability 10; storage 20; E-mode from RV12. Judicious is matching personality, source-reported +20% speed.

| Level | RV unlock | Upgrade cost | Direct purchase price (source) | Power draw | Storage |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 3 | 320 | 320 | 15 | 20 |
| 2 | 5 | 1,800 | 2,120 | 30 | 20 |
| 3 | 7 | 8,200 | 10,320 | 45 | 20 |
| 4 | 9 | 31,000 | 41,320 | 60 | 20 |
| 5 | 12 | 143,000 | 184,320 | 75 | 20 |
| 6 | 15 | 340,000 | 524,320 | 90 | 20 |
| 7 | 18 | 910,000 | 1,434,320 | 105 | 20 |
| 8 | 20 | 1,450,000 | 2,884,320 | 120 | 20 |
| 9 | 22 | 3,040,000 | 4,473,320 | 135 | 20 |

Cumulative bought-at-level is not the individual upgrade cost. Placement source: RV1 1; RV10 2. Other RV limits not supplied.

Source: https://aniimoguide.com/homeland/facilities/crafting-table — updated 31 Oct 2026; build 1.1.3846247 checked 23 Nov 2026.


## 2026-12-02 purchase-price arithmetic check

The Level 9 direct-purchase price is listed as 4,473,320 Home Coins by AniimoTools and AniimoPlay. Adding the listed sequential upgrade costs (320 + 1,800 + 8,200 + 31,000 + 143,000 + 340,000 + 910,000 + 1,450,000 + 3,040,000) yields **5,924,320**, a 1,451,000-coin difference. Preserve 4,473,320 as the source-reported direct-purchase price and 5,924,320 as the arithmetic sum of listed upgrades; do not silently reconcile until the live Furniture Store is checked.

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
