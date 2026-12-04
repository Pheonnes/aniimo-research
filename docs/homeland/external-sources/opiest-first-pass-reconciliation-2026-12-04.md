# OPIEST First-Pass Reconciliation — Items and Facilities

**Snapshot:** 2026-12-04  
**External source:** https://opiest.itch.io/aniimo-homeland-plot-calculator  
**Companion guide:** https://opiest.blogspot.com/2026/11/aniimo-homeland-plot-calculator.html  
**v6.5 update:** https://opiest.itch.io/aniimo-homeland-plot-calculator/devlog/1824731/update-v65-best-for-order-delivery-mode-8090-finals-top-tier-wood-mine-filter-clickable-multi-mode-trees

## Scope and method

Compared only the item and facility names explicitly named in the public calculator page and companion documentation against the current canonical GitHub datasets:
- `data/homeland/resources/canonical-items-and-dependency-edges.json` (240 canonical items; 198 formulas; 327 consumed-input edges).
- `data/homeland/facilities/facility-specifications.json` (29 facility families).
- `data/homeland/resources/resource-production-source-catalogue.json` (59 source-native resource formula rows).

This is a sample crosswalk of named examples and named facility families, not a full extraction of the calculator's 220+ item database. Exact normalized name matches were used; no fuzzy matching or automatic aliases were introduced.

## 1. Item name crosswalk

**Result:** 26 exact canonical matches among 27 named OPIEST item examples. The remaining entries are not all missing items: some are mode labels or Quick Formula controls, not distinct item identities.

| OPIEST name | Match result | Canonical ID / interpretation |
|---|---|---|
| Cranberry Chocolate | Exact match | item-cranberry-chocolate |
| Berry Chocolate Coconut Pudding | Exact match | item-berry-chocolate-coconut-pudding |
| Cocoa Sweet Cone | Exact match | item-cocoa-sweet-cone |
| Pearl Face Cream | Exact match | item-pearl-face-cream |
| Cocoa Spread | Exact match | item-cocoa-spread |
| Malt Sugar | Exact match | item-malt-sugar |
| Flour | No exact item identity | Needs classification; do not create item yet |
| Sweet Cone | Exact match | item-sweet-cone |
| Maple Syrup | Exact match | item-maple-syrup |
| Gold-Speck Cap | Exact match | item-gold-speck-cap |
| Natural Mineral Spring | Exact match | item-natural-mineral-spring |
| Snowmelt Cold Spring | Exact match | item-snowmelt-cold-spring |
| Deep Rock Spring Water | Exact match | item-deep-rock-spring-water |
| Sea Salt | Exact match | item-sea-salt |
| Aromathyst | Exact match | item-aromathyst |
| Wool | Exact match | item-wool |
| Petals | Exact match | item-petals |
| Star | Exact match | item-star |
| Scales | Exact match | item-scales |
| Wood Block | Exact match | item-wood-block |
| Mineral Sand | Exact match | item-mineral-sand |
| Growth Bud | Exact match | item-growth-bud |
| Growth Flower | Exact match | item-growth-flower |
| Growth Fruit | Exact match | item-growth-fruit |
| Aniipod | Exact match | item-aniipod |
| Aniipod Pro | Exact match | item-aniipod-pro |
| Aniipod Mega | Exact match | item-aniipod-mega |

### Non-item labels / formula variants

- `Quick Wheat`, `Quick Rice`, `Quick Coconut`, and `Quick Pearl` are described as Quick Formula controls/variants. The canonical identity rules state that Quick formulas point to the same output item as standard counterparts; they must be represented as formula variants/unlock conditions, not duplicate item identities.
- `Flour` appears as an illustrative intermediate search/drill-down label in the guide, but the current canonical dataset does not have an exact item named Flour. It may be a display label, shorthand, or distinct recipe ingredient; inspect the underlying guide/tree before mapping it to Refined Flour or another item. No mapping is asserted here.
- Item names such as Cranberry Chocolate, Berry Chocolate Coconut Pudding, Cocoa Sweet Cone, Pearl Face Cream, Cocoa Spread, Malt Sugar, Sweet Cone, Maple Syrup, Gold-Speck Cap, water outputs, Sea Salt, Aromathyst, Wool, Petals, Star, Scales, Wood Block, Mineral Sand, Growth Bud/Flower/Fruit and Aniipods have exact canonical identities.

