Last updated: 2026-12-03 — platform authority and synchronization instructions corrected; source findings retain their original capture dates
Status: ACTIVE — measurable submilestone beneath HPF-1A
Parent: HPF-1 — Complete Homeland Production Intelligence Foundation
Upstream milestone: HPF-1A — Canonical Recipe Catalogue & Dependency Graph
Ultimate objective: Full Aniimo research, documentation, validation and optimization completion

# HPF-1B — Primary Resource Systems Catalogue & Yield Baselines

## Goal

Create a complete, source-traceable catalogue for the four primary Homeland resource systems—Farmland, Woodland, Mine and Well—then connect their outputs to the full production network. Establish reliable yield, timer, staffing, execution-method, unlock and environment baselines so later staffing and profitability work is based on complete inputs rather than isolated examples.

This is a bounded milestone, not the final project goal. Full Aniimo completion remains the total objective.

## Why this milestone exists

These four systems feed a large share of Homeland production chains. They have different clocks and modifiers:
- Farmland and Woodland use real-time growth timers and seeds.
- Mine and Well use worked jobs or Electric fixed timers.
- Mine/Well Electric modes consume power and have different timers from staffed work.
- Environment and family restrictions affect some Woodland/Farmland outputs.
- Quick variants may not state explicit yield quantities in public sources.
- Raw material opportunity cost must be separated from processed-item sale value.

A first source-native capture on 2026-12-02 found:
| System | AniimoTools rows | Aniimo Camp rows | Difference |
| --- | ---: | ---: | ---: |
| Farmland | 25 | 21 | +4 |
| Woodland | 17 | 17 | 0 |
| Mine | 14 | 14 | 0 |
| Well | 20 | 16 | +4 |
| Total | 76 | 68 | +8 |

The four-system reconciliation identifies the current Farmland row-set mismatch and the two Well formula families absent from Aniimo Camp's current list. It does not resolve the overall 468 vs 385 (83-row) source gap.

## Work packages and acceptance gates

### A — Two-source native row manifests — COMPLETE
- Capture every visible AniimoTools and Aniimo Camp row for Farmland, Woodland, Mine and Well.
- Preserve output, yield, input/seed, tier, work units, timer, Electric method and source notes.
- Use synthetic local row keys only where the source exposes no durable row identifier.
- Mark source capture date and access limits.

Evidence: 76 AniimoTools rows and 68 Aniimo Camp rows captured across the four systems in the companion manifest.

### B — Four-system row reconciliation — COMPLETE (bounded to AniimoTools vs Aniimo Camp)
- Farmland: 20 common row labels; Tools-only Magic Pumpkin, Memory Lanternfruit, Premium Potato, Quick Agave and Sorghum; Camp-only Captain Spud.
- Woodland: 17 rows align.
- Mine: seven outputs with staffed and Electric execution align (14 rows each).
- Well: AniimoTools includes Snowmelt Cold Spring and Quick Formula — Snowmelt Cold Spring; Aniimo Camp omits both formulas and their Electric alternatives (four execution rows).
- Explain the net +8 Tools rows in these four systems.

This closes only the two named sources and four named systems. It does not imply the other databases agree or the global 468/385 discrepancy is solved.

### C — Cross-source expansion and source-scope reconciliation — IN PROGRESS
- AniimoPlay, Metabot, Aniimo.gg/Beskor and Aniiland station-level source groups have now been captured to the accessible extent.
- AniimoPlay Mine detail URL remains inaccessible, but the separate Homeland Recipes index exposes all seven timed mining jobs and their Mineral Sand co-output quantities. The extra Mineral Sand index row is a searchable byproduct record, not an eighth timed job. Beskor Farmland is fully captured at 26 rows across Level5 and Level8.
- Beskor's Farmland section is fully captured in the current index: Level5 16 + Level8 10 = 26 rows, matching Metabot's 26-recipe count. The earlier 16-row-only capture is superseded.
- Reconcile aliases, seasonal/collaboration rows, facility-level counts and all unmatched rows.
- Retain AniimoFR, AniimoVerse, calculator and Wikily scopes as separate source definitions.

Exit gate: every accessible source row for these four systems has a match or named disposition.

### D — Canonical items, yields and dependency edges — IN PROGRESS
- Assign canonical item IDs to every seed, crop, tree product, ore, water output and Quick/Premium/seasonal variant. Not yet complete.
- Normalize yields using AniimoPlay/Aniiland data where exposed; Quick quantities have been added to the companion manifest. Wood Block and Mineral Sand are classified as co-outputs of the same Woodland/Mine batch, not separate timed jobs; full canonical item IDs and graph edges remain outstanding.
- First direct downstream dependency edges have been captured in the companion manifest. Full 23-station graph remains outstanding.
- Identify shared bottlenecks, multi-source ingredients and missing upstream inputs.

