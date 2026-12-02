# Research Progress — 2026-12-02

## Branch and safety
- Repository: https://github.com/Pheonnes/aniimo-research
- Working branch: `infra/foundation-2026-12-01`
- No changes made to `main`; no merge or pull request created.
- All repository writes in this checkpoint were non-destructive feature-branch commits.

## Completed this checkpoint
- Added architecture and provenance schemas.
- Added catalogue scope ledger keeping 124 base forms, 141 reported variants, 265 expanded entries, and 18 guide-only records separate.
- Added structured November 26 patch history with explicit unknowns for Safari counts/compensation and Pathfinder trainer changes.
- Added pre-patch Whisperwake Pathfinder baseline for all eight Crescent Bay trainers.
- Added Crescent Bay three-Legendary-challenge requirement as a blocked research item pending in-game challenge detail evidence.
- Added dependency-free JSON/status validation and skill-section normalization.
- Added regression tests for Combat, Innate, Traits, Mobility, legacy headings, unknown headings, catalogue count boundaries, and patch unknowns.
- Updated GitHub Actions to run on `infra/**` feature branches, validate JSON/status values, run unit tests, and compile Python scripts.
- Read back all created schemas, data files, scripts, tests, and workflow. All four JSON files fetched in this checkpoint parse successfully.

## Key evidence findings
- Official November 26 notice confirms reduced Safari requirements for levels 41–54 and in-game mail compensation, but gives no revised per-level counts or compensation quantity.
- Official notice confirms some Whisperwake Pathfinder levels/difficulty were reduced, but names no affected trainers and gives no new round levels.
- Pre-patch Pathfinder guide reports 14 Whisperwake trainers. The SenseOS map reports 13 Pathfinder Challenge markers and 2 separate Elite Challenge markers. Counts use different source taxonomies; trainer-to-marker reconciliation remains unresolved.
- Crescent Bay region catalogue reports 8 NPC duels: Kiko, Fina, Orso, Challenge Robot 1, Antara, Kaliga, Nicoletta, and Challenge Robot 2.
- Crescent Bay Dreamfoam Ode badge source confirms three Legendary challenges are required after the Gold Crescent Glow badge, but public source does not identify the individual three challenge objectives.
- Aniimoplay Aniidex reports 124 numbered base Aniimo plus 141 regional/Prismana/combat forms = 265. AniimoVerse reports 124 base records. Row-level reconciliation and the 18 guide-only records remain open.
- AniimoVerse Homeland has conflicting formula counts (783 in search metadata vs 640 on detailed page); Aniimo France reports 240 recipes across 22 facilities. Do not normalize these into one count without matching records.

## Validation
- GitHub Actions run https://github.com/Pheonnes/aniimo-research/actions/runs/46785088363 completed successfully on commit `4614685f0f5db1c269b4acfb0ba72a603b206054`.
- The successful run executed JSON/nested-status validation, all regression tests, and Python compilation.
- Earlier runs exposed two defects: a malformed test line and a validator attempting to hash a JSON Schema object as a status value. Both were corrected; the final run passed all steps.
- All newly created JSON files were fetched back from GitHub and passed JSON parsing in the connected execution.
- The workflow now runs automatically on pushes to `infra/**` feature branches and on pull requests targeting `main`.

## Open blockers
- Safari exact requirements and mail compensation: BLOCKED pending client progression screenshots or mail evidence.
- Post-patch Whisperwake trainer identity/levels: BLOCKED pending client challenge screens or a reliable updated source.
- Crescent Bay individual Legendary challenge objectives: BLOCKED pending in-game Dreamfoam Ode badge details.
- Full 265-form identity matching, skills/stats/habitats/evolution/Resonance Training: IN PROGRESS.
- Homeland formula and RV-cost conflicts: CONFLICTING EVIDENCE.

## Next priorities
1. Reconcile the 14 trainer records against the 13 Pathfinder markers and 2 Elite markers using map coordinates and exact named NPC records.
2. Obtain post-patch client evidence for affected Whisperwake challenge rounds.
3. Obtain Safari level 41–54 progression and mail compensation evidence.
4. Capture Dreamfoam Ode's three Legendary challenge details from the game.
5. Begin row-level Aniimo identity catalogue and skill extraction with provenance.
6. Reconcile Homeland formula sources record-by-record.

## Final validation result
- Latest validation-tested code head: `4614685f0f5db1c269b4acfb0ba72a603b206054`; subsequent documentation-only checkpoint commit: `2896caca5dbdbb6a539a244f30af1f145474b012`.
- GitHub Actions: PASS — https://github.com/Pheonnes/aniimo-research/actions/runs/46785088363.
- No merge to `main`.

## Research batch — Bubbeep profile, skill-count units and validator correction (2026-12-02)

### New structured Aniimo record
- Added Bubbeep Basic Form as record 3/265.
- Captured Grass/Water, Lumin, Heal, six base stats, a separate Level-60 projection, three skill records with Might/EP/cooldown/effects, Bubble Energy, Swim Lv.1, conflicting Bubble Drift/Cloud Float labels, Homeland Grass/Water Lv.1, Glameep evolution and Crescent Bay habitat.
- Captured all seven Resonance stages and 21 training levels. Bubbeep's profile gates are 25/35/45/50/55/60; Coraliz and Emberpup remain 35/35/40/50/60/65. Resonance requirements are per-Aniimo, not universal.
- Kept conflicts: 450 versus historical 467 base stats; 4s versus 3s Bubble Energy tick; current versus legacy skill names; Bubble Drift versus Cloud Float; 105 versus 97 habitat spawn counts. No direct client verification claimed.

