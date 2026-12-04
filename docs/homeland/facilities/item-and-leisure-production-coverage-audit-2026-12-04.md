# Item and Leisure Production Facility Coverage Audit

**Date:** 2026-12-04  
**Scope:** Aniipod Maker, Dance Pad Polisher and all five Leisure resource producers.  
**Evidence boundary:** Structured/narrative source reconciliation. No live-client tests performed in this audit.

## 1. Coverage

The canonical graph contains **20 formulas across these seven facilities**: six item-production formulas and 14 Leisure resource formulas.

| Facility | Formula rows | Work ability | Matching personality | E-mode | Placement / storage |
|---|---:|---|---|---|---|
| Aniipod Maker | 3 | Lightning | None listed | RV12; power 30/60/90 by level | 1 from RV3; 20 output |
| Dance Pad Polisher | 3 | Lightning | None listed | RV12; power 30/60/90 by level | 1 from RV2; 20 output |
| Tidewhisper Sandcastle | 5 | Leisure Lv1–3 | Judicious | Not applicable | 1 RV5, 2 RV14; 200 at Lv1, 460 Lv2+ |
| Nimbus Bed | 3 | Leisure Lv2–3 | Judicious | Not applicable | 1 RV10, 2 RV16; 80 at Lv1, 120 Lv2+ |
| Dewy House | 2 | Leisure Lv2–3 | Instinctive | Not applicable | 1 RV6, 2 RV17; 80 at Lv1, 240 Lv2 |
| Starfall Hammock | 2 | Leisure Lv3 | Faithful | Not applicable | 1 RV12, 2 RV18; 40 at both levels |
| Floral Windmill | 2 | Leisure Lv3 | Nimble | Not applicable | 1 from RV18; 240 output |
| **Total** | **20** | | | | |

## 2. Item-production facilities

### Aniipod Maker
- Three recipes: Aniipod, Aniipod Pro and Aniipod Mega.
- One Lightning worker slot; no matching personality bonus documented.
- One placement from RV3; 20-item output buffer.
- E-mode from RV12; power draw 30/60/90 at facility levels 1–3.
- Source-reported Lightning Lv4 staffing is faster than E-mode for all three recipes. E-mode is a worker-release/unattended-production option, not the fastest method in the recorded model.
- Mine Rock supply is a separate upstream dependency; the facility's own timer is not whole-chain time.
- Catch-rate multipliers are community-guide claims, not controlled tests.

### Dance Pad Polisher
- Three recipes: Growth Bud, Growth Flower and Growth Fruit.
- One Lightning worker slot; no matching personality bonus documented.
- One placement from RV2; 20-item output buffer.
- E-mode from RV12; power draw 30/60/90.
- Lightning Lv4 staffing is faster than E-mode in the source model. E-mode 100% timers are 20/40/60 minutes; 120% estimates are 16m40s/33m20s/50m.
- Potato and Rose are Farmland inputs. Their crop production stages (including patch-sensitive rain/watering, preparation, growth, harvest and hauling) must be included in a full-chain calculation.
- Growth-item EXP values are source-reported; total EXP planning also depends on the target Aniimo's remaining EXP requirement.

## 3. Leisure resource producers

Leisure facilities are not ingredient-consuming processors. Their output depends on the assigned Aniimo's Leisure ability, matching personality, exact eligible family, Resource Detector formula gates and sometimes climate/lighting. These are hard constraints, not optional recipe ingredients.

### Tidewhisper Sandcastle
- Five levels; five formula rows; one Leisure worker.
- Judicious +20% source-reported.
- Sea Salt ×23: Resource Detector Lv2; eligible Panpanta, Piopiota, Popota or Susuta.
- Pearl ×4: Resource Detector Lv9; eligible Sherro, Sheldon or Shelly; Warm +1 / Heat Furnace. Without required environment, source reports 80% efficiency.
- Storage 200 at Lv1, 460 from Lv2.
- Placement one at RV5, two from RV14.