Exit gate: every known input/output maps to a canonical item or explicit unresolved item; every known downstream consumer is linked or flagged.

### E — Production baseline, verification and synchronized release — OPEN
- Record RV unlock, facility level, placement caps, environmental/module/Recipe Note gates, byproducts and collection constraints.
- Separate growth time, work units, staffed elapsed time, Electric timer, queue, replenishment, collection and hauling.
- Compute baseline output per plot/placement-hour only after yield and cycle assumptions are explicit.
- Verify high-impact conflicts against live client or independent evidence; label community-only values.
- Update current document dates and synchronize the Dropbox foundation record and relevant GitHub structured/technical artifacts; read back each write. Notion is retired and excluded.

Exit gate: all four resource-system records and their source reconciliation are current, traceable, verified to stated evidence level, and synchronized.

## Completion scorecard

| Gate | Status |
| --- | --- |
| A — Tools/Camp source manifests | COMPLETE |
| B — Tools/Camp four-system reconciliation | COMPLETE, bounded |
| C — AniimoPlay/Metabot/Beskor/Aniiland expansion | IN PROGRESS |
| D — Canonical items and dependency graph | IN PROGRESS |
| E — Yield/timing/unlock baseline, verification and sync | OPEN |

Current gate score: 2/5 complete; gates C and D have substantial partial evidence but are not closed. This is a milestone-specific score and does not change HPF-1A's 0/7 full exit-gate score.

## Efficiency rules

- Work station by station, but preserve source-native manifests before normalization.
- Compare formula identity separately from execution method. Count Electric rows separately in source-native manifests, but link them to the base formula in the canonical model.
- Use exact source quantities and timers; write “not stated” when a source omits a yield.
- Prioritize shared high-volume inputs and multi-stage chains.
- Do not use sale price alone as profit; include raw input opportunity cost, seed cost, time, worker, power, logistics and storage in later economics.
- Update Last updated on every substantive revision. Preserve original source dates and older snapshots as history.
- Synchronize each substantive change to the appropriate active destination: Dropbox for permanent narrative foundation records and GitHub for structured/technical artifacts. Verify every write by read-back; mark failures UNSYNCED. Notion is retired and must never be used.

## Relationship to the wider project

- HPF-1 remains the parent Homeland production intelligence goal.
- HPF-1A remains active for complete recipe ingestion, all-source reconciliation, canonical catalogue and dependency graph.
- HPF-1B is a focused submilestone to make the four primary resource systems measurable and reliable.
- Completion of HPF-1B does not equal completion of HPF-1A or the entire Aniimo project.
- Overall foundation status remains INCOMPLETE; no overall completion percentage is asserted until all required foundation acceptance criteria are met.

## First next actions

1. Resolve the AniimoPlay Mine detail access gap and enumerate all Beskor Farmland group rows.
2. Canonicalize Wood Block and Mineral Sand as either facility outputs, passive byproducts or source-data anomalies.
3. Normalize every seed/item alias and connect the remaining resource outputs into the full 23-station recipe graph.
4. Verify 30 vs 40 minute late-tier crop timers and resource output/work rates in the live client.
5. Add full-cycle economics only after output, timer, seed, water, power, labour, hauling and storage coverage is complete.

Last updated: 2026-12-02 — cross-source expansion and first dependency edges added.

## HPF-1B research checkpoint — 2026-12-02

Wood Block and Mineral Sand have been resolved as secondary outputs of the normal Woodland and Mine jobs, not independent planted/processed formulas. Woodland byproduct quantities are level-based: 1, 8, 21, 47, 75 and 122 at facility levels 1–6. All regular and Quick formulas at a given level share that quantity. Mine's seven primary formulas return Mineral Sand ×3, ×16, ×32, ×56, ×86, ×122 and ×165 respectively. Mineral Sand is not an eighth independent timed Mine formula.

Mine storage is 120 at Lv1 and 200 at Lv2–Lv7. Electric draw is 30/60/90/120/150/180/210 by level; Electric mode opens at RV12; placement capacity reaches 10 at RV19. Downstream edges: Wood Block ×8 → Rough Lumber; Mineral Sand ×8 → Coarse-Sifted Ore.

