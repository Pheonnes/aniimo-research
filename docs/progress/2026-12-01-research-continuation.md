# Research Continuation — 2026-12-01

## Branch and safety
- Repository: https://github.com/Pheonnes/aniimo-research
- Working branch: `infra/foundation-2026-12-01`
- All changes in this continuation were non-destructive commits to the named feature branch.
- No changes to `main`; no merges, pull requests, deletions, permission changes, or app installations.

## New structured research outputs
- `data/pathfinder-whisperwake-roster.json`: expanded pre-November-26 roster of all 14 named Whisperwake Pathfinders, with coordinates, Round 1 and Round 2 teams, levels, recommended elements, Round 2 effects, unlock conditions, and first-clear reward groups.
- `data/aniimo-database-source-inventory.json`: source-specific catalogue and mechanics count ledger preserving differing counting scopes and explicitly recording conflicts.
- `tests/test_validation.py`: regression tests for preserving the 265 vs 277 catalogue count distinction, 355 vs 605 skill-count discrepancy, and 14 named trainer vs 13 map-marker distinction.

## New findings

### Whisperwake Pathfinder roster
- MOANIIMO's November 2 guide enumerates 14 named trainers across Crescent Bay, Wildwater Gorge, Rosy Mirelands, and Cloudreach Falls.
- It provides world coordinates, both-round levels, Round 1/2 teams, Round 2 battle effects, recommended elements, and reward groupings.
- Kiko has separate Round 1 and Round 2 coordinates. Kiko requires a Coinwisp rescue before the challenges appear.
- Tito's challenge appears on a leaf in Rosy Mirelands after handing over one Incredible Egg in Mirrorsea Village.
- Nicoletta is listed as appearing during storms; Phoebe during daytime; Antara requires a quest.
- The map layer count remains 13 Pathfinder Challenge markers, with 2 separate Elite Challenge markers. The 14 trainer names and 13 map markers are not proven to be one-to-one. Conditional appearances and Kiko's separate round coordinates complicate comparison.
- All trainer data is explicitly a pre-patch community snapshot. It is not current post-November-26 evidence.

### Catalogue and skills count reconciliation
- Aniimoplay's November 2 AniimoDex reports 124 base Aniimo + 141 variants = 265 expanded entries.
- AniimoVerse's Aniilog reports 124 Aniimo, 277 forms, 9 elements, and a displayed count of 605 skills.
- AniimoVerse's dedicated skills index reports 355 skill records: 282 Combat, 53 Ultimate, and 20 Innate. Ultimate may be a subset of Combat; do not sum categories until semantics are established.
- AniimoVerse's game database summary also reports 355 skills, 72 traits, and 32 mobility abilities.
- The 605 Aniilog skill figure and 355 dedicated skill records have different/unclear counting units. Both are retained as conflicting source assertions.
- AniimoVerse describes 16 species and 17 alternate-form portraits in client files without journal entries; source says these have no associated stats, skills, or spawn data. They are not included in the released roster without further evidence.
- The 18 guide-only records remain a separate reconciliation category and are not added to the 265 total.

## Official patch evidence re-check
Official November 26 update notice:
https://www.aniimo.com/newslist/detail/100312
- Published November 23, 2026.
- Confirms Safari requirements were reduced for levels 41–54 and affected players receive in-game mail compensation.
- Does not disclose per-level new requirements, before/after counts, or exact compensation quantity.
- The 500 Glimmer stated in the notice is maintenance compensation, not Safari compensation.
- Confirms some Whisperwake Pathfinder Challenges were reduced in level and difficulty, but does not name trainers or replacement round levels.

## Validation
- Previous latest known successful Actions run: https://github.com/Pheonnes/aniimo-research/actions/runs/46785152676
- The run's `validate` job completed successfully: JSON/status validation, regression tests, and Python compilation all passed.
- New commits in this continuation:
  - `2ceace266971b48949818a5aba2c8fdae1c18b36` — 14-trainer Pathfinder roster.
  - `dcdf78fbbd37a14046733403786bcdfc4631a965` — catalogue and mechanics source inventory.
  - `cc60d3d31b084416c52ff3593487636d8129fd90` — regression tests for count conflicts and Pathfinder scope.
