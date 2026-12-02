# Aniipod Maker — Complete Facility Audit

**Last updated:** 2026-12-02  
**Current source check:** 2026-11-19 in-game; page snapshot 2026-11-20  
**Research status:** Three-level item-production facility documented; capture-item role and Mine input chain reconciled  
**Facility class:** Item Production  
**Work ability:** Lightning  
**Matching personality:** None listed  
**Unlock:** RV Level 3  
**Facility levels:** 3 (RV3, RV6, RV9)  
**Footprint:** 4.5×4.5  
**Habitability:** 10  
**Worker slots:** 1  
**Output storage:** 20  
**E-mode:** Available from RV12  
**Placement cap:** 1 from RV3 onward

## 1. Facility role

The Aniipod Maker produces three craftable capture devices:
- Aniipod (base capture device)
- Aniipod Pro (intermediate capture device)
- Aniipod Mega (higher capture-rate device)

It is an Item Production facility worked by Lightning Aniimo. Unlike many processing facilities, it has no matching personality bonus. Its three recipe tiers are unlocked at RV3, RV6 and RV9. The Maker is limited to one placement, has one worker slot and 20 output storage.

The Aniipod Maker does not generate Home Coins directly: the current station table lists no Co-op Store sale price for the outputs. Its value is in converting Mine materials into catch resources. Do not treat the products as ordinary sellable production goods.

## 2. Levels, unlocks, costs and placements

| Facility level | RV unlock | Upgrade cost | Cumulative upgrade path | Power draw | Storage | Recipe |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | 3 | Initial build 400 | 400 | 30 | 20 | Aniipod |
| 2 | 6 | 4,200 | 4,600 | 60 | 20 | Aniipod Pro |
| 3 | 9 | 24,000 | 28,600 | 90 | 20 | Aniipod Mega |

The sequential full upgrade path is **28,600 Home Coins** (400 + 4,200 + 24,000). The Furniture Store's direct-buy Level 3 price is also 28,600 in the source record.

Placement capacity is one Maker from RV3 onward. The current facility index reports no second placement unlock.

E-mode opens at RV12. The power column is the E-mode draw per Maker: 30 / 60 / 90 at Levels 1–3.

## 3. Complete recipe catalogue

| Recipe | Unlock / Maker level | Input per batch | Output | Workload | Required Lightning | Sale value |
| --- | --- | --- | --- | ---: | ---: | --- |
| Aniipod | RV3 / Lv1 | Rock ×12 | Aniipod ×1 | 1,800 | Lv1 | Not listed |
| Aniipod Pro | RV6 / Lv2 | Clay ×10 | Aniipod Pro ×1 | 2,250 | Lv2 | Not listed |
| Aniipod Mega | RV9 / Lv3 | Shell ×6 | Aniipod Mega ×1 | 2,700 | Lv3 | Not listed |

Each batch produces one capture device. The outputs are not direct Home Coin products. Current data lists the recipe input and output quantities, not an alternative output yield or byproduct.

## 4. Lightning worker roster

AniimoTools' in-game check (19 November 2026) lists **24 Aniimo/forms** with Lightning.

**Lightning Lv4 — 4 forms**
- Blazen Prismana Form
- Fenmane Prismana Form
- Fulmintis Prismana Form
- Luminelle Prismana Form

**Lightning Lv3 — 10 forms**
- Besauce
- Blazen
- Cornet Prismana Form
- Dazmand
- Fenmane
- Fulmintis
- Jabster Prismana Form
- Jaguaraun
- Luminelle
- Luminelle Rainfall Form

**Lightning Lv2 — 6 forms**
- Hoptail
- Scorchhowl Thunderstorm Form
- Sherro Thunderstorm Form
- Thornblade Thunderstorm Form
- Turbo Rainfall Form
- Veilfloat

**Lightning Lv1 — 4 forms**
- Bolty
- Bulbly
- Fentuft
- Nimbi Rainfall Form

No personality bonus is listed for the Aniipod Maker. Choose the worker by Lightning level and availability; a Nimble, Energetic or other personality does not add a station-specific bonus according to the current station record.

## 5. Worker timing and active-play assistance

Operation-specific Lightning work rates:

| Recipe asks for | Lightning Lv1 | Lightning Lv2 | Lightning Lv3 | Lightning Lv4 |
| --- | ---: | ---: | ---: | ---: |
| Lightning Lv1 | 60 work/min | 90 work/min | 120 work/min | 150 work/min |
| Lightning Lv2 | 45 work/min | 75 work/min | 105 work/min | 135 work/min |
| Lightning Lv3 | 30 work/min | 60 work/min | 90 work/min | 120 work/min |

Empty food bowl: ×0.2 work rate. Energizing Work Meal is a separate work-speed modifier; do not confuse it with Plant Growth Tonic, which affects timed crop growth.

**Derived staffed times without food modifier:**

| Recipe | At required ability level | At Lightning Lv4 |
| --- | ---: | ---: |
| Aniipod — 1,800 / Lv1 | 30m | 12m |
| Aniipod Pro — 2,250 / Lv2 | 30m | 16m 40s |
| Aniipod Mega — 2,700 / Lv3 | 30m | 22m 30s |

The Lightning Lv4 worker is faster than the recommended-level worker on each recipe. There is no matching personality multiplier.

**Player assistance:** The player adds 120 work/min to the assigned Aniimo on most work steps; the Maker's Work Efficiency does not apply to the player's contribution.
- Aniipod: Lightning Lv1 + player = 10m; Lv4 + player = 6m 40s; player alone = 15m.
- Aniipod Pro: Lightning Lv2 + player ≈ 11m 32s; Lv4 + player ≈ 8m 49s; player alone = 18m 45s.
- Aniipod Mega: Lightning Lv3 + player ≈ 12m 51s; Lv4 + player = 11m 15s; player alone = 22m 30s.

These are active-play times, not unattended throughput.

## 6. E-mode and grid efficiency

E-mode opens at RV12 and uses Crackle Generator grid supply:
- **30 minutes per batch at 100% supply.**
- **25 minutes per batch at 120% supply.**

The E-mode batch timer is the same for Aniipod, Aniipod Pro and Aniipod Mega, despite their different workload values. It removes the need for a Lightning worker but consumes grid power at the Maker's level-specific draw (30 / 60 / 90).

Comparison:
- Aniipod: Lightning Lv4 staffed 12m; E-mode 30m or 25m.
- Aniipod Pro: Lightning Lv4 staffed 16m 40s; E-mode 30m or 25m.
- Aniipod Mega: Lightning Lv4 staffed 22m 30s; E-mode 30m or 25m.

For a single Maker, staffed Lightning Lv4 is faster for all three recipes. E-mode is useful when the Lightning Aniimo is more valuable elsewhere or when the player wants unattended output and can spare grid capacity. The Maker's E-mode draw is 90 at Level 3, and its placement cap is one.

## 7. Upstream Mine dependency and production time

All three Maker recipes consume Mine outputs:

| Capture item | Mine input source | Mine output per batch | Mine workload | Earth Lv4 mine time | Maker input batches |
| --- | --- | ---: | ---: | ---: | ---: |
| Aniipod | Mine Level 1 Rock | Rock ×6 | 900 | 6m | 2 |
| Aniipod Pro | Mine Level 2 Clay | Clay ×10 | 2,250 | 16m 40s | 1 |
| Aniipod Mega | Mine Level 3 Shell | Shell ×6 | 2,250 | 16m 40s | 1 |

The Aniipod requires two Mine Level 1 Rock batches because the Maker consumes 12 Rock while the Mine outputs 6 per batch. Aniipod Pro and Aniipod Mega each consume one Mine batch at their corresponding Mine level.

**Sequential raw-material + Maker lower-bound examples** using Earth Lv4 mining and Lightning Lv4 Maker staffing, with no inventory:
- Aniipod: 2 × 6m Rock mining + 12m Maker work = **24 minutes**.
- Aniipod Pro: 16m 40s Clay mining + 16m 40s Maker work = **33m 20s**.
- Aniipod Mega: 16m 40s Shell mining + 22m 30s Maker work = **39m 10s**.

These are simplified serial lower-bound examples. They exclude Mine hauling, storage, worker travel, food, player assistance, power, any mining downtime and other uses of Mine outputs. If stock already exists, the Mine stage is removed from the immediate production cycle. If mining and Maker work are scheduled in overlapping batches across a stock buffer, actual elapsed time differs from the simple serial sum.

Mineral Sand is a Mine byproduct and is not an Aniipod Maker ingredient. The Mine's byproduct should be credited to the wider resource/economy model rather than counted as a direct Maker input.

## 8. Capture utility and min-max