Gate C remains IN PROGRESS for remaining cross-source alias/seasonal/facility-scope reconciliation; the Mine row-level and Beskor Farmland visibility blockers are CLOSED through the recipe-index crosswalks. Gate D remains IN PROGRESS because the full 23-station graph and aliases are not complete. Gate E remains OPEN pending live-client validation and complete operational timing/logistics. HPF-1B remains 2/5 fully closed gates; HPF-1A remains 0/7. Mine and Farmland source-visibility blockers are closed, but canonical item IDs, full 23-station dependency edges and operational verification remain open.

Last updated: 2026-12-02.


## Integrated RV production-chain checkpoint — 2026-12-02

A new dual-chain production model now connects the primary Woodland and Mine byproducts to the RV7–22 woodworking and ore-processing requirements:
- Woodland Wood Blocks → Rough Lumber → Standard Planks → Laminated Beams → Densified Timber Component.
- Mine Mineral Sand → Coarse-Sifted Ore → Sintered Ore Brick → Refined Ore → Microcrystalline Ore Plate.

The woodworking chain is recursively calculated at 7,435,760 Wood Blocks and 1,061,890 Woodworking Bench batches from scratch. The corrected RV22 maximum-cap Woodland supply floor is 116,093 minutes / 1,934.9 hours / 80.62 continuous days; this is not a progression ETA because Woodland Lv6 unlocks at RV18 and the 21-plot cap at RV22.

The ore chain now has three source scenarios because RV21/RV22 Microcrystalline Ore Plate requirements conflict:
- Four-source convergent: 2,270 plates, 792,440 Kiln batches, 5,549,550 total Mineral Sand including direct RV3–6.
- Aniiland: 14,710 plates, 4,437,360 Kiln batches, 31,026,670 Mineral Sand.
- AniimoWiki: 14,790 plates, 4,460,800 Kiln batches, 31,190,510 Mineral Sand.
AniimoTools' official patch timeline records an Oct 29 fix to RV21/RV22 material requirements but does not disclose the exact before/after values. Four post-fix source snapshots converge on 460/1,320; higher Aniiland/AniimoWiki values remain preserved pending live RV screen confirmation.

**Gate status unchanged:** A COMPLETE; B COMPLETE (bounded to AniimoTools vs Aniimo Camp); C IN PROGRESS; D IN PROGRESS; E OPEN. The dual-chain model materially advances dependency and bottleneck work but does not close C, D or E. HPF-1B remains 2/5 gates complete; HPF-1A remains 0/7 fully closed.

Current next actions:
1. Reconcile remaining aliases and formula identities across AniimoTools, Aniimo Camp, AniimoPlay, Metabot, Beskor and Aniiland; the former Mine-detail and Beskor-Farmland visibility blockers are closed.
2. Continue canonical item IDs, aliases and dependency edges across all 23 producer/processor systems.
3. Build phased RV progression supply curves using actual plot/facility unlock caps and starting inventory.
4. Verify RV21/RV22 plate requirements and high-impact crop/mining timers in the live client.
5. Complete hauling, storage, staffing and power-grid validation before net throughput/economics.

Full model:
- GitHub: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/rv6-22-dual-chain-production-model-2026-12-02.md
- Historical Notion source reference (retired; do not access): https://app.notion.com/p/42a201aef335811c8f43f38d6f7e90f5
- Dropbox: https://www.dropbox.com/scl/fi/su0zng8mxtnb57ypa5x7r/RV6-22-Dual-Chain-Production-Model-Woodworking-Ore-Processing-2026-12-02.paper?rlkey=j82kt365dy2w7h7tu7rsltgx4&dl=0

Last updated: 2026-12-02.


## Bootstrap and optional quest-reward correction — 2026-12-02

The RV2 bootstrap is now resolved. **Prologue: The Wondrous RV** awards Wood Block ×5 at the “Collect your RV” step, before the RV2 upgrade. RV2 consumes ×3 and leaves ×2. After RV2, Plot 2 returns ×40; RV3 consumes ×25 and Plot 3 then returns ×80. This leaves ×97 before RV4, so the RV4 Wood Block ×100 gate has a residual deficit of **×3**, not ×5. The phased table and Wood chain duration were corrected; the combined four-source JIT floor remains 114.60 days to two decimals.

A separate Home Quest, **Clear the Plot** (festival-ground debris step in “Moonlight, Harvest, and Gathering”), awards Wood Block ×1,000 and Mineral Sand ×500. This is not the numbered Plot 2–16 clearance refund. It is a conditional one-time quest reward, and its availability timing is not established, so it remains excluded from the baseline. If claimed before the relevant gates, it reduces cumulative raw material requirements by 1,000 Wood Blocks and 500 Mineral Sand. World pickups, variable Home Order rewards and finite 1:1 Resource Exchange options are also documented as optional sources, not baseline production.

