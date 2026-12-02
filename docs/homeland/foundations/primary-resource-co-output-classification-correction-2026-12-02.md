# Primary Resource Co-Output Classification Correction — 2026-12-02

**Status:** Source-level correction; live-client replication remains pending  
**Scope:** Woodland and Mine outputs, HPF-1B and the RV6–22 dual-chain model  
**Supersedes:** Any wording in earlier checkpoints that describes Wood Block or Mineral Sand as a separate timed formula or merely an unspecified passive byproduct.

## Finding

The current AniimoTools station pages, marked “Sources: In the game · checked 27 Nov 2026” and dated 28 November 2026, list Wood Block and Mineral Sand in the same Product cell as the main resource output. They are therefore best represented in the canonical model as **co-outputs of the same production batch**, not independent formulas and not separately timed jobs.

### Woodland co-output map

Each seed-based Woodland batch produces its named material plus Wood Block. The captured current level mapping is:

| Woodland level | Wood Block co-output per batch | Representative primary output |
| --- | ---: | --- |
| Lv1 | 1 | Willow Wood ×5 |
| Lv2 | 8 | Bamboo ×10; Lemon ×8 |
| Lv3 | 21 | Cherry Blossom ×7; Apple ×8; Maple Syrup ×9; Quick Bamboo ×23 |
| Lv4 | 47 | Palm Bark ×6; Chestnut ×7; Walnut ×6; Quick Lemon ×42 |
| Lv5 | 75 | Natural Rubber ×3; Coconut ×5; Quick Maple Syrup ×30 |
| Lv6 | 122 | Cocoa ×6; Orange Flower ×8; Quick Coconut ×8 |

The Wood Block co-output is shared by regular and Quick formulas at the same Woodland level. The source also specifies environment and Ecological Module gates on individual outputs; these remain formula metadata, not extra Wood Block jobs.

### Mine co-output map

Each Mine batch produces its named mineral plus Mineral Sand:

| Mine level | Primary output per batch | Mineral Sand co-output |
| --- | --- | ---: |
| Lv1 | Rock ×6 | 3 |
| Lv2 | Clay ×10 | 16 |
| Lv3 | Shell ×6 | 32 |
| Lv4 | Copper Ore ×5 | 56 |
| Lv5 | Quartz Ore ×4 | 86 |
| Lv6 | Gem ×2 | 122 |
| Lv7 | Silver Ore ×2 | 165 |

The Mine page also confirms the existing workload, Earth ability recommendation, level/RV unlock, storage, power draw, placement and Electric-mode metadata. Electric mode changes execution timing and power use; it does not create a separate Mineral Sand formula in the source model.

## Data-model correction

Represent each resource job as one formula with multiple output edges:

- Formula → primary output item + co-output item(s).
- One shared batch count and execution clock governs all outputs from that job.
- Co-output quantities must not be added as independent production batches or assigned a second timer.
- Downstream consumers should point to the co-output item exactly as they point to the primary output.
- Preserve source-native row presentation separately where a source displays the co-output as a second product label.

This is important for both the dependency graph and throughput: Woodland capacity simultaneously supplies crop/tree products and Wood Blocks; Mine capacity simultaneously supplies ores/rock and Mineral Sand. A model that treats the co-output as a separate job would double-count worker time and facility throughput.

## Impact on existing calculations

The previously calculated Wood Block and Mineral Sand demand totals are unchanged by this semantic correction, because the dual-chain model already used the level-specific quantities as outputs of the relevant Woodland/Mine batches. The corrected interpretation strengthens the production model and removes ambiguity about whether separate collection jobs exist.

The following remain unchanged and unverified in the live client:
- RV22 maximum-cap Woodland supply floor and all phased progression limitations.
- Mine steady-state throughput scenarios and staffing assumptions.
- RV21/RV22 Microcrystalline Ore Plate demand conflict (four-source convergence versus Aniiland/AniimoWiki outliers).
- Hauling, storage-buffer, worker assignment and sustained power behavior.

## Provenance and limitations

Primary source pages:
- AniimoTools Mine (page dated 28 Nov 2026; says in-game checked 27 Nov 2026): https://aniimotools.dev/systems/homeland/stations/mine/
- AniimoTools Woodland (page dated 28 Nov 2026; says in-game checked 27 Nov 2026): https://aniimotools.dev/systems/homeland/stations/woodland/
- AniimoPlay facility index (build 1.1.3846247; checked 31 Oct 2026): https://aniimoplay.com/homeland/facilities
- Beskor/Aniimo.gg recipe index: https://aniimo.gg/homeland/recipes/

AniimoTools identifies itself as an unofficial fan-maintained resource. Its station pages explicitly label the relevant data as checked in-game; this is stronger than an unverified community transcription, but it is still not an official developer statement or a fresh independent client test performed in this research pass. AniimoPlay's Mine detail URL remains inaccessible through the current retrieval route; its index count is accessible. Do not state that the AniimoPlay Mine detail gap has been closed.

## Acceptance impact

- HPF-1B Gate C: still IN PROGRESS; cross-source station coverage and the Beskor Farmland section remain incomplete.
- HPF-1B Gate D: advances in semantic normalization, but remains IN PROGRESS until all canonical items, aliases and downstream edges across the full 23-station network are complete.
- HPF-1B Gate E: remains OPEN pending operational baseline, live-client checks and logistics.
- HPF-1A remains ACTIVE; its full A–G exit gates are not closed by this correction.
- Overall Aniimo foundation estimate remains 85% qualitative and unchanged.

Last updated: 2026-12-02.
