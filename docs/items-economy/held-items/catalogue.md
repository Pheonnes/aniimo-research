# Held Item Catalogue — 28 Equipable Types

**Research date:** 2026-12-01  
**Source baseline:** AniimoTools page dated 2026-11-26, cross-checked against Aniimo Wiki's 28-item index and Aniimo Pocket's 31-record inventory group.  
**Evidence class:** community database transcription; no controlled item-proc tests performed.

## Count reconciliation

- 28 equipable Held Item types are currently indexed by AniimoTools and Aniimo Wiki.
- Aniimo Pocket shows 31 records in the Held Items category because it includes three upgrade materials: Basic Held Item Core, Common Held Item Core and Advanced Held Item Core.
- Therefore, 28 equipment types + 3 enhancement materials = 31 category records.
- Aniimoplay's 27-item list and Aniimo Camp's 25-item list are older snapshots; Aniimo Camp's page is not current count authority.
- Floral Rainbow Feather is included in the 28-type list; some older 27-item lists omit it.

## Full equipment index

The “main stat” column is the item's indexed stat category, not a full statement of its advanced effect or best build.

| Held Item | Main stat category | Published Core Effect |
| --- | --- | --- |
| Gargantuan Horn | BREAK | Equipped Aniimo gain +0.7 BREAK per level. |
| Ferocious Fang | Damage Amp | Equipped Aniimo gain +0.7 ATK per level. |
| Giant Tortoise Shell | HP | Equipped Aniimo gain +0.7 P.DEF and M.DEF per level. |
| Spirited Feather | REGEN | Equipped Aniimo gain +0.7 REGEN per level. |
| Heartseeker Pendant | Damage Amp | 50% chance to trigger an additional 10-Might damage hit after landing a critical hit. |
| Vanguard’s Whistle | Damage Amp | +25% Final Damage against targets above 70% HP. |
| Finisher Bell | Damage Amp | +30% Final Damage against targets below 30% HP. |
| Supreme Elixir | Damage Amp | +50% Final Damage, but reduces max HP to 1; does not apply to Support Aniimo. |
| Destiny’s Dice | Damage Amp | Randomizes damage dealt between 70% and 150%. |
| Ambusher’s Cloak | Damage Amp | +25% Damage Amp for attacks in stealth or from behind. |
| Capacitous Battery | Damage Amp | Ultimate damage +30%. |
| Explosive Gloves | Damage Amp | +5% Damage Amp for every 10 EP currently available. |
| Avenging Gear | BREAK | Taking damage grants a Counter Mark; next BREAK damage dealt increases by 30%. |
| Echoing Grimoire | Damage Amp | +5% damage when using the same skill consecutively; stacks up to 5 times. |
| Fission Needles | Damage Amp | Each basic attack has a 50% chance to deal double damage. |
| Auspicious Bell | REGEN | Using a skill has a 20% chance to grant 5 EP. |
| Miraculous Fleece | Enhanced Healing Effect | Transfers 10% of a target’s excess healing to the Aniimo with the lowest HP percentage. |
| Marching Flask | HP | Restores 1.4% HP for every 10 metres moved. |
| Nature’s Breath | HP | After standing still for 3 seconds, enters a rooted state and gains 25% damage reduction; moving ends the effect. |
| Lightning Needle | HP | Continuously deals Lightning damage equal to 2% of max HP to enemies within 3 metres. |
| Heritage Amulet | HP | After taking damage 10 times, grants a shield equal to 4% of max HP for 5 seconds. |
| Rekindling Feather | HP | Revives immediately after becoming Fainted and restores 10% max HP; 180-second cooldown. |
| Pearl of the Sea | REGEN | In water terrain, movement speed +25% and REGEN +15%; lasts 2 seconds after leaving water. |
| Seeds of Spring | HP | Restores 0.5% HP every second while standing on Turf. |
| Floral Rainbow Feather | Damage Amp | Summoned clones deal 30% additional damage. |
| Breathbinder Sash | Crit Rate | After entering battle, gains Momentum every 5 seconds, up to 3 stacks; the next damage skill or Ultimate consumes stacks for +15% Crit Rate per stack for 3 seconds. |
| Riftbreaker Goggles | BREAK | On a CRIT, restores BREAK value equal to 30% of BREAK damage dealt; if BREAK is full, deals an additional 30% BREAK damage to the target. |
| Omenbone Flute | Damage Amp | Inflicting an Elemental Debuff grants +10% All-Round Elemental Boost for 10 seconds, stacking up to 3 times. |

