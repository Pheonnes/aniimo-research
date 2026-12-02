# Homeland Facility Audit: Mine, Well, Woodland

**Research date:** 2026-12-01  
**Source snapshot:** AniimoTools pages dated 2026-11-28; in-game checks dated 2026-11-27.  
**Evidence status:** Community-maintained structured data, checked in-game by source author. Revalidate after client patches.  
**Currency:** Home Coins. Workload is not elapsed time.

## Mine

- Unlock: RV3. Max level 7 (RV21). One worker slot. Earth work, recommended levels Lv1–Lv3.
- Personality: Playful grants +20% work efficiency.
- Upgrade costs (Lv2–Lv7): 4,200; 31,000; 143,000; 340,000; 910,000; 2,550,000.
- Storage: Lv1 120; Lv2–Lv7 200.
- E-mode power draw by level: 30, 60, 90, 120, 150, 180, 210.

| Facility level | Output | Mineral Sand byproduct | Workload | Earth level | Co-op sale |
|---|---:|---:|---:|---:|---:|
| 1 | Rock ×6 | 3 | 900 | 1 | 42 |
| 2 | Clay ×10 | 16 | 2,250 | 2 | 220 |
| 3 | Shell ×6 | 32 | 2,250 | 2 | 456 |
| 4 | Copper Ore ×5 | 56 | 2,700 | 3 | 800 |
| 5 | Quartz Ore ×4 | 86 | 2,700 | 3 | 1,200 |
| 6 | Gem ×2 | 122 | 2,700 | 3 | 1,700 |
| 7 | Silver Ore ×2 | 165 | 2,700 | 3 | 2,310 |

Mine creates Mineral Sand as a byproduct; it is not an input. Value or reserve both outputs explicitly.

Derived staffed work-stage times reported by source:
- Rock: 15 min at Earth Lv1; 6 min at Lv4.
- Clay/Shell: 30 min at Lv2; 16m40s at Lv4.
- Copper/Quartz/Gem/Silver: 30 min at Lv3; 22m30s at Lv4.

E-mode model: Rock 15 min and later batches 30 min at 100% supply; 12m30s / 25 min at 120% supply. Treat as modeled grid times, not universal live-client stopwatch results.

Examples of Earth Lv3 workers: Bouldus, Grizbo, Minespine, Shrubclaw, Waleetle. Prismana Grizbo and Prismana Waleetle are listed at Earth Lv4. Exact form matters.

## Well

- Unlock: RV4. Max level 6 (RV21). One Water worker slot.
- Personality: Faithful grants +20% work efficiency.
- E-mode unlock: RV12, requires power.
- Upgrade costs (Lv2–Lv6): 20,000; 98,000; 240,000; 720,000; 1,820,000.
- Storage: Lv1–2 300; Lv3–6 340.
- E-mode power draw: 30, 60, 90, 120, 150, 180.

| Facility level | Output | Workload | Water level | Co-op sale | Additional unlock |
|---|---:|---:|---:|---:|---|
| 1 | Well Water ×10 | 1,800 | 1 | 120 | — |
| 1 | Well Water ×15 | 1,800 | 1 | 180 | Resource Detector Lv1 |
| 2 | Plain Fresh Water ×8 | 2,250 | 2 | 368 | — |
| 3 | Plain Fresh Water ×17 | 2,700 | 3 | 782 | Resource Detector Lv4 |
| 4 | Deep Rock Spring Water ×6 | 2,700 | 3 | 900 | — |
| 4 | Deep Rock Spring Water ×9 | 2,700 | 3 | 1,350 | Resource Detector Lv6 |
| 5 | Natural Mineral Spring ×6 | 2,700 | 3 | 1,500 | — |
| 5 | Natural Mineral Spring ×9 | 2,700 | 3 | 2,250 | Resource Detector Lv7 |
| 6 | Snowmelt Cold Spring ×6 | 2,700 | 3 | 2,310 | — |
| 6 | Snowmelt Cold Spring ×9 | 2,700 | 3 | 3,465 | Resource Detector Lv10 |

All Well recipes have no material inputs. Resource Detector unlocks the higher-yield variants; these are distinct recipe unlocks.

Derived staffed work-stage times:
- 1,800 workload: 30 min at Water Lv1; 12 min at Lv4.
- 2,250: 30 min at Lv2; 16m40s at Lv4.
- 2,700: 30 min at Lv3; 22m30s at Lv4.

AniimoTools models E-mode at 30 min with 100% supply and 25 min with 120% supply. Cross-check the live E-mode timer before treating this as guaranteed.