The Aniipod family is a capture-resource tier, not a normal crafting sale chain. AniimoVerse's capture guide reports:
- Aniipod: baseline catch rate.
- Aniipod Pro: 1.5× catch rate.
- Aniipod Mega: 2× catch rate.

These multipliers are community-guide figures, not a controlled test in this facility audit. Other Aniipod models (such as Hyper, Trace and Ultra) have different special functions and are not made by this Maker.

**Practical min-max guidance**
1. Keep a Lightning Lv4 worker assigned only when capture-item demand justifies occupying it; the four Lightning Lv4 Prismana forms are the fastest listed Maker workers.
2. For Aniipod Pro and Mega, use the appropriate Mine tier and stock buffers so the Maker is not waiting on Clay or Shell.
3. Rock consumption is doubled relative to a single Mine Rock batch: 12 Rock per Aniipod vs 6 Rock output per Mine job.
4. Use E-mode when freeing Lightning staffing is more valuable than the additional processing time and 30/60/90 power draw.
5. Keep enough Aniipods for routine catching; reserve Pro and Mega for targets where the increased capture multiplier justifies the higher resource demand.
6. Do not sell or value Aniipods as Home Coin outputs; no Co-op Store sale value is recorded for these recipes.
7. Avoid overproducing Mega solely because it is the highest tier. Compare the catch-rate gain with Shell availability and the higher Maker workload.

## 9. Source conflicts and validation status

- AniimoTools marks the Aniipod Maker record “In the game · checked 19 Nov 2026” and lists three levels, three recipes, 24 Lightning-capable forms, ability-rate table, 20-item storage, costs, placement and E-mode timing.
- Aniimoplay and AniimoGuide's 31 October data-file pages independently list the 4.5×4.5 footprint, 10 Habitability, three-level upgrade path, 30/60/90 power draw and one placement.
- Aniimo Camp independently confirms the three recipe inputs, work units, 30-minute E-mode batch timer and Lightning work-rate model.
- GameWith's item page corroborates that Aniipod is a capture device and that it can be produced at home.
- AniimoVerse's catching guide reports the 1× / 1.5× / 2× baseline/Pro/Mega multipliers; treat these as community reference data until tested in-client.

### Open verification tasks

1. Test current Co-op Store and item inventory behavior to confirm the three outputs have no sell option or sale value.
2. Validate current live capture-rate multipliers for Aniipod, Aniipod Pro and Aniipod Mega on matched target conditions.
3. Measure full serial and buffered production cycles including Mine hauling, Maker storage and worker travel.
4. Confirm the Crackle Generator's sustained 100%/120% grid supply when the Maker is running alongside other powered facilities.
5. Verify whether food/meal buffs affect Aniipod Maker work rates exactly as the general Lightning processing model predicts.
6. Recheck Mine Rock, Clay and Shell yields after the next patch; any change alters the upstream resource model.

## 10. Source register

1. AniimoTools — Aniipod Maker, 19 November 2026 in-game check; page snapshot 20 November: https://aniimotools.dev/systems/homeland/stations/aniipod-maker/  
   Primary source for Lightning roster/rates, facility levels/costs/placement, recipes, player assistance and E-mode.
2. Aniimo Camp — Home Recipes: https://aniimocamp.com/library/system-recipes/  
   Independent recipe input, workload, worker-rate and E-mode cross-check.
3. Aniimoplay — Aniipod Maker: https://aniimoplay.com/homeland/facilities/aniipod-maker  
   Data-file cross-check for footprint, Habitability, upgrade costs, power, storage and placement.
4. GameWith — Aniipod Maker: https://gamewith.ai/aniimo/en/facilities/aniipod-maker  
   Independent recipe and item-production cross-check.
5. AniimoVerse — Aniimo catching and Aniipod multipliers: https://www.aniimoverse.com/guides/catching  
   Community reference for capture multiplier differences between Aniipod, Pro and Mega.
6. AniimoTools — Mine: https://aniimotools.dev/systems/homeland/stations/mine/  
   Upstream Rock, Clay and Shell outputs and workload.
7. Aniimo Pocket — Aniipod item: https://www.aniimopocket.com/items/aniipod/  
   Additional item function and acquisition cross-check.

**Version discipline:** This record was last updated 2026-12-02. Preserve source publication/check dates above. Every substantive revision must refresh the Last updated date and current revision metadata, while retaining original source dates in history. Synchronize Notion, GitHub and Dropbox in the same work pass.