- The workflow is configured to run on feature-branch pushes. Confirm the new head's run result before treating these latest additions as CI-verified.

## Open blockers and conflicts
- Safari exact requirements and exact compensation mail quantity: BLOCKED pending client progression/mail evidence.
- Post-November-26 Pathfinder trainer identities, revised levels, teams and effects: BLOCKED pending client challenge screens or reliable updated source.
- Crescent Bay's three individual Legendary challenge names/objectives: BLOCKED pending in-game Dreamfoam Ode badge details.
- 14 named Whisperwake trainers vs 13 Pathfinder markers: CONFLICTING EVIDENCE pending coordinate-level marker reconciliation.
- 265 expanded entries vs 277 forms, and 605 Aniilog skills vs 355 skill records: CONFLICTING EVIDENCE pending row-level and counting-unit reconciliation.
- Homeland source count discrepancy remains: AniimoVerse search metadata says 783 formulas while its detailed page says 640; Aniimo France reports 240 recipes across 22 facilities. These counts remain separate until record-level matching.

## Next priorities
1. Fetch and compare the new feature-branch Actions run; correct any routine validation defects.
2. Extract the 124 base Aniimo detail records (six stats, elements, role, skills, traits, habitats, evolution) with source provenance.
3. Extract dedicated skill records including Power, EP cost, effect, and learner list; resolve the 355 vs 605 counting units.
4. Compare the 141 Aniimoplay variant rows with the 277 AniimoVerse forms and map the 18 guide-only records without forcing totals.
5. Continue Homeland formula, facility, worker, and RV component row-level reconciliation.
6. Keep Safari compensation, post-patch trainer changes, and Dreamfoam Ode challenge objectives blocked until direct evidence appears.

## Dreamfoam Ode follow-up
- Added the four published Dreamfoam Ode badge requirements: unlock Legendary Crescent Glow; own one Sparkling Prismana Gachapus; reach Prismatic research tier for Bubbeep; reach Prismatic research tier for Popapus.
- Recorded that Dreamfoam Ode awards title Poet and the Heart Bond skill.
- The individual three Legendary Crescent Bay challenge names/objectives needed to unlock Legendary Crescent Glow remain unavailable in public sources and remain BLOCKED.
- Sources: https://aniimo.gamevault.in/en/achievements/badges/dreamfoam-ode/ and https://aniimotools.dev/achievements/
- Updated `data/pathfinder-whisperwake-baseline.json` and added a regression test preventing the four badge requirements from being misrepresented as the three challenge names.
- Additional commits:
  - `42bf898d6955cd7356148a1dbd2d4f5a2d4c2d2e` — Dreamfoam Ode badge requirements and provenance.
  - `70e20518fa306c857fc1eeb25d23d5711c19b924` — regression test for the unresolved challenge names.

## Aniilog identity index
- Transcribed all 124 visible AniimoVerse Aniilog index rows into `data/aniilog-species-index.json`, preserving source numbers, names, displayed stage, displayed combat role, and separate source scopes.
- Source-row partition: 86 numbered main-roster rows, 29 Whisperwake rows, and 9 special/additional rows (124 total).
- This is a source-index transcription only; it is not being treated as the separate project's 124 base-form scope. Source numbering gaps are preserved rather than backfilled.
- The index does not yet claim six stats, elements, skills, traits, habitats, evolution conditions, or Resonance Training; those require detail-page extraction.
- Added a regression test for the 124-row partition.
- Source: https://www.aniimoverse.com/aniilog (accessed 2026-12-01; page rechecked date shown as 2026-08-26).
- Additional commits:
  - `9e1bdd2eeeb154fba49c7965148d843bd4bc0fa1` — 124-row source identity index.
  - `e3b24cc2272f3a911c67077080a16af31d72ec20` — index partition regression test.

