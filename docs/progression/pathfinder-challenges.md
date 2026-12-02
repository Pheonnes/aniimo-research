

## 2026-12-01 research addendum — taxonomy and current-patch handling

### Elite classification reconciliation

A fresh read of the two specialist catalogs confirms that the disagreement is a classification issue, not a reason to discard either list:

- AniimoGuide's 2026-11-02 data-file-backed index labels **9 badge-holding Elite Pathfinders** and lists nine badge names. It separately reports 77 map-marked trainers and 156 rounds.
- Daily Aniimo's 2026-11-14 guide has an 11-name “Elite Pathfinders never change” table: Wally, Jilly, Loulla, Aster, Wendell, Cecelia, Lita, Kyle, Lainey, Antara and Jieke. The same guide distinguishes the first seven as the fragment-yielding Elite rematch group, and lists Kyle/Lainey and Antara/Jieke with separate rewards.

**Canonical treatment:** maintain three distinct fields in encounter records: (1) has Elite badge, (2) fixed-level/high-end Pathfinder classification used by the guide, and (3) grants Besauce Fragments. Do not collapse these into a single Boolean “Elite” field. Nine badge names and eleven fixed-level names are both preserved as source-specific classifications until the in-game UI labels are audited.

### Official 2026-11-26 update — confirmed current dependencies

The official update notice explicitly confirms:
- Whisperwake Isles main-story access: complete “A New Journey”, reach Pathfinder Lv.50 and Wayfarer III; eligible players receive “A Song from the Sea”.
- “Rainbow of the Ground”: Lv.45 and Wayfarer II.
- Some Whisperwake Pathfinder Challenge levels and difficulty were lowered, but no per-trainer replacement levels were published.
- Some area and Alpha/Omega levels were lowered; listed starting area ranges include Tideblossom Coast 52–57, Crescent Bay 50–55, Rosy Mirelands 56–58, Wildwater Gorge 57–59 and Cloudreach Falls 58–60.
- Safaris required to level from 41 through 54 were reduced, with compensation mailed to affected players; exact replacement thresholds are not stated.

Therefore the old Isles Pathfinder ranges in this document remain a historical pre-patch snapshot, not a current route table. The rule to clear accessible low-level regular Pathfinders before title promotion remains supported for the areas where title scaling applies, but must not be applied to fixed-level Elite encounters as though they scale.

### Reward-route optimization clarified

Daily Aniimo's guide reports 80 total Besauce Fragments: 66 from first wins in Breezy Plains/Astra regular Pathfinder Challenges and 14 from first clears of seven Elite rematches (Wally through Lita). It reports no fragments from regular rematches, Whisperwake Pathfinders, Kyle or Lainey. Forty fragments exchange for one Besauce at Joff, Outpost → Shop → Item Exchange. Treat this as a dated community guide route and preserve exact per-trainer rows before making a completion checklist.

**Practical route:** before each promotion, sweep the accessible regular Pathfinder Challenge markers whose levels are below your current team; then decide whether rematches are worth their fixed first-clear rewards. Do not delay required story/title progression solely to clear every encounter if the roster cannot beat them reliably. Elite fights do not become easier by postponing them if their levels are fixed; attempt them when the team can clear within the five-minute Twine timer.

### Source recheck — 2026-12-01

- [AniimoGuide Pathfinder database](https://aniimoguide.com/pathfinder-challenge), updated 2026-11-02; 77 trainers, 156 rounds, 9 Elite badge holders; data-file reference build 1.1.3846247.
- [Daily Aniimo Pathfinder guide](https://dailyaniimo.com/guides/pathfinder-challenges), updated 2026-11-14; title scaling, 11-name fixed-level table, first-clear rewards and 80-fragment route.
- [Official November 26 update notice](https://aniimo.com/newslist/detail/100312), published 2026-11-23; exact new story gates and qualitative reductions.

**Status change:** source disagreement is better classified, but per-trainer post-patch Isles levels and in-client Elite labels remain unresolved.