Corrected baseline raw-material totals for the four-source RV21/RV22 scenario:
- Net Wood Blocks: 7,411,933 (recursive woodworking chain + direct RV2–6 costs − plot refunds − Prologue ×5).
- Net Mineral Sand: 5,536,650 (recursive ore chain + direct RV4–6 costs − plot refunds).
- If the optional Clear the Plot reward is claimed and usable before the gates, conditional totals fall to 7,410,933 Wood Blocks and 5,536,150 Mineral Sand.

Source links:
- Prologue quest reward: https://aniimo.gamevault.in/en/quests/prologue-the-wondrous-rv/
- Clear the Plot reward: https://aniimo.gamevault.in/en/quests/clear-the-plot-2/
- Wood Block source register: https://aniimo.gg/item/wood-block/
- Mineral Sand source register: https://www.aniimo.gg/item/mineral-sand/

Last updated: 2026-12-02.


## Clear the Plot quest availability bound — 2026-12-02

The one-time Home Quest reward of Wood Block ×1,000 and Mineral Sand ×500 is now bounded to the post-RV20 part of progression. The quest belongs to “Moonlight, Harvest, and Gathering,” which follows “The World Inside the RV”; that chapter's final milestone asks for RV20 with an Aniimo. Therefore this reward cannot fund RV2–20 gates. If claimed before RV21/RV22, it can offset raw inputs for those final processed-material requirements. In the baseline rate model, allocating the 1,000 Wood Blocks to RV21 and 500 Mineral Sand to RV22 saves approximately 24 minutes total; this does not change the rounded baseline because the reward remains excluded from the 114.60-day headline.

Sources:
- The World Inside the RV, final RV20 milestone and next chapter: https://aniimo.guide/en/quests/the-world-inside-the-rv
- Moonlight, Harvest, and Gathering: https://aniimo.guide/en/quests/moonlight-harvest-and-gathering
- Clear the Plot reward: https://aniimo.gamevault.in/en/quests/clear-the-plot-2/

Last updated: 2026-12-02.


## Farmland timer-conflict amendment — 2026-12-02

The previous first-pass source manifest preserves 40-minute values for all Farmland rows from AniimoTools. This is a source-native capture, not a resolved client timer baseline. Five formulas now have explicit conflicting evidence: Premium Potato, Quick Agave, Sorghum, Magic Pumpkin and Memory Lanternfruit. AniimoTools reports 40 minutes; AniimoPlay and AniimoGuide report 30 minutes for the three permanent Level 8 formulas; Aniiland reports 30 minutes for all five. AniimoPlay/Guide are treated as one related source cluster; Aniiland and AniimoTools are separate source lineages. Aniimo Camp omits all five formula identities in its current Farmland list.

At 30 minutes, throughput is 2 batches/plot-hour; at 40 minutes, 1.5 batches/plot-hour. This changes the yield/hour and economics baseline by 33.333% for these recipes. Keep parallel scenarios and do not promote either timer to verified live-client truth until a timed in-game validation records build, environment, tonic state and growth-phase timestamps.

Detailed record: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/farmland-30-vs-40-minute-growth-time-conflict-2026-12-02.md

Gate E remains OPEN. The timer conflict is now precisely bounded to five named formula identities; it is not a reason to mark all Farmland timings unresolved. Overall foundation remains INCOMPLETE; no overall completion percentage is asserted.

Last updated: 2026-12-02.


## Woodworking / Chimney Kiln execution semantics and cross-source scope — 2026-12-02

The 34/41 workload values, staffed worker elapsed time and Electric-mode batch time are separate fields. AniimoTools' checked station pages specify 27 s at 100% grid supply and 22.5 s at 120% for Electric batches; worker times are derived from ability-level work rates (34-work/Lv2 and 41-work/Lv3 formulas). AniimoPlay's recipe index also displays 27 s alongside 34/41 workload, and its facility index explicitly says it includes E-mode batch times and power draw. The best-supported interpretation is that AniimoPlay's 27 s is the 100%-power E-mode timer, not staffed elapsed time.

The two four-stage RV chains are structurally symmetric: one Densified Timber Component or Microcrystalline Ore Plate expands to 293 processing batches and 2,048 Wood Blocks or Mineral Sand, respectively. This is a dependency/batch count, not a player ETA. Output storage is 20 per facility and must remain a logistics constraint in the model.

Detailed report: https://github.com/Pheonnes/aniimo-research/blob/main/docs/homeland/foundations/rv-processing-execution-and-calculator-scope-audit-2026-12-02.md

Last updated: 2026-12-02.