## Enhancement tiers and cost

| Rarity | Maximum enhancement | Advanced effect access | Contract eligibility |
| --- | ---: | --- | --- |
| Rare | +5 | None | No |
| Epic | +10 | Tier 1 at +10 | No |
| Legendary | +15 | Tier 1 at +10; Tier 2 at +15 | Yes, at +15 |

The current AniimoTools source reports the enhancement stat multiplier as +5% per level through +10, then +10% per level from +11 to +15, reaching twice the base stat at +15. It reports 6,750 EXP total from +0 to +15. Core EXP values: Basic 50, Common 100, Advanced 250. Treat these as source-derived planning values and check the live enhancement panel before consuming items.

## Enhancement materials — not equipable items

| Material | Rarity label in item catalogue | EXP value |
| --- | --- | ---: |
| Basic Held Item Core | Rare | 50 |
| Common Held Item Core | Epic | 100 |
| Advanced Held Item Core | Legendary | 250 |

A full +0→+15 Legendary enhancement requires 6,750 EXP, equal to 27 Advanced Cores if using only that grade. This is an arithmetic conversion from the published EXP schedule.

## Acquisition and contract notes

- Held Items reportedly unlock at Student III through the “Promotion: Legacy’s Protection” promotion.
- Reported acquisition routes: Aniimo Trips, Alpha Challenge rewards and exploration chests.
- Current source lists 49 contractable families and 69 signature-skill variants.
- Legendary +15 contract formation is reported to cost 10 Mark of the Strong. Re-contracting also costs Marks in the post-29 October system; verify the exact cost in-client before budgeting.
- A contract enhances a compatible family's signature skill; it does not make every Held Item universally best for that Aniimo.
- Keep Core Effect, Tier 1, Tier 2 and Contract/Pact Effect as separate fields in the detailed database.

## Build-selection rubric

1. Match the item's effect to the actual rotation: basic attacks, repeated skills, Ultimate, stealth/back attacks, elemental debuffs, clones, crit frequency, or BREAK.
2. Classify the damage layer. Damage Amp is reported as additive within its own pool; Final Damage is a separate multiplier.
3. Include survivability trade-offs. Supreme Elixir's 1 HP cap and Nature's Breath movement lock are major constraints.
4. Model uptime and triggers, not just the headline percentage.
5. Include +15 EXP cost and Mark of the Strong opportunity cost before contracting.
6. Do not use game-recommended item lists as proof of a universal best-in-slot ranking.

## Source and confidence register

- [AniimoTools — Held Items & Contracts](https://aniimotools.dev/systems/held-items/) — dated 2026-11-26; 28 types, rarity, enhancement and contract coverage.
- [Aniimo Wiki — Held Items](https://aniimowiki.dev/held-items/) — 28-item index and concise Core Effect transcriptions; current crawl.
- [Aniimo Pocket — Held Items](https://www.aniimopocket.com/items/held-items/) — 31 category records, including the three Held Item Cores.
- [Aniimoplay — Held Items](https://aniimoplay.com/held-items) — 27-item snapshot updated 2026-10-29; retained as an older comparison.

Confidence: 28 equipment names and listed Core Effects = medium-high, cross-indexed community transcriptions. Rarity-specific stat amounts, exact advanced effect breakpoints, drop rates and in-client trigger behavior require item-by-item screen verification. No practical damage/proc testing was conducted in this research pass.
