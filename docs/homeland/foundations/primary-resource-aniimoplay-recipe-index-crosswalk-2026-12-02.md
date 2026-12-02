# AniimoPlay Primary-Resource Recipe Index Crosswalk — 2026-12-02

**Status:** Row-level Mine coverage recovered through the complete recipe index; facility-detail URL limitation remains  
**Scope:** Farmland, Woodland, Mine and Well source definitions in AniimoPlay  
**Parent:** HPF-1B Primary Resource Systems Catalogue & Yield Baselines

## Key correction

The AniimoPlay Mine facility-detail URL remains inaccessible through the current retrieval route, but the data gap is no longer present: AniimoPlay's separate Homeland Recipes index exposes the complete Mine group, including every primary output, its Mineral Sand quantity, workload, recommended Earth level, RV unlock and displayed sale value.

The recipe index was updated 29 October 2026 and identifies build 1.1.3846247. The facility index was updated 31 October 2026 and lists Mine as seven facility recipes. The recipe index lists eight Mine entries because it represents Mineral Sand as an additional standalone byproduct record as well as showing Mineral Sand in each primary batch's output. This is a representation difference, not an eighth timed mining job.

## Mine crosswalk

| Mine level | Main output per batch | Mineral Sand co-output | Workload | Earth requirement | RV unlock |
| --- | --- | ---: | ---: | ---: | ---: |
| Lv1 | Rock ×6 | 3 | 900 | Lv1 | RV3 |
| Lv2 | Clay ×10 | 16 | 2,250 | Lv2 | RV6 |
| Lv3 | Shell ×6 | 32 | 2,250 | Lv2 | RV9 |
| Lv4 | Copper Ore ×5 | 56 | 2,700 | Lv3 | RV12 |
| Lv5 | Quartz Ore ×4 | 86 | 2,700 | Lv3 | RV15 |
| Lv6 | Gem ×2 | 122 | 2,700 | Lv3 | RV18 |
| Lv7 | Silver Ore ×2 | 165 | 2,700 | Lv3 | RV21 |

The separate AniimoPlay Mineral Sand entry says “with the main harvest” and “collected with the main harvest.” The main Rock-to-Silver Ore records also display “Makes [primary output] + [Mineral Sand].” Canonical representation: one Mine formula/execution record with two output edges, not a standalone Mineral Sand timer.

## Woodland crosswalk

AniimoPlay's recipe index lists 18 Woodland records, while its facility index, AniimoTools, Metabot and Beskor list 17 formula identities. The extra index record is the standalone Wood Block byproduct entry. Each main Woodland formula also displays Wood Block in the same harvest:
- Lv1: Wood Block ×1
- Lv2: ×8
- Lv3: ×21
- Lv4: ×47
- Lv5: ×75
- Lv6: ×122

The separate Wood Block index record says it is produced “with the main harvest” and “collected with the main harvest.” The formula graph must therefore attach Wood Block as a co-output edge to each applicable Woodland formula. Do not assign a second crop timer or double-count the batch.

## Farmland and Well crosswalk

AniimoPlay's recipe index exposes:
- Farmland: 25 rows, including the two Harvest Moon season rows and the Magical Wonder Night season rows. The current Tools detail table separately reports 23 rows and omits the two ended Harvest Moon rows, while the Tools index retains 25. See the dedicated [Farmland cross-source reconciliation](farmland-cross-source-scope-reconciliation-2026-12-02.md).
- Well: 10 rows, including all five Quick/normal pairings and Snowmelt Cold Spring normal/Quick. This matches the AniimoPlay facility index's 10 Well recipes. The Aniimo Camp visible list omits the two Snowmelt Cold Spring formula identities and their Electric alternatives; retain that source gap separately.

## Source-count interpretation

Do not treat every item row on AniimoPlay's recipe index as a unique facility formula. Its resource index deliberately surfaces byproducts as standalone searchable rows while also displaying those same byproducts inside the primary batch's output field:
- Woodland: 17 main resource formulas + one Wood Block byproduct index row = 18 index records.
- Mine: 7 main mining formulas + one Mineral Sand byproduct index row = 8 index records.
- Farmland: 25 rows in the index, with source page scopes distinguishing the 23 current detail-table rows from the two ended Harvest Moon rows.
- Well: 10 formula rows.

## Evidence and limitations

AniimoPlay recipe index: https://aniimoplay.com/homeland/recipes  
AniimoPlay facility index: https://aniimoplay.com/homeland/facilities  
AniimoTools Mine (28 Nov 2026, marked in-game checked 27 Nov): https://aniimotools.dev/systems/homeland/stations/mine/  
AniimoTools Woodland (28 Nov 2026, marked in-game checked 27 Nov): https://aniimotools.dev/systems/homeland/stations/woodland/

AniimoPlay is an independent source using build 1.1.3846247; its recipe index is dated 29 October 2026. AniimoTools provides a later 28 November in-game-checked station record. These are source observations, not an official developer guarantee or a fresh client test in this pass.

## Milestone impact

- HPF-1B Gate C: the Mine row-level data gap is closed through the AniimoPlay recipe index. The Mine facility-detail route remains inaccessible, but its seven main formulas and co-output quantities are available from the recipe index and corroborated by AniimoTools/Metabot. Beskor Farmland visibility is also now closed.
- HPF-1B Gate D: co-output representation is normalized for Woodland and Mine; full canonical IDs, aliases and all downstream edges across the 23-station network remain IN PROGRESS.
- HPF-1B Gate E: remains OPEN pending full operational timing, storage, hauling, power, climate and live-client validation.
- Overall foundation remains 85% qualitative and unchanged.

Last updated: 2026-12-02.