## Detailed Aniimo extraction pilot
- Added `schemas/aniimo-detail.schema.json` to represent separate base stats versus observed level projections, full skill records, forms/evolution, field data, Homeland abilities, traits, mobility, habitats and Resonance Training.
- Added `data/aniimo-detail-records.json` with the first detailed record: Coraliz.
- Coraliz record includes Earth/Water elements, Nova/REGEN role, level-60 observed six-stat projection, Water Lv.2 / Earth Lv.3 / Hauling Lv.3 Homeland abilities, Coral Cluster Reef trait, Swim Lv.1, five skill entries (three combat, one innate, one ultimate), two forms, Reefish evolution requirements, Crescent Bay habitat evidence, and all seven Resonance Training stages / 21 training levels.
- Base stats remain null because the source's visible values are a Level 60 projection, not an unambiguous base-stat block. No values were promoted to base stats.
- Updated skill-section normalization to classify `Ultimate` / `Ultimate Skills` separately from Combat and Innate; added regression coverage against the previous classification defect.
- Extended source provenance schema to support `community_map` source records.
- Sources: https://www.aniimoverse.com/aniilog/coraliz and https://aniimo.gamevault.in/en/world/crescent-bay/ (accessed 2026-12-01).
- Additional commits:
  - `a4c0a32997b0f79069de7ce093ee31e1c31873c4` — detailed Aniimo record schema.
  - `d5e782b183b8326325d65e73accc3f97053be117` — provenance schema supports map sources.
  - `6916a0e62aeae1a1b7a271a0c1968b80e03b4a7b` — first detailed Coraliz record.
  - `deb306671e9ac1b88ac7eef4482e5c0a48cbbf49` — explicit Ultimate section classification.
  - `07edd467940f4d7e332653288f3d98fd34add142` — regression tests for Ultimate and detailed extraction.

## Second detailed Aniimo record
- Added Emberpup to `data/aniimo-detail-records.json`.
- Captured Fire element, Lumin/DPS role, level-60 observed six-stat projection, Fire Lv.1 and Hauling Lv.1 Homeland abilities, Scorching Flames trait, Hustle mobility, three forms, Breezy Plains spawn count, four skills with Might/EP/Break/cooldown, first evolution requirement, and seven Resonance Training stages / 21 levels.
- As with Coraliz, base stats remain null; the source page exposes a Level 60 projection, not a clearly identified base-stat block.
- The detailed-record regression test now covers both records and confirms observed projections are not mislabeled as base stats.
- Source: https://www.aniimoverse.com/aniilog/emberpup (accessed 2026-12-01).
- Additional commits:
  - `62c968595755a6c545ad833993b4aca79fa703e2` — Emberpup detailed record.
  - `8d6dbf0ef7b43390c6c33deef662ebe407c457a6` — Emberpup extraction regression test.

## Detailed-record CI validation hardening
- Added dependency-free structural validation for `data/aniimo-detail-records.json`: required fields, allowed scopes/statuses, separate base-stat and observed-stat structures, classified skill sections, provenance presence, and Resonance Training stage/level arithmetic.
- The validator now fails closed on an unclassified skill section rather than silently treating it as another category.
- Added regression tests for valid detailed records and an injected invalid `utility` section.
- Additional commits:
  - `a92ba2d45cc39ea0ca7961990db232373602b84d` — detailed-record structural validation.
  - `4b87cc5b2aabb78bbc2bf6dbb1fbc7fa96455b7e` — validation regression tests.

