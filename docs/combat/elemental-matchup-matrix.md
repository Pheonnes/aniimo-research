# Aniimo Elemental Matchup Matrix

**Research date:** 2026-12-01  
**Scope:** all 9 attacker elements × all 9 defender elements (81 ordered matchups).  
**Evidence:** community database transcription; not a live-client damage test.

## Damage multipliers

- Super-effective: ×1.6
- Neutral: ×1.0
- Resisted: ×0.625
- Immunities: none reported by the source.
- Every element resists itself except Dark, which deals neutral damage to Dark.

The table is attacker by row and defender by column.

| Attacker ↓ / Defender → | Fire | Water | Grass | Lightning | Ice | Earth | Wind | Light | Dark |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Fire | 0.625 | 0.625 | 1.6 | 1.0 | 1.6 | 0.625 | 1.0 | 0.625 | 1.0 |
| Water | 1.6 | 0.625 | 0.625 | 1.0 | 0.625 | 1.6 | 1.0 | 0.625 | 1.0 |
| Grass | 0.625 | 1.6 | 0.625 | 1.0 | 1.0 | 1.6 | 1.0 | 0.625 | 1.0 |
| Lightning | 1.0 | 1.6 | 1.0 | 0.625 | 0.625 | 0.625 | 1.6 | 1.0 | 1.0 |
| Ice | 0.625 | 1.6 | 1.0 | 1.6 | 0.625 | 0.625 | 1.0 | 1.0 | 1.0 |
| Earth | 1.6 | 0.625 | 0.625 | 1.0 | 1.6 | 0.625 | 1.0 | 1.0 | 0.625 |
| Wind | 1.0 | 1.0 | 1.6 | 0.625 | 1.0 | 1.0 | 0.625 | 1.0 | 1.6 |
| Light | 1.0 | 1.0 | 1.0 | 0.625 | 1.0 | 1.0 | 1.6 | 0.625 | 1.6 |
| Dark | 1.0 | 0.625 | 1.6 | 1.6 | 1.0 | 1.0 | 0.625 | 1.6 | 1.0 |

## Practical reading

- Choose the attacking element from the row and the opponent's element from the column.
- A ×1.6 matchup is a 60% increase over neutral before other modifiers; ×0.625 is 37.5% below neutral.
- The inverse matchup is not necessarily reciprocal. Example: Fire into Grass is ×1.6, while Grass into Fire is ×0.625; this pair happens to be reciprocal, but do not assume that for every pair.
- Team coverage should be assessed against the encounter's actual form typing, not only its species' base form. Regional and Prismana forms may change one or both elements.

## Dual-element defenders

AniimoVerse's chart page states that a dual-type Aniimo takes both elemental matchup effects and that the resulting multiplier is the product of the two matchups. Under that reported rule:

`Combined multiplier = multiplier(attacker, defender element 1) × multiplier(attacker, defender element 2)`

Examples calculated from the published chart:

| Attacking element | Dual defender | Calculation | Combined |
| --- | --- | --- | ---: |
| Fire | Water / Ice | 0.625 × 1.6 | 1.0 |
| Fire | Earth / Grass | 0.625 × 1.6 | 1.0 |
| Water | Fire / Ice | 1.6 × 0.625 | 1.0 |
| Lightning | Water / Ice | 1.6 × 0.625 | 1.0 |
| Dark | Fire / Grass | 1.0 × 1.6 | 1.6 |

These are arithmetic consequences of the source's stated dual-type rule, not measured damage samples. Verify the calculation in the client before using it for a high-cost investment or encounter breakpoint.

## Confirmed dual-type list in the source snapshot

AniimoVerse lists 17 dual-type Aniimo: Inferlupa, Glacy, Leafy, Hexxin, Budclaw, Shrubclaw, Somniwing, Lavazar, Magmarex, Reefish, Coraliz, Bubbeep, Glameep, Salabask, Crocobask, Jabster and Hoptail.

This is a source-reported list, not a guarantee that no additional forms or newly released records have dual typing. Store typing at the form level; a family-level element label can conceal regional/form changes.

## Research implications

1. The matrix is directional: do not reverse attacker and defender axes.
2. Dual-element defensive typing may neutralize a single-type advantage when one component is weak and the other resists; calculate both components.
3. Use form-specific typing when selecting a counter squad.
4. Keep same-element bonuses, Elemental Boost, Damage Amp, Final Damage and debuff effects in separate modifier categories; do not fold them into this base type chart.
5. The multiplier table does not establish the damage formula, defense routing, crit order or additive/multiplicative order of other bonuses.

## Evidence and confidence

- AniimoVerse type chart: 81 cells, ×1.6 / ×1 / ×0.625, no immunities, verified by its page on 2026-08-10. Community database; confidence: medium-high for transcription, not primary in-client evidence.
- AniimoVerse dual-type section: reports 17 dual types and product-of-both-matchups rule. Confidence: medium; requires client validation.
- No controlled in-client damage tests were conducted during this research pass.

## Sources

- [AniimoVerse Type Chart](https://www.aniimoverse.com/type-chart) — full 9×9 table and dual-type note.
- [AniimoVerse Aniilog](https://www.aniimoverse.com/aniilog) — species, form and element index.
- [Cozy Game Guides Aniilog](https://cozygameguides.com/aniimo/aniilog/) — 118 base Aniimo / 252 forms snapshot, updated 2026-10-30; useful independent roster comparison.