### Skill-count reconciliation
- Corrected the prior 355 interpretation: AniimoVerse's 355 unique named rows divide into 282 Combat + 53 Ultimate + 20 Innate. Ultimate is a separate section, not a subset of Combat in that catalogue.
- 605 is provisionally interpreted as per-Aniimo skill assignments. The 605/124 average (4.879) almost exactly matches the historical 459/94 assignment average (4.883); direct row-user summation is still required.
- AniimoTools 384 ability records and AniimoWiki.dev 385 skill IDs agree on Physical 189 and Magical 146 but differ by one Support record (49 versus 50). Exact extra ID unresolved.
- Aniimo.cc reports 481 profile entries across 98 Aniimo; preserved as another scope.

### Validation correction
- A failed Actions run found operational labels under generic `status` keys in Homeland production data. Renamed those fields to `availability_status`, `gate_status` and `listing_status` so the formal research status validator does not confuse availability or event-state labels with evidence verification.
- Added skill census validator and regression tests for section arithmetic, assignment averages, 384/385 discrepancy, Bubbeep's stage gates and the 3/265 coverage metric.
- GitHub Actions rerun is pending after the final documentation commits.

### Coverage checkpoint
- Detailed records: **3/265 = 1.13%** (2 PARTIALLY VERIFIED; 1 CONFLICTING EVIDENCE).
- Aniilog index: **124/124 transcribed**; identity reconciliation remains IN PROGRESS.
- Overall project completion is not represented by the 1.13% detailed-record metric.

### Next research priorities
1. Sum all 355 AniimoVerse skill-row user counts to test the 605 assignment hypothesis.
2. Match AniimoTools' 384 and AniimoWiki.dev's 385 records to isolate the additional Support ID.
3. Continue base-form detailed records using identity-first source mapping; next candidates should be selected where complete skill, habitat, evolution and Resonance data are available.
4. Continue post-November-26 Whisperwake Pathfinder trainer mapping and the three individual Crescent Bay Legendary challenge audit without reusing pre-patch values as current.
## Research batch — Reefish full profile and coverage invariant (2026-12-02)

### Structured record 5/265
- Added Reefish (Whisperwake No.001) with six base stats (453 total), a separate Level-60 projection, Base Magic Attack 66, Earth/Water typing, REGEN role, Basic and Rainstorm/Rainfall forms, trait, mobility, two combat skills plus innate ATK, Homeland abilities, habitats, evolution and Aniilog research.
- Captured all seven Resonance stages and 21 Star-Ups. Reefish's individual profile gates are 25/35/45/50/55/60; its generic system guide example is 35/35/40/50/60/65. Kept the difference explicit.
- Preserved source conflicts: 453 vs historical 486 stat model; Coral Cluster Reef vs Overcharged Coral; Coral Thicket/Quicksand Trap vs Coral Trap/Quicksand Slam; Lv53 vs Lv57 evolution; Rainstorm vs Rainfall naming; No.084 vs Whisperwake No.001 numbering.
- Added 16 research milestones/160 points, four goals, four accessory-slot research levels and the Epidermis Field Note.
- No direct client evidence was available. Record status: CONFLICTING EVIDENCE.

### Coverage and validation
- Detailed records: **5/265 = 1.89%** (2 PARTIALLY VERIFIED; 3 CONFLICTING EVIDENCE; 0 VERIFIED).
- Aniilog index: **124/124 transcribed**; identity reconciliation remains IN PROGRESS; 18 guide-only records remain separate.
- Added validate_research_completion to ensure actual detail-record count, denominator, percentage and status counts agree with the authoritative tracker.
- Added regression tests for Reefish's 453 total, skill section taxonomy, Resonance stage count/gates, research progression, and stale coverage values.

### Files
- data/aniimo-detail-records.json
- data/research-completion.json
- docs/aniimo/reefish.md
- docs/research-register-2026-12-02.md
- docs/progress/2026-12-02-checkpoint.md
- scripts/validate_data.py
- tests/test_validation.py

### Next focus
Continue identity-first detailed records from the remaining Whisperwake roster, using the same six-stat/skill/form/Resonance extraction standard. Keep Pathfinder post-patch trainer details and the three Crescent Bay Legendary challenge cards blocked until the individual in-game screens or equivalent current evidence are available.

### CI correction — 2026-12-02
- The Actions run on parent commit 5d0a066 failed before testing the Reefish commit because the skill-count validator required an older wording for a rule that the dataset already expressed correctly. Updated the validator to accept the current explicit section-versus-school wording as well as the older phrasing.
- Completed Reefish's structured Aniilog progression: 16 milestones/160 points across four goals, four accessory-slot research levels, and the Epidermis Field Note. This closes the missing structured fields referenced by the Reefish regression test.

### CI correction — 2026-12-02
- The Actions run on parent commit 5d0a066 failed before the Reefish commit because the skill-count validator required older wording for a rule the dataset already expressed correctly. Commit 73f97b4 updates the validator to accept both the older wording and the current explicit section-versus-school rule.
- Completed Reefish's structured Aniilog progression: 16 milestones/160 points across four goals, four accessory-slot research levels, and the Epidermis Field Note. The record now matches its regression test.