## Final repository readback for this continuation
- Read back the Aniilog index (124 rows), detailed Aniimo records (2 records), detailed schema, provenance schema, validator, tests and this progress log from the feature branch.
- Both detailed records parse as JSON; all nested status values use the permitted vocabulary.
- Coraliz and Emberpup each retain 7 Resonance Training stages and 21 level rewards. The records keep Level 60 observed projections separate from unknown base stats.
- The regression suite now contains 15 test methods. The workflow is configured to run validation, regression tests and Python compilation on every push to `infra/**`.
- Latest feature-branch commit at this readback: `aaf543816712111cc6b4dc811b82e25d2240561e`.
- Branch comparison against `main`: 42 commits ahead, 0 behind; no merge or changes to `main`.
- CI status for this latest head remains IN PROGRESS / not independently confirmed: the connected GitHub action exposes job details for a known run ID but does not expose a push-run listing or workflow-dispatch action. The latest previously inspectable run `46785152676` passed, but it predates these latest data/validator changes. Do not label the latest head CI-verified until its run is retrieved.


## Safari Lv. 41–54 community-table reconciliation
- Updated `data/patch-history.json` with the supplied 14-row pre-/post-November-26 Safari requirement table, per-level differences and post-patch cumulative totals.
- Recorded the table under the `community_guide` source tier with display label `PROVISIONAL (Community-Verified)`; formal dataset status remains `PARTIALLY VERIFIED` to preserve the repository's controlled status vocabulary.
- The table reconciles to 116,900 pre-patch Safaris, 90,300 post-patch Safaris and a 26,600 reduction. The post-patch cumulative total at Lv. 54 is 139,675, using the Lv. 40 baseline of 49,375.
- Source provenance: AniimoVerse leveling guide (updated 2026-11-14) supports the pre-patch rows and cumulative baseline. Wikily Safaris item page is recorded as the attributed community source for the post-patch table; its retrieved page confirms the Safaris resource context but does not expose the per-level table in the fetched text. The post-patch values are therefore explicitly retained as a supplied community transcription, not represented as official-client verified.
- Official notice 100312 independently confirms that requirements were reduced for Lv. 41–54 and affected players receive mail compensation. It does not publish the numeric table or progression-mail formula.
- Kept the exact per-level progression-compensation formula null and labelled it `PENDING IN-GAME SCREENSHOT`. Recorded the 500 Glimmer reward separately as maintenance compensation for accounts registered before Season 2.
- Added `validate_safari_patch_table` to `scripts/validate_data.py`. It checks the 14 contiguous levels, each per-level difference, post-patch cumulative arithmetic, aggregate totals, provisional status label, null mail formula and separate 500 Glimmer maintenance reward.
- Added three regression tests covering the table and aggregate totals, injected post-patch total corruption, and prevention of a fabricated mail formula.
- GitHub commits:
  - `89d2e1db0974f5218cab83b23ff9f65aff1b8968` — provisional Safari table and compensation evidence split.
  - `0963b9b2f07b94ea93062e9072cc53287e380b06` — Safari validator and arithmetic checks.
  - `81a27eea60e37e38758cdd7fd713b690b22354a7` — Safari regression tests.
  - `dd28a0279ce5e66402ee5e9b8e71462451a74abd` — research register and source-tier update.
- Validation status: regression checks are added but have not yet been independently executed against the latest pushed branch head; confirm the new GitHub Actions run before marking this update CI-verified.


## Whisperwake Pathfinder cross-check — 2026-12-02

- Independently checked AniimoGuide's Pathfinder Challenge database (updated Nov 2): it reports 14 Whisperwake Isles category entries and publishes Round 1/Round 2 trainer data.
- Preserved the 14 named-trainer vs 13 Pathfinder marker mismatch from SenseOS and AniimoWiki. The guide's category count corroborates the 14-name roster, but does not prove unique one-to-one map marker mapping.
- Reconfirmed official Nov 26 notice only says some Whisperwake Pathfinder Challenges had levels/difficulty lowered; no affected names or revised levels are published.
- Kept all AniimoGuide values as pre-patch historical baseline; current affected-trainer mapping remains BLOCKED.
- Added a source record and explicit post-patch evidence boundary to `data/pathfinder-whisperwake-roster.json`; expanded the completion tracker evidence; added a regression test preventing pre-patch data from being promoted to current post-patch values.
- Detailed-record coverage unchanged: 2/265 = 0.75%. Aniilog source index remains 124/124 transcribed; identity reconciliation remains IN PROGRESS.