### Nimbus Bed
- Three levels; three formula rows; one Leisure worker.
- Judicious +20% source-reported.
- Wool ×6: Resource Detector Lv5; eligible Turbo, Dreaple or Nimbi.
- Petals output also appears in the formula catalogue; no climate requirement is listed.
- Storage 80 at Lv1, 120 from Lv2.
- Placement one at RV10, two from RV16.

### Dewy House
- Two levels; two formula rows; one Leisure worker.
- Instinctive +20% source-reported.
- Aromathyst ×12: Resource Detector Lv3; eligible Fragrancier or Dewy.
- Storage 80 at Lv1, 240 at Lv2.
- Placement one at RV6, two from RV17.

### Starfall Hammock
- Two levels; two formula rows; one Leisure worker.
- Faithful +20% source-reported.
- Star and Gold-Speck Cap are separate family-locked outputs. Eligible families differ by output; a single family cannot be assumed to staff both.
- Star requires Cool climate; Gold-Speck Cap requires Warm climate. Missing climate is reported to reduce efficiency to 80%.
- Storage 40 at both levels.
- Placement one at RV12, two from RV18.

### Floral Windmill
- One level; two Scales formula rows; one Leisure worker.
- Nimble +20% source-reported.
- Scales ×12: Resource Detector Lv8; eligible Somniwing, Gracewing or Flutternym.
- Both formulas require Light / Sunlamp; source says no work without it.
- Storage 240; one placement from RV18 onward.

## 4. Calculation constraints

1. Do not combine Leisure and Lightning work-rate models. They use different ability levels and different facility requirements.
2. Family eligibility is a hard gate. A high-level Leisure Aniimo from the wrong family cannot replace the eligible family.
3. Resource Detector gates change output quantities without necessarily changing workload. Represent the base and detector variants as separate formula methods linked to the same output item.
4. Environment and Light requirements are separate from worker ability and personality.
5. E-mode is only present on Aniipod Maker and Dance Pad Polisher in this group. Do not assign E-mode to Leisure facilities.
6. Item production still requires upstream resource availability, power (when E-mode is used), output capacity and hauling.
7. Gross sale rates exclude the opportunity cost of the assigned worker, upstream resource production, environment infrastructure, storage and hauling.
8. No live-client validation was performed here; values remain source-reported or source-modelled as indicated in the focused facility records.

## 5. Integration gaps

- Normalize exact Leisure family-to-output eligibility as machine-readable constraints, not just narrative text.
- Normalize each Resource Detector gate and output variant while preserving a shared item identity.
- Join Heat Furnace, Cooling Unit and Sunlamp coverage to the exact Leisure and resource formulas that require them.
- Add Leisure workload/worker-rate tables to the common work-stage calculator with ability level, matching personality and environment as independent modifiers.
- Add Mine Rock and Farmland Potato/Rose supply to item-production chain timing.
- Keep E-mode timer, power draw and worker-staffed elapsed time as separate methods.

## 6. Sources inspected

- `docs/homeland/facilities/aniipod-maker.md`
- `docs/homeland/facilities/dance-pad-polisher.md`
- `docs/homeland/facilities/tidewhisper-sandcastle.md`
- `docs/homeland/facilities/nimbus-bed.md`
- `docs/homeland/facilities/dewy-house.md`
- `docs/homeland/facilities/starfall-hammock.md`
- `docs/homeland/facilities/floral-windmill.md`
- `data/homeland/resources/canonical-items-and-dependency-edges.json`
- Facility source links and snapshots are retained in each focused facility audit.

## 7. Status

**Coverage:** 7/7 facilities; 20 canonical formulas.  
**Normalization:** Formula identities exist; family restrictions, environment, Resource Detector and timing constraints are not yet fully represented as typed calculation inputs.  
**Live verification:** Not performed.  
**No recipe or yield values were changed by this audit.**