## 2. Facility identity crosswalk

All nine named OPIEST facility families have canonical facility identities in the 29-family specification dataset.

| OPIEST facility | Canonical ID | Canonical RV unlock | Canonical matching trait | Canonical placement cap schedule |
|---|---|---:|---|---|
| Farmland | farmland | 1 | Unknown / not specified | 20 entries |
| Woodland | woodland | 2 | Unknown / not specified | Not captured |
| Well | well | 4 | Faithful | Not captured |
| Mine | mine | 3 | Playful | Not captured |
| Tidewhisper Sandcastle | tidewhisper-sandcastle | 5 | Judicious | 2 entries |
| Dewy House | dewy-house | 6 | Instinctive | 2 entries |
| Nimbus Bed | nimbus-bed | 10 | Judicious | 2 entries |
| Starfall Hammock | starfall-hammock | 12 | Faithful | 2 entries |
| Floral Windmill | floral-windmill | 18 | Nimble | 1 entries |

### Facility-level observations

- Farmland canonical placement-cap schedule explicitly records RV1–19 and RV22, including 40 at RV19 and 42 at RV22; RV20/RV21 are flagged as not supplied in the canonical specification. OPIEST's page states 40 at RV20 and 42 at RV22. The RV20 number is therefore not directly contradicted by the current schedule, but the schedule's RV20/RV21 gap needs resolution.
- Woodland's canonical specification has no placement-cap schedule. OPIEST reports 20 at RV20 and 21 at RV22; both require reconciliation.
- Mine's canonical specification has Earth Lv.1 eligibility and Playful ×1.2; OPIEST reports Playful and a 10-Mine cap at RV19+. The trait aligns at the named level; the cap is not present in the canonical spec.
- Well's canonical specification has Water Lv.1 eligibility and Faithful ×1.2; OPIEST reports Faithful and a fourth Well at RV19. Trait aligns; cap schedule is not present in the canonical spec.
- Tidewhisper Sandcastle, Dewy House, Nimbus Bed, Starfall Hammock and Floral Windmill exist as canonical facility IDs. Their cap schedules are not captured in the current specification record. OPIEST reports two slots for the first four (with its listed RV gates) and one Floral Windmill at RV18+; these remain external claims pending source-level mapping.
- OPIEST describes Farmland/Woodland as fixed climate/yield-based and gathering stations as workload-speed-based. Preserve this distinction when comparing resource formula timers with work-ability workload calculations.

## 3. RV20 Cranberry Chocolate benchmark — status

OPIEST documents 12 Cranberry Chocolate per 40-minute cycle, 13,480 Home Coins per unit and 161,760 total, with approximately 3.75/4 Wells, 10.53 Farmland plots and 8 Woodland plots under its stated worker configuration.

The canonical graph contains an exact `item-cranberry-chocolate` identity. This pass did not yet reconstruct the full benchmark because the recipe graph and resource source catalogue must be joined through all intermediate formula IDs, source-native yield/timing rows, Quick Formula unlocks, sale values and worker assumptions. No calculated result is claimed.

## 4. Comparison status

- Exact named item examples: 26/27 exact matches.
- Named OPIEST facilities: 9/9 canonical facility identities.
- Canonical facility cap schedules: 6/9 populated for these nine families.
- This does not establish full catalogue coverage; it only establishes that the public examples largely refer to identities already present in the structured database.

## 5. Next actions

1. Inspect the canonical formula path for Cranberry Chocolate and calculate its full 40-minute resource demand.
2. Retrieve source-native Farmland/Woodland yields and Quick Formula unlock rows; compare the OPIEST climate/timer statements.
3. Map the facility cap statements to existing RV/facility documentation and fill only supported missing canonical fields.
4. Extend the OPIEST item crosswalk only when additional exact public item names are visible in its written guide or browser-rendered UI.
5. Keep unresolved labels and formula controls out of the item catalogue until their identity class is established.