Water Lv3 examples: Erlath, Gachapus, Glacy, Jeburst, Panpanta, Piopiota, Popapus, Sherro. Prismana forms may reach Water Lv4; verify exact form.

## Woodland

- Unlock: RV2. Max level 6 (RV18).
- Work stages: Grass, Water, Earth and Dark; recipes recommend Lv1.
- Upgrade costs (Lv2–Lv6): 400; 8,200; 49,000; 199,000; 910,000.
- Storage: 8, 12, 16, 20, 24, 28.
- Woodland is a tree/plant production facility, not simply a second Farmland. Each recipe consumes one seed and may generate Wood Blocks as byproduct.

| Facility level | Output | Wood Blocks | Listed timer | Environment / unlock | Co-op sale |
|---|---:|---:|---|---|---:|
| 1 | Willow Wood ×5 | 1 | 11 min | — | 15 |
| 2 | Bamboo ×10 | 8 | 40 min | — | 130 |
| 2 | Lemon ×8 | 8 | 40 min | — | 128 |
| 3 | Cherry Blossom ×7 | 21 | 40 min | Warmth +1; Heat Furnace; 80% speed without | 308 |
| 3 | Apple ×8 | 21 | 40 min | Cold -1; Cooling Unit; 80% speed without | 312 |
| 3 | Maple Syrup ×9 | 21 | 40 min | Cold -2; Cooling Unit; 50% speed without | 315 |
| 3 | Bamboo ×23 | 21 | 40 min | Ecological Module Lv2 | 299 |
| 4 | Palm Bark ×6 | 47 | 40 min | Warmth +2; Heat Furnace; 50% speed without | 720 |
| 4 | Chestnut ×7 | 47 | 40 min | Warmth +1; Heat Furnace; 80% speed without | 700 |
| 4 | Walnut ×6 | 47 | 40 min | Light required; no work without Sunlamp | 720 |
| 4 | Lemon ×42 | 47 | 40 min | Ecological Module Lv4 | 672 |
| 5 | Natural Rubber ×3 | 75 | 40 min | Warmth +2; Heat Furnace; 50% speed without | 1,110 |
| 5 | Coconut ×5 | 75 | 40 min | Warmth +2; Heat Furnace; 50% speed without | 1,100 |
| 5 | Maple Syrup ×30 | 75 | 40 min | Cold -2; Cooling Unit; 50% speed without; Ecological Module Lv6 | 1,050 |
| 6 | Cocoa ×6 | 122 | 40 min | Warmth +2; Heat Furnace; 50% speed without | 1,860 |
| 6 | Orange Flower ×8 | 122 | 40 min | Light required; no work without Sunlamp | 1,840 |
| 6 | Coconut ×8 | 122 | 40 min | Warmth +2; Heat Furnace; 50% speed without; Ecological Module Lv8 | 1,760 |

The 40-minute Woodland timer is the tree/plant growth cycle shown by the source. Worker workload and planting/harvesting stages are separate; do not collapse the entire cycle into one universal timer without live testing.

Wood Block byproducts scale by tier (1, 8, 21, 47, 75, 122 in the examples). Include them in total-output accounting but do not double-count as sale revenue if reserved for construction or processing.

Environmental constraints matter: missing Heat Furnace or Cooling Unit can reduce speed; Walnut and Orange Flower stop without Sunlamp. These are environment gates/penalties, not worker ability bonuses.

## Timing and value methodology

- Workload is not elapsed time. Use the relevant operation-specific rate, exact worker ability level, food state and matching personality.
- Empty food bowl penalty: ×0.2. Matching personality: ×1.2 where the facility supports it.
- E-mode is a separate powered batch mode. Do not apply normal Aniimo workload math unless the source explicitly says to.
- Co-op sale values are gross output values. Net chain profitability must include seed/input opportunity cost, byproducts, processor workload/time, power, environment, storage and hauling.
- Keep raw material sale values distinct from processed product sale values and calculate both gross uplift and full-chain net value.

## Sources

- [AniimoTools Mine](https://aniimotools.dev/systems/homeland/stations/mine/)
- [AniimoTools Well](https://aniimotools.dev/systems/homeland/stations/well/)
- [AniimoTools Woodland](https://aniimotools.dev/systems/homeland/stations/woodland/)
- [AniimoTools station index](https://aniimotools.dev/systems/homeland/stations/)

Source pages dated 28 Nov 2026; in-game checks dated 27 Nov 2026. Community-maintained data; verify against current client after updates.
